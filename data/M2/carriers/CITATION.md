# Citation

Aitor Invernón De Campos, *Automation of the germanium conductivity measurement*, Treball de Fi de Grau, Facultat de Física, Universitat de Barcelona, June 2017, <http://hdl.handle.net/2445/117435>. The key in `refs/` is `invernon2017`.

The file `extract/carriers.csv` has fifteen points of the 72 in Figure 3a of page 5, one for each ten degrees from 30 to 170 °C. The figure has 1/T against the logarithm of the conductivity, in one over ohm and millimetre. The column `kappa_S_per_m` has the conductivity in siemens for each metre.

## Two readings

The thesis prints no table of its points. The first reading takes the centres of the points from the vector drawing in the PDF. The second reading, `extract/carriers-second-reading.csv`, looks for the black discs in a picture of the page with 1800 dots for each inch. The two differ by 1.2 percent at most, and by 0.5 percent on average. Both were made by a program on 2026-12-28. A second reader, also an AI agent, read the drawing a third time with a script of its own, from the blue discs at 2400 dots for each inch. It found 72 points and a slope of -3895 K, and fourteen of the fifteen values agree with the table within 0.3 percent; the largest difference is 0.7 percent, at 110 °C. No person has compared the table with the page yet.

## Test against the source

A straight line through all 72 points of our first reading has the slope -3894 K. The thesis prints -3893 ± 10 K. The line through the fifteen points of this folder has the slope -3877 K, because it uses fewer points.

## Uncertainty

The points do not lie on the line without scatter. Near 60 °C they lie 6 percent below it, and at the cold and at the hot end they lie 6 percent and 7 percent off. The thesis measured the same crystal in two more ways and found gaps of 0.672 and 0.6615 eV. The spread of the three results, one hundredth of an electronvolt, tells more than the error of one line.
