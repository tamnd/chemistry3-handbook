---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. A pencil and a calculator are enough. Before you compute an exact value, write down two guesses about the stand-in: is it too high or too low, and by roughly how much?

## First steps

::: exercise exr:apx-root-tangent {level=1 kind=computation}
Use the tangent of $\sqrt{1+x}$ at $x = 0$ to find $\sqrt{1.04}$, $\sqrt{0.96}$ and $\sqrt{104}$ in your head. Compare with a calculator. Are all three answers wrong on the same side?
:::

::: exercise exr:apx-twelve-steps {level=1 kind=computation}
A chemist dilutes a solution twelve times, one step after the other. The pipette gives 1 percent too much each time.

1. How much too strong is the last solution? Compute the factor $1.01^{12}$ with the tangent and exactly.
2. A long molecule is built in 100 steps, and each step works for 99 percent of the molecules. Somebody says: "1 percent is lost a hundred times, so nothing is left." What is the true share? What went wrong here that went well in the first question?
:::

::: exercise exr:apx-which-tangent {level=1 kind=data}
@fig:apx-prob-tangents shows a curve and three straight lines through the same point P. Judge each line. Which one is the tangent at P? Which one would you get from two readings of the curve, and does it give a slope that is too steep or too flat?
:::

::: figure fig:apx-prob-tangents {fig=f1-12-prob-tangents width=0.85}
For @exr:apx-which-tangent. A concentration that falls, and three lines through the point P.
:::

::: exercise exr:apx-one-percent {level=1 kind=estimation}
Molybdenum-99 has a half-life of 2.75 days. A hospital gets some and wants to compute with a straight line. @fig:apx-prob-one-percent shows the first three days. First guess from the figure: until when is the line wrong by less than 1 percent of the value? Then estimate it with the bound of @eq:apx-gap. Why is the eye such a bad judge here?
:::

::: figure fig:apx-prob-one-percent {fig=f1-12-prob-one-percent width=0.85}
For @exr:apx-one-percent. The share of the molybdenum-99 that is left, and the tangent at the start.
:::

::: exercise exr:apx-draw-terms {level=1 kind=data views=true}
Start with 100 radioactive atoms. Each term of $1 - kt + \tfrac{1}{2}(kt)^2 - \tfrac{1}{6}(kt)^3$ takes some atoms away or puts some back.

1. Take $kt = 0.5$. Write the four terms as numbers of atoms, and draw them as bars that go down and up, one after the other. Draw a dashed line at the true number.
2. Now draw the atoms themselves, as 100 small circles in a square, and cross out those that have decayed. How many circles does the *line* cross out, and how many does nature?
3. Do the bars once more for $kt = 1.5$. What does the line say about the square of circles now?
:::

::: exercise exr:apx-i-got-a-ph {level=1 kind=explain}
A student computes the pH of hydrofluoric acid with 0.0010 mol/L by the short formula and writes 3.08. "The formula was fine," says the student. "I got a sensible pH, and there was no error message." Explain in three sentences what is missing. Which one division would have shown it?
:::

## Two steps and more

::: exercise exr:apx-base {level=2 kind=computation}
Ammonia is a weak base. The ammonium ion has $\mathrm{p}K_\mathrm{a} = 9.25$, so $K_\mathrm{b} = 10^{-4.75}$ for ammonia. The equation for the hydroxide is @eq:apx-quadratic with $K_\mathrm{b}$ in place of $K_\mathrm{a}$.

1. For 0.10 and for 0.0010 mol/L, find the hydroxide with the short formula and test it.
2. How wrong is the *pH* each time? Use $f/2$ and @ex:apx-percent, and not the quadratic.
3. Is the pH from the short formula too high or too low? For an acid it was the other way round. Why?
:::

::: exercise exr:apx-two-steps {level=2 kind=computation}
Methanoic acid has $\mathrm{p}K_\mathrm{a} = 3.74$. Find $h$ for 0.010 mol/L with the short formula and two steps of @eq:apx-steps. Between which two numbers does the true value lie? Use @eq:apx-factor to say, before you compute it, how wrong the second step will still be.
:::

