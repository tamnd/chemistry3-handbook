---
title: What flow does
---

The water in a glass does not get thinner when you stir. The molecules of sugar do not jump farther. What does the spoon do, if it does neither?

## The film gets thin {#sec:coa-thin-film}

It brings fresh water closer to the lump. The last bit of water at a surface always sticks to it. But the faster the stream, the thinner the layer that sticks (@sec:cnv-quiet-layer). And the time for a walk grows with the square of the way (@sec:stw-clock). So a thin film is a short walk.

How thin? For a ball in a stream many measurements lie close to one curve [@davis2003]:
$$ \mathrm{Sh} = \frac{k_\mathrm{m}d}{D} = 2 + 0.6\,\mathrm{Re}^{1/2}\,\mathrm{Sc}^{1/3} . $$ {#eq:coa-sherwood}
Here $d$ is the diameter of the ball. The three pure numbers come from Volume T2 (@def:cnv-nusselt-sherwood, @def:cnv-reynolds). In short: $\mathrm{Sh}$ says how many films fit into the diameter, $\mathrm{Re}$ grows with the speed, and $\mathrm{Sc}$ compares two spreads, that of push and that of molecules.

Read the sum from the left. The 2 belongs to a ball in water that does not move at all. There the film is as thick as the radius (@sec:mfx-shells). The second term is the gift of the stream, and it grows with the *root* of the speed.

::: example ex:coa-film-around-a-bead (How thick is it?)
*The question.* Water flows past a bead of 4 mm with 0.10 m/s. The dissolved substance has $D = 1.0\times10^{-9}$ m²/s, and water lets push spread with $1.0\times10^{-6}$ m²/s. How thick is the film?

*The pure numbers.* $\mathrm{Re} = 0.10\times0.004/10^{-6} = 400$, and $\mathrm{Sc} = 10^{-6}/10^{-9} = 1000$. So
$$ \mathrm{Sh} = 2 + 0.6\times20\times10 = 122 . $$

*The coefficient and the film.*
$$ k_\mathrm{m} = \frac{\mathrm{Sh}\,D}{d} = \frac{122\times\qty{1.0e-9}{m^2/s}}{\qty{0.0040}{m}} = \qty{3.05e-5}{m/s} , \qquad \delta = \frac{D}{k_\mathrm{m}} = \qty{3.3e-5}{m} . $$

*Look back.* The film has 0.033 mm, less than half the width of a hair. In water without any flow it would be 2 mm, sixty times as thick. That is the difference between the two glasses of the opening page.
:::

::: figure fig:coa-film-and-speed {fig=t6-10-film-and-speed width=1}
The film at the bead of 4 mm against the speed of the water, from @eq:coa-sherwood. The first bit of flow brings nearly everything. Later, each halving of the film costs four times the speed.
:::

One film for the whole bead is a mean. In front, where the stream meets the bead, the layer is thinnest. It grows on the way around. Behind the bead the water turns in slow circles, and the film is thick (@fig:coa-around-a-bead). A grain with a greedy surface therefore works hardest on its face.

::: figure fig:coa-around-a-bead {fig=t6-10-around-a-bead width=1}
Water flows past a bead from the left. The film is drawn much too thick, or you would not see it.
:::

## What does a double flow bring? {#sec:coa-double-flow}

For a bead in a good stream the 2 in @eq:coa-sherwood does not count for much. Then the coefficient grows with the root of the speed. Twice the flow gives 1.41 times the coefficient. Other shapes have other powers. In a pipe with eddies the power is 0.8 (@sec:cnv-correlation).

But a better film is not yet a faster reaction.

::: example ex:coa-double-the-flow (Twice the flow, three grains)
*The question.* The film of a grain gets 1.41 times better. How much faster does the whole run, when the film had 91, 50 or 9 percent of the resistance?

*One of them in full.* Call the old resistance 1. The film has 0.50 of it, and the reaction 0.50. The new film has $0.50/1.41 = 0.354$. The sum is 0.854, and the rate grows by
$$ \frac1{0.854} = 1.17 . $$

*The others.* With 91 percent it is $1/(0.09 + 0.91/1.41)$ = 1.36. With 9 percent it is 1.03.

*Look back.* A double flow gives at most 41 percent, and this only if the film is *all* of the resistance. If you measure 17 percent, the film has about half.
:::

Turn the last line around, and you have an instrument. You cannot see the film. But you can open a valve and look at the rate. How the rate answers tells you how large the film's part is.

::: figure fig:coa-flow-slide {fig=t6-10-flow-slide width=1 interactive=coa-flow-slide}
The rate against the speed of the stream, for three surfaces. Each curve climbs and then runs flat. On the flat part the film has no say any more. On screen a slider chooses the surface.
:::

Every curve in @fig:coa-flow-slide starts in the same way, whatever the surface. At a slow stream the film is thick, and all grains look equally bad. Then each curve leaves the common road and goes to its own level. This level is $k_\mathrm{s}c$. *There, and only there, you measure the reaction.*

So here is the answer to the question of the chapter, for the first time. Stir twice as hard. If the reaction runs faster, the film had a part in it. If it does not, you stand on the flat part. In neither case has the reaction at the surface changed its rate constant.

::: figure fig:coa-check-plateau {fig=t6-10-check-plateau width=1}
Somebody measures a rate at eight speeds of the stirrer. The numbers are invented.
:::

::: check chk:what-flow-does
1. From which speed on does the film of @fig:coa-check-plateau no longer matter? At which speed would you measure the reaction, and why not at the lowest speed that seems to work?
2. The speed of the water at our bead goes from 0.10 to 0.40 m/s. How thick is the film now? Leave the 2 aside.
3. A colleague doubles the flow and gets 41 percent more. Then he doubles it again. What do you expect?
:::
