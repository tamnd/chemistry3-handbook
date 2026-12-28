---
title: The curve bends
---

The first two doors are closed. What is still in the heap sits in corners and films, and only the air can take it. So you spread the wet solid out and weigh it now and then. For some hours the scale falls like a clock. Then, with nobody near it, it slows down. Nothing in the room has changed. What has changed in the heap?

## A wet surface knows only the air {#sec:scd-wet-surface}

As long as the surface is wet, the heap behaves like a puddle. Vapour leaves the wet skin and crosses the layer of still air above it. How fast this goes depends on the air: how dry it is, how warm it is, and how hard it blows. The heap below plays no part. It could be a hand deep or a finger deep.

Evaporation costs heat, and the surface gets it from the air. So the wet solid stays cool. It takes the wet-bulb temperature that you met in Chapter 5, like any other wet cloth.

There is a measurement that shows both. In 2018 a group in Algeria and France hung slices of potato in a stream of air of 51 °C and weighed them every half hour. The slices were 5, 10 and 15 mm thick [@boutelba2018]. In the first hour each of them lost about 0.8 kg of water on a square metre, the thick ones and the thin one. And after half an hour in air of 51 °C their surfaces had 25 or 26 °C. A potato is a hard case, because its skin does not stay wet for long: the drying slowed down a little within this hour, and much more after it. Wet sand or a wet towel keeps the first part for much longer.

So in this first part "which resistance?" has a clear answer: the air. More wind helps, warmer and drier air helps, and thinner slices do not make the surface dry any faster.

## Two parts of one curve {#sec:scd-two-parts}

::: definition def:scd-drying-curve (Drying curve) {lean="none: a definition"}
The **drying curve** of a solid shows its water content $X$ against the time, in air that stays the same. $X$ is the mass of water for each kilogram of *dry* solid. The slope of the curve gives the *drying speed* $w$, the mass of water that leaves one square metre in one hour.
:::

::: figure fig:scd-the-curve-bends {fig=t2-11-the-curve-bends width=1}
One drying, drawn twice. Above stands the water content against the time. Below stands the speed against the water content, and there time runs from the right to the left. Computed for @ex:scd-dryer.
:::

The upper picture of @fig:scd-the-curve-bends is what a scale tells you. It falls straight and then bends. The lower picture says it more sharply. The speed has a flat roof, and at one point the roof ends. To the left of this point the speed falls.

::: definition def:scd-critical-moisture (Critical moisture) {lean="none: a definition"}
The *critical moisture* $X_\mathrm{c}$ is the water content at which the speed begins to fall. Above it the air sets the speed. Below it the solid does.
:::

Now go back to the question at the start of the chapter. The sand lost 1 g in each hour, and after ten hours half of the water was gone. Most people say "after 20 hours". But that would need a surface that stays wet to the last drop. The surface dries first, the curve bends, and the end comes *long after* 20 hours.

::: figure fig:scd-front-goes-inside {fig=t2-11-front-goes-inside width=1}
A bed of sand in three moments, from the side. First thin threads of water reach the surface, and the air takes from them. Then the threads tear, and the wet front sinks. From there vapour has to climb through dry sand.
:::

What tears at the bend? In sand the fine ways between the grains suck water up from the wide ones, as a paper towel does. As long as these threads of water hold, the surface stays wet, although the sand below gets emptier. When the front is too deep, the threads tear (@fig:scd-front-goes-inside). In 2008 two groups in Zurich and Jerusalem dried columns with two kinds of sand. The speed dropped when the front was about 9 cm deep in the coarse sand and 14 cm deep in the fine one [@lehmann2008]. In fine sand the threads are thinner, so they can carry their water higher.

So the critical moisture is no constant of a solid. It depends on the grains, on the depth of the bed and on the wind. Each number for it is measured, for one case.

## From the inside to the skin {#sec:scd-from-inside}

A potato has no ways between grains. Its water sits in cells and has to walk to the skin by diffusion. Here you can draw the inside.

::: figure fig:scd-dry-a-slab {fig=t2-11-dry-a-slab width=1 interactive=scd-dry-a-slab}
The water inside a slab that dries on its upper side only. The skin dries first, and the middle knows nothing of it for a long time. A model with one diffusion coefficient. The number at each line is the time, counted in clocks. On screen you choose the time and the wind.
:::

The clock of Chapter 1 rules this second part: $t_L = L^2/2D$. Which distance? It is the thickness if the solid dries on one side, and *half* the thickness if it dries on both sides. Twice as thick a slice needs four times the time, and no wind in the world helps.

So the two parts ask for two different cures.

| | First part | Second part |
| --- | --- | --- |
| who holds back | the air above the skin | the way inside the solid |
| temperature of the solid | near the wet bulb, cool | climbs towards that of the air |
| what helps | wind, warm and dry air | thin slices, small grains, patience |
| twice the thickness needs | twice the time | four times the time |

The word "patience" is meant well. In the second part a hot wind does not bring the water out. It only heats the skin.

::: figure fig:scd-hard-skin {fig=t2-11-hard-skin width=0.9}
Too fast at the start. The skin has shrunk and closed, and the middle is still wet. On the right the same slice, dried slowly.
:::

