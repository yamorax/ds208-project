# One Set Away from an Upset

**How Often Do Underdogs Win the Match After Winning the First Set?**

William Andrew Bulaqueña, DS208 Programming for Data Science, UP Cebu  
[Presentation](one_set_away.pdf) · [Executed notebook](../notebooks/one_set_away.ipynb) · [Run instructions](../README.md) · [Data guide](../data/README.md)

## The sentence to remember

Across ten WTA 1000 tournaments in 2025, underdogs won 253 of 338 eligible matches after taking the first set (74.9%), compared with 60 of 457 after losing it (13.1%). These season averages cannot predict a particular player's next match.

## Before the call

1. Follow the README setup. Open the full project and run all notebook cells in order at least once while online. Confirm the final cell reports 795 verified matches. Keep the local CSV for offline use.
2. Run `python -m pytest -q` in the project environment. The suite contains 26 tests. Check that the two chart images appear in sections 5 and 6.
3. Open the PDF on slide 1 and the notebook in a second window at section 4. Find the cell with `event = 'Madrid'`. Zoom in until the output is easy to read on the shared screen. Practice switching windows once.
4. Run the Madrid example. Change it to Miami and rerun just that cell. Restore Madrid. Leave the output visible. Turn off notifications and keep a copy of the slides on the laptop.
5. Rehearse aloud with a timer. Leave the last 30 seconds for the transition to questions. If behind, skip the optional tiebreak input and the third-set breakdown. Preserve the answer and limitation.

## Fifteen-minute talk

The timings include the audience vote, pauses and screen changes. Use the suggested lines as prompts. Do not read through the whole notebook.

| Time | Slide | Purpose |
|---|---|---|
| 0:00–0:55 | 1 | Invite a vote, define a set |
| 0:55–2:30 | 2 | Compare Eala’s two meetings with Świątek and state the objectives |
| 2:30–4:15 | 3 | Define the underdog and explain the exclusions |
| 4:15–5:45 | 4 | Explain the tiebreak test |
| 5:45–8:30 | 5 | Demonstrate the sign change using Madrid and Miami |
| 8:30–10:45 | 6 | Give the headline result and defend its denominator |
| 10:45–12:45 | 7 | Discuss the opening margin and the seven-match group |
| 12:45–15:00 | 8 | Return to the vote and explain the limits |

### Slide 1. Invite a prediction

“Imagine you’re watching Alex Eala. Her opponent is ranked No. 2 in the world. Eala is No. 140. Before they play, who would you pick? Now imagine Eala wins the first set. How many of you would change your answer?”

Pause for hands or a response in chat. “You only need one tennis rule for this talk. The first player to win two sets wins the match. Eala has one. She needs one more. When a lower-ranked player gets that far, how often does she finish the job?”

### Slide 2. Two real endings

“In Miami, Eala won six games to two in the opening set. She won the second 7–5 and that was enough. A month later, she faced Świątek in Madrid. Again Eala won the opening set, this time 6–4. Świątek took the next two.”

Point to the two scores and leave time to read them. “Both opening scores here are from Eala’s side. The players are the same, but their rankings and playing conditions can change. Eala was ranked 72nd in the Madrid file. Two matches give us a question. We need a wider group to answer it.”

“I counted how often underdogs won overall, compared the matches where they started ahead and behind, and checked whether the size of a first-set lead mattered.”

### Slide 3. Who counts as an underdog?

“I used the world rankings recorded at the start of each tournament. The number can be confusing. No. 2 is higher than No. 140. The player with the larger number is my underdog. I keep that label even when she’s winning. If she wins the match, I count it as an upset.”

“The season file from Jeff Sackmann contains 2,795 records. I limited the study to the ten WTA 1000 tournaments, where the format is consistent. That left 830 entries. Nine walkovers had no play, and 21 players retired before completing the match. I could read all 800 completed scores. Five were missing a rank, so I could identify the underdog in 795.”

Give the audience time to check the subtraction. “Every observation is a match. Eala can contribute more than once. The percentage answers a question about matches.”

### Slide 4. The hidden exclusions

“Look at 7–6 with a four in parentheses. This is still a one-game margin. The four records how many points the losing player scored in the tiebreak. Treating it as another game changes the meaning of the score.”

“A basic pattern accepting only numbers, dashes and spaces read just 595 of the 800 completed scores. It would have removed 205 perfectly valid matches, all involving a tiebreak somewhere in the match. That could distort our comparison, particularly for close sets.”

“I allowed parentheses on a 7–6 or 6–7 set and checked that the recorded winner won exactly two sets, including the last one. The code now reads all 800. An unrecognized score stops the analysis so I can inspect it.”

