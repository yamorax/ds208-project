# Presenting the tennis scoring project

**Saturday, 12 December 2026 · 1:00–4:00 PM Philippine time · regular Google Meet**  
Your slot is 15 minutes for the talk and five minutes for questions. Use the time marks below as rehearsal targets. [Slides](tennis_points.pdf) · [Notebook](../notebooks/tennis_points.ipynb)

## Before sharing your screen

Run the README setup once with internet access and use **Restart Kernel and Run All Cells**. Leave the notebook at **4. Live demo** with its output visible. Keep the PDF on slide 1 in a second window. Share the application window you are speaking from, or share one screen and use Alt+Tab. Zoom until the function is legible. If the kernel disconnects, the executed notebook and slides show the same example offline.

## Fifteen-minute talk

| Time | Slide | What to do |
|---|---|---|
| 0:00–1:00 | 1 · Question | Introduce the question and distinguish match points won from ranking points. |
| 1:00–2:45 | 2 · Scoreboard | Give the audience time to choose the winner. Read the sets before revealing what the points column means. |
| 2:45–4:30 | 3 · Data | Explain which matches can enter the denominator and which ones were dropped. |
| 4:30–6:30 | 4 · Method | Reconstruct Ruud's total aloud and reconcile both players' totals. |
| 6:30–9:00 | 5 · Live demo | Run the decision cell, demonstrate an exact tie and restore the original input. |
| 9:00–11:30 | 6 · Finding | Read the two bars, identify their denominators and explain the pooled rate. |
| 11:30–13:00 | 7 · Straight-set exception | Explain the tiebreak notation and show why a third set is unnecessary. |
| 13:00–15:00 | 8 · Limitation | Give the recap takeaway, state what the study can establish, and invite questions. |

### 1 · Question

“If I told you that Djokovic won 84 points and Ruud won 73, who would you say won the match?” Pause. “Here a point means one point played within the match. Think of this as a question a commentator could ask at the end of a broadcast. I wanted to know how often the answer would surprise us. I counted every completed match at the men’s Masters 1000 tournaments in one season and compared matches that finished in two sets with those that needed three.”

DS207 used tennis data for a pre-match preview. This study starts with a completed match. Its contribution is a reproducible count and a transparent way to check it.

### 2 · Scoreboard

Read across Ruud's row: “He took the first set 6–4, lost the second 1–6 and won the third 6–4. Winning two sets settled the match. Djokovic’s 84 points were real, but the rules don’t carry extra points won in the second set into the third.” If someone is new to tennis, give the scoring order slowly: points make games, games make sets, sets decide the match.

Ask the class whether the example feels exceptional. Keep the frequency for slide 6. Explain why a single anecdote motivates the project but cannot give a denominator.

### 3 · Data

“I started with 3,076 records from Jeff Sackmann’s 2024 men’s main-draw file. I selected the Masters 1000 level and the standard best-of-three format. That left 695 records across nine tournaments. Four were walkovers. Fourteen ended when someone retired. An official winner exists in those rows, but the players didn’t complete the same sporting contest. That leaves 677.”

Describe the cleaning problem using `7-6(4)`. The parentheses record the losing player’s tiebreak points in this notation. A first pass that matched only digits separated by a dash recognized just 425 of the 677 completed scorelines. Accounting for tiebreak notation recovered all 252 missed matches. All 677 had usable service statistics. If time is short, use one example and move to the arithmetic.

### 4 · Method

“Ruud won 28 points on his first serve and 16 on his second. That’s 44. Djokovic served 79 points and won 50 of them, so Ruud won the remaining 29 as the returner. Forty-four plus 29 gives 73.”

Do the reverse for anyone who wants to check: “Djokovic won 50 serving. Ruud served 78 and won 44, leaving 34 return points for Djokovic. Fifty plus 34 gives 84. The two players won 157 points between them. They also served 157 points between them. Each point must end up with exactly one player.” Mention that the notebook checks this identity for every match. The hand-worked example helps detect a swap of the winner and loser columns that a sum check alone could miss.

### 5 · Live notebook demo

