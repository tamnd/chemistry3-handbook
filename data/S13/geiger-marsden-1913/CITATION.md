# Citation

H. Geiger and E. Marsden, "The laws of deflexion of α particles through large angles", *Philosophical Magazine*, series 6, volume 25 (1913), pages 604 to 623, <https://doi.org/10.1080/14786440408634197>, Table II on page 610, Table III on page 615 and Table VI on page 619.

The reference of the book is `geiger1913` in `refs/`. The pages were read as pictures on the Internet Archive: leaves n627, n632 and n636 of <https://archive.org/details/londonedinburg6251913lond>. The transcription of ChemTeam was read beside them.

## What was measured

Alpha particles from a radioactive source went through a narrow hole to a metal foil in a box with nearly no air. A microscope with a small zinc sulfide screen turned around the foil. The observers counted by eye the flashes on the screen. Without the foil they counted too, and they took this number away.

## Files

| File | What it holds |
| --- | --- |
| `extract/angles.csv` | Table II: the angle in degrees, 1/sin⁴ of half the angle, and for silver and gold the number of flashes N and the ratio of N to the second column. Series 1 has the angles from 150 to 15 degrees, series 2 those from 30 to 5 degrees |
| `extract/gold-foils.csv` | Table III: the number of gold foils, their thickness as centimetres of air that slow the particles by the same amount, the flashes in one minute, and the ratio |
| `extract/metals.csv` | Table VI: seven substances, the thickness of the foils used (as air), the number of flashes counted, the number N for the same thickness as air, the atomic weight to the power 3/2, and the ratio |

The numbers N of the two series of `angles.csv` have different scales: the source and the opening of the beam were not the same. Only numbers of one series can be compared. N is corrected for the loss of the source with time, for flashes without the foil and for the opening, so it is not a number of flashes that one person saw.

## Two typings

Each table was typed two times, by a program that reads images: first by rows from the transcription and the whole page, and then by columns from enlarged pictures of the pages. The two typings are the same in each cell. The same program made both, so this check is weaker than two separate readers. `fetch.py` makes a stronger one: it computes each value of 1/sin⁴ and each ratio again. No person has compared the tables with the pages yet.

## Uncertainty

- The paper gives no error for each number. For the ratio of Table II the authors say that it rises a little towards small angles in a regular way, and that a small lack of symmetry in the apparatus can cause this.
- From 150 to 60 degrees the ratios lie between 18.4 and 20.0 for silver and between 27.5 and 31.2 for gold. At 15 degrees they are 30.6 and 38.4.
- At small angles the correction for the width of the beam is at most 20 percent.
- For each substance of Table VI between 400 and 1600 flashes were counted. Chance gives such a count a spread of about 5 to 2.5 percent.

## Misprints and misfits

- The heads of columns IV and VI of Table II can be read as N divided by sin⁴. The numbers are N divided by column II, which is N times sin⁴.
- The head of column VI of Table VI is "N × A^(2/3)". The numbers are N divided by A^(3/2).
- The transcription of ChemTeam has 1.08 as the ratio of platinum in Table VI, and the page has 1.05. The page is used.
