# Citation

R. E. Hall and M. S. Sherrill, "Freezing-point lowerings of aqueous solutions", in *International Critical Tables of Numerical Data, Physics, Chemistry and Technology*, volume IV, McGraw-Hill for the National Research Council (1928), from page 254. The solubility of sodium chloride is on page 235 of the same volume, in the tables of strong electrolytes in water. Scan: <https://archive.org/details/international-critical-tables_1928_4>.

The book reference is `hall1928` in `refs/hall1928.yaml`.

## What was measured

The authors collected the freezing points that many laboratories had published, and gave one smooth column for each solute. The strength is the number of moles of the formula in 1000 g of water. The second column is the lowering of the freezing point divided by the strength. The lowering itself is the product of the two columns.

## Files

| File | Pages | What it holds |
| --- | --- | --- |
| `extract/lowerings.csv` | 257, 258, 262, 263 | nine solutes: strength in mol/kg, lowering for each mole in K kg/mol; the mark E stands at a lowest point (eutectic) |
| `extract/salt-solubility.csv` | 235 | the strength of a brine that is saturated with salt, from −21.1 to 100 °C, and the solid that lies in it |

The row for salt at 0 °C has the mark "m" in print: solid NaCl without water is metastable there, because NaCl·2H₂O is the stable solid below 0.15 °C.

## Two readings

The numbers were typed from images of the five pages, and then compared with the images in a second reading. Both readings are by the same reader, a program. No person has compared the files with the book yet. The text layer of the scan has too many errors for a third reading.

## Uncertainty

- The table of solubility gives its own uncertainty: 0.2 percent up to 55 °C and 0.5 percent above.
- For sodium chloride the lowerings agree within 1 percent, up to 0.7 mol/kg, with the osmotic coefficients of Pitzer, Peiper and Busey (1984), as `fetch.py --check` computes. A stronger brine freezes far below 0 °C. There the coefficient of 0 °C gives a lowering that is up to 7 percent too large.
- Newer sources put the lowest points at slightly other places. For magnesium chloride they give about −33.2 °C and 21 percent; this table gives −33.5 °C and 21.9 percent.
