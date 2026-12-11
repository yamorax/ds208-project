# Dataset and variable guide

**One Set Away from an Upset**  
How Often Do Underdogs Win the Match After Winning the First Set?

Jeff Sackmann’s [2025 WTA match file](https://github.com/Aneeshers/tennis-sackmann-archive/blob/83733587353df8a41f2fd4f516147d5aa83f5a8d/wta/wta_matches_2025.csv) is the sole quantitative source. The file has 2,795 match records. The loader downloads it unchanged to `data/raw/wta_matches_2025.csv` on first use. The input and generated CSVs stay out of Git. Each run checks the raw file against SHA-256 `e4eb002bc6d828b0bd21e04ed286e68722ddc8ccbbb27ea980bf62e938377f96`.

## Source fields

| Variable | How the study uses it |
|---|---|
| tourney_id, match_num | Combined match key. A missing or duplicate key stops processing. |
| tourney_level, best_of | Keep PM and 3 in this annual file. |
| tourney_name, round | Event and stage for context and the live demonstration. |
| winner_name, loser_name | Identify the match winner and opponent for display. |
| winner_rank, loser_rank | Rankings at tournament start. Lower numerical rank denotes the higher-ranked player. |
| score | Set scores from the match winner’s side, including tiebreak annotations and stoppage markers. |

The ten events in the file are Doha, Dubai, Indian Wells, Miami, Madrid, Rome, Montreal, Cincinnati, Beijing and Wuhan. The event check is specific to this 2025 snapshot. Verify level codes before applying the filter to a different season.

## Local outputs

Run `python -m src.run` from the repository root or execute the notebook.

- `results/eligibility.csv` counts mutually exclusive decisions for all 2,795 input rows.
- `results/matches.csv` has one row per eligible match. The key remains unchanged. The new columns are defined below.
- `results/win_rates.csv` contains the overall and conditional counts. The first row is the total of the other two.
- `results/margins.csv` has six groups containing 338 first-set leads. Both summary CSVs store win rates on a scale of 0 to 1, with up to ten decimal places. Displayed percentages use one decimal place and half-up rounding.
- `results/win_rates.png` and `results/margins.png` show the results visually.

| Output | Definition | Madrid example |
|---|---|---|
| event, round | Tournament and stage | Madrid, R64 |
| underdog, rank | Player with larger rank number | Alexandra Eala, 72 |
| opponent, opponent_rank | Player with smaller rank number | Iga Swiatek, 2 |
| source_score | Source text, winner first | 4-6 6-4 6-2 |
| opening_score | First set from the underdog’s side, games only | 6-4 |
| margin | Underdog’s games minus opponent’s games in set one | 2 |
| won_first | Margin greater than zero | True |
| won_match | Winner’s rank number exceeds loser’s | False |
| sets | Number of sets in the finished match | 3 |

A 7–6 set has a one-game margin even when the tiebreak score runs into double digits. A 6–4 or 7–5 set has a two-game margin. The margin analysis includes only positive margins. The raw file lists two Alex Eala matches against Iga Świątek, Miami (2025-902, 294) and Madrid (2025-1038, 238).

Source and adapted data by Jeff Sackmann, archived by Aneeshers, under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). This project filters records, reorients scores and computes summaries.
