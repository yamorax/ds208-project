"""Identify completed, standard best-of-three Masters matches and compare point totals."""

import re

import pandas as pd

SIDES = ("w", "l")
STATS = [f"{side}_{field}" for side in SIDES for field in ("svpt", "1stIn", "1stWon", "2ndWon")]
# A usual set ends at 6–0 through 6–4, 7–5, or 7–6. Tiebreak annotations are optional.
SET = re.compile(r"6-[0-4]|[0-4]-6|7-5|5-7|(?:7-6|6-7)(?:\(\d+\))?")
STOPPED = re.compile(r"\b(?:RET|DEF|W/O|WO|WALKOVER|ABD|ABN)\b", re.I)


def completed_sets(score):
    """Count ordinary completed sets from the match winner's perspective, else return None."""
    tokens = str(score).split()
    if len(tokens) not in (2, 3) or not all(SET.fullmatch(token) for token in tokens):
        return None
    won = [int(token[0]) > int(token[2]) for token in tokens]
    if won[-1] and sum(won) == 2:
        return len(tokens)
    return None


def valid_stats(stats):
    """Check integer counts and the possible number of wins on each type of serve."""
    valid = (stats.notna() & stats.ge(0) & stats.mod(1).eq(0)).all(axis=1)
    for side in SIDES:
        served = stats[f"{side}_svpt"]
        first_in = stats[f"{side}_1stIn"]
        valid &= (served > 0) & (first_in <= served)
        valid &= stats[f"{side}_1stWon"] <= first_in
        valid &= stats[f"{side}_2ndWon"] <= served - first_in
    return valid


def point_outcome(winner_points, loser_points):
    """Keep exact ties separate when counting winners who won strictly fewer points."""
    if winner_points < loser_points:
        return "Fewer"
    if winner_points == loser_points:
        return "Equal"
    return "More"


def prepare_matches(season):
    """Return eligible matches and a mutually exclusive count of every input row."""
    eligible = season["tourney_level"].eq("M") & season["best_of"].eq(3)
    frame = season.loc[eligible].copy()
    keys = frame[["tourney_id", "match_num"]]
    if keys.isna().any().any() or keys.duplicated().any():
        raise ValueError("Expected one distinct tournament and match number per Masters match.")

    scores = frame["score"].fillna("").astype(str).str.strip()
    walkover = scores.str.fullmatch(r"(?:W/O|WO|WALKOVER)", case=False)
    stopped = scores.map(lambda value: bool(STOPPED.search(value))) & ~walkover
    frame["sets"] = scores.map(completed_sets)
    unread = ~walkover & ~stopped & frame["sets"].isna()
    parsed = ~walkover & ~stopped & ~unread

    numeric = frame[STATS].apply(pd.to_numeric, errors="coerce")
    usable = valid_stats(numeric)
    keep = parsed & usable
    audit = pd.Series({
        "Outside Masters best-of-three": int((~eligible).sum()),
        "Walkover": int(walkover.sum()),
        "Retirement or other stoppage": int(stopped.sum()),
        "Unrecognized or incomplete score": int(unread.sum()),
        "Missing or invalid serve counts": int((parsed & ~usable).sum()),
        "Analysed": int(keep.sum()),
    }, name="Rows")
    assert audit.sum() == len(season)
    matches = frame.loc[keep].copy()
    matches[STATS] = numeric.loc[keep].astype(int)
    matches["sets"] = matches["sets"].astype(int)
    w_serve = matches.w_1stWon + matches.w_2ndWon
    l_serve = matches.l_1stWon + matches.l_2ndWon
    matches["winner_points"] = w_serve + (matches.l_svpt - l_serve)
    matches["loser_points"] = l_serve + (matches.w_svpt - w_serve)
    assert (matches.winner_points + matches.loser_points == matches.w_svpt + matches.l_svpt).all()
    matches["outcome"] = [point_outcome(w, l) for w, l in zip(matches.winner_points, matches.loser_points)]
    assert len(matches) == audit["Analysed"]
    return matches, audit


def summarize(matches):
    """Use all eligible matches in each group, including equal-point finishes."""
    counts = pd.crosstab(matches["sets"], matches["outcome"]).reindex(
        index=[2, 3], columns=["Fewer", "Equal", "More"], fill_value=0)
    counts.index = ["Two sets", "Three sets"]
    counts.loc["Overall"] = counts.sum()
    counts["Matches"] = counts.sum(axis=1)
    counts["Fewer (%)"] = counts["Fewer"].div(counts["Matches"].where(counts["Matches"].gt(0))).mul(100)
    assert counts.loc["Overall", "Matches"] == len(matches)
    return counts
