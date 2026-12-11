"""Rebuild the result files from the project root with python -m src.run."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from .analysis import EVENTS, prepare_matches, summarize
from .figures import draw_rates
from .source import season_file

RESULTS = Path(__file__).resolve().parents[1] / "results"


def save_results(matches, audit, rates, margins, folder=RESULTS):
    folder.mkdir(parents=True, exist_ok=True)
    for filename, obj in [("eligibility", audit), ("win_rates", rates),
                          ("margins", margins), ("matches", matches)]:
        obj.to_csv(folder / f"{filename}.csv", index=filename != "matches",
                   float_format="%.10f", lineterminator="\n")
    for name, table in [("win_rates", rates), ("margins", margins)]:
        fig = draw_rates(table, by_margin=name == "margins")
        fig.savefig(folder / f"{name}.png", dpi=145, bbox_inches="tight", pad_inches=.16)
        plt.close(fig)


def main():
    season = pd.read_csv(season_file())
    matches, audit = prepare_matches(season)
    if set(matches.event) != EVENTS:
        raise ValueError("Unexpected set of events for this season.")
    rates, margins = summarize(matches)
    save_results(matches, audit, rates, margins)
    print(audit.to_string(), rates, margins, sep="\n\n")


if __name__ == "__main__":
    main()
