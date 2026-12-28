---
title: The last steady point
---

The curve and the line of the last section belonged to one mixture with one set of numbers. Each other mixture has its own curve, and each vessel its own line. Does somebody have to draw them all? No. With the right ruler all these graphs become one.

## A ruler for the rise {#sec:rwy-a-ruler}

How many degrees make a reaction 2.7 times faster? The law of Arrhenius answers it. Go from the temperature $T_0$ of the wall to $T$. The rate constant grows by the factor
$$ \frac{k(T)}{k(T_0)} = \exp\!\left[\frac{E_\mathrm{a}}{R}\left(\frac{1}{T_0} - \frac{1}{T}\right)\right] = \exp\!\left[\frac{E_\mathrm{a}\,(T - T_0)}{R\,T_0\,T}\right] . $$
We care for rises that are small against $T_0$ itself: ten degrees against 300. So we write $T_0$ in place of the $T$ in the denominator. Then the exponent is the rise, divided by a fixed number of degrees.

This number is a **step**. Call it $\Delta T_e$, and count the rise in steps with the sign $\theta$ (theta):
$$ \Delta T_e = \frac{RT_0^2}{E_\mathrm{a}} , \qquad \theta = \frac{T - T_0}{\Delta T_e} , \qquad \frac{k(T)}{k(T_0)} \approx e^{\theta} . $$ {#eq:rwy-step}
After one step the reaction runs $e$ = 2.72 times as fast, after two steps 7.4 times, after three 20 times.

::: example ex:rwy-the-step (How long is a step?)
*The question.* How many degrees are one step for a barrier of 80 kJ/mol and a wall at 300 K?

*The sum.* $\Delta T_e = 8.314\times300^2/80\,000 = \qty{9.35}{K}$.

*Look back.* This is the "about ten degrees" of the last section. At a barrier of 50 kJ/mol a step is 15 K, and at 120 kJ/mol it is 6.2 K. A higher barrier makes the step shorter. All of them are small numbers. No common reaction gives you a hundred degrees of patience.
:::

Section 11.4 uses the same ruler for a hot place in a tube with grains (@eq:bds-yardstick).

## One number for a vessel {#sec:rwy-one-number}

Now write down the balance once more, with the ruler. Let $q_0$ be the heat that each litre makes at the temperature of the wall. Let $a$ be the heat that the wall takes from each litre for each degree. The two heats are equal when
$$ q_0\,e^{\theta} = a\,\Delta T_e\,\theta . $$ {#eq:rwy-balance}
On the left stands the curve, on the right the line. Three numbers belong to the mixture and the vessel: $q_0$, $a$ and $\Delta T_e$. They always come together. So give their combination one name.

::: definition def:rwy-semenov-number (Semenov number) {lean="none: a definition"}
The **Semenov number** $\psi$ (psi) of a stirred vessel is the heat that its content makes at the temperature of the wall, divided by the heat that the wall takes when the content is one step warmer:
$$ \psi = \frac{q_0}{a\,\Delta T_e} = \frac{q_0}{a}\,\frac{E_\mathrm{a}}{RT_0^2} . $$ {#eq:rwy-semenov-number}
:::

It has no unit. A small $\psi$ means that little is made and much can leave. For the cube of 10 cm it is $1/(0.6\times9.35) = 0.18$.

::: aside {title="The name" kind=history}
Nikolai Semenov worked in Leningrad on flames and on chains of reactions. In 1928 he gave a theory of how a mixture lights itself when its heat cannot leave [@wikipediasemyonov2026]. We know this paper from an encyclopedia only. In 1956 he shared the Nobel Prize in Chemistry with Cyril Hinshelwood, for work on how reactions go, and his lecture speaks about chains and about combustion [@semenov1956]. You met him in Volume P4 (@sec:whl-story).
:::

## The hump {#sec:rwy-the-hump}

Divide @eq:rwy-balance by $a\,\Delta T_e$ and by $e^{\theta}$. All that is left is
$$ \psi = \theta\,e^{-\theta} . $$ {#eq:rwy-hump}
On the left is the vessel, one fixed number. On the right is a curve that is the same for all vessels in the world (@fig:rwy-hump).

::: figure fig:rwy-hump {fig=t6-06-hump width=1}
The curve of $\theta e^{-\theta}$. A vessel is a level line at the height of its $\psi$. Where the line meets the curve, the vessel can stand still.
:::

For small $\theta$ the curve climbs like $\theta$ itself. For large $\theta$ the exponential wins and presses it down to zero. In between it has a top. A level line below the top meets the hump twice. These are the two crossings of @fig:rwy-line-and-exponential, and the left one lasts. A level line above the top meets nothing.

So the whole question "safe or lost" is a question about the height of this top.

::: derivation der:rwy-critical-point (The top of the hump) {lean="none: a derivative that is zero at one place"}
At the top the curve is level, so its slope is zero. The product rule gives
$$ \frac{\mathrm{d}}{\mathrm{d}\theta}\left(\theta\,e^{-\theta}\right) = e^{-\theta} - \theta\,e^{-\theta} = (1 - \theta)\,e^{-\theta} . $$
The exponential is never zero. So the slope is zero at $\theta = 1$ only. To the left of it the slope is positive and to the right negative, so this is a top. Its height is
$$ \psi_\mathrm{max} = 1\cdot e^{-1} = \frac{1}{e} = 0.368 . $$ {#eq:rwy-critical}
A steady state exists only for $\psi \le 1/e$. At the last one the vessel is one step warmer than its wall, $T = T_0 + RT_0^2/E_\mathrm{a}$.
:::

Read the result in words. *A vessel is lost when it is one step above its wall.* One step, that is the rise that makes the reaction 2.7 times faster. It does not matter which mixture it is, or how good the wall is. These numbers decide *whether* a vessel comes to the edge. The edge itself always lies at the same place.

## How near is the edge? {#sec:rwy-how-near}

::: example ex:rwy-near-the-edge (Four vessels)
*The question.* Four vessels of our mixture have $\psi$ = 0.10, 0.20, 0.30 and 0.36. How many degrees above the wall do they stand?

*What to do.* Solve $\theta e^{-\theta} = \psi$ for the smaller $\theta$. There is no formula for it with the usual keys. Guess $\theta = \psi$, and then put $\theta = \psi\,e^{\theta}$ in again and again. For 0.10 this gives 0.100, 0.111, 0.112 and stays there.

<!-- chb:allow H003 one table: the rise of the model for four numbers -->
| $\psi$ | 0.10 | 0.20 | 0.30 | 0.36 |
| :-- | --: | --: | --: | --: |
| $\theta$ | 0.112 | 0.259 | 0.489 | 0.806 |
| above the wall | 1.0 K | 2.4 K | 4.6 K | 7.5 K |

*Look back.* From 0.10 to 0.20 the rise grows by 1.4 K, and from 0.20 to 0.30 by 2.2 K. The next step in $\psi$ is only 0.06, and it brings 2.9 K. The steps get larger near the edge, and this is the only sign that the vessel gives.
:::

::: figure fig:rwy-distance-to-the-edge {fig=t6-06-distance-to-the-edge width=1 interactive=rwy-distance-to-the-edge}
The rise against $\psi$. It is the hump, turned on its side. At the edge the curve stands upright. On screen you move $\psi$ and see the vessel on the hump.
:::

Look at the right end of @fig:rwy-distance-to-the-edge. The curve stands upright there. A vessel at 0.36 answers to everything: a cleaner wall, a warmer day, a slightly stronger feed. A vessel at 0.10 hardly answers at all. So whoever runs a vessel watches for sensitivity, in the same way as with the tank of Chapter 5. And they stay far away, because the numbers in $\psi$ are never known well.

::: example ex:rwy-same-mixture-larger (The same mixture, a larger cube)
*The question.* What is $\psi$ for our cubes of 10, 20 and 30 cm?

*What to do.* $q_0$ and $\Delta T_e$ belong to the mixture and stay. Only $a$ changes. It is what the wall takes, and it goes down as $1/L$ (@eq:rwy-surface-and-volume). So $\psi$ grows with the edge.

- 10 cm: $\psi = 0.18$, and $\theta = 0.22$. This is 2.1 K.
- 20 cm: $\psi = 0.36$, and $\theta = 0.77$. This is 7.2 K.
- 30 cm: $\psi = 0.53$. This is above 0.368. There is no state.

*Look back.* These are the three cubes of @ex:rwy-three-cubes. There the second one stood at 6.8 K, and here at 7.2. The small difference comes from the $T_0$ that we wrote in place of $T$.
:::

::: figure fig:rwy-boundary {fig=t6-06-boundary width=1}
All vessels of the mixture on one map. What the wall takes goes to the right, what is made goes up. A straight line parts the two fields. The rings are our three cubes.
:::

On the map of @fig:rwy-boundary a larger cube is a walk to the left. A stronger mixture is a walk upwards. A better cooling is a walk to the right. The line between the fields is $\psi = 1/e$. It says $q_0 = 0.368\,a\,\Delta T_e$, and for our mixture this is 3.4 degrees times $a$.

## What the model hides {#sec:rwy-what-the-model-hides}

One number that decides over a vessel is a beautiful thing. Before anybody believes it, we list what was left out.

::: remark rem:rwy-limits-of-the-model (Four things that the model does not know)
1. *Nothing is used up.* In the model the reactant lasts for ever. In a real pot it gets less while the mixture warms up. When the whole heat of the reaction is small, so that $\Delta T_\mathrm{ad}$ is only a few steps, the edge gets soft: the mixture warms up and calms down again. In a pot that makes much heat the edge is sharp.
2. *One temperature.* The model has a stirrer that never stops. When it stops, the wall cools only what lies next to it.
3. *One reaction.* A mixture that is hot enough can begin a second reaction, one that nobody planned and that makes more heat than the first.
4. *No pressure.* A hot mixture can boil or make a gas. What destroys the building is the pressure. The graph shows only the temperature.
:::

We tried the first point with a computer. We let our mixture be used up, with a rise of 120 K in all, as in Chapter 5. At the edge of the simple model it then warms up by 4.7 K and calms down. At 1.5 times the edge it still comes back, after 10 K. At twice the edge it goes up by 43 K, and at 2.5 times by 86 K. So for this mixture the simple model is stricter than the full sum.

*That is no permission.* Points 2, 3 and 4 pull to the other side, and the model has no word for them. A real vessel needs measured numbers, and people who do this for a living. What the model gives you is the *shape* of the danger: an edge, close to the wall, with steps that get larger before it.

::: check chk:rwy-read-psi
::: figure fig:rwy-check-read-psi {fig=t6-06-check-read-psi width=1}
Two vessels P and Q on the hump.
:::

1. Read from @fig:rwy-check-read-psi at how many steps above the wall P and Q stand. How many degrees is this, if a step has 10 K?
2. In both vessels the wall gets dirty and takes a tenth less. What happens to P, and what to Q?
3. Somebody says: "Q stands only 6.5 degrees above its wall. That is nothing." What do you answer?
:::

You can now read from one number how near a stirred model is to its edge. But a pile of hay has no stirrer. What takes the place of the wall there?
