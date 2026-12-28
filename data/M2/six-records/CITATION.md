# Citation

Six records of the Crystallography Open Database, <https://www.crystallography.net/cod/>, taken on 2026-12-28. The address of a record is `https://www.crystallography.net/cod/NUMBER.cif`.

| Record | Solid | Temperature | Paper that the record names | Book reference |
| --- | --- | --- | --- | --- |
| 9003308 | salt, NaCl | 298 K | D. Walker and others, American Mineralogist 89 (2004) 204 to 210 | `cod9003308` |
| 9004141 | rutile, TiO2 | 25 °C | E. P. Meagher and G. A. Lager, The Canadian Mineralogist 17 (1979) 77 to 85 | `cod9004141` |
| 1526860 | quartz, SiO2 | the record names none | M. G. Tucker, M. T. Dove and D. A. Keen, Mineralogical Magazine 65 (2001) 489 to 507 | `cod1526860` |
| 3500015 | sucrose | 293 K | personal communication of L. Russo, S. Gražulis and G. Bagdziunas to the database, 2013 | `cod3500015` |
| 2104857 | aspirin, form I | 300 K | E. J. Chan and others, Acta Crystallographica B 66 (2010) 696 to 707 | `cod2104857` |
| 9009767 | iron oxide with holes, Fe0.925O | 298 K | H. Fjellvåg and others, Journal of Solid State Chemistry 124 (1996) 52 to 57 | `cod9009767` |

The papers were not opened for this folder. We read the records.

## What the files hold

- `extract/cells.csv`: for each record the symbol, the three edges in ångström (1 Å is 100 pm), the three angles in degrees, and the number of formula units in the cell.
- `extract/atoms.csv`: the list of atoms. The columns `x`, `y`, `z` are parts of the edges, and `occupancy` is the filled part of the place.
- `extract/moves.csv`: the list of moves that the record prints for its group.
- `extract/groups.csv`: how many entries of the database had a certain symbol on 2026-12-28. One group can be written in several ways, because one may choose the axes in another way. The column `group` says which symbols belong together. The first page of the database gave 535,110 entries on the same day. The book reference is `codgroups2026`.

## Uncertainty

- Most records give an uncertainty for each number. We left it out here. It lies in the last printed digits.
- The density that a record prints is computed from its own cell and its own atoms. It checks our counting. It does not check the crystal.
- The search of the database leaves out duplicates and entries with known errors, and we did not ask for every possible way to write a symbol. So a share of a group is good to about one part in fifty and no better.
- The database holds the crystals that somebody measured and gave. It is not a fair sample of all solids.
