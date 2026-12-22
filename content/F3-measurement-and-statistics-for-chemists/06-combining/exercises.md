---
title: Problems
---

Problems with one star use one idea of the chapter, and those with two stars join two. Three stars can take an evening, and each of these has a hint in the solutions. Before you calculate, ask two questions. Which money do I need, grams or percent? And which inputs share a cause?

## First steps

::: exercise exr:prp-eight-boxes {level=1 kind=derivation}
Three errors are each either $+1$ or $-1$, and they do not know of each other. Write down all eight cases with their sums. Find the root of the mean square. Does it fit the rule of the squares?
:::

::: exercise exr:prp-four-results {level=1 kind=computation}
You know $x = 10$ and $y = 9$ to 1 percent each, with separate causes. Put these four results in order, from the best known to the worst, in percent: $xy$, $x - y$, $x^2$ and $\sqrt{x}$. Guess first.
:::

::: exercise exr:prp-colder-water {level=1 kind=computation}
A salt dissolves in water, and the water cools from 21.5 °C to 15.5 °C. Two thermometers were used, one before and one after, each with $u = 0.2$ °C. How well is the cooling known, in degrees and in percent? How well would it be known with only one thermometer, whose zero is wrong by 0.2 °C and which can be read to $u = 0.05$ °C?
:::

::: exercise exr:prp-round-tablet {level=1 kind=computation}
A round tablet has a diameter of $10.0 \pm 0.1$ mm and a height of $4.0 \pm 0.1$ mm. Find its volume and the uncertainty of the volume. You may measure one of the two lengths twice as well. Which one do you take?
:::

::: exercise exr:prp-read-the-pieces {level=1 kind=data views=true}
@fig:prp-problem-pieces shows the last row of somebody's sheet. The result is 14.20 mmol/L. Draw the four squares, and compute the uncertainty of the result. What will it be if input B gets twice as good? Another laboratory has $-0.12$ for input A, and all else is equal. Has one of the two made a mistake?
:::

::: figure fig:prp-problem-pieces {fig=f3-06-problem-pieces width=0.8}
For @exr:prp-read-the-pieces. How far the result moves when each input is moved by its uncertainty, in mmol/L. The numbers are made up.
:::

## Two ideas at once

::: exercise exr:prp-argon-four {level=2 kind=data}
The eight fillings of nitrogen from compounds have three sources [@rayleigh1894]. Four are from nitric oxide: 2.30143, 2.29890, 2.29816 and 2.30182 g. Two are from nitrous oxide: 2.29869 and 2.29940 g. Two are from ammonium nitrite: 2.29849 and 2.29889 g. Compute the mean of the last four and its uncertainty. Then find the share of argon again, as in @ex:prp-argon, and compare with 1.18 percent. Was it right to leave four fillings out?
:::

::: exercise exr:prp-water-in-a-crystal {level=2 kind=computation}
A chemist finds out how much water is in a blue salt. The empty crucible has 20.00 g, with the salt it has 22.50 g, and after a long time at high temperature it has 21.60 g. Each weighing has $u = 0.01$ g, with separate causes. Write the share of water as one formula. Find its uncertainty with a sheet. Then do it by steps, first the two differences and then the quotient. Why do you get two answers, and which one is right?
:::

::: exercise exr:prp-dilute-twice {level=2 kind=computation views=true}
A solution is made a hundred times weaker in two steps (@fig:prp-problem-dilute). Each time 10 mL go into a flask of 100 mL. The pipette says ±0.02 mL and the flask ±0.1 mL, and for both we take the flat shape. How well do you know the factor 100 if the same pipette and the same flask are used twice? How well with a new pipette and a new flask for the second step? Say in one sentence what the solution "feels" in both cases.
:::

::: figure fig:prp-problem-dilute {fig=f3-06-problem-dilute width=0.9}
For @exr:prp-dilute-twice. Two steps, each ten times weaker. All three flasks hold 100 mL, and the dots count what is dissolved: 100, 10 and 1.
:::

::: exercise exr:prp-three-from-one-tube {level=2 kind=data}
A burette is filled once and used for three titrations in a row. The readings are 0.12, 8.47, 16.80 and 25.14 mL, and each has $u = 0.02$ mL from the eye. Compute the three volumes and their mean. What is the uncertainty of the mean? Do it first as if the three volumes were separate. Then write the mean as one formula with the four readings, and look which of them are left.
:::

