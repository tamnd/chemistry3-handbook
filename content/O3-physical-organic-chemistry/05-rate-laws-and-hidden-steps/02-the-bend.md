---
title: The bend
---

Now B goes higher and higher, always in large excess over A. At first $k_\mathrm{obs}$ follows. Then it follows less, and in the end it does not follow at all.

::: figure fig:hid-from-one-to-zero {fig=o3-05-from-one-to-zero width=1 interactive=bend-slider}
Model. The constant of a run against the partner in excess, with its two straight ends. On the left the rate is proportional to B. On the right it does not know B any more.
:::

Think of the ticket window before you read on. What could be the clerk here? What could be the ten seconds? Something must be full.

## A pair that forms first {#sec:hid-pair}

Say that A and B first make a pair, and that this happens fast, in both directions. The pair then turns into the product, in a step of its own:
$$ \ce{A + B <=>[K] AB} \overset{k}{\longrightarrow} \mathrm{P}. $$ {#eq:hid-scheme}

*AB* is the clerk who is busy. With little B most A are free, and each new B finds an A. With much B nearly every A sits in a pair already. More B can do nothing for them. They need only time, and that time is $1/k$.

::: figure fig:hid-full-and-empty {fig=o3-05-full-and-empty width=1}
Twelve molecules of A at three concentrations of B, with $K$ = 20 L/mol. The number of pairs goes from two to six to ten. The B that are free are not drawn, because there are far too many.
:::

::: definition def:hid-saturation (Saturation) {lean="none: a definition, with nothing to prove"}
A rate shows *saturation* when it no longer grows with the concentration of a partner, because nearly all of the other partner is bound already. The highest value is the *ceiling*. The concentration that gives half of the ceiling is the *half point*. A rate law of this shape is called **saturation kinetics**.
:::

::: law law:hid-bend (The bend) {evidence=lab:hid-one-blind-hand lean="none: one balance and one division, derived in the text"}
If A and B form a pair in a fast balance with the constant $K$, and only the pair reacts, with the constant $k$, then
$$ k_\mathrm{obs} = \frac{kK[\mathrm{B}]}{1 + K[\mathrm{B}]}. $$ {#eq:hid-bend}
Here B is in large excess over A. The ceiling is $k$, and the half point is $1/K$.
:::

The way there is short, and you know it from the surface of a catalyst (@der:cat-saturation). Let $c$ be all of A, free or in pairs: $c = [\ce{A}] + [\ce{AB}]$. The fast balance says $[\ce{AB}] = K[\ce{A}][\ce{B}]$. So the share of A in pairs is
$$ \frac{[\ce{AB}]}{c} = \frac{K[\ce{B}]}{1 + K[\ce{B}]}. $$ {#eq:hid-share}

Only pairs react, so the rate is $k[\ce{AB}]$, and dividing by $c$ gives @eq:hid-bend. Look at the two ends. When $K[\ce{B}]$ is small beside 1, the law is $k_\mathrm{obs} = kK[\ce{B}]$, a line through zero. When it is large beside 1, the law is $k_\mathrm{obs} = k$. Both ends are drawn as thin lines in @fig:hid-from-one-to-zero, and they cross at the half point.

You have met this fraction before. A hot wire full of a gas has it (@eq:cat-saturation), and so has an enzyme (@law:hel-briggs-haldane). The letters change, and the clerk stays.

::: example ex:hid-half-point (Reading a model)
In a model $K = \qty{20}{L/mol}$ and $k = \qty{2.0}{s^{-1}}$. Where is the half point? How fast is the reaction at 0.10 mol/L of B?

*Solution.* The half point is $1/K = 0.050$ mol/L. There $k_\mathrm{obs}$ is 1.0 per second. At 0.10 mol/L, $K[\ce{B}] = 2.0$, so the share in pairs is $2.0/3.0 = 67$ %, and $k_\mathrm{obs} = \qty{1.3}{s^{-1}}$.

*Look back.* You doubled B from the half point and went from 50 to 67 %, not to 100 %. To reach 90 % you need nine times the half point, 0.45 mol/L. The ceiling is far away, and most people stop too early.
:::

## Reading the two constants {#sec:hid-reading}

::: figure fig:hid-half-point-reading {fig=o3-05-half-point-reading width=1}
Model. First find the ceiling. Then go down to half of it, then across to the curve, and then down to the axis.
:::

@fig:hid-half-point-reading has the way in four steps. The first step is the weak one, because the ceiling lies where you have no points. If your largest B is the half point itself, you have seen half of the curve, and any ceiling fits nearly as well as the next. A good set of runs has points from a fifth of the half point to five times the half point. At the lower end 17 % of A is in pairs, and at the upper end 83 %.

::: example ex:hid-two-points (Is it already bending?)
B goes from 0.005 to 0.010 mol/L, with $K$ = 20 L/mol. A reaction of order one in B would go twice as fast. How much faster does this one go?

*Solution.* The shares are $0.10/1.10 = 0.0909$ and $0.20/1.20 = 0.1667$. Their ratio is 1.83, so it is 8 % less than twice.

*Look back.* If your rate constants are good to 5 %, you will hardly see that. A straight line in the first tenth of the curve is no evidence against a pair. It says that $K[\ce{B}]$ was small.
:::

How can the order be 1 here and 0 there? The order at a point is the slope of $\ln k_\mathrm{obs}$ against $\ln[\ce{B}]$. For @eq:hid-bend it is
$$ n = \frac{1}{1 + K[\mathrm{B}]}, $$ {#eq:hid-order}
and that is the share of A which is still free. Volume P4 found the same for a hot wire: the order is the share of the empty places (@sec:fad-empty-places). At the half point it is one half. No molecule reacts "with one half of a B". Half of the A are waiting for a B, and the others are waiting for time.

::: figure fig:hid-order-along-the-bend {fig=o3-05-order-along-the-bend width=1}
The order in B along the bend, for the model with $K$ = 20 L/mol. It falls from 1 to 0, and it is a whole number nowhere between them.
:::

## A low valley before the high pass {#sec:hid-valley}

::: figure fig:hid-hidden-valley {fig=o3-05-hidden-valley width=1}
The energy along the way, drawn by eye and not measured. The pair lies in a shallow valley. From there the way back is easier than the way on.
:::

In @fig:hid-hidden-valley the pair has its own valley. The pass back to A and B is much lower than the pass on to P. So the pair forms and falls apart many times before it once goes on, and that is why we may speak of a balance. With much B in the flask, the molecules wait in the valley and no longer on the left side. The climb begins at another place.

What if the two passes are of equal height? Then the balance is not fast enough, and $K$ in @eq:hid-bend is replaced by $k_1/(k_{-1} + k)$, the constant of the steady state. The curve has the same shape. So a half point from a rate is a binding constant only if $k$ is small beside $k_{-1}$. This is the story of the three pairs of people who found one curve (@sec:hel-three-stories).

## Straighten it with care {#sec:hid-straighten}

A bend is hard to judge by eye. For a hundred years people have turned it into a line. Take the reciprocal of both sides of @eq:hid-bend:
$$ \frac{1}{k_\mathrm{obs}} = \frac{1}{k} + \frac{1}{kK}\cdot\frac{1}{[\ce{B}]}. $$ {#eq:hid-reciprocal}

The intercept is $1/k$, and the slope divided by the intercept gives $1/K$. It looks like a gift. Let us try it on a reaction that people have measured. An enzyme of a bacterium opens a ring in a yellow dye. The enzyme is A, the dye is B, and B is in enormous excess. Eighteen runs with five amounts of dye are open to everybody [@frere2023], and Volume P4 works with them. We took the first nine seconds of each run.

::: figure fig:hid-straightened {fig=o3-05-straightened-with-care width=1}
First rates of an enzyme with five amounts of dye, from open data [@frere2023]. The bars show the scatter of equal runs. Left: as they are, with the curve that fits best. Right: the reciprocals with their line. The bar of the smallest amount has become the longest of all.
:::

| Fit | Ceiling, µmol/(L min) | Half point, µmol/L |
| --- | --- | --- |
| the curve through the rates | 34.1 | 32.5 |
| the line through the reciprocals | 35.4 | 34.9 |
| the curve, with the first rate 10 % too low | 35.8 | 36.5 |
| the line, with the first rate 10 % too low | 42.2 | 48.9 |

In the first two rows both ways agree within a few percent, and the paper has $31 \pm 3$ µmol/L for the half point, from whole runs. Now make one mistake of 10 %, in the smallest rate only. The half point of the curve moves by 12 %. The half point of the line moves by 40 %. Why? The reciprocal of the smallest rate is the largest number in the picture, and it sits at the far end, where it can turn the line like a lever.

So draw the reciprocals if you like, to *see* whether they lie on a line. But take the constants from a fit of the curve itself. A computer does it at once, and the problems show how to do it by hand.

::: check chk:the-bend
1. A reaction has the ceiling 0.60 per second and the half point 0.020 mol/L. What is $k_\mathrm{obs}$ at 0.020, at 0.060 and at 0.18 mol/L of B?
2. Read the ceiling and the half point from @fig:hid-check-read. Which of the two do you trust less?
3. A friend has five points between 0.001 and 0.004 mol/L of B and a straight line without a fault. "So there is no pair," says the friend. What do you answer, if $K$ could be 20 L/mol?
4. Why can a ceiling not come from a reaction with *little* A?
:::

::: figure fig:hid-check-read {fig=o3-05-check-read-the-bend width=1}
For check question 2. Model, with an error bar on each point.
:::
