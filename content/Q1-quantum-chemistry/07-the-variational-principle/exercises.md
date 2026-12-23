---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Energies in a box are in units of the lowest level $E_1$ if nothing else is said. Numbers without a source are made up.

## First steps

::: exercise exr:gue-impossible {level=1 kind=estimation views=true}
A box with a flat floor has its lowest level at 0.376 eV. A class computes seven trial functions and writes on the board: 0.38, 0.52, 0.33, 1.50, 0.376, 12 and 0.75 eV.

- *(a)* Which number is certainly wrong? Which one belongs to the right function itself?
- *(b)* Draw the board as bars that stand on a line. Beside the bars of 0.38, 1.50 and 12 eV draw a curve that could belong to them, and the cloud of each curve.
- *(c)* A pupil wants to take the average of the seven numbers as the best value. What would you tell her?
:::

::: exercise exr:gue-flat-table {level=1 kind=computation}
*Before you compute.* A trial function rises from zero in a straight line over the width $a$, runs flat, and falls in a straight line over the same width (@fig:gue-problem-table). A steep ramp is short, and a slow ramp is cheap. Do you expect the best $a$ near 0.1, near 0.25 or near 0.4 of the box?

- *(a)* Show that $\frac{E}{E_1} = \frac{2}{\pi^2a\left(1 - \frac43a\right)}$, with $a$ in units of the box.
- *(b)* Find the best $a$ and its energy.
- *(c)* What does $a = \tfrac12$ give, and which curve is this?
:::

::: figure fig:gue-problem-table {fig=q1-07-problem-flat-table width=0.95}
For @exr:gue-flat-table. Three tables with ramps of the width 0.1, 0.25 and 0.4 of the box.
:::

::: exercise exr:gue-two-rooms {level=1 kind=computation}
An electron is in the lowest state of a flat box with the length 1. Suddenly the right wall jumps away, and the box has the length 2 (@fig:gue-problem-two-rooms). At this moment the function of the electron is still the old one.

- *(a)* The overlap of the old function with the lowest state of the long box is $\frac{8}{3\pi\sqrt2}$. Compute it. How often would you find the electron in the lowest state of the long box?
- *(b)* The overlap with the *second* state of the long box is $\frac{1}{\sqrt2}$. Why is this one larger? Look at the figure.
- *(c)* Is the energy of the electron, on average, higher or lower than the lowest level of the long box? Answer without a computation.
:::

::: figure fig:gue-problem-two-rooms {fig=q1-07-problem-two-rooms width=0.95}
For @exr:gue-two-rooms. The old function, and the first two states of the box that is twice as long.
:::

::: exercise exr:gue-mixture-from-graph {level=1 kind=data}
You mix two functions without overlap. @fig:gue-problem-angle shows the energy against the angle $\theta$, with $c_1 = \cos\theta$ and $c_2 = \sin\theta$.

- *(a)* Read $H_{11}$ and $H_{22}$ from the curve. At which angles do you find them?
- *(b)* Read the best angle and the best energy, and the highest energy. What must the sum of the two energies be?
- *(c)* Which sign has the coupling $H_{12}$? Compute it from the value at 45°.
:::

::: figure fig:gue-problem-angle {fig=q1-07-problem-energy-by-angle width=0.95}
For @exr:gue-mixture-from-graph. The energy of a mixture of two invented functions against the angle of the mixture.
:::

::: exercise exr:gue-below-hydrogen {level=1 kind=context}
A friend computes hydrogen with the two bells of @ex:gue-two-bells. He finds the matrix with the rows (−0.4136, −0.4832) and (−0.4832, 0.1305), solves it, and gets −0.696 $E_\mathrm{h}$. "I have beaten the textbook," he writes.

- *(a)* How do you know that there is an error, before you look for it?
- *(b)* Find the error. All four numbers in his matrix are right.
- *(c)* He says: "The other bell has a positive energy, so it cannot matter much." What do you answer?
:::

## Two ideas

::: exercise exr:gue-fin {level=2 kind=derivation}
The curve $\phi = x^2(1 - x)$ in a box of length 1 leans to one side.

