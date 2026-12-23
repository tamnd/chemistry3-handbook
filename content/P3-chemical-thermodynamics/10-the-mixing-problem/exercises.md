---
title: Problems
---

A mole fraction has no unit, and a coefficient has none either, so the pressures may stay in mmHg as long as both have the same unit. Before you compute with an activity, write down from which state it is counted. The gas constant is 8.314 J/(mol K).

## Short ones {#sec:mix-short-ones}

::: exercise exr:mix-ideal-vapour {level=1 kind=computation}
The two bromides of @sec:mix-fewer-leave have 127.2 mmHg (A, dibromopropane) and 172.6 mmHg (B, dibromoethane) at 85.05 °C. A mixture has $x_\mathrm{A} = 0.8005$. Compute both parts, the total and $y_\mathrm{A}$. Zawidzki measured 102.5 and 34.3 mmHg, and 0.7494 in the vapour. By how much is Raoult's law off for each part?
:::

::: exercise exr:mix-river {level=1 kind=data}
@fig:mix-problem-river has the most oxygen that fresh water can hold under air, and three made-up samples of river water, A, B and C. (a) Read the largest amount at 5 °C and at 25 °C. (b) For each sample say how full of oxygen it is, in percent. (c) One sample has more than the line allows. How can that be, and what will happen to it in a bucket?
:::

::: figure fig:mix-problem-river {fig=p3-10-problem-river width=0.9}
For @exr:mix-river. The line is computed with the formula of [@usgs2011]. The three samples are invented.
:::

::: exercise exr:mix-four-references {level=1 kind=context}
A glass holds water with a little sugar and a little dissolved oxygen, and ice swims in it. Write a table with four rows: the water, the sugar, the oxygen in the water, and the ice. For each one give the state from which chemists count its activity, and a rough value of the activity: near 1, or far below 1? The oxygen above the glass has a fifth row. What is different there?
:::

## Two ideas in each {#sec:mix-two-ideas}

::: exercise exr:mix-henry-from-rows {level=2 kind=data}
At the other end of the table in @sec:mix-eleven-rows acetone is rare. Compute $p_\mathrm{B}/x_\mathrm{B}$ for the rows with $x_\mathrm{A}$ = 0.6622, 0.8022 and 0.9177. Find Henry's constant of acetone in chloroform by going on to $x_\mathrm{B} = 0$, once with a line through the last two rows, once with a line through the first and the last. How sure is your result? What is $\gamma$ of very little acetone, counted from pure acetone?
:::

::: exercise exr:mix-gas-leaves {level=2 kind=estimation}
A full bottle holds half a litre of sparkling water. The carbon dioxide under its cap has about 3 bar at 25 °C. Estimate how many litres of gas, at 1 bar, come out until the water is calm for good. How many bottles of this size would the gas fill? Why does the bottle not burst, although all this gas is inside?
:::

::: exercise exr:mix-p-to-a {level=2 kind=computation}
Carbon disulfide (A) and acetone (B) at 308.32 K, with $x_\mathrm{A} = 0.3502$: the parts are 358.3 and 263.9 mmHg, and the pure liquids have 512.3 and 343.8 mmHg. Compute both activities, both coefficients and $G_\mathrm{m}^\mathrm{E}$. Is $\Delta_\mathrm{mix}G_\mathrm{m}$ positive or negative? What would a positive one mean?
:::

::: exercise exr:mix-which-sign {level=2 kind=data views=true}
@fig:mix-problem-strange-pair has the pressure of two mixtures, M and N, and three boxes with molecules. (a) For each mixture say whether the coefficients are above or below 1. (b) Which box belongs to M, which to N, and which one to neither? (c) Write the sign of $\Omega$ for each. (d) One of the mixtures gets warm when you mix it and the other one gets cold. Which is which, if the energy of the neighbours decides?
:::

::: figure fig:mix-problem-strange-pair {fig=p3-10-problem-strange-pair width=1}
For @exr:mix-which-sign. Above: total pressure of two mixtures, with the straight line of Raoult. Below: three boxes. A thick bar between two molecules stands for a strong attraction and a thin one for a weak attraction.
:::

::: exercise exr:mix-one-number-two-curves {level=2 kind=derivation}
In a certain mixture the measured values follow $\ln\gamma_\mathrm{A} = \Omega\,(1 - x_\mathrm{A})^2/(RT)$. Use @eq:mix-duhem-gamma to find $\ln\gamma_\mathrm{B}$ as a function of $x_\mathrm{B}$. Then show that Henry's constant of B is $p_\mathrm{B}^*\,e^{\Omega/(RT)}$. Test the last formula with $\Omega = 4.09$ kJ/mol and with the constants that @lab:mix-zawidzki finds. What do you conclude about the model?
:::

::: exercise exr:mix-two-valleys {level=2 kind=computation}
A pair of liquids follows @mod:mix-regular. The two layers have the compositions $x$ and $1 - x$, where @eq:mix-first-slope is zero. (a) Show that $\Omega/(RT) = \ln\frac{1-x}{x}/(1 - 2x)$. (b) Compute $\Omega/(RT)$ for $x$ = 0.02, 0.07, 0.15, 0.25, 0.35 and 0.45. (c) With $\Omega = 6.0$ kJ/mol, turn each value into a temperature and draw the region of two layers. (d) You mix the two half and half at 0 °C. What are the layers?
:::

