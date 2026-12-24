---
title: The Circle and the Count
---

Six is a good number for a ring. So what about four? Or eight? If the secret were only "double bonds in a closed ring", then a ring of four carbon atoms with two of them should lie low as well. And a ring of eight with four should be better still.

Chemists believed something like this for a long time, and they tried to make both. The ring of eight was made before the First World War. It behaved like an ordinary alkene [@wikipediacyclooctatetraene2026]. The ring of four was much harder to get. It falls into larger molecules as soon as two of them meet, and it can be studied only when it is locked in below \qty{35}{K}, far colder than liquid nitrogen [@wikipediacyclobutadiene2026].

Six works, and four and eight do not. The reason stands in the levels of the electrons, and you can find these levels with a compass.

## A corner at the bottom {#sec:bnz-corner-down}

You need one result from quantum chemistry. In Volume Q1 it is derived from the matrix of the ring (@law:huc-ring). Here we use it as a tool, and it is a tool that fits on a beer mat.

::: law law:bnz-polygon (The circle with a corner down) {lean="none: a drawing rule for the levels of a ring; it follows from law:huc-ring of Volume Q1"}
Draw a circle and put the ring into it as a regular polygon *with one corner at the bottom*. Each corner is a level of the cloud. The centre of the circle is the energy α of one p orbital that has no partner. The radius is $2\beta$.
:::

Here β is the energy that two neighbours gain when they share an electron. It is a negative number, so a level at $\alpha + 2\beta$ is *lower* than α. In drawings we count from the centre in units of β and leave the α out: the bottom is at 2, the centre is at 0, and the top would be at −2.

::: figure fig:bnz-corner-down {fig=o2-09-corner-down width=1}
Rings with three to eight corners, each in the same circle with one corner at the bottom. The height of a corner is the energy of a level. Corners on the same height are levels with the same energy.
:::

What do all six polygons in @fig:bnz-corner-down have in common? There is one corner at the bottom, and it is always there and always single. Above it the corners come in *pairs*, left and right on the same height. Only a ring with an even number of corners has one more single corner, at the top.

Now fill in the electrons. The lowest level takes two. Each pair of levels takes four. So a ring is *filled up to a full floor* with 2, with 2 + 4 = 6, with 2 + 4 + 4 = 10, and so on. Those are the numbers 2, 6, 10, 14.

::: example ex:bnz-levels (Six corners and four corners)
*Find the levels of a ring of six and of a ring of four, and fill in one electron for each carbon atom.*

*Six corners.* One corner is at the bottom, at 2. The next two lie 60 degrees further around, and their height is $2\cos 60° = 1$. Then come two at $2\cos 120° = -1$, and the last one is at the top, at −2. The levels are 2, 1, 1, −1, −1, −2.

*Fill in six electrons.* Two go to 2, and four go to the two levels at 1. All six are below the centre, and the pair of levels is full (@fig:bnz-six-levels).

*Four corners.* The levels are 2, 0, 0, −2. The two in the middle are *at* the centre.

*Fill in four electrons.* Two go to 2. The other two find two levels of the same energy, so they take one each and stay single, with the same spin. Two half-filled levels: that is the picture of a particle that is ready to react with anything.

*Check.* The sum of all levels must be zero, because what one level gains another one loses. For six: $2 + 1 + 1 - 1 - 1 - 2 = 0$. For four: $2 + 0 + 0 - 2 = 0$.
:::

::: figure fig:bnz-six-levels {fig=o2-09-six-levels-six-electrons width=1}
The levels of benzene with their six electrons. All three filled levels lie below the dotted line, the energy of a p orbital with no partner.
:::

Play with @fig:bnz-polygon-levels. Take each ring, put in the electrons one after the other, and look for the numbers where all is full and nothing is half filled.

::: figure fig:bnz-polygon-levels {fig=o2-09-polygon-levels width=1 interactive=polygon-levels}
Levels from the circle, with electrons. On a screen you choose the ring and the number of electrons, and you read the energy of the cloud in units of β. On paper the ring of six with six electrons is shown.
:::

## Two β for a closed ring {#sec:bnz-two-beta}

