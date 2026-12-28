# Citation

I. Langmuir, *The constitution and fundamental properties of solids and liquids. II. Liquids*, Journal of the American Chemical Society 39, 1848 to 1906 (1917), <https://doi.org/10.1021/ja02254a006>. We read it in the scan at <https://zenodo.org/records/1429064>. The book reference is `langmuir1917`.

## What it is

Langmuir spread a known, tiny amount of a fat or a fatty acid on water between two strips of paper. One strip was moved by hand, the other one was held by a balance that measured the push of the layer. Table I (page 1865) gives the area for each molecule and the height of the layer for nine substances. Figures 8 and 9 (page 1873) show the push of a layer of palmitic acid against the area for each molecule, on water at 16 °C and at 45 °C.

## Files

| File | What it holds |
| --- | --- |
| `extract/curves.csv` | the 38 points that are drawn in Figures 8 and 9: temperature of the water, area for each molecule in nm², push in mN/m. The figures have 10⁻¹⁶ cm² and dynes per centimetre |
| `extract/table-1.csv` | two columns of Table I in nm² and nm, with the formula and the number of all carbon atoms of a molecule |

## Uncertainty

- The paper has no table of the curves. We read the points from the scan by a program that finds the grid lines and the small rings. A reading is good to about 0.0005 nm² and 0.3 mN/m, and the drawing itself may be less exact than that.
- The area for each molecule is counted with all molecules that were put on the water. If some leave the layer, the number is too small. Below about 0.17 nm² the molecules would have to be longer than a stretched chain, so molecules must have left there.
- The letters that Langmuir set beside the curves (H, S and Q) are not in the file.
- Langmuir counted with $6.062\times10^{23}$ for the constant of Avogadro. This makes his areas 0.7 % too small, less than one unit in the last digit.
