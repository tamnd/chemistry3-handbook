# Citation

How far a repressor turns a gene down in living cells: measured shares for three places on DNA, six numbers of repressors and twelve amounts of a sugar. Chapter 10 compares them with a sum over states.

Manuel Razo-Mejia, Stephanie L. Barnes, Nathan M. Belliveau, Griffin Chure, Tal Einav, Mitchell Lewis and Rob Phillips, "Tuning Transcriptional Regulation through Signaling: A Predictive Theory of Allosteric Induction", *Cell Systems* 2018, 6, 456 to 469. The book reference is `razomejia2018`. The tables are in the repository of the authors, <https://github.com/RPGroup-PBoC/mwc_induction>, branch `publication`, read on 2026-12-27. The values of the second meter are those of Hernan G. Garcia and Rob Phillips, *PNAS* 2011, 108, 12173 to 12178 (`garcia2011`), as the same repository gives them.

## Files

- `extract/copies.csv`: no sugar. One row for each place and number of repressors, with the number of runs, the mean share and the scatter of the runs (one standard deviation).
- `extract/sugar.csv`: place B with sugar, in µmol/L, in the same form.
- `extract/other-meter.csv`: the same three places, measured seven years before with another method. One value for each case, without a scatter.
- `fetch.py` checks the tables. With a folder it gets the two source files again and makes the tables a second time.

## What the words mean

- **share**: the signal of the gene with the repressor, divided by the signal without it. It is 1 when the repressor does nothing.
- **place**: A, B and C are three texts of the DNA, from tight to loose. The authors call them O1, O2 and O3. No text is in our files.
- **hands**: pairs of protein chains that can hold one place. The whole protein has four chains, so two hands. The source counts whole proteins in one file and pairs in the other. We give pairs in all three.
- **sugar**: a relative of the milk sugar that the cell cannot split, so its amount stays as it was poured in (isopropyl β-D-1-thiogalactoside).

## What we did with the numbers

The means and the scatter are computed from the single runs in the first source file. We took no run out. In the second file the place A has 225 pairs where the two others have 255. We give it as it stands there.

## Uncertainty

The scatter of the runs is in the tables. It does not hold an error that is the same in all runs. The number of hands comes from a separate measurement, with a scatter of 13 to 33 percent: 22 ± 4, 60 ± 20, 124 ± 30, 260 ± 40, 1220 ± 160 and 1740 ± 340. The cells give a weak light of their own. It was taken off, and a share under about 0.01 depends on how well this was done: compare place A in the two methods.
