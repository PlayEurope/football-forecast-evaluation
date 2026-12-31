# Two football models, the same picks, different probabilities

Both models call three of five matches correctly. Model B puts 90% on its top pick each time. Model A puts 50% on the same pick. Which set of probabilities better describes these five results?

Run `python3 football_scores.py` with Python 3.9 or later. The script uses five synthetic matches, no dependencies and no network calls.

| Model | Top picks correct | Mean three-way Brier score ↓ |
| --- | ---: | ---: |
| A | 3/5 | 0.5800 |
| B | 3/5 | 0.6950 |

For each match, subtract the result vector from the probability vector and add the three squared differences. The mean is over matches, with no division by the number of outcomes. A perfect forecast scores 0. The worst possible score is 2.

For match 02, the draw occurred. Model A scores `0.50² + (0.30 − 1)² + 0.20² = 0.78`. Model B scores `0.90² + (0.05 − 1)² + 0.05² = 1.715`. Its two confident errors outweigh the gains from its correct picks in this small example.

## Try two sets of your own forecasts

Save two UTF-8 CSVs with identical fixture IDs and final results. Probabilities are decimals for home win, draw and away win. A row can appear in any order. Keep the same competition, prediction cutoff and definition of full time in both files.

```csv
match,result,h,d,a
01,H,0.50,0.30,0.20
02,D,0.50,0.30,0.20
03,A,0.20,0.30,0.50
```

Run `python3 football_scores.py a.csv b.csv`. The script excludes tied favourites from top-pick accuracy and retains them for Brier scoring. It checks for duplicate fixtures, inconsistent results and invalid probabilities.

## Reproducing the comparison

Our [Czech match review](https://bitkar.cz/vyhodnoceni-predikci/) and [Slovak match review](https://bitkar.sk/vyhodnotenie-predikcii/) illustrate how we count a single most likely outcome. Play Europe publishes both sites. They are two language editions of our project. The toy models above are fictional.

For Brier scoring you need all three probabilities saved before kick-off. A weekly hit rate alone cannot recover them. Five matches illustrate the calculation. To compare real models, evaluate on a larger held-out sample and check the stability of the difference by season.

**Question for readers** — When two outcomes tie for the highest probability after rounding, do you use the unrounded probabilities, count a tie separately or split credit? Open an issue with a small fixture example to compare approaches.


## Practical tools for Rowdie UK and Sweden

Use these independent, reproducible examples to understand and audit football forecasts. They do not download data, place bets, or reproduce Rowdie's internal prediction model.

### 1. Probability calibration

Run with the included synthetic data, or use your own CSV in the format above:

```bash
python3 forecast_tools.py calibration
python3 forecast_tools.py calibration completed_matches.csv --bins 10
python3 forecast_tools.py calibration completed_matches.csv --outcome H
```

The report groups forecasts into probability bands and compares the mean prediction with the observed frequency. The signed gap is measured in percentage points. Each match contributes three related outcomes unless you select H, D or A; a small or dependent sample is not a reliable generalisation. Use forecasts recorded before kickoff, not forecasts reconstructed after the result.

- UK: [Rowdie prediction results and calibration](https://www.rowdie.co.uk/prediction-results/)
- Sverige: [Så fungerar Rowdies matchprognoser](https://rowdie.se/fotbollsakademin/sa-fungerar-modellen/)

### 2. Compare two lineup scenarios

Enter two sets of previously calculated home/draw/away percentages for the same match:

```bash
python3 forecast_tools.py shift --before 42 27 31 --after 37.5 28 34.5
```

| Outcome | Before | After | Change |
| --- | ---: | ---: | ---: |
| Home | 42.0% | 37.5% | −4.5 pp |
| Draw | 27.0% | 28.0% | +1.0 pp |
| Away | 31.0% | 34.5% | +3.5 pp |

A difference of 4.5 percentage points is not a relative decrease of 4.5%. The numbers are illustrative, not actual match forecasts. Use the same model, fixture and market; the utility does not infer a player's causal impact. Rounded inputs may differ from 100% by up to 0.15 percentage points.

- UK: [Rowdie Lineup Impact](https://www.rowdie.co.uk/lineup-impact/)
- Sverige: [Startelvans påverkan](https://rowdie.se/lineup-impact/)

### Snabbstart på svenska

Kör `python3 forecast_tools.py calibration` för att jämföra prognoser med observerade utfall. `--outcome H` avgränsar rapporten till hemmaseger. Kör `shift` med sannolikheter för 1, X och 2 före och efter en förändring i startelvan. Skillnaden visas i procentenheter. Exemplen använder påhittade siffror och är inte en kopia av Rowdies prognosmodell.

### Tests

`python3 -m unittest -v` checks the calibration counts, boundary probabilities, shifts, input validation and malformed probabilities. Python 3.9+; standard library only.
