---
title: Too Many Guards
---

You make a dressing that is stable. To be safe you add more of the thickener, twice as much. The next day it has a clear layer at the bottom. *How can more of the guard make things worse?*

## The room that nobody can use {#sec:fom-left-out}

Not every chain finds a seat on a grain. When all seats are taken, or when the chains do not like the surface, they swim about free, as coils in the water. Think of a coil as a soft ball of radius $\delta$. Its middle cannot come nearer to a grain than $\delta$. So around each grain there is a rim in which no middle of a coil is ever found.

Now two grains come near each other, and their rims overlap (@fig:fom-left-out). A piece of forbidden room is counted twice. *So the coils have a little more room than before.* They need not know the grains or like them. They only fill the room that they can get, and they fill most of it when the two grains lie side by side.

::: figure fig:fom-left-out {fig=p8-12-left-out-room interactive=fom-left-out-room width=1}
Two grains among free coils. The light rims are closed to the middles of the coils. Where the rims overlap, the coils win room. Between the grains no coil fits any more, and the coils outside push from one side only. On the website you move the grains.
:::

You can say the same with a push. As long as coils stand on all sides of a grain, they push it from all sides alike. When the gap is too narrow for a coil, there is only water in it. Outside there are still coils, with their osmotic pressure $\Pi$. *So the grains are pushed together from behind.* No force between grain and grain is needed, and no force between grain and coil.

::: theorem thm:fom-depletion (The pull of the left-out coils) {lean="none: an estimate for thin solutions of coils that act like balls"}
Two grains of radius $r$ swim among free coils of radius $\delta \ll r$ with the osmotic pressure $\Pi$. For a gap $h < 2\delta$ they have the energy
$$ V_\mathrm{out}(h) = -\,\Pi\;2\pi r\left(\delta - \tfrac{h}{2}\right)^2 , $$ {#eq:fom-depletion}
and for wider gaps it is zero. This is called **depletion attraction**, because the gap is depleted, that is emptied, of coils.
:::

::: derivation
The two rims are balls of radius $r+\delta$. They share a lens, and it is the lens that you know from @thm:fom-coat-push, with $\delta$ in place of $L$. Its volume is $2\pi r\left(\delta-\tfrac h2\right)^2$. This is the room that the coils win. Giving room to a gas under the pressure $\Pi$ sets free the work $\Pi$ times the volume, and for coils in water it is the same with the osmotic pressure. The grains go downhill by this work.
:::

Sho Asakura and Fumio Oosawa wrote it down in 1954 [@asakura1954]. See how the two ideas of this chapter use one and the same lens. In the first section the chains were *tied* in it, and the lens pushed. Now they are *kept out* of it, and the lens pulls.

## How strong is it? {#sec:fom-how-strong-out}

::: example ex:fom-depletion (Coils that nearly touch)
*Question.* Free coils with a radius of 10 nm fill the water so far that they begin to touch. How strongly do they hold two grains of radius 500 nm together?

*Plan.* Count the coils, get $\Pi$ from the law of van 't Hoff, and use @eq:fom-depletion at $h = 0$.

*Work.* "They begin to touch" means one coil in each $\tfrac43\pi(\qty{10}{nm})^3 = \qty{4190}{nm^3}$, so $2.4\times10^{23}$ coils in a cubic metre. Then
$$ \Pi = n\,k_\mathrm{B}T = 2.4\times10^{23} \times 4.12\times10^{-21} = \qty{980}{Pa} , $$
$$ V_\mathrm{out}(0) = -980 \times 2\pi \times 5.0\times10^{-7} \times \left(1.0\times10^{-8}\right)^2 = \qty{-3.1e-19}{J} = -75\,k_\mathrm{B}T . $$

*Check.* With the exact volume of the lens it is 76. And 980 Pa is the pressure of ten centimetres of water, a hundredth of an atmosphere. It does so much only because it works on the whole back of a grain.

*What it means.* 75 $k_\mathrm{B}T$ is for ever. A tenth of the coils gives 7.5 $k_\mathrm{B}T$: the grains gather, and stirring parts them again.
:::

If such a coil is a chain of 100 kg/mol, our crowd is 40 g in a litre. With longer chains it is much less, because a long chain takes far more room for its mass.

Look at the three handles in @eq:fom-depletion. The amount of coils stands in $\Pi$, to the first power. The size of the *coils* stands in the reach and in the square. The size of the *grains* stands there to the first power, so large grains are caught first. So free chains could even sort a mixture: at the right amount only the large balls gather.

And where is the salt? It is not there. This pull does not care about salt either, so more salt does not cure it, and less salt does not cure it. *Water does.* Thin the liquid, and the coils stand farther apart.

## The balls of the soap do it too {#sec:fom-soap-balls-pull}

The free coils need not be chains. Anything small that does not sit on the grain will do. In Chapter 8 the free single soap molecules stopped at the cmc, and all further soap went into balls (@def:mcl-aggregation-number). Such balls swim around in every cream with too much soap in it.

Take 0.1 mol/L of our guide. Its balls, 62 molecules each, press with about 3.7 kPa. That is more than the coils did, but the balls reach only 2 nm. For two drops of 1 µm radius @eq:fom-depletion gives 23 $k_\mathrm{B}T$, and for drops of 5 µm it gives 110. *So the drops gather in clusters and rise as clusters, faster than one by one* (@sec:stl-square-of-the-size). A cream with more soap may part sooner. We have left out the charge of the balls and of the drops. It makes the real rim wider and the sum more doubtful.

::: figure fig:fom-little-much {fig=p8-12-little-coats-much-pulls width=1}
How long do the grains stay apart? A sketch and no measurement. With no chains they touch. With too few they are tied together. With enough they wear full coats. With many free coils they are pushed together.
:::

So the amount of a guard has a window (@fig:fom-little-much). Below it there are bare places and bridges. Above it there is the push from behind. *Whoever wants to help a mixture by adding more should first ask on which side of the window he stands.* At still higher amounts the free coils touch and tangle all over the place, and theory says that they can then even keep the grains apart again [@shvets2020]. Then the liquid is a syrup, and nothing moves fast anyway.

::: check chk:fom-out (Check yourself)
1. The free coils are twice as large in radius, and their number in a litre is the same. By which factor does the pull at touch change?
2. A cream has parted after more soap went in. Somebody wants to add salt, somebody else wants to add water. Who has a reason?
3. The grains are 5 nm small and the coils have a radius of 10 nm. Why may you not use @eq:fom-depletion?
:::
