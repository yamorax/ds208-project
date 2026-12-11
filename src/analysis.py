"""Describe first sets from the lower-ranked player's point of view."""

import re

import numpy as np
import pandas as pd

# Ordinary completed sets. Tiebreak points in parentheses never count as games.
SET = re.compile(r"6-[0-4]|[0-4]-6|7-5|5-7|(?:7-6|6-7)(?:\(\d+\))?")
STOP = re.compile(r"\b(?:RET|DEF|ABD|ABN)\b", re.I)
KEY = ["tourney_id", "match_num"]
EVENTS = {"Doha", "Dubai", "Indian Wells", "Miami", "Madrid", "Rome",
          "Montreal", "Cincinnati", "Beijing", "Wuhan"}


def parse_score(score):
    """Return (winner's games, loser's games) per set for a completed match."""
    tokens = str(score).split()
    if len(tokens) not in (2, 3) or not all(SET.fullmatch(t) for t in tokens):
        raise ValueError(f"Unexpected best-of-three score: {score}")
    sets = []
    for token in tokens:
        games = token.split("(")[0]
        left, right = games.split("-")
        sets.append((int(left), int(right)))
    # The recorded winner must win exactly two sets and win the last one.
    if sum(a > b for a, b in sets) != 2 or sets[-1][0] < sets[-1][1]:
        raise ValueError(f"Score contradicts the recorded winner: {score}")
    return sets


def underdog_margin(left, right, upset):
    """A positive margin means the underdog won set one."""
    winner_margin = left - right
    return np.where(upset, winner_margin, -winner_margin)


def first_set(score, winner_rank, loser_rank):
    """Orient an official winner-first score toward the pre-match underdog."""
    if not all(pd.notna(r) and r > 0 and float(r).is_integer()
               for r in (winner_rank, loser_rank)) or winner_rank == loser_rank:
        raise ValueError("Two different positive integer ranks are required.")
    sets = parse_score(score)
    upset = bool(winner_rank > loser_rank)  # A larger number means a lower rank.
    winner_games, loser_games = sets[0]
    margin = int(underdog_margin(winner_games, loser_games, upset))
    games_for, games_against = sets[0] if upset else sets[0][::-1]
    return {
        "opening_score": f"{games_for}-{games_against}",
        "margin": margin,
        "won_first": margin > 0,
        "won_match": upset,
        "sets": len(sets),
    }


def prepare_matches(season):
    """Audit every row once. Stop on a duplicate key or unknown score format."""
    scope = season.tourney_level.eq("PM") & season.best_of.eq(3)
    draw = season.loc[scope].copy()
    if draw[KEY].isna().any().any() or draw.duplicated(KEY).any():
        raise ValueError("Missing or duplicate tournament and match key.")
    scores = draw.score.fillna("").str.strip()
    walkovers = scores.str.fullmatch(r"W/O|WO|WALKOVER", case=False)
    stopped = ~walkovers & scores.str.contains(STOP)
    completed = draw.loc[~walkovers & ~stopped].copy()
    # Validate scores even on the rows that later fail the ranking check.
    parsed = completed.score.map(parse_score)
    ranks = completed[["winner_rank", "loser_rank"]].apply(pd.to_numeric, errors="coerce")
    valid = (ranks.gt(0) & ranks.mod(1).eq(0)).all(axis=1)
    tied = valid & ranks.winner_rank.eq(ranks.loser_rank)
    keep = valid & ~tied
    audit = pd.Series({
        "Outside scope": int((~scope).sum()),
        "Walkover": int(walkovers.sum()),
        "Retirement or stoppage": int(stopped.sum()),
        "Missing or invalid rank": int((~valid).sum()),
        "Equal ranks": int(tied.sum()),
        "Eligible": int(keep.sum()),
    }, name="records")
    if audit.sum() != len(season) or not keep.any():
        raise ValueError("Check the source file and eligibility counts.")

    m = completed.loc[keep].copy()
    wr = ranks.loc[keep, "winner_rank"].astype(int)
    lr = ranks.loc[keep, "loser_rank"].astype(int)
    upset = wr > lr
    opening = parsed.loc[keep].str[0]
    left, right = opening.str[0], opening.str[1]
    margin = underdog_margin(left, right, upset)
    first_for = left.where(upset, right)
    first_against = right.where(upset, left)
    result = pd.DataFrame({
        "tourney_id": m.tourney_id, "match_num": m.match_num,
        "event": m.tourney_name, "round": m["round"],
        "underdog": m.winner_name.where(upset, m.loser_name),
        "rank": np.maximum(wr, lr),
        "opponent": m.loser_name.where(upset, m.winner_name),
        "opponent_rank": np.minimum(wr, lr),
        "source_score": m.score,
        "opening_score": first_for.astype(str) + "-" + first_against.astype(str),
        "margin": margin, "won_first": margin > 0, "won_match": upset,
        "sets": parsed.loc[keep].str.len(),
    })
    if len(result) != audit["Eligible"] or result.duplicated(KEY).any():
        raise ValueError("The output must contain one row per eligible match.")
    return result.reset_index(drop=True), audit


def summarize(matches):
    """Return counts and unrounded fractions, including all observed winning margins."""
    def count(group):
        wins = int(group.won_match.sum())
        n = len(group)
        return {"wins": wins, "losses": n - wins, "matches": n,
                "win_rate": wins / n if n else float("nan")}

    ahead = matches[matches.won_first]
    behind = matches[~matches.won_first]
    rates = pd.DataFrame.from_dict({
        "All matches": count(matches),
        "Won first set": count(ahead),
        "Lost first set": count(behind),
    }, orient="index").rename_axis("underdog")
    margins = pd.DataFrame.from_dict({
        margin: count(group) for margin, group in ahead.groupby("margin", sort=True)
    }, orient="index").rename_axis("games_ahead")
    return rates, margins
