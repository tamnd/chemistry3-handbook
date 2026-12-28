---
title: Falling through a liquid
---

Stir a spoon of sand into a glass of water and wait. The sand lies on the bottom after some seconds, and the water stays cloudy for an hour. Everything in the glass is stone. Why do the fine grains hang there?

## Weight, lift and drag {#sec:vsc-three-forces}

::: figure fig:vsc-forces-on-a-grain {fig=t2-02-forces-on-a-grain width=1}
Three forces on a grain that sinks. The weight pulls down. The lift is the weight of the water that would be in its place. The drag grows with the speed until the three add up to nothing.
:::

Three forces act on a grain (@fig:vsc-forces-on-a-grain). Two of them never change. The *weight* pulls it down. The *lift*, also called buoyancy, pushes it up with the weight of the water that would be in its place. Together they pull a ball of the diameter $d$ down with
$$ F = (\rho_\mathrm{p} - \rho)\,g\,\frac{\pi d^3}{6} , $$
where $\rho_\mathrm{p}$ is the density of the particle.

The third force is the *drag*. The water sticks to the grain and goes with it. The water far away stands still. So there is a slope of the speed all around the grain, and momentum goes out from the grain into the water. In 1851 George Gabriel Stokes worked out how much [@wikipediastokeslaw2026]. The full computation needs more than one slice, because the water must also go around the ball. We take the result.

