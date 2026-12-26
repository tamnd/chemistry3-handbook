# Citation

What 21 short helices of DNA give when they form in water: enthalpy, entropy, Gibbs energy at 37 °C and melting temperature. B3, Chapter 2, compares them with a sum over the steps.

I. I. Yushin, V. M. Golyshev, D. V. Pyshnyi and A. A. Lomzov, "Application of the weighted histogram method for calculating the thermodynamic parameters of the formation of oligodeoxyribonucleotide duplexes", *Vavilov Journal of Genetics and Breeding* 27, 807 (2023), doi:[10.18699/vjgb-23-93](https://doi.org/10.18699/vjgb-23-93). We read the article on 2026-12-27 at <https://pmc.ncbi.nlm.nih.gov/articles/PMC10777287/>. The book reference is `yushin2023`.

The numbers are the columns "Experimental values" of Table 1. The article takes them from an older paper of the same group (Lomzov and others, 2015), which we did not read. The other columns of the table come from simulations, and they are not here.

## Files

- `extract/helices.csv`: one row for each helix. The first column has one strand from 5′ to 3′, and the other strand is its right partner. Then come the enthalpy in kcal/mol, the entropy in cal/(mol K), the Gibbs energy at 37 °C in kcal/mol and the melting temperature in °C.
- `typed-again/helices.csv`: the table is a picture on the page. So it was typed twice, and the two typings agree.
- `fetch.py` checks the table.

## Uncertainty

- The article gives an error of about 10 percent for the enthalpy and the entropy, 8 percent for the Gibbs energy and 0.5 °C for the melting temperature.
- The article does not say in how much salt the helices were measured. The sums for 1 mol/L of salt agree with the measured values within 1.4 kJ/mol (root of the mean square), so it was probably much salt.
- All melting temperatures follow from the enthalpy and the entropy with 10 µmol/L of strands and the formula for two different strands. The article did this for the strands that pair with a copy of themselves too.
