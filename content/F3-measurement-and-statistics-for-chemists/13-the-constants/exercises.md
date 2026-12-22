---
title: Problems
---

One star means one idea of the chapter, and two stars join two ideas. The three problems with three stars can take an evening each, and they have hints in the solutions. Where you need a constant, take it from this chapter or from the table of constants, and write down its brackets if it has any.

## First steps

::: exercise exr:con-which-exact {level=1 kind=context}
Sort these numbers into the four kinds of @sec:con-only-look-like. (a) The speed of light, 299,792,458 m/s. (b) The mass of the proton. (c) The zero of the Celsius scale, 273.15 K. (d) The melting point of ice at 1 atm, 0.00 °C. (e) The volume of a mole of gas, 24 L. (f) The number of coulombs in a mole of electrons. Which two of them look alike and are of different kinds?
:::

::: exercise exr:con-relative {level=1 kind=computation}
Three numbers from the tables: the mass of the electron is $9.1093837139(28)\times10^{-31}$ kg, the constant of gravitation is $6.67430(15)\times10^{-11}$ in its SI unit, and the molar mass of copper is 63.546(3) g/mol. Compute the relative uncertainty of each. Which is known best, and how many times better than the worst?
:::

::: exercise exr:con-one-percent-wider {level=1 kind=computation}
Somebody measures the width of a silicon ball 1 percent too large. By how much is $N_\mathrm{A}$ wrong? Now suppose that the ruler was to blame, and that the edge of the cell was measured with the same ruler. What happens to $N_\mathrm{A}$?
:::

::: exercise exr:con-kilogram-moves {level=1 kind=context}
Suppose that the old cylinder of the kilogram lost 50 µg in one night by a scratch. (It did not.) Use @fig:con-before-and-after-2019. What would have happened to the values of these three in the tables before 2019: the mass of the electron in kilograms, $h$, and $N_\mathrm{A}$? In which direction does each move? And what would happen today?
:::

## Two ideas at once

::: exercise exr:con-ten-limits {level=2 kind=estimation}
Test your own bars. For each of these ten quantities write down a lower and an upper limit, so that you are 90 percent sure that the true value lies between them. Do not look anything up, not even in this chapter. (a) The width of a silicon ball of 1 kg, in mm. (b) The mass of its skin, in µg. (c) The distance between two neighbouring atoms in silicon, in nm. (d) The distance from the Earth to the Sun, in millions of kilometres. (e) The density of water at 30 °C. (f) The molar mass of copper. (g) The number of periods of the caesium atom in a second. (h) The years that you need to count the atoms of the ball, with a million in each second. (i) The number of results in the large study of @sec:con-why-bars-are-short. (j) The error in percent when you cut $R$ to 8. How many of your ten should hold the true value? How many do?
:::

::: exercise exr:con-second-ball {level=2 kind=data}
The second ball, Si28kg01b, has $V = \qty{431.0271095}{cm^3}$, $a_\mathrm{Si} = \qty{543.0996166}{pm}$, $m = \qty{1000.012550}{g}$ and $M = \qty{27.976942644}{g/mol}$ [@bartl2017]. How many atoms has it, and how many fewer than the first ball? What is $N_\mathrm{A}$? How far is it from the fixed value, in its own uncertainties of 0.000000084?
:::

::: exercise exr:con-grain-of-sand {level=2 kind=estimation}
How many atoms are in a grain of sand? First guess a power of ten. Then take a round grain of quartz, $\ce{SiO2}$, 0.5 mm wide. Quartz has 2.65 g/cm³ and 60.08 g/mol. How long would you count, with a million atoms in each second? Which of your numbers rules the uncertainty?
:::

::: exercise exr:con-natural-silicon {level=2 kind=computation}
You want a ball of *ordinary* silicon with exactly as many atoms as the first ball of the chapter, $2.1527754\times10^{25}$. Ordinary silicon has 28.0855 g/mol, and the edge of its cell is 543.10205 pm [@codataolder2026]. How heavy is the ball? By how many micrometres is it wider than the first one, which is 93.72 mm wide? The atomic weight can lie anywhere between 28.084 and 28.086. What does this do to your mass?
:::

::: exercise exr:con-thin-skin {level=2 kind=estimation}
How thick a layer all round the ball makes its volume larger by 10 parts in a thousand million? The ball is 93.72 mm wide. Compare the layer with the distance between two atoms, 0.235 nm. What does your result say about cleaning such a ball?
:::

::: exercise exr:con-without-the-farthest {level=2 kind=data}
In @fig:con-how-far-off the balls of 2017 are the farthest from the mean. Leave them out and join the other six values of @ex:con-seven-values again. Find the mean, its uncertainty, $\chi^2$ and $R_\mathrm{B}$. Then put them back and leave out the second farthest, 0.953(81). How far do the two means lie apart? A colleague says: "The first way has the better Birge ratio, so it is right." What do you answer?
:::

