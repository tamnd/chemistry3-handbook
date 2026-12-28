# Citation

Single values from five pages and papers, typed by us, and what follows from them. `fetch.py` holds each number as it was printed and recomputes the rest.

- A. Haynes, L. Gonsalvi, D. Evans and G. J. Sunley, "Oxidative Addition of Methyl Iodide to [RhI(CO){Ph2PCH2P(S)Ph2}]", electronic poster, article 037 of the conference ECTOC-3. <http://www.tony-haynes.staff.shef.ac.uk/research/ectoc3/kindata.html>
- S. A. Ivko, A. M. James, M. J. Derry, R. Dawson and A. Haynes, Catalysis Science and Technology 12, 2022, 664, Table 3. <https://doi.org/10.1039/d1cy01989a>
- H. Ferreira, M. M. Conradie and J. Conradie, Molecules 27, 2022, 1931, Table 4. <https://doi.org/10.3390/molecules27061931>
- B. Procacci, P. M. Aguiar, M. E. Halse, R. N. Perutz and S. B. Duckett, Chemical Science 7, 2016, 7087, Table 1 and text. <https://doi.org/10.1039/c6sc01956k>
- S. Cotton, "Vaska's Compound", Molecule of the Month, February 2013. <https://www.chm.bris.ac.uk/motm/vaska/vaskah.htm>

## Files

| File | What it holds |
| --- | --- |
| `extract/barriers.csv` | two rhodium complexes and iodomethane: enthalpy and entropy of activation, the constant at 185 °C as the poster prints it, and the constants at 25 and 185 °C that we computed |
| `extract/page.csv` | the sentence with the number that does not fit, and three ways to find a better one |
| `extract/points.csv` | six points of the graph of the poster |
| `extract/ions.csv` | the constant of $\ce{[Rh(CO)2I2]^-}$ at 25 °C beside four positive ions |
| `extract/warmer.csv` | another rhodium complex and iodomethane at five temperatures |
| `extract/hydrogen.csv` | the observed constant of hydrogen on $\ce{IrI(CO)(PPh3)2}$ at four pressures |
| `extract/solvents.csv` | the constant of the same reaction in two solvents and at a second temperature |
| `extract/bands.csv` | the band of carbon monoxide in $\ce{IrCl(CO)(PPh3)2}$ before and after seven additions, and the oxidation number that the rule assigns |

## Uncertainty

- The poster prints 1.1 × 10⁻⁴ L/(mol s) for the slope of its line. Its own barrier gives 8.7 × 10⁻⁴, its own graph about 1.1 × 10⁻³, and "about 40 times" the other complex is again 1.1 × 10⁻³. The second graph of the poster, ln(k/T) against 1/T, stands near −12.6 at 25 °C, that is 1.0 × 10⁻³. A slip in printing, by one in the exponent, is the simplest reading. The authors have not confirmed it, and we have not asked them. The printed number is kept as it stands.
- We read the six points from a small picture by eye. The error is about 0.05 mol/L and 1 × 10⁻⁴ per second.
- An error of 1 kJ/mol and 4 J/(mol K) in the barrier changes a constant at 25 °C by a factor of about 2.4. The ratio of two constants from one laboratory is better than each of them.
- The constant at 185 °C is no measurement. The barriers were measured between 10 and 35 °C and carried on to 185 °C.
- The table of the bands tells neither the solvent nor the error, and it does not say how each band was measured. For sulfur dioxide the oxidation number depends on the way of the count, so the cell is empty.
- The value 430 L/(mol s) in chlorobenzene stands in the paper of 2016 as a value of earlier authors. We have not seen the first paper.
