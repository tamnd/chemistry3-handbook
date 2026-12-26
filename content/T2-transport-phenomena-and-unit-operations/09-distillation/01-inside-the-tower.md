---
title: Inside the tower
---

You stand in front of the tower and want to know what it does. So open it in your mind from top to bottom, and follow the two streams that pass each other on every floor.

## Five parts {#sec:dst-five-parts}

::: figure fig:dst-tower-cut-open {fig=t2-09-tower-cut-open width=1}
A column cut open. Vapour (blue) goes up through the holes of each tray. Liquid (ochre) runs across the tray, over a small wall and down through a channel at the side. The red waves are heat: it goes in at the boiler and comes out at the condenser.
:::

Begin at the bottom of @fig:dst-tower-cut-open. The *boiler* heats the liquid and turns a part of it into vapour. The rest leaves as the bottom product. The vapour climbs. On its way it meets liquid on each *tray*, and it bubbles through it.

At the top the vapour is nearly pure A. In the *condenser* cold water takes its heat away, and it becomes liquid. A part of this liquid is the top product. The other part goes back onto the top tray: this is the reflux.

Somewhere in the middle the mixture comes in. This place is the *feed tray*. It cuts the tower into two halves with two different jobs.

::: definition def:dst-column-parts (The parts of a column) {lean="none: it names the parts of a machine"}
The **upper part** of a column is the part above the feed. It washes B out of the rising vapour. The **lower part** is the part below the feed. It boils A out of the falling liquid. The molar flows are $\dot n_\mathrm{F}$ for the feed, $\dot n_\mathrm{D}$ for the top product and $\dot n_\mathrm{B}$ for the bottom product. Their mole fractions of A are $x_\mathrm{F}$, $x_\mathrm{D}$ and $x_\mathrm{B}$.
:::

A is always the more volatile substance, as in Chapter 8. Here it is benzene.

*Why two halves?* Take the lower part away and feed the mixture into the boiler. Then the top may be pure, but the bottom product is as rich in A as the liquid in the boiler, and much of the A is lost with it. Take the upper part away and feed the mixture at the top. Then the bottom may be pure, but the vapour that leaves is only a bit richer than the feed. One half cleans the top, the other half cleans the bottom.

## How much of each? {#sec:dst-how-much}

Before you draw anything, make the balance round the whole tower. It needs no curve and no tray.

$$ \dot n_\mathrm{F} = \dot n_\mathrm{D} + \dot n_\mathrm{B}, \qquad \dot n_\mathrm{F}\,x_\mathrm{F} = \dot n_\mathrm{D}\,x_\mathrm{D} + \dot n_\mathrm{B}\,x_\mathrm{B} . $$ {#eq:dst-whole}

Two equations give the two products:
$$ \frac{\dot n_\mathrm{D}}{\dot n_\mathrm{F}} = \frac{x_\mathrm{F} - x_\mathrm{B}}{x_\mathrm{D} - x_\mathrm{B}} . $$ {#eq:dst-share}

**Our column.** All through the chapter we use one case, with our own round numbers. The feed is half benzene and half toluene. The top product shall have 95 percent of benzene and the bottom product 5 percent. And $\alpha = 2.5$ everywhere, which is a model for this pair (@sec:eqs-one-number). Then $\dot n_\mathrm{D}/\dot n_\mathrm{F} = 0.45/0.90 = 0.50$. Half of the feed leaves at the top and half at the bottom.

No number of trays changes this. *The balance says how much, and the trays say how pure.*

## Cold at the top, hot at the bottom {#sec:dst-cold-top}

Each floor holds a boiling liquid. But each liquid has another composition, and so another boiling point. Near the top it is nearly benzene and boils near 81 °C. In the boiler it is nearly toluene and boils near 109 °C. The temperature falls from the bottom to the top, although nobody cools the trays (@fig:dst-cold-top-hot-bottom).

::: figure fig:dst-cold-top-hot-bottom {fig=t2-09-cold-top-hot-bottom width=1}
Our column with twelve stages, computed for $R = 1.65$. On the left the share of benzene in the liquid on each stage, on the right the temperature at which this liquid boils at 1.013 bar. Stage 12 is the boiler, and the feed comes in on stage 6.
:::

Look at the shape. In the middle, near the feed, the composition changes slowly. Near both ends the temperature changes little, because there is hardly anything left to change. That is why people who run such a tower put a thermometer in the *middle* of each half, and not at the top. A thermometer at the top hardly moves while the product goes bad.

One number to compare: between stage 1 and stage 2 the temperature changes by 1.9 K, and between stage 8 and stage 9 by 3.3 K.

## Steady is not the same as equal {#sec:dst-steady}

After the start the tower comes to rest. The thermometers stand still. Each tray has the same composition today and tomorrow. This is a *steady state*.

It is not equilibrium. At equilibrium all floors would have the same temperature, and nothing would flow. Here the flows never stop. Heat goes in below and comes out above, all day long. If you turn off the heat, the vapour stops, the liquid falls down through the holes, and after some time all the floors are alike. What the heat has built is gone, although no tray has moved.

*The tower stays apart only as long as heat falls through it.* We come back to this in @sec:dst-the-bill.

::: figure fig:dst-check-label-the-tower {fig=t2-09-check-label-the-tower width=1}
For the questions. A column without names. The arrows are streams of matter or of heat.
:::

::: check chk:inside-the-tower
1. Name the streams 1 to 5 in @fig:dst-check-label-the-tower. Which of them carries heat only?
2. A feed of 200 mol each minute has 30 percent of A. The products shall have 90 and 10 percent. How much leaves at the top?
3. The feed comes in at the lowest tray of a tower. Which of the two products cannot be good, and why?
4. Two thermometers, one on the top tray and one five trays lower. The top product gets worse. Which one shows it first?
:::
