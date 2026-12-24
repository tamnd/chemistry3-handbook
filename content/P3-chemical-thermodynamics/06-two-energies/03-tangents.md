---
title: Tangents
---

## A curve that knows everything {#sec:gib-u-of-s}

Two new letters, $A$ and $G$, and the old ones $U$ and $H$ are still there. Do we need four energies? This section shows that they are four views of one thing. A pencil and a ruler are enough to go from one to the next.

Take one mole of argon in a rigid flask. There is no work, so every bit of energy comes in as heat, and on a slow path $\mathrm{d}U = T\,\mathrm{d}S$. Warm the flask from 100 K upward, count the entropy from there, and draw the energy against the entropy. @fig:gib-u-of-s shows the curve. Its slope at a point is

$$ \frac{\mathrm{d}U}{\mathrm{d}S} = T. $$ {#eq:gib-slope-is-t}

This is a strange sentence at first. The curve has no temperature on its axes, and still each point has one. It is the steepness. A steep place is a hot place: there much energy comes with little entropy. The curve bends upward all the way, because a warmer flask is a flask with more energy.

::: figure fig:gib-u-of-s {fig=p3-06-u-of-s width=1}
The energy of one mole of argon in a rigid flask against its entropy, counted from 100 K. The tangent at one point has the slope 300 J for 1 J/K. This is the temperature there.
:::

For argon the curve has a formula. The heat capacity is $\tfrac32R = 12.47$ J/K, so $U = 12.47\,T$ and $S = 12.47\ln(T/\qty{100}{K})$. At 300 K this gives $U = 3742$ J and $S = 13.70$ J/K.

## The foot of the tangent {#sec:gib-foot}

Lay a ruler along the curve at 300 K and follow it to the left, down to the axis where $S$ is zero. Where does it hit? It goes down by 300 J for each J/K, and it has 13.70 J/K to go:

$$ 3742 - 300\times\qty{13.70}{} = \qty{-368}{J}. $$ {#eq:gib-foot}

With more digits it is −369 J. The height of the foot is $U - TS$. This is $A$. The Helmholtz energy is not a new substance in the flask. It is the place where a ruler hits the axis. @fig:gib-tangent-legendre has the points and their feet.

::: figure fig:gib-tangent-legendre {fig=p3-06-tangent-legendre width=1 interactive=tangent-legendre}
Two tangents of the same curve. The slope of each is a temperature, and its foot is the Helmholtz energy at this temperature. The warmer the point, the lower the foot.
:::

| $T$, K | $U$, J | $S$, J/K | $A = U - TS$, J |
| ----: | ----: | ----: | ----: |
| 100 | 1247 | 0 | 1247 |
| 200 | 2494 | 8.64 | 765 |
| 300 | 3742 | 13.70 | −369 |
| 400 | 4989 | 17.29 | −1927 |
| 500 | 6236 | 20.07 | −3800 |

The table and the curve say the same. One lists heights for points, the other lists feet for slopes. Does anything get lost on the way from the curve to the feet? @fig:gib-curve-from-tangents gives the answer without a formula. Take the table, draw one line for each row, with the slope $T$ and the foot $A$, and forget the curve. The lines wrap around an empty shape, and its edge is the curve.

::: figure fig:gib-curve-from-tangents {fig=p3-06-curve-from-tangents width=0.85}
Nine lines, each with a slope $T$ and a foot $A$. Nobody drew the curve, and you can see it.
:::

To swap a quantity for the slope that belongs to it, and to keep the foot, is a **Legendre transform.** It works for each curve that bends to one side. Why do we want it? Because nobody can hold the entropy of a flask at a value of his choice. There is no instrument with a knob for $S$. But a bath holds $T$ with ease. The transform trades a variable that we cannot grip for one that we can.

A word of caution about the numbers. We counted $S$ from 100 K. With another starting point every foot moves by $T$ times a constant. So a value of $A$ at one temperature means nothing by itself. The difference of two states at the same temperature does mean something, and this is all that @eq:gib-both-fall and @eq:gib-most-work-a ask for.

## Four energies, one law {#sec:gib-four-energies}

Now let the volume move as well. On a slow path the heat is $T\,\mathrm{d}S$ and the work is $-p\,\mathrm{d}V$. Put both into the first law, and you have the two laws in one line: $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$. All in this line belongs to the state. So it holds between any two neighbouring states, whether the way between them was slow or not.

The other three follow. From $A = U - TS$ comes $\mathrm{d}A = \mathrm{d}U - T\,\mathrm{d}S - S\,\mathrm{d}T$, and the terms with $\mathrm{d}S$ cancel. In the same way $H = U + pV$ trades $V$ for $p$, and $G$ trades both.

::: law law:gib-fundamental (The four fundamental equations)
For a calm system of fixed composition that can do no other work than the push on its surroundings:
$$ \begin{aligned} \mathrm{d}U &= T\,\mathrm{d}S - p\,\mathrm{d}V, & \mathrm{d}H &= T\,\mathrm{d}S + V\,\mathrm{d}p, \\ \mathrm{d}A &= -S\,\mathrm{d}T - p\,\mathrm{d}V, & \mathrm{d}G &= -S\,\mathrm{d}T + V\,\mathrm{d}p. \end{aligned} $$ {#eq:gib-fundamental}
Each of them is a **fundamental equation**. It holds the same knowledge as the other three.
:::

::: lean law:gib-fundamental
**A computer checked this.** Lean checked what @fig:gib-curve-from-tangents shows, at constant volume. Take a curve $U(S)$ that bends upward and has one slope $T$ at each point. Give away the curve and keep only the numbers $A(T) = U - TS$, one for each of these slopes. Then the whole curve $U(S)$ comes back from them: at each $S$ it is the largest value of $A(T) + TS$. Lean did not check the four equations. The first one is physics, and the other three follow from it by the rule for the change of a product.
:::

Each energy has two variables of its own, the ones behind the $\mathrm{d}$. @fig:gib-four-energies lists them. The pair tells you two things: what you have to hold, and which energy decides when you hold it. Hold $T$ and $p$, and $G$ falls to its lowest value. Hold $T$ and $V$, and it is $A$. In a thermos bottle that is shut and rigid, $U$ and $V$ are held, and there the entropy decides and goes up.

::: figure fig:gib-four-energies {fig=p3-06-four-energies width=1}
The four energies, their own two variables, and the case for each.
:::

@fig:gib-which-energy puts the question to four vessels. You never choose an energy because you like its letter. The vessel has chosen it already.

::: figure fig:gib-which-energy {fig=p3-06-which-energy width=1 interactive=which-energy}
The walls choose the energy. Two questions are enough: does heat pass, and does the wall give way?
:::

## Slopes are instruments {#sec:gib-slopes}

Read @eq:gib-fundamental like a total change (@eq:var-total). What stands in front of a $\mathrm{d}$ is the slope of the energy with that variable while the other one is held.

::: law law:gib-slopes (The rule of the slope) {lean="none: it reads the slopes from the fundamental equations"}
$$ \left(\frac{\partial G}{\partial T}\right)_p = -S, \qquad \left(\frac{\partial G}{\partial p}\right)_T = V, \qquad \left(\frac{\partial A}{\partial T}\right)_V = -S, \qquad \left(\frac{\partial A}{\partial V}\right)_T = -p. $$ {#eq:gib-slopes}
:::

So whoever knows $G$ for all temperatures and pressures knows the entropy, the volume, and with them the enthalpy $G + TS$ and the energy too. @fig:gib-slopes-as-instruments has the list. This is why so many tables print $G$: the rest is a matter of slopes.

::: figure fig:gib-slopes-as-instruments {fig=p3-06-slopes-as-instruments width=1}
What a slope says. Each row names an energy, the handle that turns, the handle that is held, and the quantity that comes out.
:::

Willard Gibbs knew what such an equation is worth. In 1876 he wrote that a single equation of this kind gives "all its thermal, mechanical, and chemical properties", as long as the shape of the body does not matter [@gibbs1906, p. 86].

::: check chk:gib-tangents
1. In @fig:gib-check-foot-of-the-tangent a tangent is drawn at a point of a curve $U(S)$. Read the temperature and $A$.
2. Which of the two flasks in the figure is warmer?
3. A gas is shut in a rigid steel vessel in a bath. Which energy falls, and what stands still when it has arrived?
4. The curve of $G$ against $p$ has the slope $V$. Can this curve ever fall?
:::

::: figure fig:gib-check-foot-of-the-tangent {fig=p3-06-check-foot-of-the-tangent width=0.85}
Two points on a curve $U(S)$ and one tangent, for the check above.
:::
