---
title: A drop that vanishes
---

The glass had walls that kept the air quiet. A drop has none. Around it the vapour walks away in all directions. How thick is the film around a ball, when nobody has built it?

## Shell after shell {#sec:mfx-shells}

Draw a ball around the drop, somewhat larger than the drop. Then draw one that is twice as large (@fig:mfx-shell-round-a-drop). All vapour that leaves the drop goes through the first ball, and the same vapour goes through the second. But the second has four times the area. So each square metre of it sees a quarter of the flux.

::: figure fig:mfx-shell-round-a-drop {fig=t2-04-shell-round-a-drop width=1}
The same stream through shells of growing size. At twice the distance from the middle the area is four times as large, and the flux is a quarter.
:::

In a flat film the flux was the same everywhere, and the line was straight. Here the flux falls outwards with the square of the distance $r$ from the middle. So the slope falls in the same way: steep at the drop, flat far away. Which curve has a slope like $1/r^2$? You know it from F1. It is $1/r$ (@fig:mfx-profile-round-a-drop).

::: figure fig:mfx-profile-round-a-drop {fig=t2-04-profile-round-a-drop width=1}
The vapour around a drop. The curve falls like $1/r$. The dashed line continues the slope at the surface. It reaches the value of the room after one radius of the drop.
:::

