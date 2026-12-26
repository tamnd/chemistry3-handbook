---
title: Through a gas that stands still
---

In the last section the vapour climbed through the air of a glass, and we forgot the air. That was a little too easy. The vapour has a slope, and so the air must have one, too.

## The air has a slope as well {#sec:mfx-air-has-a-slope}

The whole gas has the same pressure at each height. So the molecules of vapour and air together have one concentration $c_\mathrm{t}$ everywhere. At 20 °C it is 41.6 mol/m³. Where there is more vapour, there is less air (@fig:mfx-air-stands-still).

At the water 2.3 percent of the molecules are vapour, and 97.7 percent are air. At the rim it is 1.2 and 98.8 percent. So the air has a slope of its own, downwards. By Fick's law air walks down to the water in each second.

But the water does not take it. No air vanishes there. After a few minutes no net air goes down, and none comes up. How can a gas have a slope and no flux?

::: figure fig:mfx-air-stands-still {fig=t2-04-air-stands-still width=1}
The air in the glass. It walks down its slope, and the slow stream upwards carries it back. The two parts are equal, and the net flux of the air is zero. The vapour is carried and walks, both in the same direction.
:::

Something brings the air back up. It is a slow stream of the whole gas, away from the water. The vapour that leaves the water needs room, and it pushes the gas in front of it. This stream has a name, after a physicist from Vienna: **Stefan flow**. It is slow. In our glass it goes with $u = J/c_\mathrm{t} = 2.3\times10^{-4}/41.6 = 5.5\times10^{-6}$ m/s, or half a metre in a day. It is just fast enough to keep the air where it is.

Look at the vapour again. Now it has *two* rides. It walks down its slope, and the stream carries it as well. So a little more goes out than the simple law says.

## How much more? {#sec:mfx-drift}

Write $y$ for the mole fraction of the vapour in the gas, so $c = c_\mathrm{t}\,y$. At the water it is $y_1$, at the rim $y_2$.