::: exercise exr:apx-small-pressure {level=2 kind=derivation}
A gas pushes a piston slowly at one temperature, and its pressure falls from $p$ to $p - \Delta p$. By @sec:a-small-table the gas does the work $nRT\ln\dfrac{p}{p - \Delta p}$.

1. Show that for a small loss of pressure this work is about $V\,\Delta p$, with the volume $V$ at the start.
2. Is $V\,\Delta p$ too high or too low? By which share, in terms of $\Delta p/p$?
3. One mole at 298.15 K loses 2 percent of its pressure, and then another one loses 20 percent. Compute the exact work and the stand-in for both.
:::

::: exercise exr:apx-four-acids {level=2 kind=data views=true}
@fig:apx-prob-regions has four solutions of weak acids on a map.

1. Read the $\mathrm{p}K_\mathrm{a}$ and the concentration of each one. For which of them is the short formula wrong by less than 1 percent in $h$, for which by less than 5 percent, and for which by more?
2. One of the four fails for another reason than the others. Which one, and which term was dropped there?
3. Draw a glass with 40 acid particles for the solution B and one for the solution C. Show how many of them have split.
:::

::: figure fig:apx-prob-regions {fig=f1-12-prob-regions width=0.85}
For @exr:apx-four-acids. Four solutions, A to D, of four weak acids.
:::

::: exercise exr:apx-spring-from-curve {level=2 kind=data}
@fig:apx-prob-well shows the energy of a bond near its lowest point. Read the energy at 10 pm on the left and at 10 pm on the right of the lowest point. Each of the two readings gives a stiffness $k_\mathrm{s}$ with @eq:apx-spring, and they do not agree. Why is the mean of the two better than each of them? Find $k_\mathrm{s}$ in kJ/mol per pm² and in N/m. (One kJ/mol per pm² is 1661 N/m for one molecule.)
:::

::: figure fig:apx-prob-well {fig=f1-12-prob-well width=0.85}
For @exr:apx-spring-from-curve. The energy of a made-up bond on squared paper, against the stretch.
:::

::: exercise exr:apx-ten-digits {level=2 kind=find-the-error}
A student adds a drop of acid to a solution, and the pH goes from 4.32 to 4.30. The report says: "The oxonium rose from $4.786300923\times10^{-5}$ to $5.011872336\times10^{-5}$ mol/L. So the drop added $2.255714130\times10^{-6}$ mol/L." Each pH was read from a display with two digits after the point. How much of the last number is true? Find the two mistakes, and write the sentence as it should be.
:::

::: exercise exr:apx-four-digits {level=2 kind=computation}
Hydrofluoric acid with $1.0\times10^{-5}$ mol/L and $K_\mathrm{a} = 6.92\times10^{-4}$: how much of it has not split? Play a calculator with four digits. Round the result of *every* step to four digits before you go on.

1. Use @eq:apx-bad-form and then $c - h$.
2. Use @eq:apx-good-form and then $h^2/K_\mathrm{a}$.
3. The true value is $1.405\times10^{-7}$ mol/L. How many good digits did each way give? In which step did the first way lose the most?
:::

::: exercise exr:apx-one-degree {level=2 kind=context}
A rate constant follows $k = A\,\mathrm{e}^{-E_\mathrm{a}/RT}$ (@sec:the-rules). Take a reaction with $E_\mathrm{a}$ = 50 kJ/mol.

1. Show that cooling by a small $\Delta T$ multiplies the rate by about $1 - \dfrac{E_\mathrm{a}\,\Delta T}{RT^2}$.
2. How much slower is the reaction at 24 °C than at 25 °C?
3. A refrigerator is 20 degrees colder than the room. What does the formula of question 1 say now? Repair it: use the tangent only *inside* the exponent. Compare with the exact ratio.
:::

## Longer ones

