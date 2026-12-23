# Citation

- P. J. Linstrom and W. G. Mallard (editors), *NIST Chemistry WebBook, Standard Reference Database 69*, National Institute of Standards and Technology. *Thermophysical Properties of Fluid Systems*, <https://webbook.nist.gov/chemistry/fluid/>, saturation tables of water, carbon dioxide, ammonia and propane, and the pages *Phase change data* of ethanol and carbon dioxide, read on 2026-12-23. The book references are `nistvapour2026` and `nistphase2026`.
- International Association for the Properties of Water and Steam, IAPWS R14-08(2011), *Revised Release on the Pressure along the Melting and Sublimation Curves of Ordinary Water Substance* (2011), <https://iapws.org/technical-guidance/release/MeltSub>. The book reference is `iapwsmelting2011`.
- Alexander Findlay, *The Phase Rule and Its Applications*, Longmans, Green and Co., 1904, pages 26 and 31, <https://www.gutenberg.org/ebooks/34457>. The book reference is `findlay1904`.

## Files

| File | What it holds |
| --- | --- |
| `extract/lines.csv` | Pressure, volumes and enthalpies of the liquid and of the vapour that stand side by side, at 37 temperatures for water, 11 for carbon dioxide, 14 for ammonia and 12 for propane |
| `extract/formulas.csv` | The constants of log10(p in bar) = A - B/(T + C) for liquid ethanol (Ambrose and Sprake 1970) and solid carbon dioxide (Giauque and Egan 1937), as the WebBook gives them, with the range |
| `extract/ice-line-coefficients.csv` | The coefficients of equations (1) to (4) and (6) of the release: the pressure at which common ice melts, from 251.165 K to 273.16 K, the same for ice III, V and VI up to 355 K, and the pressure of the vapour of ice, from 50 K to 273.16 K |
| `extract/ice-triple-points.csv` | Table 1 of the release |
| `extract/check-values.csv` | The five values of Table 3 of the release that test these equations |
| `extract/findlay-1904.csv` | The vapour pressure of cold water and of ice, and the pressures at which ice melts, as Findlay prints them |

A program took the rows of the WebBook from its text tables, and nobody typed them. The coefficients of the release were typed once from the text of its PDF file. With them the equations give the check values in all the printed digits, and the two lines meet at the triple point.

## Uncertainty

- The tables of the WebBook come from an equation of state that was fitted to many measurements, and they have five digits. They have no scatter. The pages for these tables show no uncertainty for a single value.
- The release gives 2 percent for the pressure at which ice melts, and 3 percent for the pressures of the triple points with other ices. For the vapour of ice it gives 0.0011 percent at the triple point and more below it.
- The numbers of 1904 are on the old scale of temperature, and Findlay gives no uncertainty. He has 4.602 mmHg for ice and 4.618 mmHg for water at 0 °C, and at that point the two must be the same within a thousandth. So take 0.02 mmHg as the smallest error of a value.
- The unit of the pressures on ice is the kilogram-force per square centimetre, 98,066.5 Pa.
