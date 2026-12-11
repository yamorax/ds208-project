"""Two reproducible, directly labelled figures for the notebook and report."""
from decimal import Decimal, ROUND_HALF_UP

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

INK, TEAL, GREY, RED = "#102D40", "#006F73", "#526B7A", "#A14225"


def percent(rate):
    """Use conventional half-up rounding for the notebook and presentation."""
    value = (Decimal(str(rate)) * 100).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return f"{value}%"


def draw_rates(table, by_margin=False):
    if by_margin:
        title = "Match win rates did not rise steadily with the size of the lead"
        subtitle = "First-set lead in games, among the 338 matches in which the underdog took the set"
        labels = [f"{n} game" + ("s" if n != 1 else "") for n in table.index]
        colors = [RED if n < 10 else TEAL for n in table.matches]
        note = "Just seven matches started 6–0 for the underdog. One result moves that rate by 14.3 percentage points."
    else:
        title = "Underdogs won about three in four matches after winning the first set"
        subtitle = "Match win rate for the lower-ranked player, 2025 WTA 1000 singles"
        labels = list(table.index)
        colors = [GREY, TEAL, RED]
        note = "The first row includes both groups below it. The figures describe completed matches."
    fig, ax = plt.subplots(figsize=(10.4, 5.15 if by_margin else 3.85), dpi=105)
    fig.subplots_adjust(left=.17, right=.96, top=.79 if by_margin else .74, bottom=.19 if by_margin else .24)
    fig.text(.025, .92, title, fontsize=15, fontweight="bold", color=INK)
    fig.text(.025, .85 if by_margin else .83, subtitle, fontsize=11, color=GREY)
    bars = ax.barh(labels, table.win_rate, color=colors, height=.56)
    for bar, row in zip(bars, table.itertuples()):
        ax.text(bar.get_width() + .011, bar.get_y() + bar.get_height()/2,
                f"{percent(row.win_rate)}  ({row.wins}/{row.matches})",
                color=INK, va="center", fontsize=10.5, fontweight="bold")
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.set_xticks([0, .25, .5, .75, 1])
    ax.xaxis.set_major_formatter(PercentFormatter(1, decimals=0))
    ax.tick_params(length=0, pad=8, colors=INK, labelsize=10.5)
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#DCE6E8", linewidth=.8)
    ax.spines[:].set_visible(False)
    fig.text(.025, .036, note, color=GREY, fontsize=10)
    return fig
