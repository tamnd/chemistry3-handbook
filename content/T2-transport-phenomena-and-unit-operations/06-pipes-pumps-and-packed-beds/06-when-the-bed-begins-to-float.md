---
title: When the bed begins to float
---

So far the water went down through the sand. Now turn it round and let it come from below, slowly at first.

## Push equals weight {#sec:pum-push-weight}

The water loses pressure on its way up. So the pressure below the bed is higher than above it, and the bed is pushed up. While the push is small, nothing moves, since the weight of the sand holds it down. Give more water, and the push grows. At some speed it is as large as the weight. What then?

::: figure fig:pum-bed-lifts {fig=t2-06-bed-lifts width=1 interactive=pum-bed-lifts}
Pressure below a bed of sand of 0.5 mm, 1 m high, against the speed of the water from below, computed. It rises until it carries the weight of the bed. Then it stays, and the bed gets higher in its place. On screen a slider moves the speed.
:::

The grains lift off a little. The ways between them get wider, so the water loses less pressure, and the push falls back to the weight. More water, wider ways, the same push. The pressure *stays* where it is, and the bed grows (@fig:pum-bed-lifts). Each grain is now carried by the stream and not by its neighbour.

::: definition def:pum-fluidized-bed (Fluidized bed) {lean="none: a definition"}
A **fluidized bed** is a bed of grains that is carried by a liquid or a gas from below, so that the grains can move past each other. The pressure that the stream loses in it is the weight of the grains in the stream, for each square metre.
:::

::: derivation der:pum-floating (The speed at which it begins) {lean="none: a balance of forces with a correlation in it"}
1. In a bed of the height $L$ lie the grains $(1-\varepsilon)L$ over each square metre. Their weight, less what the liquid carries by itself, is $(1-\varepsilon)(\rho_\mathrm{p} - \rho)gL$.
2. The push for each square metre is $\Delta p$. At the start of floating
$$ \frac{\Delta p}{L} = (1-\varepsilon)(\rho_\mathrm{p} - \rho)\,g . $$ {#eq:pum-weight}
3. Put @eq:pum-ergun on the left. For small grains only its first part counts, and then
$$ u_\mathrm{mf} \approx \frac{\varepsilon^3}{150\,(1-\varepsilon)}\,\frac{(\rho_\mathrm{p} - \rho)\,g\,d_\mathrm{p}^2}{\eta} . $$ {#eq:pum-umf}
:::

Line 2 is a law, a balance of forces. Line 3 has a correlation in it, so it is an estimate. The index mf is short for "minimum of fluidization". Look at the square of the grain and at the viscosity below: it is Stokes' law once more (@eq:vsc-settling), with another number in front.

::: example ex:pum-floating (Sand in water, sand in air)
Loose sand has $\varepsilon = 0.42$ and 2650 kg/m³.

*Water, 0.5 mm.* The weight in water is $0.58\times1652\times9.81 = 9400$ Pa for each metre of the bed. With both parts of @eq:pum-ergun the push has this value at $u_\mathrm{mf} = 3.3$ mm/s. (The short rule @eq:pum-umf gives 3.4.)

*Air, 0.2 mm.* Here the weight is 15.1 kPa for each metre, and the speed is 4.8 cm/s.

*How far may one go?* A single grain of 0.5 mm sinks in still water with about 8 cm/s. If the water comes faster than that, it carries the sand away. Between 3.3 mm/s and 8 cm/s there is much room, a factor of 20.

*Look back.* To find $u_\mathrm{mf}$ with both parts you solve a square equation, or you try numbers until the push is right. An error of 0.02 in $\varepsilon$ changes the answer by nearly a fifth.
:::

This is how a sand filter is washed. When it is full of dirt, water comes from below, in many works together with air, until the bed floats. The grains rub on each other, the dirt goes over the rim, and the sand stays [@wikipediarapidfilter2026]. Too much water, and the sand goes over the rim, too.

## A bed like a liquid {#sec:pum-like-a-liquid}

::: figure fig:pum-bed-like-a-liquid {fig=t2-06-bed-like-a-liquid width=1}
Sand that floats in air, drawn after a description. A light ball swims, and a heavy one sinks. When the vessel is tilted, the surface stays level. Through a hole in the side the sand runs out like water.
:::

A bed that floats has the manners of a liquid. It has a level surface. A piece of wood swims on it, and a steel ball sinks to the bottom, by the rule of Archimedes. Pressure in it grows with the depth. It runs through a pipe from one vessel into another [@wikipediafluidized2026].

With water the grains mostly move apart evenly. With air it looks different. A little more air than needed, and the rest goes up as bubbles, like in boiling water. The bubbles stir the bed. So a hot grain is at one moment here and at the next moment there, and the whole bed has nearly one temperature. For a reaction that gives much heat this is worth a lot.

::: figure fig:pum-history-first-fluid-bed {fig=t2-06-history-first-fluid-bed width=1}
Two floating beds of catalyst and one circle, drawn as a scheme and not as a plan. In one bed oil vapour is cut into smaller molecules, and soot settles on the grains. In the other one air burns the soot away. The grains run round.
:::

## Baton Rouge, 1942 {#sec:pum-baton-rouge}

To make petrol, large molecules of oil are cut into smaller ones on the grains of a catalyst. Within a short time the grains are covered with soot, and they work no more. Air can burn the soot away. In the first plants the bed lay still. So the oil had to be stopped, the soot burned off, and the oil let in again.

In 1938 several oil companies looked for a way to let the grains themselves travel. Two professors of the MIT, Warren Lewis and Edwin Gilliland, told them that a slow stream of gas might lift a powder enough to make it flow like a liquid. Donald Campbell, Homer Martin, Eger Murphree and Charles Tyson built on this idea. The first large plant began its work in Baton Rouge in Louisiana on 25 May 1942 and took in 13,000 barrels of oil in a day, about 2100 m³ [@wikipediafcc2026]. The powder ran round between two vessels, one for the oil and one for the air, all day and all night. That plant ran for 21 years.

It was not the first floating bed. Fritz Winkler had used one for coal in 1922 [@wikipediafluidized2026]. We tell this story after two general articles and did not open the old papers. What the catalyst does to the molecules belongs to Volume T6.

::: check chk:when-the-bed-begins-to-float
1. A bed floats, and somebody doubles the flow of the water. What happens to $\Delta p$, and what to the height of the bed?
2. Twice as much sand of the same kind is put into the vessel. How do $\Delta p$ and $u_\mathrm{mf}$ change?
3. Sand of 0.5 mm and sand of 1 mm lie mixed in one bed. Water comes from below, faster and faster. What will you see first?
:::
