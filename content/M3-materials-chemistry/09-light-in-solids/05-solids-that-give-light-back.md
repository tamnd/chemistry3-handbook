---
title: Solids that give light back
---

So far the solids passed the light on or threw it back. Some do a third thing. They *take* a photon, keep its energy for a while, and then send out another photon. The new one never brings more energy than the old one. The rest stays behind as heat. This section follows the rest.

## In with blue, out with yellow {#sec:lum-blue-yellow}

A white lamp of today has a diode that shines blue, and a yellow powder in front of it. The powder is a *phosphor*, and you find it in E1 (@sec:led-powder). A part of the blue light goes through, and the powder turns the other part into yellow. Blue and yellow together look white.

What happens in the powder? A foreign ion in a clear host takes the blue photon. An electron of the ion goes up. The neighbours feel the new cloud and move a little, and this costs a part of the energy. Then the electron falls back, by a shorter way than it came, and a yellow photon leaves (@fig:lum-inout).

::: figure fig:lum-inout {fig=m3-09-in-blue-out-yellow width=1}
Energy in a phosphor. Blue goes in with 2.76 eV, yellow comes out with 2.21 eV. The two small steps, 0.54 eV together, go into the shaking of the net.
:::

One photon in, one photon out: more is not to be had. So even a perfect powder loses energy. A photon has the energy $E_\mathrm{ph} = hc/\lambda$. The share that stays as heat is therefore

$$\text{share lost} = 1 - \frac{\lambda_\text{in}}{\lambda_\text{out}}$$ {#eq:lum-least-heat}

::: example ex:lum-white-lamp (The least heat of a white lamp)
*A diode shines at 450 nm. Of its light 30 percent passes as blue, and 70 percent becomes yellow at 560 nm. How much of the light energy becomes heat, even if every photon counts?*

*One photon.* $1 - 450/560 = 0.196$. So 19.6 percent of the energy of each turned photon are lost.

*The lamp.* Only 70 percent of the light is turned: $0.70 \times 0.196 = 0.138$.

*Back.* At least 14 percent of the light of the diode warm the powder. No better chemistry can avoid it as long as blue is turned into yellow. The 30 and 70 percent are our choice; real lamps differ.
:::

The number is a *floor*. A real powder also swallows some photons without an answer. And the powder gets hot on its place, so it must stay a good phosphor at the temperature of the diode. Still the whole lamp is far better than the glowing wire. A bulb gives 16 lumens of light for each watt, and the best white diodes gave more than 300 [@nobelphysics2014background]. The glowing wire turns nine tenths of its energy into heat [@doelighting2021].

The powder is white or yellow on a lamp for one more reason. Its grains scatter, as in @sec:lum-twenty-faces. Here this is part of the job. The blue light runs to and fro between the grains, so it has many chances to be taken, and it leaves to all sides.

## A glow that waits {#sec:lum-glow}

Most phosphors answer in less than a thousandth of a second. A few answer in hours. The stars on the ceiling of a child's room shine long after the lamp is out. Where does the energy wait?

In a *trap*. A crystal has faults, and some of them hold an electron a little below the upper band. Light lifts an electron from an ion into this band. On its way it falls into a trap. There it sits, and it cannot go on without help. Now and then the warmth of the crystal gives it a push. It climbs out, wanders, finds an ion with an empty seat, and falls back with a flash of light (@fig:lum-glow).

::: figure fig:lum-glow {fig=m3-09-glow-that-lasts width=1}
A trap a little below the upper band. Light lifts the electron, the trap catches it, warmth lets it go, and an ion shines. The waiting is in the third step.
:::

How long it waits is a matter of the depth $E_\mathrm{t}$ and of $\mathrm{e}^{-E_\mathrm{t}/k_\mathrm{B}T}$. If the trap is shallower than about 0.4 eV, it is empty at once at room temperature. At 2 eV nothing ever comes out. A review of such phosphors puts the best depth near 0.65 eV [@vandeneeckhout2010]. The exponential is strict: a trap of 0.75 eV lets its electrons go 50 times more slowly. The glow would last longer and would be 50 times weaker.

This also says what cold does. From 20 °C to 0 °C a trap of 0.65 eV slows down by a factor of 6.6. A star from the warm ceiling, laid in the cold, gets dimmer. Warmed again, it gives the saved light back. The number of electrons is the same. Only the rate changes.

People have known such stones for a long time. In 1602 a shoemaker in Bologna, Vincenzo Casciarolo, found one that shone in the dark after it had lain in the light. For many decades zinc sulfide with copper did this job, on watches and in toys. Its glow was weak and short. To make it last, traces of radioactive elements were often mixed in. So nobody takes an old watch with glowing hands apart [@epaantiques2026]. In 1996 a group reported on strontium aluminate with europium and dysprosium. It is more than ten times as bright, glows for more than thirty hours and needs nothing radioactive [@vandeneeckhout2010]. How the electron moves from ion to trap and back is still discussed.

A trap can have a colour of its own. An empty place in a salt that holds an electron takes light, and the salt turns yellow or violet. You know it from M2 Chapter 9 (@sec:vac-electron).

::: check chk:lum-coldest-white
::: figure fig:lum-check-coldest {fig=m3-09-check-coldest-white width=1}
Three ways to make white light: the light that a diode sends out, and the colours that arise from it.
:::

1. Which step loses the larger share, blue 450 nm into yellow 560 nm, or violet 405 nm into red 620 nm? Compute both.
2. Lamp *b* turns all its violet light, in three equal parts of the energy, into blue, green and red. How much becomes heat at least?
3. Lamp *c* has three diodes and no powder. What is its least heat from turning light?
4. Can a phosphor turn yellow light into blue, one photon for one?
:::
