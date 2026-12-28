# Citation

- Vanadocene at 108 K, record [2101468](https://www.crystallography.net/cod/2101468.html): M. Yu. Antipin, R. Boese, *Acta Crystallographica B* **52**, 1996, 314 to 322, [doi 10.1107/S0108768195012213](https://doi.org/10.1107/S0108768195012213).
- Dibenzenechromium at 100 K, record [1505734](https://www.crystallography.net/cod/1505734.html): K. A. Lyssenko, A. A. Korlyukov, D. G. Golovanov, S. Yu. Ketkov, M. Yu. Antipin, *The Journal of Physical Chemistry A* **110**, 2006, 6545 to 6551, [doi 10.1021/jp057516v](https://doi.org/10.1021/jp057516v).
- Ferrocene at 298 K, records [7033930](https://www.crystallography.net/cod/7033930.html) and [7033932](https://www.crystallography.net/cod/7033932.html), and nickelocene at 298 K, record [7033933](https://www.crystallography.net/cod/7033933.html): Y. Miyamoto, S. Takamizawa, *Dalton Transactions* **44**, 2015, 5688 to 5691, [doi 10.1039/c4dt03922j](https://doi.org/10.1039/c4dt03922j).
- Magnetic moments: H. Zhang, B. Yu. Yavorsky, R. E. Cohen, *Molecules* **24**, 2019, 486, [doi 10.3390/molecules24030486](https://doi.org/10.3390/molecules24030486), Table 1.
- Energy to take one electron away: [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/), pages of the five sandwiches.
- Distances in the gas and of cobaltocene: Wikipedia, [Ferrocene](https://en.wikipedia.org/wiki/Ferrocene) and [Cobaltocene](https://en.wikipedia.org/wiki/Cobaltocene).

## Files

| File | What it holds |
| --- | --- |
| `extract/crystals.csv` | one row for each ring: distances from metal to carbon and from carbon to carbon in pm, the height of the metal over the ring, the share of the site, the temperature |
| `extract/atoms.csv` | the places of the carbon atoms around the metal in pm, for the figures |
| `extract/sandwiches.csv` | five sandwiches: electron count, distance, moment and energy to take one electron away, each with its source. This table was typed |

## Uncertainty

- No person has compared `sandwiches.csv` with its sources a second time.
- In warm ferrocene and nickelocene a ring has two sites. The distances of the smaller site are much less sure than those of the larger one.
- Distances from a warm crystal come out a little too short, because the ring swings. We have not corrected them.
- The distance of cobaltocene, about 210 pm, is one number from Wikipedia without an error.
- The five crystals were measured at different temperatures, and so a difference of 1 pm between two metals says nothing.
