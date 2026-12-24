# Citation

Jean Perrin, *Les Atomes*, Félix Alcan, Paris 1913, pages 147, 148, 165, 168, 170 and 289. The book reference is `perrin1913`. The pages were read as pictures on the Internet Archive, <https://archive.org/details/perrin-jean-les-atomes-ed.-librairie-felix-alcan-paris-1913>. Printed page 147 is leaf n169 there, and the others follow by the same step of 22.

Two tables come from the English text of 1910, *Brownian Movement and Molecular Reality*, translated by Frederick Soddy, in the excerpt of C. Giunta, <https://web.lemoyne.edu/giunta/perrin.html>. The book reference is `perrin1910`. They are the fifty looks at two levels, of which the French book prints only the first ten, and the series with the radius 0.14 µm.

The book names 1908 as the year of the first experiments, and it cites the reports of 1908 and 1909. So the folder has the name of 1909.

## What was measured

Grains of the resins gamboge and mastic in water, all of nearly one size, were watched through a microscope. In a still drop they were counted at several heights. In another set of experiments the place of one grain was marked every 30 seconds.

## Files

| File | What it holds |
| --- | --- |
| `extract/levels.csv` | Three series of counts at equally spaced heights, with the numbers that Perrin calculated for a fall by equal shares. The heights are over the floor of the cell for gamboge, and over the lowest plane for mastic |
| `extract/fifty-looks.csv` | The number of grains in the small window in fifty looks at a lower and fifty at an upper level, 30 µm apart |
| `extract/rings.csv` | 500 displacements in 30 s of grains with the radius 0.367 µm, by distance. The unit e is the root of the mean square, 7.84 µm |
| `extract/projections.csv` | Displacements along one axis of grains with the radius 0.212 µm, two series |
| `extract/track.csv` | The middle one of the three tracks on page 165, in squares of the printed grid. **This is our reading of a drawing.** Sixteen squares are 50 µm, and 30 s go by from one dot to the next |
| `extract/thirteen.csv` | The table of page 289: thirteen ways to the number of molecules in one mole, in 10²² |

## One typing

A program that reads images typed the numbers of the French book from the pictures of the pages, and compared them with the text layer of the scan. The two agree where the text layer can be read. There is no second typing that was made without a look at the first one. No person has compared the numbers with the book yet.

## Uncertainty

- Perrin gives no errors. The counts at the four levels rest on 13,000 grains in all. The error of a count by chance is its square root.
- For the radius 0.212 µm he had several methods that agree to about one percent.
- The found numbers of `rings.csv` have the sum 501, and the text says 500.
- A dot of `track.csv` was read to about a tenth of a square, or 0.3 µm.
- The value for the blue of the sky has a question mark in the book.
- The French book prints no temperature of the water with these series. The text of 1910 gives 20 °C for the grains with the radius 0.212 µm. We found no temperature for the smaller grains.
