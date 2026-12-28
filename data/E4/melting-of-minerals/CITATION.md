# Citation

1. Richard A. Robie and Bruce S. Hemingway, *Thermodynamic Properties of Minerals and Related Substances at 298.15 K and 1 Bar (10^5 Pascals) Pressure and at Higher Temperatures*, U.S. Geological Survey Bulletin 2131, 1995. [pubs.usgs.gov/bul/2131/report.pdf](https://pubs.usgs.gov/bul/2131/report.pdf).
2. George W. Morey, *Data of Geochemistry, Sixth Edition, Chapter L. Phase-Equilibrium Relations of the Common Rock-Forming Oxides Except Water*, U.S. Geological Survey Professional Paper 440-L, 1964. [pubs.usgs.gov/pp/0440l/report.pdf](https://pubs.usgs.gov/pp/0440l/report.pdf).

The book references are `robie1995` and `morey1964`.

## Files

| File | What it holds |
| --- | --- |
| `extract/two-minerals.csv` | Diopside and anorthite: molar mass, melting point, heat of fusion and volume of a mole, from the first report, with its pages |
| `extract/points.csv` | Four measured points from the second report, which cites N. L. Bowen and others for them |
| `extract/plagioclase.csv` | The two curves of plagioclase: where the first crystals come from a melt that cools, and where the last melt is gone. Read from Figure 60 on page L89 of the second report |
| `typed-again/` | The same three files a second time |

In `points.csv` the column of anorthite is empty for diopside, because it holds none. For albite it is 0, and the rest is albite.

## The curves of plagioclase

The curves are drawn in the report after the points of Bowen (1913) and J. F. Schairer (1960). We read them every ten percent, by eye on the image of the page. Then a program looked for the dark points of both curves in the same image at 220 dots per inch and counted from the marks of the axis. The two readings differ by 3 °C at most, and the table gives them on 5 °C. The ends are the numbers printed at the figure.

The lower curve is dashed in the report, and the points beside it are 20 to 60 °C apart, because it is hard to see in a furnace when the first drop appears. The text on page L86 says that a mixture with 40 percent of anorthite is solid at "about 1200 °C". The drawn curve has 1230 °C there. We use the curve and say so.

## Two reports, two melting points

For diopside the reports give 1668 K, which is 1395 °C, and 1391.5 °C. For anorthite they give 1830 K, which is 1557 °C, and 1553 °C. The computed lines of Chapter 4 use the first pair, together with the heats of the same tables.

## Two readings

The numbers of `two-minerals.csv` and `points.csv` were read in the text layer and on the images of the pages. A program did both readings. No person has compared the tables with the reports yet.

## Uncertainty

Plagioclase, upper curve: about 5 °C from the reading. Lower curve: tens of degrees from the experiment itself. The reports print no uncertainty for the melting points and heats that we use here.