::: theorem thm:mfx-stefan (Through a gas that stands still) {lean="none: a balance over a model with two gases, not a statement of mathematics alone"}
One gas goes through a film of the thickness $L$ in which a second gas has no net flux. Pressure and temperature are the same everywhere. Then its flux is
$$ J = \frac{D\,c_\mathrm{t}}{L}\,\ln\frac{1-y_2}{1-y_1} . $$ {#eq:mfx-stefan}
:::

::: derivation der:mfx-stefan (Where the logarithm comes from) {for=thm:mfx-stefan lean="none: the steps are balances of a model"}
1. *The whole stream.* Only vapour crosses a surface in the net. So the whole gas has the flux $c_\mathrm{t}u = J$.
2. *The full law.* From @eq:mfx-fick-full for the vapour, with $c\,u = c_\mathrm{t}\,y\,u = yJ$:
$$ J = yJ - D\,c_\mathrm{t}\,\frac{\mathrm{d}y}{\mathrm{d}x} . $$
3. *Collect $J$.* It follows that $J\,(1 - y) = -D\,c_\mathrm{t}\,\mathrm{d}y/\mathrm{d}x$. The flux is steady, so $J$ is the same at each height. Where much vapour is, $1 - y$ is small, and the slope is flat. There the stream does a large part of the work.
4. *Sum over the film.* Bring all $y$ to one side:
$$ J\,\mathrm{d}x = -D\,c_\mathrm{t}\,\frac{\mathrm{d}y}{1-y} . $$
The area under $1/(1-y)$ between $y_2$ and $y_1$ is $\ln\frac{1-y_2}{1-y_1}$. On the left the sum is $JL$.
:::

*Test the two ends.* If both $y$ are equal, the logarithm is zero, and nothing goes. If both are small, then $\ln(1-y)$ is nearly $-y$, and you get $J = D\,c_\mathrm{t}(y_1-y_2)/L$. This is the film of @eq:mfx-film. So the simple law is not wrong. It is the case of a thin vapour.

::: figure fig:mfx-straight-and-bent-profile {fig=t2-04-straight-and-bent-profile width=1}
The share of the vapour in the film, for water of 20 °C and of 80 °C under dry air. At 20 °C you see a straight line. At 80 °C it bends: flat near the water, where the stream carries much, and steep at the rim, where the vapour has to walk. Computed.
:::

## When does it count? {#sec:mfx-when-it-counts}

Divide the full flux by the simple one. This *drift factor* is
$$ \frac{\ln\frac{1-y_2}{1-y_1}}{y_1 - y_2} . $$

::: example ex:mfx-drift (Warm water under dry air)
Water of several temperatures stands under dry air, so $y_2 = 0$. The vapour pressures come from the table of water and steam in Volume T1 [@iapws2012]. For 60 °C it is 19.95 kPa, so $y_1 = 19.95/101.3 = 0.197$, and the factor is $-\ln(1-0.197)/0.197 = 1.11$.

| Water at | 20 °C | 40 °C | 60 °C | 80 °C | 90 °C | 95 °C |
| -------- | ---: | ---: | ---: | ---: | ---: | ---: |
| share of vapour $y_1$ | 0.023 | 0.073 | 0.197 | 0.468 | 0.693 | 0.835 |
| drift factor | 1.01 | 1.04 | 1.11 | 1.35 | 1.70 | 2.16 |

*Look back.* At room temperature the drift adds one percent. No kitchen scale will see it. At 80 °C it adds a third. Near the boiling point the factor grows without a limit.
:::

::: figure fig:mfx-drift-factor {fig=t2-04-drift-factor width=1 interactive=mfx-drift-factor}
The drift factor for water under dry air against the temperature. On screen two sliders set the temperature and the moisture of the room, and the profile follows.
:::

There is a rule for the head. For small shares the factor is about $1 + \tfrac12(y_1 + y_2)$. The drift adds *half of the two shares together*. For our glass that is $\tfrac12(0.023 + 0.012)$, less than 2 percent. If the vapour has less than a tenth of the gas, the short law is good to about 5 percent.

What happens at 100 °C under air of the same pressure? Then $y_1 = 1$ and the logarithm has no value. There is no air left at the surface that could hold the vapour back. The film is gone, and the vapour streams out as fast as heat makes it. This is boiling (@sec:vap-boiling). Below this point evaporation goes on all the time, and the air decides how fast. At the boiling point the heat decides.

::: figure fig:mfx-loss-against-depth {fig=t2-04-loss-against-depth width=1}
What a glass with an opening of 35 cm² loses in a day at 20 °C, against the depth of the water below the rim, for three moistures of the room. Computed with the drift.
:::

For daily use @fig:mfx-loss-against-depth is enough. All three curves go with one over the depth. The moisture of the room moves them up and down, and the drift hardly shows.

## A tube in Vienna {#sec:mfx-history}

::: figure fig:mfx-history-stefan {fig=t2-04-history-stefan width=1}
A narrow tube, a liquid at its bottom, and a gas that blows over its mouth. The level sinks, and from its speed you get the diffusion coefficient. Drawn after a description, not after an old picture.
:::

Josef Stefan was born in 1835 and worked in Vienna. He is known for the law of the heat that a glowing body gives off. He also studied how liquids evaporate, and the slow stream bears his name [@wikipediajosefstefan2026]. In 1874 he used a tube for it (@fig:mfx-history-stefan). A volatile liquid stands at the bottom of a narrow vertical tube, and a gas flows over the mouth. One measures how fast the level sinks. Then @eq:mfx-stefan, read backwards, gives $D$. Such a tube is still in use today [@wikipediastefantube2026].

This is a good trick. Something that nobody can see, the walk of molecules in a gas, becomes a length that you can read on a ruler. The home lab of this chapter does the same with two glasses and a scale.

::: check chk:through-a-gas-that-stands-still
1. Air has a slope in the glass, and its net flux is zero. Which two parts cancel?
2. In which direction does the drift change the flux of the vapour, and why?
3. Water stands at 40 °C under a room in which $y_2 = 0.012$. Estimate the drift factor with the rule for the head.
4. Two gases A and B change places through a film, and as many molecules of A go up as molecules of B go down. How large is $u$, and which law holds?
:::
