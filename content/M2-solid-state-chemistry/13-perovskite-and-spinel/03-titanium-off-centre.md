---
title: Titanium off centre
---

Calcium was too small for its room. Barium is too large. Its factor is 1.06. The octahedra cannot lean now, because leaning makes the room smaller. What happens?

## The frame is held open {#sec:pvk-held-open}

Compare two cubes. Strontium titanate has the edge 390.53 pm. Barium titanate at 140 °C has 400.97 pm [@wikipediabariumtitanate2026]. The octahedron is the same, one titanium and six oxide ions. In the first crystal titanium has its oxide ions at 195.3 pm on all sides. In the second one they are at 200.5 pm. The big barium ion holds the frame open, and titanium has 5 pm of free space on each side.

A titanium ion in the middle of six walls that are all a little too far away. Would you stay in the middle? You could go to one wall and leave the other one. Then you have one short bond and one long bond in place of two that are both too long.

This is what titanium does, as soon as the crystal is cool enough. Below about 120 °C the cube gets longer along one edge [@wikipediabariumtitanate2026], and in the long direction titanium moves toward one of its oxide ions (@fig:pvk-shift-of-titanium).

::: figure fig:pvk-shift-of-titanium {fig=m2-13-shift-of-titanium width=1 interactive=shift-of-titanium}
The octahedron in barium titanate from the side. Left: the hot cube. Right: near room temperature. The six distances are computed from a record [@cod2100858], and the shift is drawn four times too large.
:::

::: example ex:pvk-shift (Two records of one shift)
*The question.* How far does titanium move? Two groups have measured it, and we compute the distances from both records.

| Distance from Ti, pm | Record of 1992 [@cod2100858] | Record of 2009 [@cod1513252] |
| ---------------- | -----: | -----: |
| the near oxygen | 187.2 | 175.0 |
| four at the side | 200.4 | 200.9 |
| the far oxygen | 214.6 | 229.1 |

*The shift* against the middle of the near and the far oxygen: $\frac12(214.6-187.2) = 14$ pm in the first record, and $\frac12(229.1-175.0) = 27$ pm in the second.

*Which one is right?* Both say the same thing about the direction and disagree about the length. The second paper gives the place of the oxide ion with an error of 0.013 of the edge, and this is 5 pm. The first one gives an error of 0.005 of the edge or less. So the first record says more, and we use it from here on.

*What it says.* Titanium moves by about 14 pm. This is 7 percent of a bond. The four oxide ions at the side do not notice much.
:::

A list of distances often looks as if it were cut in stone. Here you see that it is not. X-rays are scattered by electrons, and an oxide ion has 10 of them against 54 of barium. It is hard to see a weak lamp beside a strong one.

## Off centre means a voltage {#sec:pvk-off-centre}

A shift of 14 pm would be a small thing, if ions had no charge. But titanium carries +4, and the oxide ions carry −2. When positive charge goes up and negative charge goes down, the cell gets a plus end and a minus end. It has an electric moment (@eq:sha-dipole).

Could a perfect cube have one? You know the answer from molecules. A shape with a centre has no moment, because for each charge there is an equal one on the other side (@sec:fbd-five). The ideal cube has a centre, in the middle of the octahedron. A leaned frame like calcium titanate has centres too, on each titanium ion. Only when titanium leaves the middle, the centre is lost (@sec:brk-crystal). So without a shift there is no moment in any perovskite. The voltage begins where the cube ends.

And all cells of a region shift in the same direction. Each moment pulls on its neighbours, plus end to minus end. So the small moments add up, and the crystal has a plus face and a minus face. How much charge is this? You estimate it in @exr:pvk-charge-on-the-face, from three numbers of the record.

## A crystal that can be switched {#sec:pvk-switch}

Titanium could go up. It could also go down. Both are equally good, since the cube does not know up from down. Draw the energy against the shift, and you get a curve with two bottoms and a hill between them (@fig:pvk-well-with-two-bottoms).

::: figure fig:pvk-well-with-two-bottoms {fig=m2-13-well-with-two-bottoms width=1}
The energy of the crystal against the shift of titanium, as a sketch from a model. In the hot crystal the middle is the best place. In the cool crystal the middle is a hill.
:::

::: derivation der:pvk-two-bottoms (Two bottoms from two terms) {lean="none: the slope of a polynomial set to zero, for a model of the energy"}
**The model.** Let $s$ be the shift. The curve must be the same for $s$ and $-s$. The simplest one with two bottoms is
$$ E(s) = -A\,s^2+B\,s^4 , $$
with $A$ and $B$ positive. The first term is what titanium wins by leaving the middle, the second is the wall.

**The bottoms.** The slope is $-2As+4Bs^3$. It is zero at $s = 0$, the top of the hill, and at
$$ s_0 = \pm\sqrt{\frac{A}{2B}} . $$

**The height of the hill.** Put $s_0$ into the energy: $E(s_0) = -\dfrac{A^2}{4B}$.

