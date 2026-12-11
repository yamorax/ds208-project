"""Small counterexamples that run without the season file."""
import pandas as pd
import pytest

from src.analysis import first_set, parse_score, prepare_matches, summarize


@pytest.mark.parametrize("score, wr, lr, expected", [
    ("6-2 7-5", 140, 2, ("6-2", 4, True, True)),
    ("4-6 6-4 6-2", 2, 72, ("6-4", 2, True, False)),
    ("6-7(10) 6-3 6-2", 21, 8, ("6-7", -1, False, True)),
    (" 7-6(3)  7-5 ", 3, 31, ("6-7", -1, False, False)),
    ("0-6 6-0 7-5", 1, 2, ("6-0", 6, True, False)),
])
def test_score_orientation(score, wr, lr, expected):
    x = first_set(score, wr, lr)
    assert (x["opening_score"], x["margin"], x["won_first"], x["won_match"]) == expected


@pytest.mark.parametrize("score", ["6-4", "6-1 6-1 0-6", "4-6 6-4", "6-3 6-5",
                                   "7-6(4) 4-6 2-1 RET", "W/O", "6-2(1) 6-4", None])
def test_invalid_scores(score):
    with pytest.raises(ValueError):
        parse_score(score)


@pytest.mark.parametrize("ranks", [(5, 5), (None, 2), (4, 0), (-1, 4), (1.5, 6)])
def test_ambiguous_or_bad_rank(ranks):
    with pytest.raises(ValueError):
        first_set("6-0 6-4", *ranks)


def fixture():
    sample = dict(tourney_level="PM", best_of=3, tourney_id="x", tourney_name="Miami",
                  round="F", winner_name="W", loser_name="L", winner_rank=70,
                  loser_rank=4, score="6-4 6-2")
    changes = [{}, {"tourney_level":"G"}, {"score":"W/O", "winner_rank":None},
               {"score":"3-1 RET"}, {"winner_rank":None}, {"winner_rank":4}]
    return pd.DataFrame([dict(sample | edits, match_num=i) for i, edits in enumerate(changes)])


def test_disjoint_eligibility_and_empty_group():
    m, audit = prepare_matches(fixture())
    assert audit.tolist() == [1, 1, 1, 1, 1, 1]
    rates, margins = summarize(m)
    assert pd.isna(rates.loc["Lost first set", "win_rate"])
    assert margins.loc[2, "matches"] == 1


def test_duplicate_keys_fail():
    x = fixture()
    with pytest.raises(ValueError, match="duplicate"):
        prepare_matches(pd.concat([x, x]))


def test_unknown_score_fails():
    x = fixture()
    x.loc[0, "score"] = "9-8 6-3"
    with pytest.raises(ValueError, match="Unexpected"):
        prepare_matches(x)


def test_tiebreak_annotation_does_not_drop_a_completed_match():
    season = fixture()
    season.loc[0, "score"] = "7-6(12) 6-3"
    m, _ = prepare_matches(season)
    assert len(m) == 1 and m.loc[0, "margin"] == 1


def test_vectorized_matches_follow_the_scalar_rule():
    season = fixture().iloc[[0, 0, 0, 0]].reset_index(drop=True)
    season["match_num"] = range(4)
    season["score"] = ["6-4 6-2", "4-6 7-5 6-2", "6-7(5) 6-2 6-0", "7-6(1) 6-2"]
    season["winner_rank"] = [50, 1, 50, 1]
    matches, _ = prepare_matches(season)
    for i, row in season.iterrows():
        check = first_set(row.score, row.winner_rank, row.loser_rank)
        assert matches.loc[i, list(check)].to_dict() == check