::: exercise exr:apx-take-twice {level=3 kind=derivation}
@sec:apx-between says that for $\mathrm{e}^x$ with a small positive $x$ the mistake is a little larger than the first missing term, and that twice this term is safe. Show it. Call the miss of three terms $M = \mathrm{e}^x - 1 - x - \tfrac{1}{2}x^2$, and show for $x > 0$ that
$$ \frac{x^3}{6} \;<\; M \;<\; \frac{x^3}{6}\,\mathrm{e}^x. $$
Up to which $x$ is "take twice the term" safe by this result? @fig:apx-prob-twice shows how large the miss is in truth. Is the bound a good one?
:::

::: figure fig:apx-prob-twice {fig=f1-12-prob-twice width=0.85}
For @exr:apx-take-twice. The miss of three terms, divided by the first missing term $x^3/6$.
:::

::: exercise exr:apx-best-step {level=3 kind=estimation}
A slope from the points $x$ and $x + s$ leaves an error of about $s/2$ as a share, and with 16 digits the best step was near $10^{-8}$. Now take one point on each side, $x - s$ and $x + s$, and divide the difference of the heights by $2s$. For $\mathrm{e}^x$ at $x = 1$ the error of this slope is 0.00167 of the slope for $s = 0.1$, and 0.0000167 for $s = 0.01$.

1. By which power of $s$ does this error fall? Where does this power come from?
2. Draw the error into @fig:apx-prob-best-step, on both sides of its valley. Take $10^{-16}/s$ for the part that comes from the digits.
3. Read the best step and the number of good digits from your drawing. Then find both by a short calculation.
:::

::: figure fig:apx-prob-best-step {fig=f1-12-prob-best-step width=0.95}
For @exr:apx-best-step. The error for two points $x$ and $x + s$, computed with 16 digits. The room below is for your drawing.
:::

::: exercise exr:apx-one-partner-in-excess {level=3 kind=derivation}
A reacts with B, one to one, and the rate is $k\,[\ce{A}]\,[\ce{B}]$. There is $n$ times as much B as A at the start (@fig:apx-prob-excess). Chemists then treat $[\ce{B}]$ as constant and write $[\ce{A}] = [\ce{A}]_0\,\mathrm{e}^{-u}$ with $u = k[\ce{B}]_0t$. How good is this?

1. Between which two values does $[\ce{B}]$ stay during the whole reaction? So between which two exponentials does the true share of A lie? Compute both for $n = 10$ at the moment when the simple formula says that half of A is gone.
2. Do better. Take the simple formula to find how much B is used up at each moment, and put this back into the rate. Show that
$$ \ln\frac{[\ce{A}]}{[\ce{A}]_0} \approx -u + \frac{u - 1 + \mathrm{e}^{-u}}{n}. $$
3. How large must $n$ be if the share of A at that moment has to be right within 1 percent of its value?
:::

::: figure fig:apx-prob-excess {fig=f1-12-prob-excess width=1}
For @exr:apx-one-partner-in-excess. Before and after half of A has reacted, for equal amounts and for ten times as much B. Red-brown: A. Grey-blue: B. The product is not drawn.
:::

::: exercise exr:apx-when-steps-fail {level=3 kind=derivation}
@fig:apx-prob-steps shows the steps of @eq:apx-steps as a path between two curves, for an acid that is 50 percent split and for one that is 80 percent split.

1. Follow the path in both graphs, and say in words what one corner of the path means.
2. By @eq:apx-factor the steps settle only if less than two thirds of the acid has split. To which $c/K_\mathrm{a}$ does this belong? And why can the short formula not even start the steps when $c$ is less than $K_\mathrm{a}$?
3. Turn the equation around: $x_\text{new} = c - x_\text{old}^2/K_\mathrm{a}$. Find the factor for the error of this step. For which shares does it settle?
:::

::: figure fig:apx-prob-steps {fig=f1-12-prob-steps width=1}
For @exr:apx-when-steps-fail. Green: $\sqrt{K_\mathrm{a}(c - x)}$. Grey: $x$ itself. Both axes are counted in parts of $c$. The path begins at the dot.
:::
