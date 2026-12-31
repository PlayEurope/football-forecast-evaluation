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