- *(a)* Where is its top?
- *(b)* Show that its energy is $14/\pi^2$, and give the error in percent.
- *(c)* The chances of the first two states are $c_1^2 = 0.874$ and $c_2^2 = 0.123$. Which energy do these two states give? Where is the rest?
- *(d)* Add a second function that mends the fault, without any integral. Which one would you choose?
:::

::: exercise exr:gue-bell-for-a-spring {level=2 kind=derivation}
A particle on a line has $\hat H = -\frac12\frac{\mathrm{d}^2}{\mathrm{d}x^2} + V(x)$, in units that make all constants one. Take the bell $\phi = \mathrm{e}^{-gx^2}$. In these units its motion costs $\tfrac g2$. The average of $x^2$ is $\tfrac1{4g}$, and that of $x^4$ is $\tfrac{3}{16g^2}$.

- *(a)* For a spring, $V = \tfrac12x^2$, find the best $g$ and the energy. Chapter 4 has the right value, $\tfrac12$. What do you conclude about the bell?
- *(b)* For a stiffer wall, $V = x^4$, find the best $g$ and the energy.
- *(c)* A computation gives 0.6680 for (b). How large is the error, in percent? In which way must the right function differ from a bell?
:::

::: exercise exr:gue-helium-ion {level=2 kind=computation}
The ion He⁺ has one electron and a nucleus with the charge $Z = 2$. Its lowest level is $-\tfrac12Z^2 = -2$ in hartree.

- *(a)* How does @eq:gue-bell-energy change if the pull is $Z$ times as strong?
- *(b)* Find the best $g$ and the energy for any $Z$.
- *(c)* Which part of the right energy does one bell reach for hydrogen, and which for He⁺? Why is it the same?
:::

::: exercise exr:gue-two-wells {level=2 kind=computation}
An electron can sit in two equal wells side by side, with one function in each (@fig:gue-problem-double-well). The invented numbers are $H_{11} = H_{22} = -1.0$ eV, $H_{12} = -0.8$ eV and $S_{12} = 0.5$.

- *(a)* Find both energies with the overlap.
- *(b)* Find them again with the overlap set to zero. What does the overlap do to the lower level, and what to the upper one?
- *(c)* In (a), which level has moved more from −1.0 eV?
:::

::: figure fig:gue-problem-double-well {fig=q1-07-problem-double-well width=0.95}
For @exr:gue-two-wells. Two wells, each with a function of its own. The grey area is where the two overlap.
:::

::: exercise exr:gue-bump {level=2 kind=computation views=true}
The floor of a box has a bump in the middle third, with the height $4E_1$ (@fig:gue-problem-bump).

- *(a)* Three friends draw the cloud of the lowest state. A draws one hill in the middle, B two hills with a shallow dip, and C two hills with nothing between them. Whom do you believe? Write it down first.
- *(b)* Take the states 1 and 3 of the plain box. The areas over the middle third are 0.6090 for $\psi_1^2$, 0.3333 for $\psi_3^2$ and −0.4135 for $\psi_1\psi_3$. Set up the matrix and find the lowest energy. Why did we leave out state 2?
- *(c)* Find the mixture, and compute the height of the function at the middle and at 0.29. Who was right?
- *(d)* Draw the mixture, its cloud, and its energy between the levels 2 and 4.
:::

::: figure fig:gue-problem-bump {fig=q1-07-problem-well-with-a-bump width=1}
For @exr:gue-bump. Left: the box with the bump. Right: the clouds that A, B and C draw.
:::

::: exercise exr:gue-energy-against-density {level=2 kind=data}
Here are the best sums of bells for hydrogen once more, with two errors for each: the energy, and the density at the nucleus.

| Bells | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Error of the energy, $10^{-3}E_\mathrm{h}$ | 75.6 | 14.2 | 3.02 | 0.722 | 0.190 | 0.054 |
| Error of the density, percent | 76.0 | 45.0 | 26.0 | 15.6 | 9.7 | 6.2 |

- *(a)* Draw the logarithm of the second row against the logarithm of the first. What do you see?
- *(b)* Find the slope. If the energy error falls by a factor of 1000, by which factor does the error of the density fall?
- *(c)* You need this density to one percent. Which error of the energy would you need, if the line goes on?
- *(d)* *What does this number not say?* A paper gives an energy with an error of $10^{-5}E_\mathrm{h}$. Write one sentence for its readers.
:::