And it can do harm (@fig:scd-hard-skin). When the outside of a slice or of a piece of wood dries much faster than its inside, it shrinks first. It tears, or it closes like a lid. Bread shows it well: the crust is dry and hard, and the middle is moist.

## The water that never leaves {#sec:scd-water-that-stays}

Leave a wet cloth on the line for a week. Is it dry then? It is as dry as the *air* allows. Cloth, wood and grain always hold some water, and they trade it with the air. When as much comes as goes, the solid has its *equilibrium moisture* $X^*$. The wetter the air, the larger it is.

::: figure fig:scd-water-that-stays {fig=t2-11-water-that-stays width=1}
What stays in a solid when it has waited long enough in air of 21 °C, against the relative humidity. The points for corn and wheat were measured, and the line for wood is a formula fitted to measurements [@wikipediaemc2026]. Table salt takes nothing until 75 percent, and then it takes so much water that it dissolves in it [@greenspan1977].
:::

Read @fig:scd-water-that-stays at 50 percent. Wood holds about 9 percent of its dry mass, and corn about 12 percent. In a rainy month with 80 percent wood holds 16 percent. The wood of a door takes this water, swells, and the door jams. Sand holds next to nothing, a fraction of a percent. So sand can get truly dry on your table, and a towel cannot.

This gives the drying curve its end. It does not run to zero. It runs to $X^*$, and nobody gets below it without other air.

## The time for a given dryness {#sec:scd-drying-time}

Now put both parts into one line. We need a rule for the second part, and we take the simplest one: the speed falls in a *straight line* from $w_0$ at $X_\mathrm{c}$ to zero at $X^*$. This is a model. For many beds of grains it is fair, and for thick slices it is rough.

::: theorem thm:scd-drying-time (The time of a drying) {lean="none: one straight part and one exponential"}
A dry mass $m_\mathrm{s}$ lies on the area $A$ and starts with $X_0 > X_\mathrm{c}$. The speed is $w_0$ down to $X_\mathrm{c}$. Then it falls in a straight line to zero at $X^*$. The time to reach $X$, with $X^* < X < X_\mathrm{c}$, is
$$ t = \frac{m_\mathrm{s}}{A\,w_0}\left[(X_0 - X_\mathrm{c}) + (X_\mathrm{c} - X^*)\ln\frac{X_\mathrm{c} - X^*}{X - X^*}\right] . $$ {#eq:scd-drying-time}
:::

::: proof
In the first part the water goes evenly. The mass $m_\mathrm{s}(X_0 - X_\mathrm{c})$ leaves with $A w_0$ in each hour, and this is the first term.

In the second part write $y = X - X^*$ for the water that can still leave. The speed is $w_0\,y/(X_\mathrm{c} - X^*)$. So
$$ -\frac{\mathrm dy}{\mathrm dt} = \frac{A\,w_0}{m_\mathrm{s}(X_\mathrm{c} - X^*)}\;y . $$
What leaves is always the same share of what is still there. This is the same equation as for a reaction of first order. Its solution is an exponential, and the time from $X_\mathrm{c} - X^*$ down to $X - X^*$ is the second term.
:::

::: example ex:scd-dryer (Nine kilograms, and then two)
*The question.* 20 kg of dry solid lie on a tray of 1 m² with $X_0 = 0.60$. The wet surface loses 1.5 kg of water in each hour. The critical moisture is 0.15 and the equilibrium moisture 0.02. How long does it take to get to 0.05? The numbers are our round numbers.

*First part,* from 0.60 to 0.15: 9.0 kg of water have to go, and that takes
$$ \frac{\qty{9.0}{kg}}{\qty{1.5}{kg/h}} = \qty{6.0}{h} . $$

*Second part,* from 0.15 to 0.05: 2.0 kg have to go. At full speed this would take 1.3 h. With the falling speed it is
$$ \frac{\qty{20}{kg}\times \qty{0.13}{}}{\qty{1.5}{kg/h}}\,\ln\frac{\qty{0.13}{}}{\qty{0.03}{}} = \qty{2.5}{h} . $$

*Which resistance?* At $X = 0.05$ the speed is 0.35 kg/h, a quarter of the first one. Three quarters of the resistance now sit in the solid.

*Look back.* From 0.05 down to 0.03 it is only 0.4 kg more, but it takes another 1.9 h. And 0.02 is never reached. Whoever asks for "completely dry" asks for an endless time.
:::

::: figure fig:scd-check-limits {fig=t2-11-check-limits width=0.9}
For question 2. Two solids, each dried twice, in weak and in strong wind.
:::

::: check chk:the-curve-bends
1. A tray loses 2 kg an hour for four hours and then less and less. What sets the speed in the first four hours, and what does afterwards?
2. In @fig:scd-check-limits the wind helps one solid and not the other. Which one needs patience?
3. Rice was dried in a dry month and is now stored in a wet one. What does its water content do?
4. Two slices of one potato dry on both sides. One is 4 mm thick and the other 8 mm. Which distance counts for each, and how do the times of the second part compare?
:::
