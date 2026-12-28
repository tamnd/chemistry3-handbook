# Citation

The cells are from *Standard X-ray Diffraction Powder Patterns*, Circular 539 of the National Bureau of Standards, volumes I to V, 1953 to 1955, <https://doi.org/10.6028/NBS.CIRC.539v1> to `v5`. The keys in `refs/` are `swanson1953a` (volume I), `swanson1953` (II), `swanson1954` (III), `swanson1955` (IV) and `swanson1955a` (V). The column `volume` of `extract/cells.csv` says which one. We took the line of the bureau itself in each table of lattice constants. The circular gives the edges in ångström, and 1 Å is 100 pm.

The column `density_circular` is the density in g/cm³ that the circular computes from its own cell. The column `density_table` is the nominal density in table 1 of J. H. Hubbell and S. M. Seltzer, <https://physics.nist.gov/PhysRefData/XrayMassCoef/tab1.html>, `hubbell2004` in `refs/`.

`extract/records.csv` has three records of the Crystallography Open Database, <https://www.crystallography.net/cod/>: copper (5000216, from the circular), magnesium (9012001, M. E. Straumanis, Journal of Applied Physics 20 (1949) 726 to 734) and polonium (1509138, W. H. Beamer and C. R. Maxwell, Journal of Chemical Physics 17 (1949) 1293 to 1298). The papers were not opened.

All were taken on 2026-12-28.

## How the numbers were checked

The edges were typed from the text layer of the scans, by a program that reads text. No person has compared them with the pages yet. A second reader, also a program, compared 15 of the 23: iron, ruthenium, iridium and osmium on pictures of the pages, and 11 others in the text layer. All 15 agree. The check is another number of the same page: the density that the circular prints was not used for the typing, and each cell gives it back within 0.3 percent. There are two exceptions. For ruthenium the printed density is higher by 0.6 percent, and for iridium by 0.5 percent. This is not a fault of the cells. The circular divided by the atomic weights of its time, and its densities fit 101.7 for ruthenium and 193.1 for iridium. Today they are 101.07 and 192.22. For iron the text layer does not show the density. It was read later from a picture of the page.

## Uncertainty

The circular prints the edges to the last digit or to a hundredth of an ångström, and it gives no error for each metal. For aluminium, eight laboratories in the same table lie between 404.89 and 404.98 pm. The densities of the second table are rounded and do not say how pure a piece was.
