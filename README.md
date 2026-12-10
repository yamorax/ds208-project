# Can you win a tennis match with fewer points?

William Andrew Bulaqueña · DS208 Programming for Data Science · UP Cebu

**Question.** In the 2024 men's ATP Masters 1000 main draws, how often did the match winner win fewer total points than the opponent? How did that frequency differ between matches completed in two sets and three?

**Finding.** The winner took fewer points in **31 of 677 matches (4.58%)**. The pattern occurred in **30 of 241 three-setters (12.45%)** and **1 of 436 two-setters (0.23%)**. Twelve matches had equal point totals. All twelve remain in the denominator. In Monte Carlo, Casper Ruud beat Novak Djokovic 6–4, 1–6, 6–4 while trailing 73–84 in points.

[Open the executed notebook](notebooks/tennis_points.ipynb) · [Presentation slides](talk/tennis_points.pdf) · [Timed talk, demo and panel Q&A](talk/presenter-guide.md)

## Run from a fresh clone

Use Python 3.12 and run the commands from the repository root. The first notebook run needs internet access to download one 650 KB CSV. Subsequent runs work offline with the verified cache. On Windows PowerShell:

```powershell
git clone https://github.com/yamorax/ds208-project.git
cd ds208-project
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m jupyter lab notebooks/tennis_points.ipynb
```

On macOS or Linux:

```bash
git clone https://github.com/yamorax/ds208-project.git
cd ds208-project
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest -q
.venv/bin/python -m jupyter lab notebooks/tennis_points.ipynb
```

Select **Kernel → Restart Kernel and Run All Cells**. To execute headlessly, use the same environment's Python:

```bash
python -m jupyter nbconvert --execute --to notebook --inplace --ExecutePreprocessor.timeout=120 notebooks/tennis_points.ipynb
```

## Data and cleaning decisions

[Jeff Sackmann's 2024 ATP season file, preserved at a fixed revision by farhadGithub](https://github.com/farhadGithub/tennis-atp-data/blob/8175b463e2a8f6b482046acbe80e96cc82d44042/data/raw/atp_matches_2024.csv). [Attribution](https://github.com/farhadGithub/tennis-atp-data/blob/8175b463e2a8f6b482046acbe80e96cc82d44042/README.md) and [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Data-derived outputs in this project carry the same attribution and license. The repository contains the code and results. The notebook caches the unchanged CSV under `data/raw/`, which Git ignores.

If the first download is blocked, download the [exact raw snapshot](https://raw.githubusercontent.com/farhadGithub/tennis-atp-data/8175b463e2a8f6b482046acbe80e96cc82d44042/data/raw/atp_matches_2024.csv) to `data/raw/atp_matches_2024.csv`. The loader verifies SHA-256 `73aec32247a0db68d8aa8fd8003eefea132905177f1cb145502d9215b53311be`.

| Stage | Count | Decision |
|---|---:|---|
| Annual main-draw file | 3,076 | One match per row |
| Best-of-three Masters 1000 records | 695 | Nine tournaments, 2,381 records outside scope |
| Walkovers | 4 | Exclude because the players did not play |
| Retirements | 14 | Exclude because the match ended early |
| Remaining scores parsed | 677/677 | Accept a legal completed match from the winner's perspective |
| Invalid or missing serve counts among completed matches | 0 | Require plausible counts for both players |
| Analysed | 677 | Account for every point and retain equal totals |

Service points won are first-serve wins plus second-serve wins. The opponent's service points lost give the player's return points won. Tiebreak points already appear in the service statistics. A pattern accepting only digits and dashes missed 252 valid matches because it rejected scores such as `7-6(4)`. A regression test now covers that case. Checks also cover row counts, duplicate match keys, serve-count bounds, point accounting and ties.

## Scope and interpretation

These rates describe one season of men's Masters 1000 singles. The eventual number of sets is unknown before play. Group differences can reflect player balance and scoring structure. The season file does not say who won each rally in sequence. A broadcaster can use the totals to explain a finished match. Forecasting a future match would require a separate design.

## Repository map

| Path | Purpose |
|---|---|
| `src/source.py` | Download once, verify the checksum and preserve the raw file |
| `src/analysis.py` | Validate scores and serve counts, reconstruct points, count outcomes |
| `tests/` | Self-contained tests using synthetic match records |
| `notebooks/tennis_points.ipynb` | Run the analysis and reproduce the tables and figure |
| `talk/` | Presentation and timed speaking guide with panel questions |
| `requirements.txt` | Pinned analysis, notebook and test packages for Python 3.12 |

[ATP match report for Ruud–Djokovic](https://www.atptour.com/en/news/djokovic-ruud-monte-carlo-2024-sf) · [Match point totals for Ruud–Djokovic](https://wiki.tennis/match/monte-carlo-masters-ruud-djokovic-2024-5871790) · [ATP match report for Fritz–Atmane](https://www.atptour.com/en/news/fritz-atmane-shanghai-2024-monday)
