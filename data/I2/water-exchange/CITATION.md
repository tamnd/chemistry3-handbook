# Citation

How long a ligand stays: single values, typed from these sources.

- D. Mejia-Rodriguez, A. A. Kunitsa, E. Aprà, N. Govind, 2023, arXiv 2304.03381 [`mejiarodriguez2023`], Table 1: the constants of nine ions. The authors take them from two reviews that nobody has opened for this book.
- L. Helm, A. E. Merbach, CHIMIA 73, 179 to 184, 2019, https://doi.org/10.2533/chimia.2019.179 [`helmmerbach2019`]: the mean stay on V²⁺, Al³⁺, Rh³⁺ and Ir³⁺.
- G. M. Begun, ORNL-2852, 1959, https://www.osti.gov/servlets/purl/4202689 [`begun1959`]: a bibliography with summaries, entries 982, 1308, 1540 and 2261. The papers behind it were not opened.
- F. J. Monlien, L. Helm, A. Abou-Hamdan, A. E. Merbach, Inorganic Chemistry 41, 1717 to 1727, 2002, https://doi.org/10.1021/ic010917e [`monlien2002`]: read as an abstract only.

## Files

`extract/water.csv` has one row for each metal ion with water round it.

| Column | What it holds |
| --- | --- |
| `ion`, `charge`, `d_electrons` | the ion, its charge and the number of its d electrons; all are high-spin where there is a choice, but for rhodium and iridium |
| `constant_per_s` | the constant $k$ of the exchange of one water molecule, per second, at 25 °C |
| `relation` | `=`, `>` (the source gives a lower limit) or `about` |
| `printed_as` | `constant`, or the mean stay that the source prints; then $k = 1/\tau$, with two digits |
| `source` | the key of the book reference |

`extract/other.csv` has eight other values: what they are, the value, the unit, the temperature and the source.

## Uncertainty

- No source gives an error for the values of water. For chromium(III) the first measurement had a half-life of about 40 hours, and the constant of the table gives 80 hours. So a factor of two is possible.
- The value of Cr²⁺ is a lower limit.
- The two half-lives of aquation are computed from the lines that Begun prints, $k = 1.17 \times 10^{13} \exp(-24900/RT)$ and $0.85 \times 10^{13} \exp(-26800/RT)$ per minute, with the energies in calories. For cobalt this is a long way below the temperatures at which one can measure such a slow change.
- No person has compared the rows with the sources.
