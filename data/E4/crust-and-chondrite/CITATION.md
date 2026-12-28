# Citation

Two sources stand in this folder.

- R. L. Parker, *Data of Geochemistry*, sixth edition, Chapter D, *Composition of the Earth's Crust*, U.S. Geological Survey Professional Paper 440-D, 1967, Table 20 on page D15, <https://pubs.usgs.gov/pp/0440d/report.pdf>. In the references of the book it is `parker1967`.
- K. Lodders, M. Bergemann and H. Palme, *Solar System Elemental Abundances from the Solar Photosphere and CI-Chondrites*, Space Science Reviews 221, 23, 2025, <https://doi.org/10.1007/s11214-025-01146-w>, Table 4, read in the accepted manuscript at <https://ntrs.nasa.gov/citations/20250008646>. In the references of the book it is `lodders2025`.

## Files

| File | What it holds |
| --- | --- |
| `extract/crust-and-chondrite.csv` | 35 elements: the charge number, the symbol, the crust in ppm by mass (Parker, column of Taylor, 1964), the CI chondrite in ppm by mass, and the abundance in the chondrite and in the Sun as a logarithm. |
| `extract/five-authors.csv` | Iron, tin and tungsten in the crust or in igneous rocks, by six pairs or single authors from 1924 to 1964. |

`a_chondrite` and `a_sun` are logarithms to the base ten of the number of atoms, on the scale where hydrogen in the Sun has 12. An empty cell means that we did not type the value, or that the source has none. It does not mean zero.

We typed the values by hand. The column of Taylor and the rows of tin and tungsten were read on the image of the page, because the text of the scan has faults. Then `fetch.py --check` found the numbers a second time in the text of both files.

## Uncertainty

- The crust has no error in the source. The six columns of the table show how far authors disagree: iron from 4.65 to 5.63 percent, tin from 2 to 40 ppm.
- Taylor mixed one part of dark rocks and one part of light rocks. Another mixture gives another crust.
- The chondrite has an uncertainty of 3 to 5 percent for most common elements, and of 10 percent and more for tin, tungsten, carbon and mercury. The source gives it for each element.
- The Sun has an uncertainty of about 0.05 in the logarithm for most elements, which is a factor of 1.12, and more for some.
