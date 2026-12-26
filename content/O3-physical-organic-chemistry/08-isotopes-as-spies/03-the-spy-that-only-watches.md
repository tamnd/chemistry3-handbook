---
title: The Spy That Only Watches
---

Until now the heavy atom sat in the bond that breaks. Now put it beside this place. Its own bond is there before the reaction and after it, and nothing happens to it. You should think that such an atom has nothing to report. But the effects are there. They are small, 10 or 20 percent, and one can measure them well. They tell a thing that the large effect cannot tell: whether a carbon atom is opening or closing on the pass.

::: definition def:kie-secondary (Secondary isotope effect) {lean="none: a definition, with nothing to prove"}
A **secondary isotope effect** is the effect of an isotope whose own bond is neither broken nor made in the reaction. It is *normal* when it is above 1 and *inverse* when it is below 1.
:::

::: figure fig:kie-watcher {fig=o3-08-watcher-beside-the-place width=0.9}
A carbon atom loses its partner X. The coloured hydrogen atom stays where it is. It is an α hydrogen, because it sits on the carbon atom where the change happens. One carbon atom further it would be a β hydrogen.
:::

## More room, softer bends {#sec:kie-opens}

A C−H bond does not only stretch. It also bends, like a stick that you push to the side. How stiff the bend is depends on how crowded the carbon atom is.

A carbon atom with four neighbours is crowded on all sides. Push the hydrogen atom in any direction and it comes near to something. When one neighbour leaves, the other three go into one plane, and above and below the plane there is room (@fig:kie-opens). The bend out of the plane becomes soft. In a well-known estimate its wavenumber falls from 1,350 to 800 cm⁻¹ [@knowles2005kie].

::: figure fig:kie-opens {fig=o3-08-carbon-opens width=1 interactive=kie-opens}
From four neighbours to three. On the left the hydrogen atom is wedged in, on the right it can swing up and down. In the digital book you turn the two molecules and let the bend swing.
:::

A soft bend has its steps close together, for H and for D. So the gap between the two floors gets *smaller* on the way, and we have the story of @sec:kie-gap again, on a small scale. The light molecule has the shorter climb: a normal effect. And in the other direction, when a carbon atom takes a fourth neighbour, the bend gets stiffer and the gap grows. Then the heavy molecule has the shorter climb, and it wins: an inverse effect (@fig:kie-normal-inverse).

::: figure fig:kie-normal-inverse {fig=o3-08-normal-and-inverse width=1}
On the left a carbon atom opens: the gap shrinks up to the pass, and H is faster. On the right it closes: the gap grows, and D is faster.
:::

::: example ex:kie-watcher
**The largest watcher.** *A bend goes from 1,350 to 800 cm⁻¹ on the way to the pass. Deuterium makes each wavenumber smaller by the factor 0.734. What effect do you expect at 25 °C, and what effect on the way back?*

*Solution.* The gap in wavenumbers is $(1 - 0.734) \times 1{,}350 = 359$ at the start and $(1 - 0.734) \times 800 = 213$ on the pass. So 146 cm⁻¹ are lost. As energy this is $\tfrac12 \times 11.96 \times 146 = 874$ J/mol, or 0.87 kJ/mol, and $e^{0.874/2.479} = 1.42$. On the way back the sign changes: $1/1.42 = 0.70$.

*Check.* This is the end of the way, a carbon atom with three neighbours in one plane. On the pass it is only partly open. So measured values should lie between 1 and 1.4, and they do: 1.1 to 1.2 is usual for a carbon atom that opens, and 0.8 to 0.9 for one that closes [@knowles2005kie].
:::

So a heavy molecule can be the faster one. No story about slow atoms can tell you this.

## A sugar with six watchers {#sec:kie-sugar}

Does a real molecule do what the model says? Take glucose in water. Its ring opens and closes all the time, and one form of the ring turns into the other through an open chain. When the ring opens, the first carbon atom loses one of its two oxygen neighbours. So C1 goes from four neighbours to three.

A group in the United States and Canada made glucose with deuterium in one place after the other, and measured the speed of the change with each of them at 25 °C [@lewis2006]. No C−H bond breaks in this reaction. All these hydrogen atoms are watchers.

| Deuterium on | C1 | C2 | C3 | C4 | C5 | C6 (two) |
| ------ | ------ | ------ | ------ | ------ | ------ | ------ |
| $k_\mathrm{H}/k_\mathrm{D}$ | 1.119 | 1.017 | 1.009 | 0.994 | 1.004 | 1.004 |
| error | 0.004 | 0.002 | 0.002 | 0.003 | 0.002 | 0.002 |

The model is right about the place. C1 has 12 percent, and all the others have less than 2 (@fig:kie-scale). And it is right about the sign: C1 opens, and the light molecule is faster. If you had no idea where in the molecule something happens, this table would tell you.

::: figure fig:kie-scale {fig=o3-08-scale-of-watchers width=1}
The six places of glucose on a line from 0.7 to 1.4, with the usual ranges for a carbon atom that opens and one that closes, and the two ends of the model.
:::

## One carbon atom further {#sec:kie-loan}

A hydrogen atom one carbon atom further, in the β place, should be too far away for the bends. Still, when a plus appears on the neighbour, effects of 1.15 to 1.25 are given [@knowles2005kie]. The reason is another one. The empty orbital of the cation is filled a little by the pair of the C−H bond next to it (@fig:kie-loan). A bond that lends its pair is a weaker bond, with a lower wavenumber, and so its gap gets smaller.

::: figure fig:kie-loan {fig=o3-08-loan-of-a-c-h-beside-a-cation width=0.8}
A C−H bond lends a part of its pair to the empty orbital beside it. This works only when the bond stands parallel to the orbital.
:::

This makes the β hydrogen atom a good test for a plus. When a partner comes in from behind while the old one leaves, as in SN2, there is little plus and little loan, and the effect stays near 1.

::: check chk:kie-opens-or-closes
1. For each of the four changes in @fig:kie-check-opens, say whether the marked carbon atom opens or closes, and whether you expect an effect above or below 1.
2. A reaction has the effect 0.88 for an α deuterium atom. Which mechanism can you throw out: one in which a leaving group goes first, or one in which a partner comes first?
3. In an SN2 step one partner comes and one goes at the same time. What do you expect for the α effect?
4. Why is a change of 12 percent for glucose C1 a reason to be sure, and a change of 0.4 percent for C5 not?
:::

::: figure fig:kie-check-opens {fig=o3-08-check-opens-or-closes width=1}
Four changes at a carbon atom, for @chk:kie-opens-or-closes. The coloured atom is the one to judge.
:::
