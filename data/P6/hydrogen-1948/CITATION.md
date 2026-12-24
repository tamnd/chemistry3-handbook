# Citation

Harold W. Woolley, Russell B. Scott and F. G. Brickwedde, "Compilation of Thermal Properties of Hydrogen in Its Various Isotopic and Ortho-Para Modifications", *Journal of Research of the National Bureau of Standards* **41**, 379-475 (1948). doi:[10.6028/jres.041.037](https://doi.org/10.6028/jres.041.037).

The book reference is `woolley1948` in `refs/woolley1948.yaml`.

## Files

| File | Page | What it holds |
| --- | --- | --- |
| `extract/table-4-heats.csv` | 387 | Table 4, the last three columns from 40 to 300 K: the heat capacity at constant pressure of para, ortho and normal hydrogen as ideal gases, in cal/(mol K). **Computed** by the authors from the levels of the molecule |
| `extract/table-12-shares.csv` | 395 | Table 12: the share of the para kind in hydrogen and in deuterium that follow the temperature, in percent. **Computed** in the same way |
| `extract/figure-5-points.csv` | 395 | Figure 5, the 17 points: the **measured** equilibrium constant of H2 + D2 = 2 HD, with 1 for a filled mark and 0 for an open mark |
| `extract/figure-5-curve.csv` | 395 | Figure 5, nine places on the curve that the authors **computed** from the levels |
| `extract/figure-3-cold-points.csv` | 389 | Figure 3, the 27 points below 400 K: the **measured** heat capacity of hydrogen at constant pressure, in cal/(mol K), read from the drawing |

"Normal" hydrogen is the mixture of a warm gas: one part para and three parts ortho.

## Units

The gas constant of the authors is 1.98714 cal/(mol K). Divide by this number and the unit of the calorie drops out.

## The points of Figure 3

The figure joins measurements from many laboratories, and its legend names them. The marks of the laboratories are small, and we could not tell all of them apart. So the file does not say who measured which point. A program read the middle of each mark on an image with 600 dots for each inch. It used the lines of the grid for the scale. No person has compared the points with the figure. The seven points above 400 K are left out.

## The points of Figure 5

The figure has K from 0 to 4 against T from 0 to 800 K, both on even scales. The filled marks are measurements of Gould, Bleakney and Taylor, and the open ones are of Rittenberg, Bleakney and Urey, both of 1934. A program read the middle of each mark and nine places on the curve from an image of the page. The authors write that some of the points of the first group are not in the article of that group. One of the three marks at 272.4 K is half hidden, and its value 3.17 is less sure than the others. No person has compared the points with the figure.

## Two typings

The two tables were typed two times from the image, first row by row and then column by column. The same program typed both. No person has compared them with the paper yet. `fetch.py --check` compares the typings.

## Uncertainty

- Reading: about 5 K and 0.03 cal/(mol K) for a point.
- Drawing: the figure also has a curve, drawn by hand, for normal hydrogen. It should agree with Table 4 of the same paper. It lies up to 13 K beside it. So a mark, too, can stand some kelvin beside its true place.
- Measuring: the figure gives no error for the points. The points of the file lie 0.08 cal/(mol K) from the computed curve in the mean, and 0.27 at most.
- With these errors the points can tell a mixture that stays as it is from one that follows the temperature: between 60 and 100 K the two differ by 1.3 to 3.4 cal/(mol K). They cannot test the third digit of anything.
- Figure 5: the marks at one temperature differ by up to 0.85 in K (at 670 K). The points lie 4 % from the curve in the mean, and 15 % at most. The curve that we read lies up to 2.5 % below a sum with stiff molecules, most in the cold.
