# One Set Away from an Upset

**How Often Do Underdogs Win the Match After Winning the First Set?**

William Andrew Bulaqueña  
DS208 Programming for Data Science, University of the Philippines Cebu

[Executed notebook](notebooks/one_set_away.ipynb) · [Eight-slide talk](talk/one_set_away.pdf) · [Presenter and defense guide](talk/presenter-guide.md) · [Data dictionary](data/README.md)

In the ten 2025 WTA 1000 tournaments, underdogs won **253 of 338 eligible matches (74.9%)** after winning the opening set, compared with **60 of 457 (13.1%)** after losing it. Those rates describe this season. They cannot give a particular player’s chance of winning her next match.

Alex Eala won the first set against Iga Świątek in both [Miami](https://www.wtatennis.com/news/4237578/nadal-shouts-out-academy-product-eala-in-miami) and [Madrid](https://www.wtatennis.com/news/4253484/eala-ousts-defending-champion-swiatek-from-madrid). Eala finished the Miami match in two sets. Świątek won the next two in Madrid. The two matches illustrate why the question matters to a fan watching after the first set.

## Three questions

1. How often did the lower-ranked player win overall?
2. How often did she win after taking or losing the opening set?
3. When she took the first set, did her match win rate rise consistently with her lead in games?

The **underdog** has the larger numerical ranking at the tournament’s start. The designation stays fixed. An **upset** means that player won the match. The first player to take two sets wins.

## Findings

| Underdog’s first set | Match wins | Match losses | Matches | Match win rate |
|---|---:|---:|---:|---:|
| Won | 253 | 85 | 338 | 74.9% |
| Lost | 60 | 397 | 457 | 13.1% |
| All matches | 313 | 482 | 795 | 39.4% |

![Underdog match win rates overall and by opening set](results/win_rates.png)

The 338 matches where the underdog led include 184 wins in two sets, 69 wins in three and 85 losses. The headline uses all 338. Using the unrounded fractions, the two first-set groups differ by **61.7 percentage points**.

![Match win rate by first-set margin in games, with counts](results/margins.png)

The rates did not rise steadily. The underdog won 31 of 41 matches after a 7–6 opener and 49 of 60 after a 6–2 opener. Just seven matches started with a 6–0 set for the underdog. A single different result would move that last percentage by 14.3 points.

## Reproduce the study

Use Python 3.12. Clone the whole repository so the notebook can import the source modules. Start in a directory where you want to create the project.

**Windows PowerShell**

```powershell
git clone https://github.com/yamorax/ds208-project.git
Set-Location ds208-project
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m jupyter lab notebooks/one_set_away.ipynb
```

**macOS or Linux**

```bash
git clone https://github.com/yamorax/ds208-project.git
cd ds208-project
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest -q
.venv/bin/python -m jupyter lab notebooks/one_set_away.ipynb
```

Choose the environment’s Python kernel and **Restart Kernel and Run All Cells**. The first run needs a connection to fetch [the unchanged season CSV](https://raw.githubusercontent.com/Aneeshers/tennis-sackmann-archive/83733587353df8a41f2fd4f516147d5aa83f5a8d/wta/wta_matches_2025.csv). The program checks its SHA-256 digest, caches it in `data/raw/` and reuses it offline. If the download is blocked, save that exact CSV as `data/raw/wta_matches_2025.csv`. Avoid resaving it in Excel. The checksum detects any byte changes.

For a terminal run, use the virtual environment’s Python from the root.

```bash
python -m pytest -q
python -m src.run
python -m jupyter nbconvert --execute --to notebook --inplace --ExecutePreprocessor.timeout=120 notebooks/one_set_away.ipynb
```

The Python command rebuilds the tables and figures. The notebook also independently reconstructs each opening result and compares all 795 rows, checks the counts and demonstrates both Eala matches. The unit tests use synthetic data and can run offline.

## How the sample was built

| Stage | Count | Decision |
|---|---:|---|
| Annual singles file | 2,795 | One row per match record |
| WTA 1000, best of three | 830 | Keep the ten events coded PM, remove 1,965 other rows |
| Walkovers | 9 | No play |
| Retirements | 21 | Incomplete match |
| Completed scores | 800 | All 800 parsed, including 205 with tiebreak notation |
| Missing rank | 5 | Cannot identify the underdog |
| Tied ranks | 0 | Would also exclude |
| Analysed | **795** | Same eligibility criteria for all questions |

**A coding decision that matters.** The score lists the eventual match winner first. Madrid’s first set reads `4-6` from Świątek’s side. The program reverses the sign of the winner’s margin when the winner is the higher-ranked player. The underdog’s margin is therefore +2. A simple pattern allowing only digits, dashes and spaces would discard 205 complete scores. The parser explicitly accepts tiebreaks such as `7-6(4)` and counts that set as a one-game lead. An unexpected score or duplicate key stops the run.

## Limits

Winning the first set already supplies one of the two sets required. Strength, opponent, surface and tournament round can differ across groups, and the same player appears repeatedly. These counts cannot isolate the effect of momentum. The analysis describes completed matches in one tournament category and season. It does not estimate betting probabilities or forecast an individual match.

## Project files

| Location | Purpose |
|---|---|
| [src/source.py](src/source.py) | Verify and cache the pinned file |
| [src/analysis.py](src/analysis.py) | Validate scores, orient games, count wins and losses |
| [src/validate.py](src/validate.py) | Reconstruct labels independently and check totals |
| [src/figures.py](src/figures.py) and [src/run.py](src/run.py) | Generate two figures and four CSVs |
| [tests](tests) | Check domain rules, row counts, tiebreaks and download failures |
| [notebooks](notebooks) | Executed analysis and live demo in section 4 |
| [talk](talk) | Slides, speaking notes and panel questions |

## Source and attribution

Jeff Sackmann, [WTA results](https://github.com/Aneeshers/tennis-sackmann-archive/blob/83733587353df8a41f2fd4f516147d5aa83f5a8d/wta/wta_matches_2025.csv), preserved by Aneeshers. [Archive documentation](https://github.com/Aneeshers/tennis-sackmann-archive/tree/83733587353df8a41f2fd4f516147d5aa83f5a8d). The source dataset, filtered records, summaries and figures carry [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Changes include filtering the events, reorienting scores and summarizing results. The cover is an AI-generated illustration of a fictional tennis player.
