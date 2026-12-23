# Citation

Twenty metals: melting point, density, electrical resistivity and heat conductivity. S14, Chapter 8, uses them in the data lab `lab:met-twenty-metals`, in problems and in figures.

| Reference in `refs/` | What we took | Where |
| --- | --- | --- |
| `robie1995` | densities, and the melting points of 17 metals | Bulletin 2131 of the U.S. Geological Survey, <https://pubs.usgs.gov/bul/2131/report.pdf>. For 17 metals the numbers are those of `data/S13/element-cards`. Molybdenum, platinum and tungsten were read for this chapter |
| `narayana2024` | melting points of lithium, sodium and potassium | as in `data/S13/element-cards` |
| `wikipediaresistivity2026` | electrical resistivity, the rows with the mark CRC | <https://en.wikipedia.org/wiki/Electrical_resistivities_of_the_elements_(data_page)>, read on 2026-12-23 |
| `ho1972` | heat conductivity at 298.2 K | *J. Phys. Chem. Ref. Data* 1, 279, <https://srd.nist.gov/JPCRD/jpcrd7.pdf>, the table on the page of each element |

## Files

| File | What it holds |
| --- | --- |
| `extract/metals.csv` | one line for each metal. The melting point is in kelvin, the resistivity in units of 1e-8 ohm metre, the heat conductivity in watts per metre and kelvin |
| `typed-again/metals.csv` | the second reading |

The number of outer electrons is given only for the six metals of the first two columns and aluminium's column. For the others the simple count of the school does not say how many electrons take part.

## Two readings

The table of heat conductivity was read twice from pictures of the pages. The resistivities were read by eye and then by a program from the page. The same agent made both readings, so this check is weaker than two separate readers. No person has compared the table with the pages yet. `fetch.py --check` compares 17 metals with the element cards of S13.

## Uncertainty

- The resistivity of titanium and of tin is for 273 K, because the page has no value for 298 K. Near room temperature a metal conducts a little worse when it is warmer, so these two are somewhat too good in our table.
- The page of Wikipedia names a handbook as the source. We did not open the handbook.
- In the scan of the page for tungsten the first digit of 1.73 is not readable. It follows from the curve on the same page.
- The authors of the heat table call the value for calcium provisional. For tungsten they give an error of 3 to 5 percent near room temperature.
- The melting points of tungsten differ between sources by some tens of degrees: 3680 K in Bulletin 2131, and 3660 K on the page of the heat table.
- For 19 metals the heat conductivity and the resistivity fit together: their product, divided by the temperature, lies between 2.0 and 3.2 in units of 1e-8 watt ohm per kelvin squared. For chromium it is 4.0, because its atoms carry a larger part of the heat.
