# Citation

Four papers of the school of C. K. Ingold, printed one after the other in the *Journal of the Chemical Society* 1948. The numbers come from the scan of the journal at the Internet Archive, read on 2026-12-23.

- K. A. Cooper, E. D. Hughes, C. K. Ingold, B. J. MacNulty, "Mechanism of elimination reactions. Part VIII", from page 2049, https://doi.org/10.1039/jr9480002049. The book reference is `cooper1948temperature`.
- M. L. Dhar, E. D. Hughes, C. K. Ingold, "Part X", from page 2058, https://doi.org/10.1039/jr9480002058. The book reference is `dhar1948secondary`.
- M. L. Dhar, E. D. Hughes, C. K. Ingold, "Part XI", from page 2065, https://doi.org/10.1039/jr9480002065. The book reference is `dhar1948tertiary`.
- M. L. Dhar, E. D. Hughes, C. K. Ingold, A. M. M. Mandour, G. A. Maw, L. I. Woolf, "Part XVI", from page 2093, https://doi.org/10.1039/jr9480002093. The book reference is `dhar1948`.

## Files

Each constant that ends in `_1e5` is the printed number, which is 100,000 times the constant. The first column is the page.

- `extract/secondary.csv`: Table II, page 2061. Four bromides with two bases in ethanol: the constant of the whole reaction, the share of alkene, the constants of the two ways, and the constant of elimination for each side of the molecule.
- `extract/tertiary.csv`: Table I, page 2067. Two tertiary bromides in ethanol at 25.0 °C with five strengths of sodium ethoxide. An empty cell means that the paper prints no share.
- `extract/two-alkenes.csv`: Table IV, page 2069. The two alkenes from 2-bromo-2-methylbutane at 25 °C.
- `extract/strong-base-55.csv`: page 2107. Bromides with sodium ethoxide in ethanol at 55 °C. "small" and "~100" are the words and signs of the paper.
- `extract/primary.csv`: page 2104. The constant of E2 for six primary bromides with ethoxide in ethanol at 55 °C.
- `extract/temperature.csv` and `extract/arrhenius.csv`: Tables II and I, page 2050. The share of alkene from the reaction with a base at several temperatures, and the constants of the Arrhenius equation of both ways, in kcal/mol.
- `extract/no-base.csv`: pages 2108 and 2109. The share of alkene in the solvent by itself, from bromides, chlorides and the ions of sulfur with the same carbon group.
- `extract/menthyl.csv`: page 2118. The two alkenes from menthyl and from neomenthyl chloride. The paper quotes them from W. Hückel, W. Tappe and G. Legutke and prints them as about 75, 25, 70 and 30 %.

## Two typings

`extract/` was typed from the page images. `typed-again/` was typed by columns after a second reading of enlarged parts of the same images. The two are the same in each cell. The same program made both, and it had seen the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet. `fetch.py` gets the images, so that a person can do it.

## Uncertainty

- On page 2060 the authors say that the shares of alkene can be wrong by up to 3 %. For the reactions with 4 mol/L of potassium hydroxide, this makes the constants of SN2 uncertain by up to 5 units of the last place of the table.
- The constants for "1 mol/L or more" of base are not comparable with the ones for about 0.1 mol/L to the last digit: the salt itself changes the rate.
- The share for 2-bromo-2-methylpropane at 55 °C is printed as about 100 %, because its SN2 was too slow to measure.
