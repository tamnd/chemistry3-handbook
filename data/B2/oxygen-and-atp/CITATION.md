# Citation

D. Roussel and Y. Voituron, "Mitochondrial costs of being hot: effects of acute thermal change on liver bioenergetics in toads (Bufo bufo)", *Frontiers in Physiology* 11, 153 (2020), <https://doi.org/10.3389/fphys.2020.00153>. Read on 2026-12-26. The reference of the book is `roussel2020`.

The numbers are from Table 1 and from the text above it. They were copied by hand.

## Files

| File | What it holds |
| --- | --- |
| `extract/toad-liver.csv` | the oxygen that mitochondria of toad liver use without and with ADP, the ATP that they make, and the slope of ATP against oxygen, at 20, 25 and 30 °C |
| `fetch.py` | the check of the numbers in the text. It needs no network |

Oxygen is counted in atoms (nmol O), as in the paper. The food is succinate. All rates are for one milligram of protein and one minute.

## Uncertainty

`sem` is the standard error of the mean of five preparations, as the paper gives it. The rates of one preparation at different temperatures hang together, so the errors in a row must not be used as if they were free of each other. The paper has more rows than this table. We left out those that the lab does not need.
