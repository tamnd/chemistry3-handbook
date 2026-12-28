---
title: Four ways to fall apart
---

Milk fresh from the cow gets a layer of cream overnight. A sauce of oil and vinegar parts in a minute. A mayonnaise that somebody stirred too long gets thin, and oil stands on it. In each case one says that the emulsion "broke". But not the same thing has happened, and the cure is not the same.

::: figure fig:yol-four-ways {fig=e3-10-four-ways-to-fall-apart width=1}
Four ways in which an emulsion ends. Rise: the drops move up, each for itself. Stick: they hang together in clusters, with their skins whole. Join: two drops become one. Feed: small drops shrink and large ones grow, and no drop has touched another.
:::

Here are the four, with the names that you find in other books: *creaming*, *flocculation*, *coalescence* and *Ostwald ripening* [@wikipediaemulsion2026].

## Rise {#sec:yol-rise}

Fat is lighter than water, so a drop of fat goes up. How fast? For a ball that moves slowly in a liquid you know the drag from Stokes (@law:vsc-stokes). The lift pushes, the drag holds back, and soon the two are equal. T2 used it for grains that sink. A drop that rises is the same sum with the other sign.

::: law law:yol-creaming (How fast a drop rises) {lean="none: it follows from Stokes' law, which is taken from a source"}
A single drop with the radius $r$ rises in a still liquid with the speed
$$ v = \frac{2 r^2\,\Delta\varrho\,g}{9\eta} , $$ {#eq:yol-creaming}
where $\Delta\varrho$ is the difference of the densities and $\eta$ the viscosity of the liquid outside. With the diameter this is $v = d^2\Delta\varrho\,g/(18\eta)$. It holds for one drop far from all others.
:::

Look at the square. *Half the size, a quarter of the speed.* A tenth of the size, a hundredth of the speed.

::: example ex:yol-rise (An hour in still water)
Oil is 80 kg/m³ lighter than water, and water has $\eta = 1.0$ mPa s. How far do drops of 1, 3 and 10 µm rise in an hour?

For 3 µm:
$$ v = \frac{(3\times10^{-6})^2 \times 80 \times \qty{9.81}{}}{18\times \qty{1.0e-3}{}}\ \text{m/s} = \qty{3.9e-7}{}\ \text{m/s} . $$
Times 3600 s this is 1.4 mm, or 0.14 cm.

| Diameter | Way in an hour | Way in a day |
| --- | --- | --- |
| 1 µm | 0.016 cm | 0.38 cm |
| 3 µm | 0.14 cm | 3.4 cm |
| 10 µm | 1.6 cm | 38 cm |

*What this means.* In a glass that is 8 cm high, drops of 10 µm are at the top after 5 hours. Drops of 1 µm need three weeks. The drops of 1 mm that a fork makes would be up in a few seconds, and for them Stokes' law is no longer right.
:::

::: figure fig:yol-rise-size {fig=e3-10-rise-against-size width=1}
How far a drop of oil rises in an hour in still water, computed with @eq:yol-creaming. Both scales go in steps of ten. The line is twice as steep as in @fig:yol-area-size: ten times larger, a hundred times faster.
:::

::: figure fig:yol-drop-rises {fig=e3-10-drop-that-rises width=1 interactive=drop-that-rises}
The height of a drop in a glass of 8 cm against the time, for three sizes, computed. In the moving picture you set the size and the thickness of the liquid. Before you move the slider, say how much sooner a drop of twice the size is at the top.
:::

The formula shows three things that one can do. Make the drops smaller. Make the liquid outside thicker, for example with starch or a gum. Or bring the two densities closer to each other. The first one helps most, because it counts twice.

Rising does no harm to the drops. Turn the bottle over a few times, and the cream is spread out again.

## Stick {#sec:yol-stick}

Drops that touch can hang together with their skins whole, like grapes. The charge that kept them apart may be gone, because somebody added acid or salt, or because a long molecule ties two drops together.

A cluster is not one large drop. Stir, and it often comes apart. But it *rises* like something large. Raw milk shows this. By @eq:yol-creaming a drop of fat of 3 to 4 µm would need days for the height of a bottle. In truth the cream is up after 12 to 24 hours. The fat of raw cow's milk gathers in clusters, and they rise much faster than single drops [@wikipediamilk2026].

So if an emulsion parts faster than your sum says, look for clusters.

## Join {#sec:yol-join}

::: definition def:yol-coalescence (Coalescence) {lean="none: a definition"}
**Joining of drops**, or *coalescence*, is what happens when the film between two drops tears and their insides run together to one drop.
:::

This is the only one of the four ways in which a skin breaks. And it does not go back. To get the small drops again, somebody has to do the work of the whisk once more, and there must be enough skin.

Drops join when they are pressed together for long, when they are stirred, when their skin is thin, or when crystals of ice or fat stick through it. The right picture of @fig:yol-micrograph shows the result. After five hours of slow stirring the mean drop had grown from 3.4 to 7.9 µm [@serial2022]. In volume this is a factor of $(7.9/3.4)^3 \approx 13$. So on average thirteen drops became one.

## Feed {#sec:yol-feed}

The last way is the strangest one, because nothing touches.

A curved border presses on its inside, as the rubber of a balloon presses on the air in it. The smaller the ball, the stronger the pressure.

::: law law:yol-pressure (The pressure in a small drop) {lean="none: a balance of forces on half a ball, shown in words below"}
In a drop with the radius $r$ and the interfacial tension $\gamma$ the pressure is higher than outside by
$$ \Delta p = \frac{2\gamma}{r} . $$ {#eq:yol-pressure}
The same holds for a bubble of gas in a liquid.
:::

You can see where it comes from. Cut the drop in half in your mind. Along the rim, which is $2\pi r$ long, the border pulls with $2\pi r\gamma$ and holds the halves together. The pressure pushes them apart over the area $\pi r^2$. The two are equal, so $\Delta p = 2\gamma/r$.

::: example ex:yol-pressure (Pressed like a tyre?)
A drop of oil of 1 µm diameter has a skin with $\gamma = 10$ mN/m, which is a round number of ours. What is the pressure inside?
$$ \Delta p = \frac{2\times\qty{0.010}{}\ \text{N/m}}{\qty{0.5e-6}{}\ \text{m}} = \qty{4.0e4}{}\ \text{Pa} = 40\ \text{kPa} . $$
This is two fifths of the pressure of the air. A drop of 10 µm has a tenth of it, 4 kPa.

*Look back.* It also says why it is so hard to make drops of 1 µm with a whisk. A drop resists being pulled apart with about this pressure.
:::

A molecule that is pressed goes away more easily. So oil from a small drop dissolves in the water a little better than oil from a large one. It wanders through the water and settles in a large drop, where the pressure is lower. The small ones shrink and vanish, and the large ones grow (@fig:yol-feeds). Wilhelm Ostwald described this in 1896 for small and large crystals [@wikipediaostwaldripening2026], and you have met it with the ice in Chapter 1 (@sec:jam-crystals).

::: figure fig:yol-feeds {fig=e3-10-small-feeds-large width=1}
A small drop feeds a large one. The pressure in the small one is higher, so its molecules leave more easily. They cross the water one by one. No skin is torn.
:::

In a mayonnaise this way does not count for much, because the fat of food hardly dissolves in water. It counts in a foam. Air does dissolve in water, and so the small bubbles of a foam feed the large ones within minutes to hours.

## Milk before and after {#sec:yol-milk}

The milk in the shop has no layer of cream, not even after a week. What has been done to it?

It was pressed through a narrow gap under high pressure. This is called *homogenization*, and Auguste Gaulin showed a machine for it in Paris in 1900. It tears the drops of fat. From 2 to 4 µm in the mean they come down to about 0.4 µm [@wikipediamilk2026].

::: figure fig:yol-milk {fig=e3-10-milk-before-and-after width=1}
Fat in milk before and after the press, drawn to one scale. The fat is the same amount in both pictures. The old skins do not reach for the new area, and protein of the milk fills the gaps. In a space there are even more small drops than on the paper: about 420 for each large one.
:::

Now compute. Take fat that is 110 kg/m³ lighter than the milk around it, and a viscosity of 1.5 mPa s. A drop of 3 µm rises 3.1 cm in a day. One of 0.4 µm rises half a millimetre. And the same fat has $3/0.4 = 7.5$ times the area. The old skins cannot cover it. Casein and other proteins of the milk go to the bare places, and the new skin does not gather the drops in clusters. So both things that make cream rise are gone.

::: figure fig:yol-check-jar {fig=e3-10-check-which-jar width=1}
For the check below. On the left the emulsion at the start, then three jars of it, some time after somebody put them down.
:::

::: check chk:yol-which-way
Look at the three jars of @fig:yol-check-jar. All three began as the same white emulsion.

1. Which of the four ways has happened in jar A, in jar B and in jar C?
2. In which jars does it help to turn the jar over a few times?
3. In jar C some drops are *smaller* than they were at the start, and no drop was torn. How can that be?
:::

**Look back.** Rise, stick, join, feed. Only one of them breaks the skin, and only two of them make the drops larger. In milk, most drops are far from each other. In a mayonnaise they are not. What happens when there is no way left to rise?
