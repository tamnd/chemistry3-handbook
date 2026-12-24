# Citation

Hub'Eau, service "Qualité de l'eau potable", <https://hubeau.eaufrance.fr/page/api-qualite-eau-potable>, read on 2026-12-24. It gives the results of the official control of drinking water in France. The samples are taken and judged for the regional health offices (Agences régionales de santé), and the ministry of health publishes them.

Book reference: `hubeau2026`.

We asked for all results of the town of Rennes (code 35238) with a sample date in the year 2025.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/numbers.csv` | for 25 things that were measured: the number of results, the lowest, the median and the highest one, how many are above zero, and the limit or the reference of quality as the source prints it |
| `extract/samples.csv` | for each of the 285 samples: the date, *E. coli*, free chlorine, pH, nitrate and turbidity |
| `extract/trihalomethanes.csv` | for each of the 15 samples with the four trihalomethanes: the date, the four molecules and their sum |

The source calls two kinds of border by two names. A *limit* of quality protects the health, and water above it must be made good. A *reference* of quality shows that the works runs as it should.

## Two readings

A program read the numbers, and nobody typed them. `fetch.py --check` tests the extract against itself: the medians of the big ions must balance in charge, the four trihalomethanes must add up to their sum, and the samples must agree with the table of numbers. The same agent wrote the program and the check.

## Uncertainty

- **A zero is no proof of nothing.** The source writes 0 when a result is below the smallest amount that the method finds.
- **One result is missing.** The comment to the sample of 21 May 2025 says that coliform bacteria were found, and the list has no number for them. The sample of 27 May was in order. So the row "coliform bacteria, highest 0" holds for the numbers in the list only.
- The samples come from taps, tanks and the works. They are a control at chosen places and hours, and no mean over all the water of the town.
- pH is measured twice in many samples, at the tap and in the laboratory. The table of numbers has both, and the list of samples has the first one.
- Calcium, sodium and other salts were measured in 8 to 15 samples only, so their medians are less sure than that of nitrate with 281.
- The service changes when results are corrected. `SHA256SUMS` has the sum of the answer as we read it on 2026-12-24, `35238-2025.json`. A new download can differ from it, and then it has another sum.