::: exercise exr:mix-a-paper {level=2 kind=judge}
A made-up abstract: "We measured the vapour over mixtures of the liquids A and B at 298 K. At $x_\mathrm{A} = 0.50$ both activity coefficients are 0.80, counted from the pure liquids. The strong interaction of the unlike molecules leads to a hump in the Gibbs energy of mixing, and the mixture parts into two layers below 310 K." Compute $G_\mathrm{m}^\mathrm{E}$ and, with the one-number rule, $\Omega/(RT)$. Which sentence cannot be true together with the numbers? Say which single measurement you would ask the authors for.
:::

## Take your time {#sec:mix-take-your-time}

::: exercise exr:mix-two-paths {level=3 kind=derivation}
**Two paths.** Find the coefficient of acetone at $x_\mathrm{A} = 0.4934$ in two ways that share as little as possible.

*Path 1.* From the pressure of acetone in the table of @sec:mix-eleven-rows.

*Path 2.* Do not look at the acetone column. Compute $\ln\gamma_\mathrm{A}$ of chloroform for all rows up to 0.4934, and use $K_\mathrm{H} = 148$ mmHg for the start at $x_\mathrm{A} = 0$. Then @eq:mix-duhem-gamma gives $\ln\gamma_\mathrm{B}$ as an area. Add it up with trapezoids.

How far apart are the two results, and which path do you trust more?
:::

::: hint
Solve the equation for $\mathrm{d}\ln\gamma_\mathrm{B}$. Its factor is $x_\mathrm{A}/x_\mathrm{B}$. Take the mean of this factor over each step and multiply it by the change of $\ln\gamma_\mathrm{A}$. In pure acetone $\ln\gamma_\mathrm{B}$ is zero.
:::

::: exercise exr:mix-azeotrope {level=3 kind=derivation}
Show that a mixture of two liquids has a highest or a lowest total pressure exactly where $x_\mathrm{A} = y_\mathrm{A}$. Start from @eq:mix-duhem-pressures, and take the vapour as ideal.
:::

::: hint
Write $p_\mathrm{A} = y_\mathrm{A}\,p$ and $p_\mathrm{B} = (1 - y_\mathrm{A})\,p$, take the logarithms and put them in. Collect the terms with $\mathrm{d}\ln p$ on one side.
:::

::: exercise exr:mix-diver {level=3 kind=context}
This is a sum on paper about a cup of water and not a rule for a dive. At a depth of 30 m the pressure is 4 bar, and air is 78 % nitrogen. For nitrogen in water $k$ is 0.00065 mol/(kg bar) at 25 °C, and with the temperature it changes by the factor $\exp[1300\,\mathrm{K}\,(1/T - 1/298.15\,\mathrm{K})]$. (a) How much nitrogen does 1 kg of water hold at 37 °C, at the surface and at 30 m, when it had time to come into balance? (b) How many millilitres of gas is the difference, at 37 °C and 1 bar? (c) @fig:mix-diver shows the line. Why is it straight, and what happens in the water when somebody takes the pressure away fast? Name one thing in a body that this sum leaves out.
:::

::: hint
First correct $k$ to 310.15 K. The pressure of nitrogen is 0.78 times the total pressure. For (c) think of the bottle in @sec:mix-bottle-account.
:::

::: figure fig:mix-diver {fig=p3-10-diver width=0.8}
For @exr:mix-diver. The most nitrogen that 1 kg of water at 37 °C holds, against the depth. Computed for water. A body is not water alone.
:::

::: exercise exr:mix-vapour-to-excess {level=3 kind=data views=true}
@fig:mix-problem-vapour-to-excess has the two parts of the pressure over mixtures of a pair Q and R at 300 K, and an empty paper beside it. (a) Read both parts at $x_\mathrm{Q}$ = 0.25, 0.50 and 0.75 and compute $G_\mathrm{m}^\mathrm{E}$. (b) Draw the three points on the paper and a curve through them. (c) Does one $\Omega$ fit all three? (d) Say in one sentence what the molecules do. (e) Will the pair part into two layers when it is cooled to 250 K, if $\Omega$ stays the same?
:::

::: hint
Read the pressures of the pure liquids at the two edges first. For (e) compare $\Omega$ with $2RT$ at 250 K.
:::

::: figure fig:mix-problem-vapour-to-excess {fig=p3-10-problem-vapour-to-excess width=1}
For @exr:mix-vapour-to-excess. Left: the parts of the pressure at 300 K, for an invented pair. Right: paper for the result.
:::

::: exercise exr:mix-regular {level=3 kind=derivation}
Start from $G_\mathrm{m}^\mathrm{E} = \Omega\,x_\mathrm{A}x_\mathrm{B}$ and find $\ln\gamma_\mathrm{A}$ and $\ln\gamma_\mathrm{B}$. The excess for any amounts is $G^\mathrm{E} = \Omega\,n_\mathrm{A}n_\mathrm{B}/(n_\mathrm{A} + n_\mathrm{B})$, and $RT\ln\gamma_\mathrm{A}$ is its slope when a little A is added and $n_\mathrm{B}$ is kept. Check your result with @eq:mix-duhem-gamma. Then use it to say how a coefficient behaves near $x_\mathrm{A} = 1$: does the curve arrive at 1 with a slope or flat? Which law of this chapter follows from the answer?
:::

::: hint
Use the rule for the slope of a quotient. For the second part look at the square in your result.
:::
