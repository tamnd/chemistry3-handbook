---
title: Six pipes, one curve
---

In @sec:cnv-cloud-and-line a cloud of points fell on one line. Here you make it happen with your own hands. You need a pencil, a calculator and paper.

::: lab lab:cnv-hundred-pipes (Pull the cloud together) {kind=data data=T2/smooth-pipes}

**The numbers.** Stanton and Pannell blew air and pressed water through smooth pipes and measured how strongly the wall held the stream back [@stantonpannell1914]. These are nine of their 74 measurements. The viscosity follows from the Reynolds number that they print.

| | Fluid | $d$ in mm | $\bar u$ in m/s | $\tau_\mathrm s$ in Pa | $\rho$ in kg/m³ | $\eta$ in mPa s |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| A | water | 12.55 | 0.386 | 0.73 | 999 | 1.11 |
| B | water | 12.55 | 1.16 | 5.03 | 999 | 1.14 |
| C | water | 12.55 | 5.24 | 69.3 | 999 | 1.11 |
| D | air | 28.55 | 3.11 | 0.0544 | 1.226 | 0.0181 |
| E | air | 28.55 | 9.85 | 0.402 | 1.226 | 0.0181 |
| F | air | 126.2 | 10.0 | 0.292 | 1.219 | 0.0182 |
| G | air | 126.2 | 31.7 | 2.22 | 1.219 | 0.0182 |
| H | oil | 101.3 | 0.0802 | 2.72 | 930 | 444 |
| I | oil | 101.3 | 0.549 | 17.7 | 930 | 424 |

1. Draw $\tau_\mathrm s$ against $\bar u$, with a step of the same length for each power of ten on both axes. Can you draw one line through the nine points?
2. Compute $\mathrm{Re} = \rho\bar ud/\eta$ and $f = 8\tau_\mathrm s/(\rho\bar u^2)$ for each row. Share the rows if you are more than one.
3. Draw $f$ against $\mathrm{Re}$ on axes of the same kind. Which rows belong to a smooth flow?
4. For rows H and I compute $64/\mathrm{Re}$, and for the others $0.316\,\mathrm{Re}^{-1/4}$. By how many percent does each point miss its line?
5. The second line was made for $\mathrm{Re}$ below 100,000. Which row lies outside, and on which side does it miss?
6. Now foretell something that is not in the table. Water with $\eta$ = 1.00 mPa s runs with 2.0 m/s through a smooth pipe of 50 mm. How strong is the friction at its wall?

:::

## What the numbers say {#sec:cnv-pipes-answer}

Cover this part until you have your own table.

| | $\mathrm{Re}$ | $f$ | The line | It misses by |
| --- | ---: | ---: | ---: | ---: |
| A | 4,360 | 0.0392 | 0.0389 | +1 % |
| B | 12,800 | 0.0299 | 0.0297 | +1 % |
| C | 59,200 | 0.0202 | 0.0203 | +0 % |
| D | 6,010 | 0.0367 | 0.0359 | +2 % |
| E | 19,000 | 0.0270 | 0.0269 | +1 % |
| F | 84,900 | 0.0190 | 0.0185 | +3 % |
| G | 268,000 | 0.0144 | 0.0139 | +4 % |
| H | 17 | 3.64 | 3.76 | −3 % |
| I | 122 | 0.51 | 0.52 | −4 % |

The nine frictions lie between 0.05 Pa and 69 Pa, and no line goes through them. In the second drawing they lie on two lines. Rows H and I are smooth, and they are near $64/\mathrm{Re}$. The oil was the hardest to measure, because its viscosity changes much with each degree. Rows A to F miss the other line by at most 3 percent. Row G has $\mathrm{Re}$ = 268,000, beyond the range, and it lies 4 percent above the line. Farther out it gets worse. At 430,000, the largest value of the set, water lies 13 percent above it. A correlation that is used outside its range does not warn you.

For the last question $\mathrm{Re}$ is 100,000, so $f$ = 0.0178 and $\tau_\mathrm s = \tfrac f8\rho\bar u^2$ = 8.9 Pa. Nobody in 1914 measured this pipe. The curve knows it, because it knows only one number.

The whole set with 74 rows is part of the project (`T2/smooth-pipes`). In it you can also see the thinnest pipe of 3.6 mm, where the flow stays smooth a little longer than in the others.
