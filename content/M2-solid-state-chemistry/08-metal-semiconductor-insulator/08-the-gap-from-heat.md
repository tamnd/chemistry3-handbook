---
title: The gap from heat
---

**A lab on paper.** You need a pencil, a sheet with squares and a pocket calculator with the key ln.

## The question {#sec:mse-heat-question}

Light says that germanium has a gap of 0.665 eV at room temperature [@strehlow1973]. Can you find this number with a thermometer and a meter for the current, without any light? How close will you come: to 1 percent, to 10 percent, or only to the right size? I expect ______.

::: lab lab:mse-gap-from-heat (The gap from heat) {kind=data data=M2/carriers}

**Where the numbers come from.** In 2017 Aitor Invernón measured a crystal of germanium for his final work at the University of Barcelona, and a computer turned the heater up and read the instruments [@invernon2017]. His figure has 72 points. We read fifteen of them from the drawing, one for each ten degrees, to about 1 percent.

| Temperature / °C | Conductivity $\kappa$ / (S/m) |
| ---: | ---: |
| 30 | 4.11 |
| 40 | 5.94 |
| 50 | 8.74 |
| 60 | 11.6 |
| 70 | 17.1 |
| 80 | 23.3 |
| 90 | 31.9 |
| 100 | 42.6 |
| 110 | 56.8 |
| 120 | 73.5 |
| 130 | 95.6 |
| 140 | 121.5 |
| 150 | 149 |
| 160 | 183 |
| 170 | 217 |

**Your work.**

1. **Look.** Is it a metal? By which factor does the conductivity grow from 30 to 170 °C?
2. **Change the axes.** For each line compute $1000/T$, with $T$ in kelvin, and $\ln \kappa$. (Add 273.15 to the Celsius temperature.)
3. **Draw** $\ln \kappa$ against $1000/T$. Lay a ruler through the points, so that as many lie above it as below.
4. **The slope.** Take two places on your *line*, far apart, and not two points of the table. Compute the slope in kelvin.
5. **The gap.** By @eq:mse-log the slope is $-E_\mathrm{g}/2k_\mathrm{B}$. Compute $E_\mathrm{g}$, with $k_\mathrm{B} = 8.617 \times 10^{-5}$ eV/K.
6. **Doubt.** Do it once more with only the five coldest points. How far does the answer move?
7. **Decide.** Write your gap with an uncertainty that you can defend, and compare it with the number from light.
:::

## Compare {#sec:mse-heat-compare}

*Step 1.* No metal does this. The conductivity grows 53 times.

*Step 2.*

| °C | $1000/T$ | $\ln\kappa$ | | °C | $1000/T$ | $\ln\kappa$ |
| ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 30 | 3.299 | 1.41 | | 110 | 2.610 | 4.04 |
| 40 | 3.193 | 1.78 | | 120 | 2.544 | 4.30 |
| 50 | 3.095 | 2.17 | | 130 | 2.480 | 4.56 |
| 60 | 3.002 | 2.45 | | 140 | 2.420 | 4.80 |
| 70 | 2.914 | 2.84 | | 150 | 2.363 | 5.00 |
| 80 | 2.832 | 3.15 | | 160 | 2.309 | 5.21 |
| 90 | 2.754 | 3.46 | | 170 | 2.257 | 5.38 |
| 100 | 2.680 | 3.75 | | | | |

*Steps 4 and 5.* The best line through all fifteen points has the slope −3877 K. That gives $2 \times 8.617 \times 10^{-5} \times 3877 = 0.668$ eV. With a ruler, everything between 0.64 and 0.69 is good work.

*Step 6.* The five coldest points give −3662 K and 0.631 eV. A single point can sit 6 percent off the line, and on a short stretch this turns the ruler.

*Step 7.* Something like $0.67 \pm 0.02$ eV. Light says 0.665. The author has 0.671 from all his points. He also measured the same crystal in two other ways and got 0.672 and 0.662 eV [@invernon2017].

So heat and light give the same number. This is the strongest argument of the chapter. A photon that lifts an electron and a shake that lifts an electron climb the same step.

## What these numbers cannot do {#sec:mse-heat-limits}

The agreement is a little too good. We put all the change into the exponential, and three other things change as well. A warm crystal has more free seats near the edges of the bands. The free path gets shorter. And the gap itself shrinks a little. The first two pull in opposite directions and nearly cancel in germanium. So trust the second digit, and be polite to the third.

The numbers also cannot tell you whether the crystal is clean. They only show that between 30 and 170 °C its *own* pairs carry the current. With many foreign atoms the cold end of the line would bend and run flat. You meet such a line in @exr:mse-line-with-a-bend.