**What heat does.** In a hot crystal all ions swing, and the middle becomes the better place on average. In the model this means that the sign of the first term changes. Then only one bottom is left, at $s = 0$.
:::

Now lay a voltage on the crystal. The field pulls titanium in one direction and oxygen in the other. If the voltage is weak, titanium stays in its bottom. If it is strong enough, all the titanium ions of a region go over the hill, and the moment points the other way. Take the voltage off, and they stay there.

::: definition def:pvk-ferroelectric (Ferroelectric) {lean="none: a definition, with nothing to prove"}
A solid shows [[ferroelectricity]] if it has an electric moment without a voltage, and if a voltage can turn this moment around. The moment of one cubic metre is the **polarization** $P$, in C/m². It is the charge on one square metre of the face.
:::

::: figure fig:pvk-loop-of-a-switch {fig=m2-13-loop-of-a-switch width=1}
A sketch of the charge on the face of a ferroelectric against the voltage. Follow the arrows. At zero voltage there are two answers, and which one you find depends on what was done before.
:::

The figure is a loop (@fig:pvk-loop-of-a-switch). At zero voltage the crystal can hold plus or minus, and it remembers the last one. A thing that remembers one of two is a memory for one bit. Thin ferroelectric layers are used in this way, as memory in computers and in cards that are read by radio [@wikipediaferroelectricity2026].

The name is a trap. *Ferro* means iron, and most ferroelectrics hold no iron at all. The first one was found in 1920 by Joseph Valasek in a salt of tartaric acid. He had seen loops like this in the books on iron magnets, and so the name came over [@wikipediaferroelectricity2026].

## Four forms in a row {#sec:pvk-four-forms}

Barium titanate does not stop at one shift. Cool it further, and it changes twice more [@wikipediabariumtitanate2026].

| Form | Below about | Titanium goes toward | Edges of the small cell, pm |
| ------------ | -----: | ---------------- | -------------------------- |
| cube | | nowhere, on average | 401.0 |
| tetragonal | 120 °C | a corner of the octahedron | 399.3, 399.3, 403.7 |
| orthorhombic | 5 °C | an edge | 398.4, 401.8, 401.8 |
| rhombohedral | −90 °C | a face | 400.4, 400.4, 400.4 |

::: figure fig:pvk-four-forms-in-a-row {fig=m2-13-four-forms-in-a-row width=1}
The edges of the small cell of barium titanate at four temperatures [@wikipediabariumtitanate2026]. The broken lines stand at the changes. The sign above shows the way of titanium in the octahedron.
:::

Follow titanium. First it goes to one oxide ion, then between two, then between three. All octahedra keep their shared corners. In the last form all three edges are equal again. Is it a cube once more? No. Its angles are 89.84° and not 90°. (For the third form the source gives a larger cell. We halved its two diagonals.)

This is a good crystal for learning caution. Three equal edges do not make a cube. And the ion does not sit "in the middle" of the hot cube either: a record gives the *mean* of many cells and many moments.

## Why titanium and not zirconium? {#sec:pvk-why-titanium}

Free space alone is not enough. Barium zirconate, $\ce{BaZrO3}$, has a factor of 1.00. Barium stannate, $\ce{BaSnO3}$, has 1.02. Let us not ask only about size. Ask what titanium *gains* when it goes to one wall.

Ti⁴⁺ has no d electrons. Its five d orbitals are empty, and they lie not far above the filled p orbitals of oxygen. In the middle of the octahedron, symmetry keeps them apart. When titanium moves, they can mix. The filled level goes down, the empty one goes up, and only the lower one holds electrons (@fig:pvk-electrons-help-the-shift). So the crystal wins energy. You have met this twice: a chain of atoms that pairs up by itself (@sec:rtb-by-itself), and the two levels that help each other (@der:brk-two-levels).

::: figure fig:pvk-electrons-help-the-shift {fig=m2-13-electrons-help-the-shift width=1}
Why the shift can pay. Left: titanium in the middle, and the two levels do not mix. Right: titanium near one oxide ion, and the filled level is pushed down.
:::

It is a gain against a cost. The gain is large if the empty level is near. The cost is the push of the closed shells, and it is small if the room is wide. So barium titanate has both on its side. Strontium titanate has the same empty orbitals, but its frame is 5 pm tighter, and at room temperature its titanium sits in the middle. We have no numbers here that could test this story, and F7 warns you that such a story can always be told. Take it as a reason to look and not as a proof.

::: figure fig:pvk-check-can-it-switch {fig=m2-13-check-can-it-switch width=1}
For the check: three octahedra from the side. The small ball is the B ion.
:::

::: check chk:titanium-off-centre
1. Which of the three drawings in @fig:pvk-check-can-it-switch can belong to a ferroelectric? Which rule do you use?
2. A crystal of barium titanate is heated to 200 °C and cooled again. Will it remember which face was the plus face?
3. Why can calcium titanate have bent links and still no moment?
:::
