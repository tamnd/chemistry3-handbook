# Citation

- E. E. Kwan, Y. Park, H. A. Besser, T. L. Anderson, E. N. Jacobsen, *Sensitive and Accurate 13C Kinetic Isotope Effect Measurements Enabled by Polarization Transfer*, Journal of the American Chemical Society, 2017, Table 1, https://pmc.ncbi.nlm.nih.gov/articles/PMC5674980/. The book reference is `kwan2017`.
- B. E. Lewis, N. Choytun, V. L. Schramm, A. J. Bennet, *Transition states for glucopyranose interconversion*, Journal of the American Chemical Society 128, 2006, 5049 to 5058, Table 1, https://pmc.ncbi.nlm.nih.gov/articles/PMC2527694/. The book reference is `lewis2006`.

Both were read on 2026-12-25 as the open text at PubMed Central.

## Files

- `extract/isoprene.csv`: isoprene and maleic anhydride at 25 °C, the effects of carbon-12 against carbon-13 relative to the methyl carbon atom. The sets 1 and 2 are the single pulse runs and 3 and 4 the DEPT-55 runs of the paper. `older` is the first row that the paper calls "reported". A second reported row without errors (1.022, 0.999, 1.019) is not in the file. `C5 C6` are the two C−H carbon atoms of maleic anhydride.
- `extract/glucose.csv`: the change of α-glucose into β-glucose in water at 25 °C. `seen` is the effect as observed, and `one_way` the effect on the way from α to β alone. The chapter uses `one_way`.

## Two readings

An AI agent typed `extract/` from the text. For `typed-again/` a program took the numbers out of the text of the same pages. Both are the same in each cell. No person has compared them with the pages yet.

## Uncertainty

- The errors are the standard errors that the papers give. The chapter uses them as they are.
- The four runs of isoprene are of one laboratory. The older set is of another one and was measured on the substance that was left over.
- In `glucose.csv` the error of 0.000 at `6-D2` is a rounded number of the paper. It does not mean that there is no error.