::: exercise exr:prp-light-that-comes-through {level=2 kind=data}
How strong is a coloured solution? A chemist sends light through it and measures which share $T$ of the light comes out. The strength is proportional to $A = -\log_{10} T$. The instrument gives $T$ to $\pm 0.005$ everywhere. Use one step up and one step down to find how well $A$ is known, in percent, for $T = 0.90$, 0.37 and 0.02. Then look at @fig:prp-problem-light. What would you do with a solution that lets 2 percent of the light through?
:::

::: figure fig:prp-problem-light {fig=f3-06-problem-light width=0.85}
For @exr:prp-light-that-comes-through. The relative uncertainty of $A$ when $T$ is known to 0.005.
:::

::: exercise exr:prp-which-gas {level=2 kind=context}
Somebody has a flask of a colourless gas and weighs it. The gas has $m = 0.4540 \pm 0.0014$ g, the pressure is $101.0 \pm 0.5$ kPa, the volume $250.0 \pm 0.5$ mL and the temperature $295 \pm 1$ K. The molar mass is $M = \frac{mRT}{pV}$. Compute it with its uncertainty. The label is lost, and three gases are possible: ethane (30.07 g/mol), carbon dioxide (44.01 g/mol) and propane (44.10 g/mol). What can you say?
:::

::: exercise exr:prp-one-day-of-air {level=2 kind=estimation}
How many litres of air go in and out of you in one day? Count your breaths for one minute while you sit, and guess the volume of one breath. Give each of the two a standard uncertainty, and carry both to the result. Is it worth it to count for ten minutes?
:::

::: exercise exr:prp-sixty-carbons {level=2 kind=derivation}
A molecule has $n$ atoms of one element, and all come from one lot. Show that the uncertainty of its weight is $\sqrt{n}$ times larger than somebody finds who takes the atoms as separate. Compute both numbers for the molecule $\ce{C60}$, with $u = 0.00058$ for one carbon (@lab:prp-one-molecule).
:::

## An evening's work

::: exercise exr:prp-second-temperature {level=3 kind=context}
The energy $E_\mathrm{a}$ of a reaction can be found from two rates, $k_1$ at the temperature $T_1$ and $k_2$ at $T_2$:
$$ E_\mathrm{a} = \frac{R\,\ln(k_2/k_1)}{1/T_1 - 1/T_2}. $$ {#eq:prp-two-rates}
Each rate is good to 5 percent. The first is measured at 25 °C, and the true energy is 50 kJ/mol. How well do you find it if the second temperature is 35 °C, and how well if it is 65 °C? Look at @fig:prp-problem-second-temperature first and guess. Then let the thermometer be wrong too. What happens if both temperatures are 1 K too high, and what if only the second one is 0.5 K too high?
:::

::: figure fig:prp-problem-second-temperature {fig=f3-06-problem-second-temperature width=0.95}
For @exr:prp-second-temperature. Two rates on an axis where each mark is a factor, and the steepest and the flattest line through their bars. (a) 10 K apart. (b) 40 K apart. The bars are drawn four times too long.
:::

::: exercise exr:prp-twenty-fillings {level=3 kind=derivation}
You may fill a globe 20 times and want the *difference* of two gases. One filling of the first gas scatters by $s_1$, one of the second by $s_2$. Show that you should divide the fillings in the ratio of the two scatters. Rayleigh's gases had $s_1 = 0.14$ mg and $s_2 = 1.39$ mg, and he did 12 and 8. What would your plan be, and how much better is it? Then say why it is still not the best that he could do.
:::

::: exercise exr:prp-members-that-cannot-be {level=3 kind=data}
Do the half-life from the beginning of @sec:when-a-slope-is-not-enough with a crowd. Draw 10 000 rate constants from a bell with the middle 0.10 and the standard uncertainty 0.04 per hour, and compute $\ln 2/k$ for each. In a spreadsheet this is `=LN(2)/NORM.INV(RAND(),0.10,0.04)`. Find the mean, the standard deviation, the middle one, and the ends with one sixth on each side. Let the sheet calculate again a few times. Which of the five numbers jump, and why?
:::

::: exercise exr:prp-find-three-faults {level=3 kind=context}
@fig:prp-problem-report is a page from a report. All the arithmetic is right, and still there are three faults in it. Find them, and write the page again. How far off was the last line?
:::

::: figure fig:prp-problem-report {fig=f3-06-problem-report width=0.9}
For @exr:prp-find-three-faults. The density of a block of glass. The numbers are made up.
:::
