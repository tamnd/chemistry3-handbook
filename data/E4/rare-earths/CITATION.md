# Citation

Four sources stand in this folder.

- K. Lodders, M. Bergemann and H. Palme, *Solar System Elemental Abundances from the Solar Photosphere and CI-Chondrites*, Space Science Reviews 221, 23 (2025), <https://doi.org/10.1007/s11214-025-01146-w>, Table 4, read in the accepted manuscript at <https://ntrs.nasa.gov/citations/20250008646>. It gives the column `chondrite_ppm`. The book reference is `lodders2025`.
- R. L. Parker, *Data of Geochemistry*, sixth edition, Chapter D, *Composition of the Earth's Crust*, U.S. Geological Survey Professional Paper 440-D (1967), Table 20 on page D15, <https://pubs.usgs.gov/pp/0440d/report.pdf>. It gives the column `crust_ppm`, which is the column of Taylor (1964) in that table. The book reference is `parker1967`.
- D. L. Anderson, *The composition and origin of the Moon*, contractor report for NASA (1972), <https://ntrs.nasa.gov/api/citations/19720025156/downloads/19720025156.pdf>, Table 3. It gives the mean of basalts from the landing place of Apollo 11 (after Mason and Melson, 1970) and the anorthosite 15415 from Apollo 15 (after Hubbard and others, 1971). The book reference is `anderson1972`.
- pymatgen, version 2023.9.10, the table of the elements with the radii of Shannon (1976), <https://github.com/materialsproject/pymatgen/blob/v2023.9.10/pymatgen/core/periodic_table.json>. It gives the radius of the ion with three charges and eight neighbours. The book reference is `shannonpymatgen2023`.

## What it holds

`extract/rare-earths.csv` has the fourteen rare earths from lanthanum to lutetium, without promethium: the charge number, the symbol, four columns in ppm by mass, and the radius in pm. An empty cell means that the source has no value for this element.

## Uncertainty

- The chondrite has an uncertainty of 3 to 5 percent for most of these elements.
- The crust is a mixture that Taylor chose, one part of dark rocks and one part of light ones. Another mixture gives another crust.
- The anorthosite has one or two digits. A ratio that is made of 0.05 can be wrong by 10 percent from the rounding only.
- The basalt of Apollo 11 is a mean of several stones, and the source gives no spread.
