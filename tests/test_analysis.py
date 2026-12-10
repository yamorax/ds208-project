"""Synthetic fixtures keep all tests independent of downloads and raw season rows."""

from unittest import TestCase

import pandas as pd

from src.analysis import completed_sets, point_outcome, prepare_matches, summarize


def match(number=1, **changes):
    """Build one synthetic record with sensible service counts."""
    record = dict(tourney_level="M", best_of=3, tourney_id="synthetic", match_num=number,
                  score="6-3 6-4", w_svpt=60, w_1stIn=40, w_1stWon=29, w_2ndWon=10,
                  l_svpt=68, l_1stIn=44, l_1stWon=27, l_2ndWon=12)
    return {**record, **changes}


class ScoringTests(TestCase):
    def test_one_output_row_per_retained_match(self):
        raw = pd.DataFrame([match(1), match(2, score="4-6 6-3 6-2"), match(3, score="W/O")])
        kept, audit = prepare_matches(raw)
        self.assertEqual(kept.match_num.tolist(), [1, 2])
        self.assertEqual(audit.sum(), len(raw))
        self.assertEqual(audit["Walkover"], 1)

    def test_known_point_totals(self):
        kept, _ = prepare_matches(pd.DataFrame([match()]))
        # Each server won 39 points. Winner took 29 on return, loser took 21.
        self.assertEqual(kept.iloc[0][["winner_points", "loser_points"]].tolist(), [68, 60])

    def test_impossible_first_or_second_serve_counts(self):
        for column, value in [("w_1stWon", 41), ("l_2ndWon", 25), ("l_svpt", -2),
                              ("w_svpt", 60.1), ("w_2ndWon", None), ("w_2ndWon", "bad")]:
            with self.subTest(column=column, value=value):
                kept, audit = prepare_matches(pd.DataFrame([match(**{column: value})]))
                self.assertTrue(kept.empty)
                self.assertEqual(audit["Missing or invalid serve counts"], 1)

    def test_retirement_after_two_tokens_is_not_straight_sets(self):
        self.assertIsNone(completed_sets("6-2 3-1 RET"))
        self.assertIsNone(completed_sets("6-2 3-1"))

    def test_parenthesized_tiebreak_is_part_of_one_set(self):
        self.assertEqual(completed_sets("7-6(4) 7-6(5)"), 2)
        self.assertEqual(completed_sets("6-7(12) 6-4 7-6(8)"), 3)

    def test_invalid_winner_or_extra_set_is_rejected(self):
        for score in ("6-2 4-6", "6-2 6-1 4-6", "6-2 6-2 6-2", "6-4 6-7(2) [10-6]"):
            self.assertIsNone(completed_sets(score))

    def test_ties_stay_in_denominator(self):
        self.assertEqual(point_outcome(70, 70), "Equal")
        m = pd.DataFrame({"sets": [3, 3, 3], "outcome": ["Equal", "Fewer", "More"]})
        totals = summarize(m)
        self.assertAlmostEqual(totals.loc["Three sets", "Fewer (%)"], 100 / 3)
        self.assertTrue(pd.isna(totals.loc["Two sets", "Fewer (%)"]))

    def test_duplicate_match_keys_fail(self):
        with self.assertRaisesRegex(ValueError, "distinct"):
            prepare_matches(pd.DataFrame([match(), match()]))

    def test_exclusions_are_mutually_exclusive(self):
        cases = [match(1), match(2, score="W/O", w_svpt=None), match(3, score="6-2 3-1 RET"),
                 match(4, score="6-4 4-4"), match(5, w_1stWon=50), match(6, tourney_level="G")]
        kept, audit = prepare_matches(pd.DataFrame(cases))
        self.assertEqual(audit.tolist(), [1, 1, 1, 1, 1, 1])
        self.assertEqual(len(kept), 1)
