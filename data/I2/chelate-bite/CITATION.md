# Citation

Fifteen records of the Crystallography Open Database (COD), <https://www.crystallography.net/cod/>. Each record takes its structure from a paper. We read the records and not the papers.

| Record | Crystal | Paper | Book reference |
| --- | --- | --- | --- |
| 1541970 | carbonatotetraamminecobalt(III) bromide | C. O. Haagensen and S. E. Rasmussen, Acta Chemica Scandinavica 17, 1963, pages 1630 to 1634 | `cod1541970` |
| 7704756 | tripotassium tris(oxalato)ferrate(III) trihydrate | Z. Razmara and J. Janczak, Dalton Transactions 49, 2020, pages 10498 to 10508, doi:10.1039/d0dt01230k | `cod7704756` |
| 2200710 | tris(ethane-1,2-diamine)cobalt(III) triiodide monohydrate | R. Matsuki, M. Shiro, T. Asahi and H. Asai, Acta Crystallographica E 57, 2001, pages m448 to m450, doi:10.1107/S1600536801015008 | `cod2200710` |
| 7052006 | tris(ethane-1,2-diamine)chromium(III) chloride | S. Takamizawa, M. Kohbara, T. Akatsuka and R. Miyake, New Journal of Chemistry 32, 2008, page 1782, doi:10.1039/b806467a | `cod7052006` |
| 2300357 | a salt of the tris(ethane-1,2-diamine)nickel(II) ion | P. Macchi, H.-B. Bürgi, A. S. Chimpri, J. Hauser and Z. Gál, Journal of Applied Crystallography 44, 2011, pages 763 to 771, doi:10.1107/S0021889811016232 | `cod2300357` |
| 2104880 | tris(ethane-1,2-diamine)zinc(II) sulfate | S. Smeets, P. Parois, H.-B. Bürgi and M. Lutz, Acta Crystallographica B 67, 2011, pages 53 to 62, doi:10.1107/S0108768110054571 | `cod2104880` |
| 7710003 | tris(ethane-1,2-diamine)manganese(II) sulfate | C. Wu, K. Gao, Z.-S. Yao and J. Tao, Dalton Transactions, 2022, doi:10.1039/D2DT00506A | `cod7710003` |
| 2016055 | tris(acetylacetonato)cobalt(III) | L. S. von Chrzanowski, M. Lutz and A. L. Spek, Acta Crystallographica C 63, 2007, pages m283 to m288, doi:10.1107/S0108270107022950 | `cod2016055` |
| 2201443 | a salt of the tris(propane-1,3-diamine)nickel(II) ion | R. D. Willett and F. F. Awwadi, Acta Crystallographica E 58, 2002, pages m471 to m472, doi:10.1107/S1600536802014113 | `cod2201443` |
| 1525674 | a salt of the hexol ion | I. Bernal, J. Cetrullo and S. Berhane, Journal of Coordination Chemistry 52, 2000, pages 185 to 205 | `cod1525674` |
| 9009874 | cobalt(II) chloride dihydrate | B. Morosin, Journal of Chemical Physics 44, 1966, pages 252 to 257, doi:10.1063/1.1726454 | `cod9009874` |
| 2017857 | a salt with nickel(II), sulfate and the ring molecule cyclam | A. J. Churchard, M. K. Cyrański and W. Grochala, Acta Crystallographica C 66, 2010, pages m263 to m265, doi:10.1107/S0108270110031598 | `cod2017857` |
| 4509867 | a calcium etidronate hydrate | F. Niekiel and N. Stock, Crystal Growth & Design 14, 2014, page 599, doi:10.1021/cg401459a | `cod4509867` |
| 2203000 | a silver(I) salt with butane-1,4-diamine | H.-L. Zhu and others, Acta Crystallographica E 59, 2003, pages m1048 to m1049, doi:10.1107/S1600536803023298 | `cod2203000` |
| 2100664 | ethane-1,2-diamine | A. Budzianowski, A. Olejniczak and A. Katrusiak, Acta Crystallographica B 62, 2006, pages 1078 to 1089, doi:10.1107/S010876810602982X | `cod2100664` |

## Files

`fetch.py` computes all numbers from the cell, the symmetry and the places of the atoms, so nobody typed them.

| File | What it holds |
| --- | --- |
| `extract/bites.csv` | for each ligand that holds a metal twice: the two distances to the metal, the angle at the metal and the distance of the two donor atoms, in picometres and degrees |
| `extract/bridges.csv` | for each atom that holds two metals: the two distances, the angle at the bridge and the distance of the two metals |
| `extract/holds.csv` | the neighbours of calcium in calcium etidronate and of silver in a silver salt, each with a letter for the molecule that it belongs to; and the distance of the two nitrogen atoms in ethane-1,2-diamine without a metal |
| `extract/places.csv` | the places of the atoms that the drawings use, in picometres from the metal in the middle. `part` is a number for the molecule or the name of the metal |

## Uncertainty

- The distances of the records with a small R factor are good to about 0.5 pm or better. The records 1541970, 1525674 and 9009874 give no uncertainty. In the first one the four distances from cobalt to nitrogen go from 187 to 202 pm, a wider range than in the newer records, so take its ring as good to a few picometres.
- The temperatures go from 90 K to 298 K. In a warm crystal the atoms tremble, and a bond seems a little shorter than it is. The numbers are not corrected for this.
- The record 4509867 comes from a powder and has no hydrogen atoms. Its distances are good to about 5 pm.
- The two ring sizes of the record 2017857 are told apart by the angle: below 90° is the ring of five atoms.
- Hydrogen atoms are left out.
- The file of the record 9009874 has the cell of 298 K, and the title of the paper says that the places of the atoms were found at 5 K.
