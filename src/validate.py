"""Cross-check the fixed seasonal extract separately from the unit tests."""

from .analysis import EVENTS


def validate_season(raw, m, audit, rates, margins):
    """Independently check the published numbers and every reoriented score."""
    assert len(raw) == 2795 and audit.tolist() == [1965, 9, 21, 5, 0, 795]
    assert set(m.event) == EVENTS
    assert (m["rank"] > m.opponent_rank).all()
    assert rates[["wins", "matches"]].values.tolist() == [[313, 795], [253, 338], [60, 457]]
    assert margins.wins.tolist() == [31, 87, 57, 49, 26, 3]
    assert margins.matches.tolist() == [41, 118, 80, 60, 32, 7]
    assert (m.won_first == (m.margin > 0)).all()
    # Alternate check: work directly with the source's winner-first scores.
    x = raw.loc[raw.tourney_level.eq("PM") & raw.best_of.eq(3)
                & ~raw.score.str.contains("RET|W/O")].dropna(subset=["winner_rank", "loser_rank"])
    x = x[x.winner_rank != x.loser_rank]
    opening = x.score.str.extract(r"^(\d+)-(\d+)").astype(int)
    upset = x.winner_rank.gt(x.loser_rank)
    underdog_led = (opening[0] > opening[1]) == upset
    assert list(zip(x.tourney_id, x.match_num)) == list(zip(m.tourney_id, m.match_num))
    assert underdog_led.tolist() == m.won_first.tolist()
    assert upset.tolist() == m.won_match.tolist()
    assert (opening[0] - opening[1]).abs().tolist() == m.margin.abs().tolist()
