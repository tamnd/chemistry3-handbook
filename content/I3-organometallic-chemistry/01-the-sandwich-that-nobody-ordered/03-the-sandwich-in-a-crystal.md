---
title: The Sandwich in a Crystal
---

A drawing that has survived three measurements still has no size. For that one needs distances. They come from two places: from a gas, where the molecules fly one by one and scatter electrons, and from crystals, where X-rays do the same work.

## Ten equal distances {#sec:snd-ten-equal}

In the gas there are two numbers [@wikipediaferrocene2026]. From iron to carbon it is 206.4 pm, ten times the same. From carbon to its neighbour in the ring it is 144.0 pm, also ten times. In benzene this distance is 139 or 140 pm, and a single bond between two carbon atoms has 154 pm. So the bonds in the ring lie between one and two lines, and none of the five is special.

::: figure fig:snd-in-space {fig=i3-01-ferrocene-in-space width=1 interactive=ferrocene-in-space}
Ferrocene with the distances of the gas, the hydrogen atoms in the planes of the rings. On the screen you can turn one ring against the other. Watch the readout: the angle changes, and the ten distances to iron do not.
:::

From these two numbers you get all the rest with a triangle. A ring of five with the side 144.0 pm has its corners at $144.0/(2 \sin 36°) = 122.5$ pm from its middle. Iron stands straight above this middle. So its height is

$$\sqrt{\qty{206.4}{}^2 - \qty{122.5}{}^2} = \qty{166.1}{}\ \text{pm}.$$

The two rings are twice as far apart, 332 pm. That is about the distance of two layers in graphite. The iron atom has just the size to fill the gap. This is luck, if you like, but a good deal hangs on it.

::: pitfall pit:snd-two-distances (Which distance is meant?)
"Iron is 166 pm from the ring" and "iron is 206 pm from the ring" can both be right. The first goes to the *middle* of the ring, where there is no atom. The second goes to a *carbon atom*. Papers and tables use both, and they do not always say which.
:::

## The rings turn {#sec:snd-rings-turn}

Look at the sandwich from above. The upper ring can stand with its corners over the corners of the lower one. Or it can be turned by 36°, and its corners stand over the gaps. The first form is called *eclipsed*, the second *staggered*. All ten distances to iron are the same in both.

::: figure fig:snd-ring-above-ring {fig=i3-01-ring-above-ring width=1}
From above. Corner over corner, turned by 9°, and corner over gap. The lower ring is drawn with an open line.
:::

Which one is the right one? In the gas the lowest form has corner over corner. To get to the other one the molecule has to go over a small hill of 3.8 kJ/mol, and this number is uncertain by about 1.3 [@katrusiak2023]. In the crystal another experiment gave 4.4 with an error of 0.5 [@polarmetallocenes2019].

Is that much? At room temperature the push of heat, $RT$, is 2.5 kJ/mol. The hill is less than twice as high. So the rings turn all the time, a little hesitating at the bottoms. Remember the hydrogen atoms of the last section. The five of one ring need no trick to be alike, because they are alike in each picture. But if somebody asked in which of two positions the ring stands, the answer would be a mean.

::: figure fig:snd-turning {fig=i3-01-turning-costs-little width=1}
The energy against the angle between the rings. The shape is a model, five equal hills in one turn. Only the height was measured, 3.8 kJ/mol, and the band shows its error. The dashed line is $RT$ at 298 K.
:::

## A blurred ring {#sec:snd-blurred}

Now the crystal, and here is a story in which everybody measured well and the answer was still wrong for some years.

The first X-ray studies said: corner over gap. Then in 1960 Willis looked with neutrons, which see hydrogen well, and he found that the rings of a warm crystal do not have *one* place [@katrusiak2023]. What had happened?

X-rays do not look at a molecule. They look at all the molecules of the crystal at once and give their mean. If all stand in the same way, the mean is a sharp picture. If the rings stand a little to the left in some molecules and a little to the right in others, the mean is a ring of ten faint spots, or a blur.

::: figure fig:snd-blurred {fig=i3-01-a-blurred-ring width=1}
Simulated with a fixed seed. Left, one ring. In the middle, 40 rings that all stand in one of two ways, laid on top of each other. Right, 40 rings that turn freely. The record of a crystal can only show the sum.
:::

This is what *disorder* means in a crystal. It does not mean that the crystal is a heap. The iron atoms stand in perfect rows. But from cell to cell one part of the molecule stands in different ways, and the record gives each way with its share.

A record of 2015, measured at 298 K, has two places for the ring, with the shares 0.69 and 0.31 [@cod7033930]. The two are turned by about 34° against each other. We have computed the distances from it. For the larger share iron is 202 to 207 pm from the five carbon atoms. For the smaller one it is 198 to 207 pm, and from carbon to carbon you find anything from 133 to 147 pm. Does that mean that the bonds of some rings are uneven? It does not. Those are the marks of a blurred photograph, and nobody should build a theory on them.

And the "corner over gap"? In this crystal iron sits on a point through which everything is mirrored: for each atom above there is one below on the opposite side (@sec:kal-inversion). A five-cornered ring that is put through such a point comes out turned by 36°. So the *mean* of the crystal must have its corners over gaps, whatever the single molecules do. The symmetry of the crowd was read as the shape of the member.

What did single molecules do? The careful neutron work gave ring places that lie 9° to 16° away from the staggered form [@katrusiak2023]. A cold crystal shows it better.

::: figure fig:snd-cold-warm {fig=i3-01-cold-and-warm-crystal width=1}
The three forms of the crystal and the angle between the rings. Warm: two places for each ring, and only the mean is staggered. Below 164 K the rings stand in order, about 9° away from corner over corner. In the third form, also found in the cold, corner stands over corner.
:::

Below 164 K the disorder goes away, and the rings stand 9° from corner over corner. In the coldest form it is 0°, as in the gas [@katrusiak2023]. The crystal and the lone molecule agree, once one asks the crystal in the cold.

What did we learn about the sandwich? Its ten distances were never in doubt. The one thing in it that was argued about for years was the thing that costs hardly any energy. This is often so. What costs little, wobbles, and what wobbles is hard to measure.

::: check chk:snd-read-distances
@fig:snd-check-distances has the distances of three sandwiches from crystals.

1. Which column is the longer side of a triangle, and which is its height?
2. Compute the distance between the two rings of nickelocene.
3. In dibenzenechromium the height is smaller than in ferrocene, and yet chromium is farther from the carbon atoms. How can that be?
:::

::: figure fig:snd-check-distances {fig=i3-01-check-read-the-distances width=1}
For @chk:snd-read-distances. Distances computed from the records of crystals. For the two warm crystals we took the place of the ring with the larger share.
:::
