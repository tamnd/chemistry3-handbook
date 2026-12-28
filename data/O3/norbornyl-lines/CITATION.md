# Citation

- George A. Olah, "My Search for Carbocations and Their Role in Chemistry", Nobel lecture, 8 December 1994, <https://www.nobelprize.org/uploads/2018/06/olah-lecture.pdf>, Figure 3b on page 163. The reference of the book is `olah1994`.

## Files

| File | What it holds |
| --- | --- |
| `extract/lines.csv` | the places of the carbon-13 lines at two temperatures in ppm, with the numbers of the carbon atoms as they stand in the figure |
| `extract/lines-second-reading.csv` | the same lines, measured a second time by a program from the picture of the page: seven marks of the axis give 4.65 points for each ppm |

At −159 °C the line of C4 and the line of C3 and C7 lie so close together that a reading cannot part them, and C5 and C6 lie close together, too. These pairs of lines have one number here.

## Uncertainty

An AI agent read the lines from the printed figure with the help of its axis, first by eye and then by a program that finds dark columns in the picture. The two readings differ by at most 1 ppm. The axis is drawn by hand, and we count on 3 ppm. The test in `fetch.py` helps: with the exchange of three atoms, the warm line must stand at the mean of the cold ones, and it does so within 4 ppm. The heights of the lines do not count atoms exactly, so they are not kept.
