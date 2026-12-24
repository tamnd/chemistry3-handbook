---
title: Why a valley
---

In @fig:ext-slope-along-the-road the ground fell, reached a lowest point and rose again. Is that a property of this reaction, or must it be so? If it must, then no reaction in a gas ever goes to its end. That is a strong claim, and we should see where it comes from.

## A line and a sagging rope {#sec:ext-valley}

Take the smallest case. A substance A turns into B and back, and both are ideal gases. They may be two shapes of one molecule. One mole of A is in a cylinder at 25 °C and 1 bar. After some reaction the share $x$ has become B, so the cylinder holds $(1-x)$ mol of A and $x$ mol of B. The total stays at 1 mol, so $x$ is also the mole fraction of B.

::: derivation der:ext-valley (A straight line and the mixing curve) {lean="none: the plain sum with the potentials of two ideal gases"}
*Step 1.* The Gibbs energy of a mixture is the sum of the amounts times their prices, @eq:pot-sum. For one mole in all,
$$ G_\mathrm{sys}/n = (1-x)\,\mu_\mathrm{A} + x\,\mu_\mathrm{B}. $$

*Step 2.* The total pressure is 1 bar. So the partial pressures are $(1-x)$ and $x$ bar, and @eq:pot-gas-in-mixture gives
$$ \mu_\mathrm{A} = \mu^\circ_\mathrm{A} + RT\ln(1-x), \qquad \mu_\mathrm{B} = \mu^\circ_\mathrm{B} + RT\ln x. $$

*Step 3.* Put them in, and collect the terms without a logarithm:
$$ G_\mathrm{sys}/n = \mu^\circ_\mathrm{A} + x\,(\mu^\circ_\mathrm{B} - \mu^\circ_\mathrm{A}) + RT\,\bigl[x\ln x + (1-x)\ln(1-x)\bigr]. $$