### Slide 5. Show the coding decision

“The person listed first in the source is the eventual match winner. I want to read the first set from the underdog’s side. In Madrid, Świątek won the match, so the file shows 4–6. From her side that is minus two games. From Eala’s side it is plus two.”

Point to the return line. “The flag called `upset` tells the function whose perspective the file already uses. When the lower-ranked player won the match, I keep the difference. Otherwise I reverse its sign. NumPy applies that choice across the rows.”

**Live sequence, approximately 90 seconds**

1. Switch to section 4 and point to the two real rows. Ask who won the first set in the row beginning `4-6`.
2. Run the single Madrid cell. Read the last three lines aloud. The result is 6–4, True, False.
3. Change only `event = 'Madrid'` to `event = 'Miami'`. Run the cell. The result is 6–2, True, True. Restore Madrid.
4. If time permits, run the next synthetic example. It credits the underdog with a 7–6 set and a one-game margin. The example never enters the dataset.
5. Return to slide 6. “Now we can count every first-set lead in exactly the same way.”

**If the kernel or connection fails**, keep the executed output on screen or stay on slide 5. Trace the Madrid calculation by hand. In Miami the match winner was Eala, so the code keeps 6 minus 2, or +4. State that you are walking through the saved result. Do not spend the talk reinstalling packages.

### Slide 6. Answer the title question

“Start with the first bar. In 313 of 795 matches, the underdog won. That is just under four in ten. The remaining bars divide those same matches by the first-set outcome.”

“Now imagine the first set has just finished and the underdog is ahead. Which matches answer our question? Only the 338 occasions when the underdog actually took the first set. Of those, 253 ended in an upset. That is 74.9%, roughly three in four. The other 85 went the way Madrid did.”

“If the underdog lost the first set, she still won 60 of 457 matches, or 13.1%. She had to win both remaining sets. The player who won the opener had two chances to win one more.”

Optional detail if asked how the 253 victories happened. “There were 184 wins in two sets. In 154 cases the opponent drew level, and the underdog won 69 of those deciding sets. Adding 184 and 69 gives 253.”

### Slide 7. Does a bigger win mean more?

“Suppose the underdog wins the opener 7–6. Would you feel more confident if she had won it 6–2? I grouped the opening leads by the difference in games. That puts 6–4 and 7–5 together, since both are two-game leads.”

“Underdogs won 31 of the 41 matches after taking the first set by one game. After a four-game lead they won 49 of 60. Look across the full chart. The rate falls, then rises, then drops again.”

Pause on the last bar. “The 6–0 group looks striking. It contains seven matches. If just one of those losses had been a win, the rate would change from 42.9% to 57.1%. That is too little evidence to advise anyone to worry about a 6–0 lead.”

### Slide 8. Close the loop

“Think back to your vote. If you picked Eala after she took the opener, the wider pattern gives you a reason to be hopeful. The underdog went on to win roughly three of every four matches in that situation.”

“But the scoreboard already gives the leader an advantage. One set counts toward the two needed. I cannot separate that advantage from differences in ability, opponent or conditions, and I cannot infer what either player was feeling. This rate belongs to a set of matches, and an individual pairing can be quite different.”

“Miami shows one of the 253 wins. Madrid shows one of the 85 losses. Both belong in the answer. Thank you. I’m happy to take questions.”

## Five-minute defense

Aim to answer the question in your first sentence. Use one example, then pause. Prepare for three to five of the following.

### Research and interpretation

**1. Why call her an underdog after she takes the first set?**  
The term refers to her tournament-start ranking. It stays fixed throughout the study. A live prediction could change during play, but I never reassign either player’s label.

**2. Why use world rank instead of ranking points or betting odds?**  
Rank directly answers which player placed lower in the official list. It is easy to apply across the season. Ranking points measure a different quantity. The file does not contain live market expectations. A lower-ranked player may still be the stronger player on a particular day.

**3. Why divide 253 by 338 instead of 795 or 313?**  
The question begins after the underdog wins the first set. Only 338 matches meet that condition. The fraction 253/795 asks how often the underdog won both set one and the match across all matches. The fraction 253/313 asks what share of all upsets started with an opening-set win.

**4. Does this tell us anything beyond the rules of tennis?**  
The rules tell us the leader needs one more set. They do not tell us how often lower-ranked players actually finish the match. The season gives us that frequency, the 85 exceptions and the evidence on different opening margins.

**5. Is 74.9% Eala’s chance against a top-two player?**  
No. The 338 matches include many players, surfaces and ranking gaps. A matchup-specific estimate would need more comparable data and independent evaluation.

