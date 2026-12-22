# Citation

A. Pyka-Pająk, M. Dołowy, W. Parys, K. Bober, G. Janikowska, "A Simple and Cost-Effective TLC-Densitometric Method for the Quantitative Determination of Acetylsalicylic Acid and Ascorbic Acid in Combined Effervescent Tablets", *Molecules* 23(12), 3115, 2018, https://doi.org/10.3390/molecules23123115. The book reference is `pyka2018`. The text was read on 2026-12-23. `fetch.py` gets it as a file from Europe PMC, where the paper is PMC6320878.

## Files

- `extract/rf.csv`: the retention factors of three substances on a plate of silica gel 60 F254, in a mixture of chloroform, ethanol and acetic acid, with the ± that the paper gives.

The numbers of the compounds are those of PubChem. We added them.

## Uncertainty

- The column `plus_minus` is copied from the paper. The book treats it as one standard uncertainty.
- The values hold for this kind of plate and this liquid. They are no help for finding a substance on a plate that ran in another liquid.
- One program typed the values. `fetch.py` looks for each of them, with its ±, in the text of the paper and finds all three. No person has compared them yet.