1. Open **4. Live demo**. Run its one code cell with **Shift+Enter**. Point to `73 vs 84 → Fewer`.
2. Change `winner_demo, loser_demo = 73, 84` to `84, 84` and run it again. The output changes to `Equal`. Only the two example numbers change.
3. Explain the rule in plain language. A tie contributes one completed match to the denominator and zero to the count of winners with fewer points. Read the point-accounting assertion aloud as a sentence.
4. Restore `73, 84`, run the cell, and return to slide 6. If the live kernel fails, stay with slide 5 and use the two printed examples. You can also show the saved notebook outputs on GitHub.

### 6 · Finding

“Read the denominator below each bar before comparing the percentages. Of 436 two-set matches, one had a winner with fewer points. Of 241 three-set matches, 30 did. That’s 0.23% against 12.45%, or a gap of about 12.22 percentage points. Among three-setters, it happened about once in eight.”

For the overall result, add counts first: 1 + 30 = 31 and 436 + 241 = 677. Dividing gives 4.58%, about once in 22. Averaging the two displayed percentages would give unequal-sized groups the same weight. If anyone asks where the other matches went, report the three exhaustive outcomes: 31 fewer, 12 equal and 634 more.

### 7 · Straight-set exception

“Here’s the match I would have missed if I’d assumed the pattern required three sets. Taylor Fritz beat Terence Atmane in Shanghai, 7–6(4), 7–6(5). Both sets ended in tiebreaks and Fritz won both of them. Across the whole match Atmane won 83 points, Fritz 80. Taking two narrow sets is enough to win even when the opponent picks up more points elsewhere.” The totals establish the exception. They do not locate exactly which rallies produced the difference.

### 8 · Limitation and close

“A match recap can accurately say that Djokovic won more points and Ruud won the match. In these nine tournaments, that kind of finish was unusual overall and much more common in three-setters. Before the first serve, we do not know how many sets the players will need. Evenly matched players could be more likely to reach a third set. I can describe the difference between the groups, but I can’t infer what would have happened if the same match had been made longer.”

End with the sentence on slide 8 and leave it on screen for Q&A. If you are running early, take the class back to the single straight-sets example and let them explain the scoreboard. If you are running late, shorten that example and preserve the limitation.

## Five-minute panel Q&A

| Likely question | Short answer to rehearse |
|---|---|
| Could I compute point totals from the score alone? | A set score counts games. Games of equal score can take different numbers of points. The score identifies the number of sets. Both players’ service totals supply the missing point information. |
| How did you guard against double-counting tiebreak points? | They are already in the service totals. I use the score string to validate completion and count sets. I never add the parenthesized tiebreak numbers to the point totals. |
| Why keep tied-point matches? | The question is the share of **all** completed matches whose winner took strictly fewer points. Changing the definition to “at most as many” would give 43/677, or 6.35%. |
| Why compare rates instead of saying 30 of the 31 were three-setters? | Both are true but answer different questions. 30/31 describes where the unusual matches occurred. 30/241 describes how frequently it happened among all three-setters. |
| Do three sets cause reversals? | Number of sets is an observed outcome. Player balance and how games unfold can affect both totals. This analysis provides a descriptive comparison. |
| Why no prediction model, holdout or accuracy score? | All inputs describe finished matches and the target is an exact season count. Correctness comes from validating scores, conserving points, checking a real match and testing edge cases. Prediction would be a different project. |
| Why no hypothesis test? | We counted the complete eligible records for the specified nine tournaments. Generalizing to future seasons would require more years and a design that handles repeated players and tournaments. |
| What would change if you included retirements? | The target would change to include administrative or early endings. A player could lead when retirement determines the official outcome. Report those separately if that is the new question. |
| What was the most consequential coding mistake? | The plain score pattern rejected parentheses, missing 252 valid scorelines. The test for two tiebreak sets protects precisely the unusual Fritz example. |
| Can the data tell you who played the important points better? | Match-level totals do not preserve the rally order or score at each point. Point-by-point records and a definition of “important” would be needed to test that. |
| How does this project demonstrate DS208? | One fixed CSV, a checksum and cache, reusable Python functions, regex and validation, a pandas cross-tabulation, a labelled matplotlib chart, automated tests, and a repeatable notebook. |