## An evening each

::: exercise exr:gue-how-much-is-right {level=3 kind=derivation}
From the energy you can learn something about the function after all.

- *(a)* Show that the chance of all wrong states together is at most
$$ 1 - c_1^2 \le \frac{E[\phi] - E_1}{E_2 - E_1}. $$
- *(b)* What does this promise for the parabola in the box? The computed chance is $c_1^2 = 960/\pi^6$. Compare.
- *(c)* The parabola is symmetric. How can you make the promise much better?
- *(d)* What does the formula promise for one bell in hydrogen, with $E_2 = -\tfrac18E_\mathrm{h}$? The computed chance of the lowest state is 0.957.
:::

::: exercise exr:gue-odd-state {level=3 kind=derivation}
You want the second level of the flat box and do not know its function. You know only that it is odd: the right half is the left half with the opposite sign.

- *(a)* Why does the energy of each odd guess lie at the second level or above it?
- *(b)* Compute the energy of $\phi = x(1 - x)(1 - 2x)$ in units of $E_1$. How large is the error?
- *(c)* In a box with a step in its floor this trick fails. Why?
:::

::: exercise exr:gue-your-own-bells {level=3 kind=computation}
Choose two exponents of your own for hydrogen, one between 0.15 and 0.25 and one between 1 and 2. Do not take 0.2 and 1.3.

- *(a)* Compute the overlap and the three elements with @eq:gue-bell-integrals.
- *(b)* Find the lower energy with @eq:gue-determinant, or with the square axes.
- *(c)* Find the ratio of the two coefficients.
- *(d)* How much worse than −0.48581 $E_\mathrm{h}$ are you? What does this say about the care that you must take with the exponents?
:::

::: exercise exr:gue-no-use {level=3 kind=context}
A program for molecules can add functions one after the other. Each new function costs time. The program should add only those that help.

- *(a)* You have the best mixture $\phi$ with the energy $E$, and a new function $\chi$ without overlap with $\phi$. Its energy is $H_{\chi\chi}$, and the coupling is $H_{\phi\chi}$. When does $\chi$ bring nothing at all?
- *(b)* Show that for a small coupling the gain is about $H_{\phi\chi}^2/(H_{\chi\chi} - E)$.
- *(c)* Test this with the third block in the box with the step: $E = 1.7765$, $H_{33} = 10$, and the coupling is −0.130. The matrix gave 1.7744.
- *(d)* Name three kinds of functions that are of no use, each with an example from this chapter.
:::

::: exercise exr:gue-learning-machine {level=3 kind=context}
A computer can hold a trial function with a hundred thousand knobs, as a net that learns. It learns by one rule: turn the knobs so that the average energy falls [@pfau2020]. The energies are averages over random samples, so each has a statistical error. For the helium atom an invented net prints this list, in hartree (@fig:gue-problem-machine).

| Round | 1 | 10 | 100 | 1000 | 3000 | 10 000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Energy | −2.710 | −2.852 | −2.889 | −2.9012 | −2.9044 | −2.9035 |
| Statistical error | 0.010 | 0.005 | 0.002 | 0.0010 | 0.0006 | 0.0002 |

The exact energy of this atom with a fixed nucleus is −2.9037 $E_\mathrm{h}$ (Chapter 8).

- *(a)* No picture of an answer was ever shown to the net. Why can it learn all the same?
- *(b)* Round 3000 lies below the exact energy. Has the net broken the principle?
- *(c)* In round 10 000 the energy is right to 0.0002. What do you know about the function now, and what not? Which test would you ask for?
- *(d)* For a new molecule nobody knows the exact energy. Two nets give −40.512 ± 0.001 and −40.498 ± 0.001. Which one do you trust more, and why is this argument only possible with the variational principle?
:::

::: figure fig:gue-problem-machine {fig=q1-07-problem-learning-machine width=1}
For @exr:gue-learning-machine. The knobs, the samples and the energy go round in a circle. On the right are the energies of the list with their statistical errors, and the line of the exact energy.
:::