::: exercise exr:con-epsilon {level=2 kind=derivation}
The fine-structure constant is a pure number, $\alpha = e^2/(2\varepsilon_0hc) = 0.0072973525643(11)$. Until 2019 the electric constant $\varepsilon_0$ was exact. Solve for it, and say why it cannot be exact any more. What is its relative uncertainty now? Compute $\varepsilon_0$ to six digits.
:::

::: exercise exr:con-cell-views {level=2 kind=context views=true}
Show the *density* of silicon-28 in three ways, side by side: what you see when you hold the ball and a litre of water, what one cell looks like, and a formula. For the middle picture count the atoms in @fig:con-silicon-cell: which of them belong to one cell only, and which are shared with others? Then compute the density from the cell, with 27.97694 g/mol and 543.09962 pm. Does it fit the ball?
:::

::: exercise exr:con-many-balls {level=2 kind=derivation}
Extend @der:con-shared to $n$ balls. Each has an uncertainty of its own, $u_1$, and all of them share $u_2$. Check your formula with @fig:con-problem-many-balls, where $u_1^2 = 79.1$ and $u_2^2 = 113.3$. How many balls do you need until, in the sum of the squares, the own part is a tenth of the shared part? Suppose that a ball costs a million euros. How would you spend ten million?
:::

::: figure fig:con-problem-many-balls {fig=f3-13-problem-many-balls width=0.9}
For @exr:con-many-balls. The uncertainty of the mean of many balls. Computed from the budgets of [@bartl2017], with the choice of @ex:con-shared-balls.
:::

::: exercise exr:con-own-notes {level=2 kind=context views=true}
Take a number that you measured twice in the last weeks, in a laboratory or at home. Draw the two measurements as two chains, from the first thing that you touched to the final number. Colour each link that both chains share. Which mistakes could your second measurement have found, and which not? Add one line for something that is no instrument.
:::

## An evening's work

::: exercise exr:con-fifteen-bars {level=3 kind=derivation}
@fig:con-problem-fifteen-bars has the chances for fifteen honest bars, each of which holds the true value with the chance $p = 0.683$. (a) Where do the heights come from? Compute the ones for $k = 0$, 1 and 2, which are too small to see. (b) How rare is a list with two or fewer? (c) Which numbers of bars would you call nothing special? (d) The fifteen distances to the Sun share instruments and habits, so they are not independent. Does this make two of fifteen more likely or less likely?
:::

::: figure fig:con-problem-fifteen-bars {fig=f3-13-problem-fifteen-bars width=0.9}
For @exr:con-fifteen-bars. The chance, in percent, that exactly $k$ of fifteen honest bars hold the true value. The arrow is at the number that was found for the Sun.
:::

::: exercise exr:con-kibble {level=3 kind=derivation}
A Kibble balance works in two halves (@fig:con-problem-coil-twice). In the first the current $I$ in the coil holds the weight, $mg = BLI$. Here $B$ belongs to the magnet and $L$ is the length of the wire. In the second the weight is taken off, the coil moves with the speed $v$ through the same magnet, and the voltage $U = BLv$ appears. (a) Get rid of $B$ and $L$. Why is this good news for the people who build it? (b) A voltage can be compared with a frequency, $U = fh/(2e)$, and a resistance with $R = h/(i\,e^2)$, where $i$ is a whole number. The current is measured as a voltage over a resistance. Derive the mass from two frequencies. Where has $e$ gone? (c) Which numbers does the balance need besides the frequencies, and which of them can you measure with a clock and a laser?
:::

::: figure fig:con-problem-coil-twice {fig=f3-13-problem-coil-twice width=1}
For @exr:con-kibble. One coil in one magnet, used twice. (a) A current holds the weight. (b) The coil moves, and there is a voltage at its ends.
:::

::: exercise exr:con-faraday-half {level=3 kind=derivation}
In the table of 2014 these relative uncertainties stood, in parts in a thousand million: 12.3 for $N_\mathrm{A}$, 6.1 for $e$, 12.2 for $h$ and 6.1 for $F$ [@codataolder2026]. But $F = N_\mathrm{A}e$. (a) What do you get for $F$ if you add the squares of $N_\mathrm{A}$ and $e$? (b) The table has less than half of this, and even less than the 12.3 of $N_\mathrm{A}$. No mistake was made. Find the reason. Two ties of the net will help you: the product $N_\mathrm{A}h$ was known far better than its factors, and $e^2$ is $h$ times numbers that were exact or nearly so. (c) What is the uncertainty of $N_\mathrm{A}e^2$? What do you learn from this for a budget with shared doubts?
:::
