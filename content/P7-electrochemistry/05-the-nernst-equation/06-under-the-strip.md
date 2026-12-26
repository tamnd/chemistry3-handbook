---
title: Under the strip
---

**A lab on paper.** You need the tables below and a spreadsheet, or a calculator with a key for $\ln$. A program typed the voltages from pictures of the printed pages, and a second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question {#sec:nst-the-question}

How many of the 77 hidden voltages can you write down within one millivolt, and what limits you when you miss one?

::: lab lab:nst-within-a-millivolt (Seventy-seven numbers) {kind=data data=P2/bates-bower-1954 materials=none}

Here is all that you get. The first row is measured, at 0.001 mol/kg [@bates1954]. The others are $RT/F$ and the two constants of the cloud, for $\ln\gamma_\pm = -A\sqrt m/(1 + Ba\sqrt m)$. They come from the permittivity and the density of clean water [@iapws2011]. No cell went into them.

| $t$, °C | $E$ at 0.001 mol/kg, mV | $RT/F$, mV | $A$ | $B$, nm⁻¹ |
| --- | --- | --- | --- | --- |
| 0 | 563.30 | 23.538 | 1.129 | 3.24 |
| 10 | 570.19 | 24.400 | 1.146 | 3.26 |
| 20 | 576.31 | 25.262 | 1.165 | 3.28 |
| 25 | 579.09 | 25.693 | 1.175 | 3.28 |
| 30 | 581.78 | 26.123 | 1.185 | 3.29 |
| 40 | 586.83 | 26.985 | 1.206 | 3.31 |
| 50 | 591.25 | 27.847 | 1.230 | 3.33 |
| 60 | 595.25 | 28.709 | 1.254 | 3.34 |
| 70 | 598.60 | 29.570 | 1.281 | 3.36 |
| 80 | 601.50 | 30.432 | 1.309 | 3.38 |
| 90 | 604.30 | 31.294 | 1.339 | 3.40 |

**Your work.** With a calculator, take two temperatures. With a spreadsheet, take all of them.

1. Show with @eq:nst-common-cell that two rows of one temperature differ by
$$ E(m) - E(\qty{0.001}{}) = -\frac{2RT}{F}\left[\ln\frac{m}{\qty{0.001}{}} + \ln\gamma_\pm(m) - \ln\gamma_\pm(\qty{0.001}{})\right]. $$
2. Take $a = \qty{0.50}{nm}$. Compute $\ln\gamma_\pm$ for 0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.07 and 0.1 mol/kg.
3. Predict the seven voltages of each temperature. Write them down with two decimals of a millivolt.
4. Compute $E^\circ$ for your temperatures, too.
5. Say, before you look, in which corner of the page you expect the largest error, and which sign it has.
6. Now go to the next section and subtract. Count the errors below 1 mV. Compute the mean size of your errors.
7. Repeat step 3 with $a = 0$, and with a size that you choose. Which size would you take for this acid?
:::

One number as a test of your spreadsheet: at 60 °C and 0.02 mol/kg you should get 429.32 mV.

Do your own work first. The rest of the page has the hidden numbers and our results.

## Compare {#sec:nst-under-the-strip}

The voltages in mV, from 0 to 40 °C:

| $m$, mol/kg | 0 | 10 | 20 | 25 | 30 | 40 |
| --- | --- | --- | --- | --- | --- | --- |
| 0.002 | 531.31 | 537.01 | 541.98 | 544.18 | 546.28 | 550.18 |
| 0.005 | 489.31 | 493.51 | 496.95 | 498.40 | 499.77 | 502.11 |
| 0.01 | 457.87 | 460.91 | 463.23 | 464.12 | 464.93 | 466.13 |
| 0.02 | 426.69 | 428.53 | 429.85 | 430.19 | 430.44 | 430.49 |
| 0.05 | 385.88 | 386.36 | 386.13 | 385.79 | 385.33 | 383.91 |
| 0.07 | 370.94 | 370.89 | 370.16 | 369.57 | 368.85 | 366.91 |
| 0.1 | 355.05 | 354.44 | 353.16 | 352.33 | 351.34 | 348.88 |

And from 50 to 90 °C:

| $m$, mol/kg | 50 | 60 | 70 | 80 | 90 |
| --- | --- | --- | --- | --- | --- |
| 0.002 | 553.44 | 556.28 | 558.48 | 560.20 | 561.90 |
| 0.005 | 503.88 | 505.17 | 505.89 | 506.20 | 506.30 |
| 0.01 | 466.78 | 466.94 | 466.55 | 465.70 | 464.80 |
| 0.02 | 430.06 | 429.09 | 427.64 | 425.80 | 423.80 |
| 0.05 | 382.11 | 379.69 | 376.91 | 373.70 | 370.30 |
| 0.07 | 364.61 | 361.74 | 358.48 | 354.80 | 350.90 |
| 0.1 | 346.08 | 342.75 | 339.04 | 334.90 | 330.40 |

::: figure fig:nst-seventy-seven-errors {fig=p7-05-seventy-seven-errors width=1}
Our errors, prediction minus paper, for a size of 0.50 nm. Each dot is one of the 77 numbers. The grey band is 1 mV to each side. The ring marks the one that is out, at 0.1 mol/kg and 10 °C. Data from [@bates1954].
:::

**The count.** We have 76 of 77 within 1 mV. The mean size of the errors is 0.27 mV. Up to 0.02 mol/kg no error is larger than 0.23 mV.

**The corner.** The errors sit at the thick side of the page, and nearly all of them are plus. We take a little too much from the acid, so its true cloud is thinner than ours. With $a = 0.55$ or 0.60 nm all 77 are in. With $a = 0$ only 29 are, and with no cloud at all 11.

**What did the work?** Take one part away and look. If you use the $RT/F$ of 25 °C for each temperature, only 9 of the 77 are left, and the worst is off by 49 mV. If you use the *cloud* of 25 °C for each temperature, 71 are left. So the factor carries nearly all the warmth in this page.

**The first row as a witness.** From it we get $E^\circ = 236.51$, 222.31, 196.46 and 169.44 mV at 0, 25, 60 and 90 °C. The authors have 236.55, 222.34, 196.49 and 169.52 mV. A single row of cells does the work of the page, because the page is one law.

**A misprint under the strip.** At 10 °C and 0.02 mol/kg our error is 0.21 mV, and its neighbours have 0.10 and 0.09. Volume P2 found the reason: the printed 428.53 should be 428.63. A good prediction can correct a page.

## What makes a millivolt? {#sec:nst-budget}

::: figure fig:nst-budget-of-a-millivolt {fig=p7-05-budget-of-a-millivolt width=1}
How much of a mistake is worth one millivolt in this cell, at 0.01 mol/kg and 25 °C. The bars show the error in mV for a usual slip in each input. Computed.
:::

| A slip | moves the voltage by |
| --- | --- |
| 1 percent in the molality | 0.51 mV |
| hydrogen at 1 bar in the place of 1 atm | 0.17 mV |
| the vapour of water forgotten in the hydrogen, 3 percent | 0.41 mV |
| a size of 0.40 in the place of 0.50 nm | 0.15 mV |
| no cloud at all | 5.2 mV |

A tenth of a millivolt is easy to *read* today. To *own* it you must know the acid to 0.2 percent, and you must take the water vapour out of the pressure.

## Seven cups, watched {#sec:nst-watched}

The next page belongs to a teacher. It shows the factor for *two* electrons.

::: lab lab:nst-seven-ratios (Seven ratios of copper and zinc, watched) {kind=supervised data=P2/nbs-270}

You watch, and only a teacher does. Some teachers show this row of cells in a school laboratory, by the rules of the school. If yours does not, take the points of the figure below. You miss nothing. This page does not tell how to do it, and nobody does it at home.

::: safety {ghs=GHS05,GHS07,GHS09}

The two metal salts carry these signs in the solid state. They hurt eyes, they are harmful when swallowed, and they poison water with living things in it.

- **Only watch:** in a class, wear safety glasses and touch neither the cups nor the strips.
- **In the room:** when something goes wrong, do what the teacher says. The teacher also collects the solutions.

:::

The cell is copper in its ions and zinc in its ions, with a bridge. Only the ratio $Q_\mathrm{r} = a(\ce{Zn^2+})/a(\ce{Cu^2+})$ changes from cup to cup.

1. Before the first reading, write down what you expect for each ratio. Take $E^\circ = \qty{1.1015}{V}$ and two electrons.
2. Copy the table and fill in what the meter shows.
3. Plot both against $\lg Q_\mathrm{r}$. Read the slope of each.
4. Mark each entry with "seen" or "computed".

| $\lg Q_\mathrm{r}$ | −3 | −2 | −1 | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| expected, V | | | | | | | |
| seen, V | | | | | | | |

:::

::: figure fig:nst-seven-ratios {fig=p7-05-seven-ratios width=1}
What the law expects for copper and zinc at 25 °C. The slope is $-29.6$ mV for each factor of ten, half of that for one electron. The points are computed from Gibbs energies [@wagman1968]. They are not measured.
:::

The law expects 1.190, 1.161, 1.131, 1.102, 1.072, 1.042 and 1.013 V. A row of real cups gives a flatter or a shifted line. Three reasons are certain. The ions have two charges, so their cloud is thick. The amounts on the labels are concentrations, and the law asks for activities. And a bridge adds some millivolts of its own (@sec:sit-two-waters). Do not repair the readings. Ask which reason has the right sign and size.

## Change one thing {#sec:nst-change-one-thing}

- Hide the top row and give yourself the *bottom* one. How many of the 77 do you get now? Why are there fewer?
- Take two rows, 0.001 and 0.1 mol/kg at 25 °C, and no size. Which $a$ makes them agree on $E^\circ$?
- Put $A$ and $B$ of 25 °C into all columns and look at which temperatures leave the band first.