**6. Did winning the first set cause a 61.7-point increase?**  
The two groups are different matches. The first set is also part of the outcome. The observed difference is descriptive. It cannot isolate a causal effect or measure confidence and momentum.

**7. Why is 74.9 minus 13.1 different from the reported 61.7 points?**  
The bars are rounded. Subtracting the unrounded fractions, 100 × (253/338 − 60/457), gives about 61.72 percentage points. Rounding only at the end gives 61.7.

**8. Is the difference statistically significant?**  
I have described the defined season and have not tested a population hypothesis. For a broader claim, I would repeat the analysis across seasons and account for repeated players and tournament clustering. Treating every match as independent could understate uncertainty.

**9. Why no prediction model, holdout, accuracy, precision or recall?**  
There is no trained classifier. The task is to count outcomes in a historical dataset. For a future prediction task I would define the prediction time, remove information unavailable then, train on older events and evaluate on later events.

**10. How does this differ from DS207?**  
DS207 estimated upset probabilities before a match using ranking points and player history. DS208 uses ranking positions and completed score strings to reconstruct a situation after the first set. Its technical focus is data processing, validation and communication.

### Programming and reliability

**11. Are you leaking the final result by using the winner’s column?**  
The file stores scores in winner-first order. I use that order to reconstruct what the scoreboard showed. The calculation describes historical outcomes. A live system would read each player’s identity and first-set score directly and could never use the final winner as an input.

**12. What is the key line of code?**  
`np.where(upset, winner_margin, -winner_margin)` keeps or reverses the signed difference. The result is always positive when the underdog wins the opener. The same function works with single scores and entire columns.

**13. How do you know the score conversion is correct?**  
The tests cover all four combinations of opening and match outcomes. Separately, the validator extracts the opening games directly and compares the match winner’s rank and the side that took the opener. Its flags match all 795 output rows. The two Eala examples give a manual check.

**14. What real parsing error did you address?**  
Restricting scores to digits, spaces and dashes missed 205 valid matches. A synthetic 7–6(12) test checks that the row survives and the margin remains one. The coverage denominator is 800 completed matches before the ranking filter.

**15. How do you handle missing values and duplicates?**  
The program excludes five completed matches with a missing rank. A tied rank would be excluded too. An unknown score or duplicate tournament ID and match-number pair raises an error. The cleaning counts must add up to 2,795.

**16. Why exclude retirements when the first set might be complete?**  
I defined a match win as finishing a normal best-of-three match. A retirement can end play without winning two sets. This choice limits the conclusion to completed matches. Including official decisions after a completed opener would be a different sensitivity analysis.

**17. How do you reproduce the results?**  
The repository pins package versions and a source revision. A SHA-256 check protects the original bytes. The first run caches the file. The command-line script and the notebook use the same functions. A fresh run checks counts and regenerates the charts.

**18. How would you extend the study?**  
Repeat the same rule on another season first. Then compare within prespecified ranking-gap or surface groups where counts are large enough. To study momentum, I would also need point-by-point sequences and a design separating scoreboard advantage from performance changes.

## Quick reference

| Quantity | Calculation | Result |
|---|---|---:|
| Eligible matches | 830 − 9 − 21 − 5 | 795 |
| All underdog wins | 253 + 60 | 313 |
| Openers won by underdog | 253 + 85 | 338 |
| Openers lost by underdog | 60 + 397 | 457 |
| Headline win rate | 253 / 338 | 74.9% |
| Comeback rate for underdogs | 60 / 457 | 13.1% |
| Overall rate | 313 / 795 | 39.4% |
| Wins after a lead and then a tied match | 69 / 154 | 44.8% |
| Upsets that started with set one | 253 / 313 | 80.8% |
| Underdog won both opener and match, across all matches | 253 / 795 | 31.8% |

| Underdog’s opening score | Lead | Wins / matches | Match win rate |
|---|---:|---:|---:|
| 7–6 | 1 | 31 / 41 | 75.6% |
| 6–4 or 7–5 | 2 | 87 / 118 | 73.7% |
| 6–3 | 3 | 57 / 80 | 71.3% |
| 6–2 | 4 | 49 / 60 | 81.7% |
| 6–1 | 5 | 26 / 32 | 81.3% |
| 6–0 | 6 | 3 / 7 | 42.9% |

The guide uses [Jeff Sackmann’s WTA records](../data/README.md) and WTA reports from [Miami](https://www.wtatennis.com/news/4237578/nadal-shouts-out-academy-product-eala-in-miami) and [Madrid](https://www.wtatennis.com/news/4253484/eala-ousts-defending-champion-swiatek-from-madrid). The linked data guide records the source, modifications and license.
