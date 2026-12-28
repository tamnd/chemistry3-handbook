---
title: Seats That Differ
---

Four witnesses said that the seats of the carbon are not alike. *What does a curve look like when some seats are better than others?*

## The best seats go first {#sec:sts-strong-first}

Look at a real surface from the side (@fig:sts-strong-first). On the flat part a molecule touches one wall. At a step it touches two. In a narrow hole it has walls all around. Each wall pulls. So the hold differs from place to place, and the molecules are choosy: at low pressure nearly all that stay sit in the best places.

::: figure fig:sts-strong-first {fig=p8-05-strong-seats-first width=1}
Three places on one solid. The more walls a molecule touches, the stronger it is held.
:::

Take the simplest case, two kinds of seats. Each kind follows Langmuir with its own $K$, and the uptakes add (@fig:sts-two-kinds):
$$ n = n_1\,\frac{K_1p}{1+K_1p} + n_2\,\frac{K_2p}{1+K_2p}. $$ {#eq:sts-two-kinds}

::: figure fig:sts-two-kinds {fig=p8-05-two-kinds-of-seats width=1}
A few strong seats and many weak ones, with invented numbers. The sum begins steep, bends early and then climbs for a long time.
:::

Compare the sum with the points of butane in @fig:sts-butane-points. The shape is the same: a steep start, an early bend and a long climb. So we put @eq:sts-two-kinds through the 45 points at 298 K. The smile is nearly gone, and $R^2$ is 0.999. And what are the seats? There are 7.7 mmol/g strong ones and 74 mmol/g weak ones. The second number is nonsense. One gram of carbon would hold 4.3 g of butane.

This is worth a pause. We added two free numbers, and the fit got better, as each fit does. But the points end at 2.2 bar, and there the weak seats are far from full. Nothing in the data says how many there are. *A better fit is not a better picture.*

## Many kinds of seats {#sec:sts-power}

Now think of not two kinds but a whole crowd, from good to bad. At each pressure some kind is just at its half. When you raise the pressure, the next kind has its turn. The uptake climbs and climbs and never finds an end. On paper with two log axes such a curve is often close to a straight line over a wide range.

::: definition def:sts-freundlich (The power law of Freundlich) {lean="none: a formula that describes data"}
The **Freundlich isotherm** describes the uptake by a power of the pressure,
$$ n = k_\mathrm{F}\,p^{b}, \qquad 0 < b < 1. $$ {#eq:sts-freundlich}
Here $p$ is the number of bars. $k_\mathrm{F}$ is the uptake at 1 bar, and $b$ is the slope on log axes.
:::

For butane at 298 K it gives $n = 11.6\,p^{0.35}$ with $R^2 = 0.998$, and up to 2 bar no point is more than 0.33 mmol/g away. The last four points climb above it, by up to 0.9. The typical distance is 0.24 mmol/g, and for Langmuir it was 1.0. So the power law is four times better, with the same number of free constants (@fig:sts-power).

::: figure fig:sts-power {fig=p8-05-power-law width=1}
Butane at 298 K on log axes, with the power law. The line is good over more than a factor of 40 in pressure. Below 0.03 bar the points fall away from it.
:::

Is the power law then *the* law? Look at its two ends. At high pressure it goes to infinity, and no gram of a solid holds an infinite amount. At low pressure its slope is $n/p = k_\mathrm{F}\,p^{b-1}$, and this becomes infinite too. But a nearly empty surface has no crowd. Each molecule there finds its seat for itself, so the uptake must go in proportion to $p$, with slope 1 on log axes. The points in @fig:sts-power do turn that way at the left end. (They are also the points with the largest error, so we do not lean on them.)

## A law and a fit {#sec:sts-law-or-fit}

What is the difference? Not the $R^2$. Ask what happens to the constants when you change something else.

| Question | A law | A fit |
| ----------------------------- | --------------------------- | --------------------------- |
| Do the constants stay when you take other points? | yes | no |
| Does a constant mean a thing that one can count or weigh in another way? | yes, seats or a heat | no |
| Do they change with the temperature in the way that theory says? | $n_\mathrm{m}$ stays, and $K$ follows the heat | somehow |
| May you go outside the measured range? | yes, until an assumption breaks | no |

A fit is not a bad thing. With $11.6\,p^{0.35}$ an engineer can compute the uptake at 0.7 bar to a few percent, and that may be all that is needed. It becomes a lie when somebody prints its constant with the name "number of seats".

## Weak hold or real bond {#sec:sts-weak-or-bond}

In @fig:sts-well there were two wells. They are so different that they have two names (@fig:sts-weak-or-bond). In *physisorption* the molecule stays whole and is held by the forces between molecules. In *chemisorption* electrons are shared, and a new bond joins the molecule or its pieces to the solid.

::: figure fig:sts-weak-or-bond {fig=p8-05-weak-hold-or-bond width=1}
Five questions that tell the two apart. In each row there are cases in between.
:::

The butane of this chapter is held weakly. It comes and goes, it gives not much more heat than condensing, and it takes each wall that it finds. The hydrogen atoms on the glass of the bulb are held by a bond. They fill one layer, and they stay until the glass is hot.

The two are often steps of one path. First a molecule lies in the shallow well. Then it climbs over the hill between the wells, breaks, and falls into the deep one. If the hill is high, a cold surface holds the gas weakly, and a warm one holds it by a bond. Then the amount can go *up* when it gets warmer. This does not break the rule of @sec:sts-always-warm. On the cold surface the gas was not yet at rest.

## From a seat to a rate {#sec:sts-to-rates}

Now back to P4. Many reactions of industry run on a solid. A molecule sits down, changes on its seat, and the product leaves (@fig:sts-to-rates). If the change is the slow step, then only those who sit can react, and the rate is $k\,\theta$.

::: figure fig:sts-to-rates {fig=p8-05-from-seats-to-rates width=1}
Three steps on a surface. The middle one is often the slow one.
:::

So the law of the seats is behind the strange orders of @sec:hel-tungsten. On a nearly empty surface the rate goes with $p$, and on a full one it does not care. With two gases @eq:sts-two-gases takes over. A gas that sits too well blocks the seats, and more of it makes the reaction slower. P4 has the rest.

::: check chk:sts-differ
1. In @eq:sts-two-kinds $n_1$ = 2 and $n_2$ = 8 mmol/g, $K_1$ = 50 and $K_2$ = 0.5 per bar. How much is held at 0.02 bar, and which part of it is on strong seats?
2. With $n = 11.6\,p^{0.35}$, how much more gas does the carbon hold when the pressure doubles?
3. A solid takes up a gas at 200 °C and gives it back in a vacuum at 200 °C only in part. The rest comes at 500 °C. Weak hold or bond?
:::
