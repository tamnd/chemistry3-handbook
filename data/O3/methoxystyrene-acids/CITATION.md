# Citation

- John P. Richard and Kathleen B. Williams, "A Marcus Treatment of Rate Constants for Protonation of Ring-Substituted α-Methoxystyrenes: Intrinsic Reaction Barriers and the Shape of the Reaction Coordinate", Journal of the American Chemical Society 129 (2007) 6952-6961, <https://doi.org/10.1021/ja071007k>. We read the author manuscript, <https://pmc.ncbi.nlm.nih.gov/articles/PMC2615229/>. The reference of the book is `richard2007`.

## Files

| File | What it holds |
| --- | --- |
| `extract/rates.csv` | the rate constant of each acid with three α-methoxystyrenes (methoxy group, plain, nitro group, each opposite the double bond), in L/(mol s), in water at 25 °C and ionic strength 1.0 mol/L with potassium chloride; `pKa` is the value of the paper for the acid under these conditions |
| `typed-again/rates.csv` | the same table, typed a second time |

The fourth column of numbers in the table of the paper is not kept here.

## Uncertainty

The paper says that a measured rate constant came out the same within 5 percent when it was measured again. The constants of the acids are slopes of straight lines. For the acid of water the paper gives ± 150, ± 5 and ± 0.014 L/(mol s) with its three values 870, 85 and 1.5. The p$K_\mathrm{a}$ values have no error in the table. `fetch.py --check` fits a line to the five acids of each compound and gets the slopes 0.67 ± 0.04, 0.74 ± 0.03 and 0.78 ± 0.03, the same as the paper.
