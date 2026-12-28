---
title: Twins and a soft vibration
---

Quartz goes over 573 °C and back, and everything leans again. But *which way* does it lean?

## Two ways to lean {#sec:flp-two-ways}

In the hot form the tetrahedra stand straight. Straight is a middle position, and from the middle one can lean to the left or to the right. Neither side is better. The energy is the same, because the hot crystal looks the same after a half turn about its main axis, and this half turn makes one lean out of the other.

Now cool a large crystal. The change begins at several places at once, and each place takes its side by chance. The parts grow, they meet, and at the border they do not agree.

::: figure fig:flp-two-ways {fig=m2-14-two-ways-to-lean width=1}
A flat net that stands straight in the heat. In the cold the upper part leans to one side and the lower part to the other. The atoms of the red row belong to both. For the row it makes no difference on which side it is.
:::

::: definition def:flp-twin (Twin) {concept=twinning lean="none: a definition of a word, with nothing to prove"}
Two parts of one solid form a twin when they have the same structure in two positions, and one move brings one position into the other, a move that the crystal itself does not have. This is called **twinning**.
:::

The last words are important. If the crystal *had* the move, the two positions would be the same, and there would be no border. So the moves that a crystal loses on cooling are the moves that make its twins. That gives you a way to count.

::: derivation der:flp-ways (How many ways to lean) {lean="none: a count of moves in one paragraph; the general statement on groups is in Volume F7"}
Let the hot form have $N$ moves, and let the cold form keep $n$ of them. Take one piece of the cold form and apply all $N$ moves to it, one after the other. Each result is a cold piece that could have come just as well. But $n$ of the moves give the same piece again. So the $N$ results fall into groups of $n$ that look alike, and the number of different positions is $N/n$.
:::

For quartz this is $12/6 = 2$. For barium titanate the cube has 48 moves. In the cold the small ion goes a little toward one face, and only 8 moves leave this as it is. So there are $48/8 = 6$ ways, one for each face of the cube. You could have counted that without a formula, and it is good when both agree.

## A plate that works against itself {#sec:flp-press}

Now you can answer the question about the clock. A fork that was over 573 °C is cold quartz again, but it is a *patchwork*. The half turn that relates the two parts turns an arrow of charge around. So under the same push one part gives plus on the right, and the other part gives plus on the left (@fig:flp-press).

::: figure fig:flp-press {fig=m2-14-press-and-charge width=1 interactive=press-and-charge}
A pressed plate of cold quartz. The lower part is a twin. The red arrow is the sum over all rows. In the moving figure you choose how large the twin is.
:::

A share $s$ of twin takes away its own charge and as much from the rest, so $1-2s$ is left. With three rows of ten it is 40 percent. At one half nothing is left. The plate is quartz, pure, cold and without a crack, and it is silent. This is why a crystal for a clock may not pass the change on its way [@wikipediacrystaloscillator2026].

And you do not see it. Both parts have the same colour, the same density, the same hardness, even the same powder pattern. A push shows the difference.

## Twins that you can see {#sec:flp-minerals}

Twins do not only come from a change of form. There are three ways to them [@wikipediacrystaltwinning2026]:

- *Growth.* A layer begins in the wrong position, and all later layers follow it. The twin is as old as the crystal.
- *Change of form.* This is the way of quartz at 573 °C.
- *A push from the side.* Rows of atoms shift one after the other, until a part of the crystal leans the other way. Calcite does this in stones that were pressed in the mountains.

::: figure fig:flp-minerals {fig=m2-14-twins-in-minerals width=1}
Three drawings of twins. In gypsum two crystals share a plane, and at the top they leave a notch like the tail of a swallow [@wikipediacrystaltwinning2026]. In fluorite two cubes go through each other. In quartz the parts can be hidden inside one column.
:::

How do you know a twin from two crystals that only grew side by side by chance? Look for the notch. A single crystal that grows freely has flat faces and corners that point outward. A corner that points *inward* says that two parts meet there. Then measure the angle between the parts. By chance it could be anything. In a twin it is always the same angle, in each piece from each country, because it comes from the structure.

The *shared plane* is the place where the two parts fit. In the simplest twins it is a mirror. Look along the rows of atoms: the shared row is the one on which the slant changes its direction.

::: check chk:flp-find-the-plane
::: figure fig:flp-check-plane {fig=m2-14-check-find-the-plane width=1}
Atoms of a twin, and four lines.
:::

1. Which line in @fig:flp-check-plane is the shared plane? How did you find it?
2. A solid has 16 moves in the hot form and 4 in the cold one. How many positions can the cold parts have?
3. A plate of quartz has 20 percent of twin. How much of its charge is left under a push?
4. A friend finds a notch in a crystal of gypsum and says: "It is broken." Which two things would you look at?
:::

## A vibration that gets slow {#sec:flp-soft}

One question is left. How does a net know that it has to lean?

It does not know. It *tries* all the time. In a warm crystal nothing stands still. In the hot form the tetrahedra swing about their straight position, to the left, to the right, and back. This is one of the vibrations of the crystal. It has a frequency, as a swing in a garden has one, and the frequency says how strongly the crystal pulls the tetrahedra back to the middle.

Now cool the crystal. In many solids this pull gets weaker and weaker as the change comes near. The swing gets slow. When nothing pulls back any more, the net goes to one side and does not return. This is called a *soft mode*, and the change is a vibration that stopped half way [@dove1997]. People have watched it. In strontium titanate, a relative of barium titanate, neutrons and scattered light both show a vibration that gets slow. In it the octahedra of oxygen swing from side to side, and in the cold they stand turned, on the same way on which they swung.

::: figure fig:flp-soft {fig=m2-14-vibration-gets-slow width=1}
Left, the simplest model, in which the pull is proportional to the distance from the change. The frequency at 100 degrees above it is called 100 percent. Right, the lean of the tetrahedra in quartz, computed from measured places [@codkihara2026].
:::

The simplest model needs one line. For a swing the frequency is proportional to the square root of the pull. If the pull grows in proportion to $T - T_0$, then

$$ \nu \propto \sqrt{T-T_0}. $$ {#eq:flp-soft}

So at a quarter of the distance the frequency is one half, and at a hundredth of it one tenth. The curve runs steeply into zero. In many measurements the frequency does follow this root [@dove1997].

Is quartz like this? Only in part, and the right picture shows it. If the change were a perfect case of the model, the lean would grow from zero, slowly, without any jump. In the data it is 16 degrees, then 10, then 8, and then suddenly nothing. The net does not wait until the pull has gone to zero. It jumps a little before. So quartz has something of both: a long approach, in which it straightens up by itself, and a jump at the end, with heat and with a step in the volume. The step is what breaks the plate.