::: law law:vsc-stokes (Stokes' law) {lean="none: a result about a slow flow around a ball, taken from a source and not derived here"}
A ball of the diameter $d$ that goes slowly through a liquid with the speed $u$ feels the drag
$$ F = 3\pi\eta\,d\,u . $$ {#eq:vsc-stokes}
It holds for $\mathrm{Re} = \rho u d/\eta$ far below 1. At $\mathrm{Re} = 1$ the true drag is already about 15 % larger.
:::

Look at what stands in it. It is the *diameter* and not the area. The drag is made by the viscosity, and the density of the liquid does not count.

At first the grain is slow, and the drag is small. The grain gets faster, the drag grows, and soon the forces add up to zero. For a grain of 0.1 mm this takes some thousandths of a second. From then on the speed stays the same. It is the **settling velocity**
$$ u = \frac{(\rho_\mathrm{p} - \rho)\,g\,d^2}{18\,\eta} . $$ {#eq:vsc-settling}

The pull goes with $d^3$ and the drag with $d$, so $d^2$ is left. *A grain of a tenth of the size needs a hundred times the time.* You know this square. It stood in the clock of Chapter 1 and in the film on the wall.

::: example ex:vsc-stokes (Sand, fog and milk)
*Sand in water.* A grain of 50 µm has the density 2650 kg/m³. In water with 998 kg/m³ and 1.0 mPa s it gets
$$ u = \frac{(2650-998)\times\qty{9.81}{}\times(50\times10^{-6})^2}{18\times\qty{0.0010}{}}\ \text{m/s} = \qty{2.3e-3}{m/s} . $$
It needs 44 s for 10 cm. A grain of 10 µm has a fifth of the size, so it is 25 times as slow: 0.09 mm/s, and 18 minutes. A grain of 100 µm gets 9.0 mm/s. This is at the edge of the law, since $\mathrm{Re} = 0.9$.

*A drop of fog in air.* It has 10 µm, and the air has 1.2 kg/m³ and 0.018 mPa s. The same formula gives 3.0 mm/s. In a minute it falls 18 cm.

*A ball of fat in milk.* Take 920 kg/m³ for the fat, 1030 kg/m³ and 1.5 mPa s for the liquid around it. These are our round numbers. A ball of 3 µm gets $-3.6\times10^{-7}$ m/s. The minus sign says that it goes up, by 3.1 cm in a day. A ball of 0.5 µm rises 0.9 mm in a day.

*Look back.* Fog is made of water, and it falls like water. It is only so slow that the smallest wind lifts it again.
:::

::: figure fig:vsc-sinking-times {fig=t2-02-sinking-times width=1}
The time for 10 cm against the size, for sand in water, drops in air and balls of fat in milk. Both axes go in steps of ten. The three lines have the same slope: ten times smaller, a hundred times slower. Computed.
:::

## What falls out first {#sec:vsc-sorting}

A river carries stones, sand and mud into a lake. There the water gets slow, and everything begins to sink. The coarse things arrive first, close to the mouth of the river. The fine ones drift far out before they reach the bottom (@fig:vsc-sorting-by-water). So a lake sorts what a river brings, with nobody at work.

::: figure fig:vsc-sorting-by-water {fig=t2-02-sorting-by-water width=1}
A river runs into a lake. Gravel lies at the mouth, sand comes next, and silt goes far out. Not to scale.
:::

| Grain | Size | Time for 1 m of still water |
| --- | --- | --- |
| coarse sand | 1 mm | 6 s |
| fine sand | 0.1 mm | 2 minutes |
| silt | 10 µm | 3 hours |
| clay | 1 µm | 13 days |

The first line does not come from Stokes, as you will see in a moment. The last line holds only for water that stands perfectly still. No lake does.

Now to the milk. The milk of a cow has balls of fat with a mean size of 2 to 4 µm. After 12 to 24 hours a layer of cream stands on top. Dairies press the milk at high pressure through narrow tubes. After this the balls have about 0.4 µm [@wikipediamilk2026]. What does the square say? Eight times smaller is 64 times slower. No cream comes in the time that a bottle lasts (@fig:vsc-cream-on-milk).

::: figure fig:vsc-cream-on-milk {fig=t2-02-cream-on-milk width=1}
Two glasses of milk after a day. With balls of 3 µm the fat is on its way up. With balls of 0.4 µm nearly nothing has happened. The balls are drawn far too large.
:::

> **The simple model is too slow.** By our formula the fat would rise 3 cm in a day. In a tall can of fresh milk the cream is faster than that. The same page says why: the balls gather in large clusters, and a cluster rises like one big ball. When a number does not fit, ask first whether $d$ is the size that you think it is.

## Where the law stops {#sec:vsc-stokes-stops}

Put 1 mm into the formula. It says that a grain of sand sinks with 0.9 m/s, one metre in a second. Nobody has seen that. A grain of this size makes the water swirl behind it, and that costs far more than sticking does.

::: figure fig:vsc-where-stokes-stops {fig=t2-02-where-stokes-stops width=1}
The true drag divided by the drag of Stokes, against the Reynolds number. Up to about 0.1 the law is right within 3 %. At 1 it misses 15 %, and at 100 the drag is 4.5 times as large. The line is a fit of Schiller and Naumann.
:::

For balls between $\mathrm{Re} = 0.1$ and 1000 a common fit is
$$ \frac{F}{F_\mathrm{Stokes}} = 1 + \qty{0.15}{}\,\mathrm{Re}^{\qty{0.687}{}} , $$ {#eq:vsc-schiller}
from Schiller and Naumann [@argatov2023]. It is a *correlation*, a line laid through measurements, and not a law. With it the grain of 1 mm sinks with 0.16 m/s, six times slower than Stokes would say. The grain of 0.1 mm has 8.0 in place of 9.0 mm/s.

So the way to work is this. Compute the speed with Stokes. Then compute Re with this speed. If it is below 0.1, you are done. If it is about 1, your speed is some 10 % too high. If it is far above 1, the number is worth nothing, and you begin again with the fit.

::: check chk:falling-through-a-liquid
1. A grain sinks in 20 s. How long does a grain of the same stone need that is three times as large? Both are far below $\mathrm{Re} = 1$.
2. Honey has a viscosity thousands of times that of water. What happens to the settling velocity of a grain, and what happens to Re?
3. Does a ball of steel fall faster through air than a ball of wood of the same size, if both are so small that the law of Stokes holds?
4. In a rocket that floats around the Earth, nothing has weight. What does the cream do?
:::
