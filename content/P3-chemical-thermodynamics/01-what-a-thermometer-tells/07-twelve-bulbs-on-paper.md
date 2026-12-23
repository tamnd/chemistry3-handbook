---
title: Twelve bulbs on paper
---

**A lab on paper.** You need the two tables below, a calculator, and paper for a drawing. The numbers of the first table are calculated from equations that fit many measurements [@nistfluid2026]. They are not readings of a gauge. The numbers of the second table are simulated.

## The question

A metal melts in a closed oven. It is kept at the point where solid and liquid stand side by side, so its temperature does not move. Twelve bulbs of gas have been in this bath, and also in the triple point cell of water. How hot is the metal, and which metal is it?

Look at the first and the last row of the table before you begin. If you had only one bulb, which one would you take?

::: lab lab:zer-gas-thermometer (Twelve bulbs in a bath of metal) {kind=data data=gas-thermometer}

All the work here is with numbers. Molten metal and closed bulbs of hot gas are for a laboratory.

| Gas | Density, mol/L | $p_3$ in the triple point cell, bar | $p$ in the bath of metal, bar |
| --- | --- | --- | --- |
| helium | 0.01 | 0.2271449 | 0.4199913 |
| helium | 0.02 | 0.4543441 | 0.8400749 |
| helium | 0.03 | 0.6815976 | 1.260251 |
| helium | 0.04 | 0.9089054 | 1.680520 |
| nitrogen | 0.01 | 0.2270958 | 0.4200183 |
| nitrogen | 0.02 | 0.4541451 | 0.8401782 |
| nitrogen | 0.03 | 0.6811480 | 1.260480 |
| nitrogen | 0.04 | 0.9081047 | 1.680924 |
| carbon dioxide | 0.01 | 0.2267779 | 0.4198233 |
| carbon dioxide | 0.02 | 0.4528739 | 0.8393985 |
| carbon dioxide | 0.03 | 0.6782886 | 1.258726 |
| carbon dioxide | 0.04 | 0.9030228 | 1.677807 |

**Your work.**

1. **The ratios.** Calculate $p/p_3$ for each row, with five decimals.
2. **The drawing.** Draw the ratios against the density, as in @fig:zer-lab-page. The points of carbon dioxide are there already. Draw the best straight line for each gas and follow it to the density zero.
3. **The temperature.** Use @eq:zer-gas-thermometer. Give the result in K and in °C.
4. **The name of the metal.** Pure metals freeze at fixed temperatures: indium at 429.7485 K, tin at 505.078 K and zinc at 692.677 K [@bipm2018]. Which one is it?
5. **One bulb.** How far off is the temperature if you trust one bulb of carbon dioxide at 0.04 mol/L? And one bulb of helium?
6. **A real gauge.** The next table has nitrogen again. This time the gauge shows four decimals, and each reading has a random error of about 0.0002 bar. Calculate the four ratios and the temperature that each bulb gives. Which bulb is the best one now?

| Density of nitrogen, mol/L | $p_3$, simulated, bar | $p$, simulated, bar |
| --- | --- | --- |
| 0.01 | 0.2273 | 0.4199 |
| 0.02 | 0.4543 | 0.8402 |
| 0.03 | 0.6814 | 1.2606 |
| 0.04 | 0.9081 | 1.6813 |

::: figure fig:zer-lab-page {fig=p3-01-lab-page-gas-thermometer width=0.97}
Your page. The four points of carbon dioxide are in place, and the other eight are your work. Where will the three lines meet the left edge?
:::

:::

## The formula for the doubt

If each pressure has the uncertainty $u$, the ratio $Q = p/p_3$ has
$$ u(Q) = Q\sqrt{\left(\frac{u}{p_3}\right)^2 + \left(\frac{u}{p}\right)^2}. $$ {#eq:zer-lab-doubt}
The error of the gauge is the same for a thin gas and for a dense one. But in the thin gas it is a larger part of a small pressure.

## Compare

Do your own work first. A program did the same steps, and it found the numbers below.

- **The ratios.** Helium has 1.84900, 1.84898, 1.84897 and 1.84895. Nitrogen has 1.84952, 1.85002, 1.85052 and 1.85102. Carbon dioxide has 1.85125, 1.85349, 1.85574 and 1.85799.
- **The end of the lines.** Helium and nitrogen meet the edge at 1.84902, carbon dioxide at 1.84900.
- **The temperature.** $1.84902 \times \qty{273.16}{K} = \qty{505.08}{K}$, and this is 231.93 °C.
- **The metal** is tin. We chose the bath, so this is no discovery. It shows that the rule works as far from water as this.
- **One bulb.** Carbon dioxide at 0.04 mol/L gives 507.53 K, 2.5 K too much. Helium at the same density gives 505.06 K, and this is only 0.02 K too low.

**The real gauge.** Now the four bulbs of nitrogen give these temperatures (@fig:zer-lab-gauge):

| Density, mol/L | $p/p_3$ | $T$, K | Doubt from the gauge, K | Error because the gas is not ideal, K |
| --- | --- | --- | --- | --- |
| 0.01 | 1.8473 | 504.6 | 0.5 | +0.14 |
| 0.02 | 1.8494 | 505.2 | 0.25 | +0.27 |
| 0.03 | 1.8500 | 505.4 | 0.17 | +0.41 |
| 0.04 | 1.8514 | 505.7 | 0.13 | +0.55 |

::: figure fig:zer-lab-gauge {fig=p3-01-lab-gauge-and-line width=0.82}
The four simulated readings with nitrogen and their doubt. The thin gas has the long bar, and the dense gas has the short bar in the wrong place. The rule of the thin gas asks you to go to the left edge, and there the line is least sure.
:::

Two errors pull in two directions. A thin gas is nearly ideal, but the gauge can hardly read it. A dense gas is easy to read, and it is wrong by a known kind of amount. The line through all four points, in which a bulb with a small doubt counts more (weight $1/u^2$ for the doubt $u$), gives 504.4 K with an uncertainty of 0.4 K. If all four count the same, you get 504.3 K and 0.5 K. With the first line the true value is 1.7 times the uncertainty away. Such a thing happens in about one of eleven cases, and nobody has made a mistake.

**What helps?** Three things. Read each bulb many times. Build a better gauge. Or take helium. Its line is so flat that you need not go to the left edge at all: one bulb at 0.04 mol/L is wrong by 0.02 K because of the gas and by 0.13 K because of our gauge. The scale of 1990 has a gas thermometer for the range from 3 K to 24.6 K, and it is filled with helium [@bipm2018].

**What we may not say.** This lab does not prove that all gases agree at zero density. The equations behind the first table were built so (@rem:zer-honest-table). It shows how much a careful reader can get out of twelve pairs of numbers, and where the doubt comes from.

## Change one thing

- Use only the two densest bulbs of nitrogen in the second table and draw the line through them. Where does it meet the edge? We get 504.2 K with an uncertainty of 0.8 K, twice as uncertain as with four bulbs.
- The gauge shows 0.0005 bar too much at each reading. Which bulb suffers most? Does the line to zero density help?
- The folder `data/P3/gas-thermometer/extract/` has the same twelve bulbs in a third bath, the water that boils at 1.01325 bar. Its numbers belong to the table of @sec:zer-bulb. Do the first gas again, and compare your ratios with that table.