How much does benzene gain, in units of β? Add up.

::: derivation der:bnz-two-beta (Eight against six) {lean="none: sums of the levels of a model; the levels come from law:bnz-polygon"}
*The ring.* Two electrons at 2 and four at 1 make
$$ 2 \times 2 + 4 \times 1 = 8. $$
So the cloud of benzene has the energy $6\alpha + 8\beta$.

*Three double bonds that never met.* One double bond has two p orbitals and two levels, at 1 and at −1. Its two electrons sit at 1, so it has $2\alpha + 2\beta$. Three of them have $6\alpha + 6\beta$.

*The difference* is
$$ 8\beta - 6\beta = 2\beta. $$ {#eq:bnz-two-beta}
Since β is negative, the ring lies lower.
:::

Two β is the gap of the first section, seen from the other side. Put the measured 150 kJ/mol in, and one β would be 75 kJ/mol. Do not carry this number to other questions! With colours one finds a β that is far larger. The model leaves out much, and each measurement pays for this in its own way (@sec:huc-what-beta-hides). The *signs* and the *pattern* are what we keep.

## The ring that fails {#sec:bnz-four-fails}

Now do the same for four electrons in a ring of four (@fig:bnz-four-levels). The sum is $2 \times 2 + 2 \times 0 = 4$. Two separate double bonds have $2 \times 2 = 4$ as well. The gain is zero.

::: figure fig:bnz-four-levels {fig=o2-09-four-levels-four-electrons width=1}
The levels of a square of four carbon atoms, on paper. The last two electrons stay single, in two levels with the energy of a p orbital that has no partner. The ring has gained nothing.
:::

Zero sounds harmless. But an *open* chain of four carbon atoms with two double bonds has 4.47, so the chain is better than the ring. Closing the chain costs something. Compare this with six, where the chain has 6.99 and the ring has 8. There, closing the chain is a gain.

::: figure fig:bnz-ring-or-chain {fig=o2-09-ring-against-chain width=1}
What a chain gains or loses when it closes to a ring, in units of β, with one electron for each carbon atom. Above the line the ring is better, and below it the chain.
:::

@fig:bnz-ring-or-chain shows a zigzag, 6 up, 10 and 14 up, 4 down. (The ring of eight stands a little above the line, and still it does not work. If a flat ring gains nearly nothing, any small trouble is enough to bend it, and you will see the trouble in a minute.)

What does a molecule do when its square shape gives it nothing? It leaves the square. Cyclobutadiene is a *rectangle*, with two short bonds and two long ones (@fig:bnz-rectangle).

::: figure fig:bnz-rectangle {fig=o2-09-cyclobutadiene-is-a-rectangle width=1}
Two rings that made different choices. The ring of six has six equal bonds. The ring of four has two short and two long ones, so its two drawings are two molecules, and between them stands an arrow of reaction.
:::

Look at the arrows in this figure, since they say something that is easy to miss. For benzene, ↔ joins two drawings of *one* molecule. For cyclobutadiene the two drawings have their atoms at different places. They are two molecules, and ⇌ is the right sign. Kekulé's picture of 1872, two forms that change into each other, was right after all, for a ring that he never saw.

And the ring of eight? A flat ring with eight corners has angles of 135°. Carbon atoms with three partners fit best to 120°, so the ring has a reason to bend, and the electrons give it no reason to stay flat. It bends into a tub, with angles of 126.1° [@wikipediacyclooctatetraene2026]. Turn it in @fig:bnz-tub.

::: figure fig:bnz-tub {fig=o2-09-bent-ring-of-eight width=1 interactive=bent-ring-of-eight}
Cyclooctatetraene, a ring of eight with four double bonds. It is shaped like a tub. The p orbitals of neighbouring double bonds point in different directions, 58° apart. On a screen you turn it, and you can lay a flat ring beside it.
:::

In a tub the p orbitals of one double bond are turned against those of the next one. With angles of 126.1° in the ring the turn is 58°, and about half of the overlap is lost. So there are four ordinary double bonds, long and short in turn, and they do what double bonds do. They also give their full heat with hydrogen, and you will work with this heat in the problems.

## Four questions {#sec:bnz-four-questions}

Now all is there. Let us give the good case a name.

::: definition def:bnz-aromaticity (Aromaticity) {lean="none: a definition, with nothing to prove"}
**Aromaticity** is the extra stability of a flat, closed ring of p orbitals whose electrons fill all the levels below the centre of the circle and leave none half full. A molecule or an ion with such a ring is called *aromatic*.
:::

::: law law:bnz-four-questions (Four questions for a ring) {lean="none: a working rule for molecules; the count in question 4 is law:huc-four-n-plus-two of Volume Q1"}
A ring is aromatic if you can answer yes four times.

1. Is there a *closed ring*?
2. Is it *flat*, or can it be?
3. Has *each* atom of the ring a p orbital that stands on the ring?
4. Are there $4n + 2$ electrons in these p orbitals, with $n = 0, 1, 2, \ldots$, so 2, 6, 10, 14 and so on?
:::

The numbers in question 4 are those that you found with the circle. Ask in this order, and stop at the first no. @fig:bnz-path shows the questions as four gates.

::: figure fig:bnz-path {fig=o2-09-four-questions-path width=1}
Four gates. A ring that passes all of them is aromatic. At each gate one molecule is sent away, and it stands under the gate where it had to stop.
:::

Many people count first, because counting is easy. Then a ring of seven with three double bonds looks aromatic, for it has six electrons. But one of its carbon atoms has four single bonds and no p orbital to give. The ring of electrons is cut there. The third question stops it.

What if we help it? Take one hydrogen atom away from this carbon atom, *together with its pair*. Now the atom has an empty p orbital. The ring is closed, it has seven places and six electrons, and a plus charge. It is the ion of Doering and Knox (@sec:huc-ions-of-rings), and its salts can be stored.

In the ring of five it goes the other way (@fig:bnz-ions). Cyclopentadiene has two double bonds and one carbon atom with four single bonds. Take a hydrogen atom away *without* its pair, as a proton. The pair stays behind in a p orbital. Four and two make six.

::: figure fig:bnz-ions {fig=o2-09-rings-with-a-charge width=1}
Two rings that become aromatic with a charge. The ring of five gives away a proton and keeps the pair. The ring of seven gives away a hydrogen atom with its pair. Both end with six electrons.
:::

This shows in a number. For a C−H bond, cyclopentadiene is a strong acid. Its p$K_\mathrm{a}$ is 16, near the one of water [@wikipediacyclopentadiene2026]. An ordinary hydrogen atom at a double bond, as in ethene, has 44 (@sec:whe-orbital). That is 28 powers of ten, and the count of six has a large part in it.

::: example ex:bnz-ring-of-three (The smallest one)
*Is the ring of three carbon atoms with a plus charge, $\ce{C3H3+}$, aromatic?*

*Closed ring?* Yes, three carbon atoms.

*Flat?* Three points always lie in one plane. Yes.

*A p orbital on each atom?* Two atoms belong to the double bond, and the third has an empty p orbital, because it has the plus charge. Yes.

*The count.* There are only the two electrons of the double bond. With $n = 0$ the rule asks for 2. Yes.

*Check with the circle.* A triangle with a corner down has the levels 2, −1 and −1. Two electrons at 2 make 4, and the double bond with an empty neighbour that it does not touch has 2. The gain is $2\beta$, the same as for benzene. (With *two electrons more* the ion with a minus sign would have to put them at −1, above the centre. No gain there.)
:::

::: check chk:bnz-test
1. Test the six rings in @fig:bnz-check-rings with the four questions. For each no, say which question gave it.
2. How many electrons must a flat ring of *nine* carbon atoms have to be aromatic, if it has a charge of one, plus or minus? Which of the two charges is it?
3. The ring of eight can take up two electrons and becomes $\ce{C8H8^{2-}}$, which is flat. Explain it with the circle.
4. A friend counts the electrons of the ring of eight and says: "Eight is an even number, so all electrons have a partner, so it is fine." Which half-sentence is wrong?
:::

::: figure fig:bnz-check-rings {fig=o2-09-check-test-six-rings width=1}
For question 1. Six rings, some of them with a charge.
:::