Let $r_\mathrm{d}$ be the radius of the drop, $c_\mathrm{s}$ the concentration at its surface and $c_\infty$ the one of the room. Then
$$ c = c_\infty + (c_\mathrm{s} - c_\infty)\,\frac{r_\mathrm{d}}{r} . $$ {#eq:mfx-ball-profile}
At the surface the slope is $-(c_\mathrm{s} - c_\infty)/r_\mathrm{d}$. So the flux there is
$$ J = \frac{D\,(c_\mathrm{s}-c_\infty)}{r_\mathrm{d}} . $$ {#eq:mfx-ball-flux}

Compare this with @eq:mfx-film. It is a flat film with the thickness $\delta = r_\mathrm{d}$. *A drop wears a film as thick as its own radius.* This sentence is the heart of the section. A small drop wears a thin coat, and so each square metre of a small drop loses more.

## The square falls evenly {#sec:mfx-square-law}

::: theorem thm:mfx-square-law (The square law) {lean="none: a balance over a model drop, not a statement of mathematics alone"}
A round drop of one liquid with the diameter $d_0$ dries in still air at a fixed temperature. The density of the liquid is $\rho$ and its molar mass is $M$. Then the *square* of the diameter falls evenly in time:
$$ d^2 = d_0^2 - b\,t , \qquad b = \frac{8\,D\,M\,(c_\mathrm{s}-c_\infty)}{\rho} . $$ {#eq:mfx-square-law}
The drop is gone after the time $d_0^2/b$.
:::

::: derivation der:mfx-square-law (From the coat to the square) {for=thm:mfx-square-law lean="none: the steps are balances of a model"}
1. *What leaves.* The drop has the surface $\pi d^2$, and the flux is $2D(c_\mathrm{s}-c_\infty)/d$. The product is the amount that leaves in a second, $2\pi D\,(c_\mathrm{s}-c_\infty)\,d$. It goes with the *width* of the drop, and not with its surface.
2. *What is there.* The drop holds the amount $\rho\,\pi d^3/(6M)$.
3. *One thin layer.* Let the diameter shrink by a small $\Delta d$. The amount falls by $\rho\,\pi d^2\,\Delta d/(2M)$. Set this equal to what leaves in the time $\Delta t$:
$$ \frac{\rho\,\pi d^2}{2M}\,\Delta d = 2\pi D\,(c_\mathrm{s}-c_\infty)\,d\,\Delta t . $$
4. *Look at the square.* When $d$ shrinks by $\Delta d$, its square shrinks by $2d\,\Delta d$. Divide step 3 by $\pi d$ and sort:
$$ 2d\,\Delta d = \frac{8DM\,(c_\mathrm{s}-c_\infty)}{\rho}\,\Delta t . $$
On the right nothing depends on $d$. So the square loses the same amount in each second.
:::

::: figure fig:mfx-square-law {fig=t2-04-square-law width=1}
The same drop three times: its diameter, its square and its volume against the time. The square falls on a straight line. The volume falls fast at first and slowly at the end, and the diameter does the opposite.
:::

Look at @fig:mfx-square-law and at the end of the drop. Half of the time is over, and the square is a half. The diameter is still 71 percent, but only 35 percent of the water is left. In the last tenth of its time the drop falls from a third of its width to nothing. That is what you see on the leaf: long hardly a change, and then it is gone.

::: example ex:mfx-drop (Three drops at a fixed temperature)
How long do drops of 10 µm, 0.1 mm and 1 mm live at 20 °C and 50 percent, if they stay at 20 °C?

*The rate.*
$$ b = \frac{8\times\qty{2.4e-5}{m^2/s}\times\qty{0.0180}{kg/mol}\times\qty{0.480}{mol/m^3}}{\qty{998}{kg/m^3}} = \qty{1.66e-9}{m^2/s} . $$

*The lives.* For 1 mm it is $(10^{-3})^2/(1.66\times10^{-9}) = 600$ s, or 10 minutes. For 0.1 mm it is a hundredth of this, 6 s. For 10 µm it is 0.06 s.

*Look back.* Ten times the width gives a hundred times the life. So a fog of small drops is gone at the door of a dry room, and a puddle stays for hours. But the drops do not stay at 20 °C, and the next part repairs that.
:::

## The drop gets cold {#sec:mfx-drop-cold}

Water that evaporates takes heat along, 44.5 kJ for each mole (Volume T1). Nobody heats the drop. So it cools, until as much heat comes in from the air as the vapour carries out (@fig:mfx-drop-gets-cold).

::: figure fig:mfx-drop-gets-cold {fig=t2-04-drop-gets-cold width=1}
The temperature of a drop of 1 mm in its first half minute, in still air of 20 °C with 50 percent. It falls to 13.3 °C and stays there. Computed with one temperature for the whole drop.
:::

The heat walks in through the same coat through which the vapour walks out. So both have the thickness $r_\mathrm{d}$, and it drops out of the balance:
$$ \lambda\,(T_\infty - T_\mathrm{s}) = D\,L_\mathrm{v}\,(c_\mathrm{s} - c_\infty) . $$ {#eq:mfx-cold-drop}
Here $\lambda$ is the thermal conductivity of the air, about 0.0257 W/(m K) [@wikipediathermalconductivities2026], and $L_\mathrm{v}$ is the heat of evaporation of one mole. The left side grows when the drop gets colder. The right side shrinks, because cold water has less vapour over it. Try some temperatures:

| Drop at | $c_\mathrm{s}$ in mol/m³ | heat in, left side in mW/m | heat needed, right side in mW/m |
| ------: | ---: | ---: | ---: |
| 20 °C | 0.960 | 0 | 513 |
| 16 °C | 0.760 | 103 | 299 |
| 14 °C | 0.672 | 154 | 205 |
| 13.3 °C | 0.644 | 172 | 175 |
| 12 °C | 0.594 | 206 | 122 |

So the drop comes to rest near 13.3 °C. Three things about this number are surprising.

- *It does not depend on the size.* A drop of fog and a drop of rain get equally cold, only the small one does it sooner.
- *The difference has shrunk a lot.* It is no longer 0.480 but 0.164 mol/m³. So the cold drop lives *three times as long*: 0.2 s, 18 s and 30 minutes in place of the three lives above.
- *The heat now decides, too.* A drop on a warm stone gets its heat from the stone, and then the first numbers are closer to the truth.

In moving air a drop comes to rest at 13.8 °C and lives 2.6 times as long as at 20 °C. Chapter 5 has the reason. We compute with still air.

::: figure fig:mfx-life-of-a-drop {fig=t2-04-life-of-a-drop width=1 interactive=mfx-life-of-a-drop}
The life of a drop at 20 °C against its first width, for three moistures. Both scales go in steps of ten, and the line has the slope two. The drops are as cold as still air makes them. On screen two sliders set the size and the moisture.
:::

Now the opening question has an answer. The two drops on the leaf are 1 mm and 2 mm wide. In still air of 20 °C with 50 percent the small one lives half an hour, and the large one two hours. If the sun warms the leaf, it goes up to three times as fast. And at sunrise the air is hardly ever that dry. With 90 percent the drop of 2 mm lives 11 hours, and with 100 percent it stays (@fig:mfx-life-of-a-drop).

> **A drop that sits on a leaf.** Our ball hangs free. Half a ball on a flat leaf that takes no water and gives no heat lives just as long. The reason is a mirror. The leaf cuts the ball and its coat into two equal halves, and no vapour crosses the cut.

## Fall or vanish? {#sec:mfx-fall}

::: example ex:mfx-fall (Does the drop reach the floor?)
Drops of 0.1 mm and of 10 µm leave a mouth or a spray bottle 2 m above the floor, at 20 °C and 50 percent. Which of them arrives?

*The fall.* A small ball in air falls with a steady speed, $v = \rho g d^2/18\eta$ (@law:vsc-stokes) [@wikipediastokeslaw2026]. Air has the viscosity $\eta$ = 1.8 × 10⁻⁵ Pa s [@wikipediaviscosity2026]. For 0.1 mm
$$ v = \frac{998\times\qty{9.81}{}\times(10^{-4})^2}{18\times\qty{1.8e-5}{}} = \qty{0.30}{m/s} , $$
and 2 m take about 7 s. In truth it is 8 s: Re is 2 here, and at Re = 2 Stokes' law is about a fifth too fast (@sec:vsc-stokes-stops). The cold drop lives 18 s. So it arrives, smaller than it was.

*The small one.* A tenth of the size means a hundredth of the speed: 3 mm/s, or 11 minutes for 2 m. It lives 0.2 s. In this time it falls by less than a millimetre.

*Look back.* The time to fall goes with one over the square of the size, and the life goes with the square. So the two curves cross steeply (@fig:mfx-fall-or-vanish). The border between "arrives" and "never arrives" is sharp, and it lies near a tenth of a millimetre.
:::

::: figure fig:mfx-fall-or-vanish {fig=t2-04-fall-or-vanish width=1}
Time to fall 2 m, and time to vanish, against the size of the drop, for air of 20 °C with 50 percent. The lines cross near 0.08 mm. Computed for cold drops that keep their speed.
:::

::: figure fig:mfx-cloud-of-a-sneeze {fig=t2-04-cloud-of-a-sneeze width=1}
A cloud of drops of many sizes leaves a mouth. The large ones fall in a bow. The small ones dry in a moment, and what was dissolved in them stays in the air as a grain. The sizes are drawn too large.
:::

A drop of pure water vanishes. A drop of saliva or of sea water does not, because salts and other things stay behind. Drops of saliva that hung in a stream of sound dried down to about a fifth of their first width, whatever the moisture was between 6 and 65 percent [@lieber2021]. A fifth of the width falls 25 times more slowly, if the grain is as dense as the drop. So a sneeze has two ends: one part on the floor after some seconds, and one part that floats for hours (@fig:mfx-cloud-of-a-sneeze).

::: check chk:a-drop-that-vanishes
1. A drop of 2 mm and one of 1 mm dry side by side. Which one loses more water in a second, and by which factor?
2. After ten minutes the square of a diameter has fallen from 4 to 3 mm². When is the drop gone?
3. A cold drop comes to rest at a temperature that does not depend on its size. Why?
4. Why does a wet towel feel cold, although it hangs in a warm room?
:::
