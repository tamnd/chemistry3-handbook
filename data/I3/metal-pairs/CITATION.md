# Citation

Records of the [Crystallography Open Database](https://www.crystallography.net/cod/), each with the paper that it names.

| Record | Pair | Paper |
| --- | --- | --- |
| [2103865](https://www.crystallography.net/cod/2103865.html) | manganese | L. J. Farrugia, P. R. Mallinson, B. Stewart, *Acta Crystallographica B* **59**, 2003, 234 to 247, [doi 10.1107/S0108768103000892](https://doi.org/10.1107/S0108768103000892) |
| [4344214](https://www.crystallography.net/cod/4344214.html) | rhenium, ten CO | M. R. Churchill, K. N. Amoh, H. J. Wasserman, *Inorganic Chemistry* **20**, 1981, 1609 to 1611 |
| [4343761](https://www.crystallography.net/cod/4343761.html) | rhenium, eight chlorides | F. A. Cotton, W. T. Hall, *Inorganic Chemistry* **16**, 1977, 1867 to 1871 |
| [2010320](https://www.crystallography.net/cod/2010320.html) | chromium, six CO | W. Chen, L. Y. Goh, M. S. Tay, *Acta Crystallographica C* **50**, 1994, 1874 to 1875, [doi 10.1107/S0108270194005585](https://doi.org/10.1107/S0108270194005585) |
| [2108331](https://www.crystallography.net/cod/2108331.html) | chromium, four acetates | P. Herich and others, *Acta Crystallographica B* **74**, 2018, 681 to 692, [doi 10.1107/S2052520618013707](https://doi.org/10.1107/S2052520618013707) |
| [1518803](https://www.crystallography.net/cod/1518803.html) | molybdenum, four bridges | I. Mendoza and others, *Inorganica Chimica Acta* **424**, 2015, 120 to 128 |
| [4104985](https://www.crystallography.net/cod/4104985.html) | molybdenum, two bridges | Y.-C. Tsai and others, *Journal of the American Chemical Society* **131**, 2009, 12534 to 12535, [doi 10.1021/ja905035f](https://doi.org/10.1021/ja905035f) |
| [1518910](https://www.crystallography.net/cod/1518910.html) | tungsten(V) | B. Modec, P. Bukovec, *Inorganica Chimica Acta* **424**, 2015, 226 to 234 |
| [4311114](https://www.crystallography.net/cod/4311114.html) | tungsten(III) | D. R. Manke, Z.-H. Loh, D. G. Nocera, *Inorganic Chemistry* **43**, 2004, 3618 to 3624, [doi 10.1021/ic049795r](https://doi.org/10.1021/ic049795r) |
| [4323261](https://www.crystallography.net/cod/4323261.html) | tungsten(II) | K. D. John and others, *Inorganic Chemistry* **37**, 1998, 6858 to 6873, [doi 10.1021/ic980866u](https://doi.org/10.1021/ic980866u) |
| [2106876](https://www.crystallography.net/cod/2106876.html) | cobalt, eight CO | P. C. Leung, P. Coppens, *Acta Crystallographica B* **39**, 1983, 535 to 542 |
| [1507140](https://www.crystallography.net/cod/1507140.html) | three rutheniums | L. J. Farrugia, H. M. Senn, *The Journal of Physical Chemistry A* **116**, 2012, 738 to 746, [doi 10.1021/jp2100039](https://doi.org/10.1021/jp2100039) |
| [4343647](https://www.crystallography.net/cod/4343647.html) | three osmiums | M. R. Churchill, B. G. DeBoer, *Inorganic Chemistry* **16**, 1977, 878 to 884 |
| [4321144](https://www.crystallography.net/cod/4321144.html) | methylcobalamin | L. Randaccio and others, *Inorganic Chemistry* **39**, 2000, 3403 to 3413, [doi 10.1021/ic0001199](https://doi.org/10.1021/ic0001199) |

- The chromium pair with two aryl groups, 183.5 pm: M. Hlinčík and others, *ACS Omega* **10**, 2025, 48652 to 48661, [doi 10.1021/acsomega.5c06364](https://doi.org/10.1021/acsomega.5c06364), who take it from a paper of 2005.
- Radii: B. Cordero and others, *Dalton Transactions* 2008, 2832 to 2838, [doi 10.1039/B801115J](https://doi.org/10.1039/B801115J), as the element pages of [PubChem](https://pubchem.ncbi.nlm.nih.gov/) repeat them.
- Strengths of the bond from cobalt to carbon: M. Tsybizova and others, *Journal of the American Chemical Society* **145**, 2023, 19561 to 19570, [doi 10.1021/jacs.3c03001](https://doi.org/10.1021/jacs.3c03001); the computed one from the review of E. N. G. Marsh and G. D. R. Meléndez, *Biochimica et Biophysica Acta* **1824**, 2012, 1154 to 1164.

## Files

| File | What it holds |
| --- | --- |
| `extract/distances.csv` | for each record all distances between two metal atoms under a limit, in pm, computed |
| `extract/cobalt.csv` | the six neighbours of cobalt in methylcobalamin, computed |
| `extract/pairs.csv` | 13 pairs: name of the bond, what the count comes from, number of electron pairs, bridges, shortest length, radius of the metal, length divided by two radii. This table was typed, and `fetch.py` compares its lengths with the computed ones |
| `extract/cobalt-carbon.csv` | four strengths of the bond from cobalt to carbon, typed |

## Uncertainty

- No person has compared the typed tables with their sources a second time.
- The number of pairs is a count, not a measurement. Where `counted_from` says "18-electron count", the rule of 18 asks for the bond. Where it says "clouds", the d electrons were put into clouds.
- The records have different temperatures, and some do not name one. A difference of 1 pm between two metals says nothing.
- For manganese and cobalt the radius of the low-spin form was taken. The radii have an uncertainty of 3 to 7 pm.
- The address of the database did not answer on 28 December 2026. We loaded the files from its copy at the University of Granada, <http://qiserver.ugr.es/cod/>.