*Step 4.* The bracket in the middle is the price of pure B minus that of pure A, both at 1 bar. This is $\Delta G^\circ$ of the reaction. Count from pure A, which means that we take $\mu^\circ_\mathrm{A}$ off:
$$ G_\mathrm{sys}/n - \mu^\circ_\mathrm{A} = x\,\Delta G^\circ + RT\,\bigl[x\ln x + (1-x)\ln(1-x)\bigr]. $$ {#eq:ext-valley}
:::

Two terms, two pictures. The first is a straight line from zero to $\Delta G^\circ$. It would be the whole story if A and B were kept in two boxes, each at 1 bar. The second is the mixing curve of @eq:pot-mixing. It does not know which reaction runs, and it is the same for each pair of ideal gases at this temperature. It hangs between its two ends like a slack rope, lowest in the middle, at $-RT\ln 2 = \qty{-1.72}{kJ/mol}$.

Add a rope to a line, and you get a tilted rope. @fig:ext-valley-from-mixing lets you tilt it.

::: figure fig:ext-valley-from-mixing {fig=p3-12-valley-from-mixing width=1 interactive=valley-from-mixing}
The Gibbs energy of one mole of A and B at 25 °C and 1 bar. The straight line is for the gases in two boxes, the thin curve is the gain by mixing, and the thick curve is the sum. The dot is the lowest point. $\Delta G^\circ$ moves it to one side.
:::

Now the question of the opening page has its answer. For $\Delta G^\circ = 0$ the line is flat, only the rope is left, and it is lowest in the middle. Half of A has become B. Without any push from $\Delta G^\circ$ the reaction still runs, because a mixture is lower than a pure substance.

::: example ex:ext-uphill (An uphill reaction that happens)
<!-- chb:allow N007 the energy is given in the question, and it belongs to no reaction of a table -->
The system is one mole of pure A in a cylinder at 25 °C and 1 bar. A turns into B, and $\Delta G^\circ = \qty{+5.00}{kJ/mol}$. How far does it go, and how much does $G$ fall?

At the lowest point the slope is zero, so the prices of A and B are equal there:
$$ \mu^\circ_\mathrm{A} + RT\ln(1-x) = \mu^\circ_\mathrm{B} + RT\ln x. $$
Bring the logarithms to one side:
<!-- chb:allow N007 the energy is given in the question, and it belongs to no reaction of a table -->
$$ \ln\frac{x}{1-x} = -\frac{\Delta G^\circ}{RT} = -\frac{\qty{5.00}{}}{\qty{2.479}{}} = -\qty{2.017}{}, \qquad \frac{x}{1-x} = \qty{0.133}{}. $$
Then $x = 0.133/1.133 = 0.117$. So 11.7 percent of A turns into B, uphill by the table and downhill in the cylinder.

How far down? The line term is $0.117 \times 5.00 = \qty{+0.59}{kJ}$. The rope term is
$$ \qty{2.479}{} \times (\qty{0.117}{}\ln \qty{0.117}{} + \qty{0.883}{}\ln \qty{0.883}{}) = \qty{-0.90}{kJ}. $$
The sum is −0.31 kJ. Mixing pays 0.90 and the uphill line takes 0.59.

*Second way.* Test the neighbours. At $x = 0.10$ @eq:ext-valley gives $0.500 - 0.806 = \qty{-0.306}{kJ}$, and at $x = 0.20$ it gives $1.000 - 1.240 = \qty{-0.240}{kJ}$. Both are higher than −0.310 kJ, so the lowest point is between 0 and 0.20 and near 0.12.
:::

@fig:ext-without-mixing shows the same reaction for two worlds, one with mixing and one without.

::: figure fig:ext-without-mixing {fig=p3-12-without-mixing-no-valley width=1}
The reaction of @ex:ext-uphill. On the left A and B stay in two boxes, and the lowest point is the start: nothing happens. On the right they mix, and the lowest point is inside.
:::

## Why the ends are steep {#sec:ext-steep-ends}

How large may $\Delta G^\circ$ be before the reaction does nothing? Look at the slope of @eq:ext-valley near the left end. It is
$$ \Delta G = \Delta G^\circ + RT\ln\frac{x}{1-x}, $$ {#eq:ext-slope-ab}
and here the logarithm has no lower limit. When one molecule in a million is B, it is already −13.8, and the slope is $5.00 - 34.2 = \qty{-29.2}{kJ/mol}$. When one in $10^{12}$ is B, it is −63.5 kJ/mol. At $x = 0$ it is minus infinity.

So the curve starts straight down at the left end, however high the right end lies. Take $\Delta G^\circ = \qty{+100}{kJ/mol}$, which is hopeless by all common sense. The lowest point is at $x = 3 \times 10^{-18}$. In one mole this is nearly two million molecules of B. No instrument might ever find them, but the lowest point is not at zero (@fig:ext-steep-ends).

::: figure fig:ext-steep-ends {fig=p3-12-steep-ends width=1}
The left end of the road under a magnifying glass, for four values of $\Delta G^\circ$ at 25 °C. The scale of the share goes in factors of ten. Each curve falls first and rises later. The heights are not to one scale: each curve is stretched until its lowest point lies as low as the others.
:::

The right end is a mirror. The last molecules of A are as reluctant to vanish as the first of B are quick to appear, and a reaction with $\Delta G^\circ = \qty{-100}{kJ/mol}$ leaves a trace of A. In a gas or a solution, "complete" means "too little left to matter".

Why is the first molecule so cheap? Remember what the logarithm counts. A molecule of B among many of A can be in as many places as there are. The first one has the whole cylinder. The table says that this molecule costs energy, and the empty room pays for it.

## One lowest point and no other {#sec:ext-one-minimum}

Between two valleys there can be a hill. A ball in the higher valley stays there, although a lower place exists. Could a gas mixture get caught like this?

::: derivation der:ext-one-minimum (There is one lowest point)
*Step 1.* Take the slope, @eq:ext-slope-ab, and find how it changes with $x$. $\Delta G^\circ$ is a constant at this temperature. The derivative of $\ln x$ is $1/x$, and that of $-\ln(1-x)$ is $+1/(1-x)$:
$$ \frac{\mathrm{d}\,\Delta G}{\mathrm{d}x} = RT\left(\frac{1}{x} + \frac{1}{1-x}\right). $$

*Step 2.* Write both fractions over $x(1-x)$. The numerators add up to $(1-x) + x = 1$:
$$ \frac{\mathrm{d}\,\Delta G}{\mathrm{d}x} = \frac{RT}{x\,(1-x)}. $$ {#eq:ext-curvature}

*Step 3.* For each $x$ between 0 and 1 all three factors are positive. So the slope climbs all the way from left to right.

*Step 4.* At the left end the slope is minus infinity and at the right end plus infinity, and it has no jumps between. So it passes through zero at some place. Because it only climbs, it cannot come back and pass through zero again. There is one point with $\Delta G = 0$. To its left $G_\mathrm{sys}$ falls, and to its right it rises. It is the lowest point of the whole road.
:::

::: lean der:ext-one-minimum
**A computer checked this.** Lean checked it for every $\Delta G^\circ$ and each temperature above zero. The lowest point lies at $x = K/(1 + K)$ with $K = \mathrm{e}^{-\Delta G^\circ/(RT)}$, never at an end, and every other share lies higher. The formula for the chemical potential of an ideal gas went in as it is.
:::

@fig:ext-one-bottom-only sets this curve beside one with a hill.

::: figure fig:ext-one-bottom-only {fig=p3-12-one-bottom-only width=1}
Left, a curve that bends upwards everywhere: a ball comes to one place from both sides. Right, a curve that no reaction in an ideal gas can have.
:::

$\Delta G^\circ$ dropped out in step 1. It tilts the curve and never changes how strongly it bends. We did this for A and B, but the result holds for each reaction of ideal gases, at constant pressure too. The proof for four substances is a little longer, and it is @exr:ext-one-lowest-point.

So a gas mixture has no higher valley to be caught in. If it stays in a wrong place, then only because it is stuck (@sec:ext-stuck).

## The valley in kilojoule {#sec:ext-depth}

Go back to $\ce{CO}$ and steam. How much does the account fall, and who pays?

::: example ex:ext-water-gas (One mole of each at 1000 K)
<!-- chb:allow N007 the values are those of the JANAF tables at 1000 K, printed in the chapter -->
The system is the cylinder of @sec:ext-road: one mole of $\ce{CO}$ and one mole of steam at 1000 K and 1 bar. From the table, $\Delta G^\circ = -395.886 + 0 + 200.275 + 192.590 = \qty{-3.02}{kJ/mol}$. Where is the lowest point, and how far does it lie below the unmixed gases?

Let the share $x$ of both have reacted. The amounts are $1-x$, $1-x$, $x$ and $x$ mol, 2 mol together. The partial pressures are $(1-x)/2$ and $x/2$ bar. The prices of both sides are equal when
<!-- chb:allow N007 the values are those of the JANAF tables at 1000 K, printed in the chapter -->
$$ \Delta G^\circ + 2RT\ln\frac{x/2}{(1-x)/2} = 0, \qquad \ln\frac{x}{1-x} = \frac{\qty{3.02}{}}{2 \times \qty{8.314}{}} = \qty{0.182}{}. $$
Then $x/(1-x) = 1.199$ and $x = 0.545$. So 54.5 percent of the $\ce{CO}$ reacts.

Now the depth, counted from the unmixed $\ce{CO}$ and steam, each at 1 bar. The line term is $0.545 \times (-3.02) = \qty{-1.65}{kJ}$. The rope term has the four logarithms,
$$ 2 \times \qty{8.314}{} \times \bigl(\qty{0.455}{}\ln \qty{0.227}{} + \qty{0.545}{}\ln \qty{0.273}{}\bigr) = \qty{-22.98}{kJ}. $$
Together −24.6 kJ. Only 1.65 of it comes from $\Delta G^\circ$.

*Second way.* At the lowest point both sides cost the same, −417.5 kJ/mol, and there is one mole of pairs in the cylinder, either kind. So $G_\mathrm{sys} = \qty{-417.5}{kJ}$. The unmixed start has −392.9 kJ. The difference is −24.6 kJ.
:::

A good part of this fall has nothing to do with the reaction. $\ce{CO}$ and steam mix before they react, and that gives 11.5 kJ. The reaction brings the other 13.1 kJ, as @fig:ext-depth-of-the-valley shows.

::: figure fig:ext-depth-of-the-valley {fig=p3-12-depth-of-the-valley width=1}
The cylinder with $\ce{CO}$ and steam at 1000 K, in kilojoule from the unmixed gases. First the gases mix, then they react to the lowest point.
:::

## No rope, no valley {#sec:ext-no-valley}

Hot limestone falls apart into lime and carbon dioxide (Volume P2, Chapter 4):
$$ \ce{CaCO3(s) <=> CaO(s) + CO2(g)}. $$
Let the stone lie under a piston in pure $\ce{CO2}$ that is held at 1 bar. The two solids do not mix. Each has the price of the pure solid, also when only a crumb of it is left. The gas is pure and stays at 1 bar, so its price is fixed too. Then $\Delta G$ is the same number on the whole road, and $G_\mathrm{sys}$ is a straight line (@fig:ext-solids-no-valley).

::: figure fig:ext-solids-no-valley {fig=p3-12-solids-have-no-valley width=1}
Limestone under pure $\ce{CO2}$ at 1 bar, at three temperatures. The line falls, lies level or climbs, and it has no lowest point inside. Computed with the values of P2, $\Delta H^\circ = \qty{178.3}{kJ/mol}$ and $\Delta S^\circ = \qty{160.6}{J/(K mol)}$, taken as constant.
:::

A line has its lowest point at one end. At 1000 K, $\Delta G = \qty{+17.7}{kJ/mol}$ and no crumb turns. At 1200 K it is −14.4 kJ/mol, and the last crumb turns. Between them, near 1110 K, the line lies level, and there each mixture of stone and lime can stay as it is.

So the shape of the road decides. Where substances mix, there is a valley and a balance inside it. Where nothing mixes, it is all or nothing.

::: check chk:why-a-valley
1. @fig:ext-check-bottom shows the curve for a reaction A ⇌ B at 25 °C. Where does it stop? Is $\Delta G^\circ$ positive or negative, and how do you see its value?
2. Two reactions A ⇌ B have $\Delta G^\circ$ of +3 and −3 kJ/mol. How do their lowest points lie to each other?
3. Can the mixing curve ever make a reaction with a negative $\Delta G^\circ$ stop before the middle, for A ⇌ B?
4. Ice at −5 °C and 1 bar turns into liquid water or it does not. Has this road a valley? Why?
:::

::: figure fig:ext-check-bottom {fig=p3-12-check-bottom width=0.85}
For question 1. The Gibbs energy of one mole of A and B at 25 °C and 1 bar, counted from pure A.
:::
