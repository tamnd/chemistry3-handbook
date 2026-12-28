---
title: Boxes That Are Not Free
---

Where does a dye get a jump of 2 to 3 eV from? A single bond has nothing of this kind to offer, and a single double bond has not either. It takes a long row.

## Who has a jump that fits? {#sec:cfl-who-has-a-jump}

Take a molecule with single bonds only, such as the ones in candle wax. All its electrons sit in σ bonds. The next free places lie far above, and the first jump needs light of less than 200 nm. Such a molecule is clear or white, whatever its size.

Now put in one double bond. Its second pair sits in a π cloud, higher than the σ bonds and less firmly held. Above it stands an empty place, the antibonding cloud π*. For ethene the strong band lies at 171 nm, which is 7.25 eV [@clark2023]. This is still far in the ultraviolet.

Two double bonds with one single bond between them are more than two double bonds. Their π clouds touch over the single bond and form one common cloud. This is called *conjugation*. The highest filled level goes up, the lowest empty one goes down, and the jump gets smaller. Butadiene has its band at 217 nm. With each further double bond in the row the jump shrinks again.

The part of a molecule with the jump that makes its colour is called the *chromophore*, the carrier of the colour. In a molecule like the carrot dye this is not one atom or one bond. It is the whole row.

So here is the first look at a structure: count how many double bonds stand in one unbroken row, with exactly one single bond between two neighbours. Double bonds that are farther apart do not count together.

## The row grows {#sec:cfl-the-row-grows}

::: figure fig:cfl-longer-row {fig=p5-09-longer-row-redder width=1 interactive=longer-row-redder}
Where chains with $q$ double bonds in a row take their light. Filled dots: measured, for chains in a solution [@kuhn1949]. The dashed curve is a free box with the same number of electrons. The solid curve is a box with a gap, from @eq:cfl-gap-that-stays. The coloured field is the light that we see. On the screen you can add double bonds and watch the colour of the solution.
:::

@fig:cfl-longer-row has the measured chains. Kuhn collected them in 1949.

| Double bonds $q$ | 3 | 4 | 5 | 6 | 11 | 12 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Wavelength, nm | 260 | 302 | 346 | 369 | 451 | 475 | 504 |
| Photon, eV | 4.77 | 4.11 | 3.58 | 3.36 | 2.75 | 2.61 | 2.46 |

Now you can answer the prediction. The chain with 5 double bonds takes its light at 346 nm. This is ultraviolet, and the substance has *no colour*. The one with 11 has its band in the blue, and it is yellow to orange. The one with 7 is not in the table. A smooth line through the others puts its band near 395 nm, at the violet edge of our eye. Its foot takes a little violet and blue, and that makes it *pale yellow*.

In a glass the colour begins somewhere between six and eight double bonds. This is a rule for plain chains. Other groups at the ends help, as we shall see.

## The carrot in a box {#sec:cfl-carrot-in-a-box}

Q1 treated some dyes as boxes in which the electrons run freely, and it worked not badly. Let us try the same with the carrot.

::: example ex:cfl-box-for-a-carrot (A free box for a carrot)
*Beta-carotene has 11 double bonds in a row. Where would it take light if its row were a free box?*

There are 22 electrons in the cloud, two from each double bond. The row has 21 bonds from its first to its last atom. Along the axis of the zigzag each bond brings about 123 pm, so $L = 21 \times 123 = 2583$ pm. The electrons fill 11 levels. With @eq:box-gap the first jump is
$$ \Delta E = \frac{h^2}{8m_\mathrm{e}L^2}(22 + 1) = \frac{\qty{0.376}{eV.nm^2}}{(\qty{2.583}{}\ \mathrm{nm})^2} \times 23 = \qty{1.30}{eV}. $$
This is light of 956 nm.

*Look back.* The measured band is at 451 nm, or 2.75 eV. If the box were right, the carrot would take infrared light and would have no colour from this band. The box is wrong by more than a factor of two. A longer box would make it worse.
:::

::: figure fig:cfl-carrot-box {fig=p5-09-carrot-in-a-box width=1}
The levels near the border for the carrot dye. Left, the free box. Middle, a box with a floor that goes up and down with the bonds. Right, the measured jump. The filled levels move down and the empty ones up. In the middle the box ends one bond further out on each side, and the height of the waves is chosen so that the jump is the measured one.
:::

For the dyes of Q1 the box erred by less than a third, and it always gave *too much* energy. Here it gives far too little. So something new must be at work in the carrot. What do the dyes of Q1 have that the carrot does not have?

## Bonds that take turns {#sec:cfl-taking-turns}

::: figure fig:cfl-alternate {fig=p5-09-bonds-that-alternate width=1}
Two chains with their clouds. Above, a dye of Q1: two equally good drawings, so all bonds are alike. Below, a piece of the carrot chain: only one good drawing, so short and long bonds take turns. Under it stand the last filled wave and the first empty one.
:::

A dye of Q1 has a nitrogen at each end and one charge. You can draw the double bonds in two ways, and both ways are equally good. So each bond is halfway between single and double. The floor of the box is flat.

The carrot chain has carbon to its ends. If you move all the double bonds by one place, both ends are left with a lonely electron. This second drawing is bad, and the molecule is not half of it. Its bonds are short, long, short, long.

What does this do to the levels? Look at the two waves in @fig:cfl-alternate. The chain of the carrot has 11 short bonds, and its last filled wave has 11 humps, one on each *short* bond. There the electron is close to two nuclei, and its energy goes down. The first empty wave has one hump more. So in the middle of the chain its humps lie on the *long* bonds. There it is held less well, and its energy goes up. The two levels were close together in the free box. Now they are pushed apart.

This push does not get smaller when the chain gets longer. It comes from the difference between a short and a long bond, and each piece of the chain has it. So Kuhn added a second term [@kuhn1949]. With $q$ double bonds, we can write the photon energy as a straight line in $1/q$:
$$ E(q) \approx E_\infty + \frac{b}{q}. $$ {#eq:cfl-gap-that-stays}
The best line through the chains with 3 to 15 double bonds has $E_\infty = 1.9$ eV and $b = 8.6$ eV. The second term is the box, and it dies out. The first one is the push, and it *stays*.

::: proposition prop:cfl-gap-stays (A chain with bonds that take turns keeps a gap) {lean="none: a model with a fitted line, tested with seven measured chains"}
In a chain with equal bonds the first jump goes to zero when the chain grows. In a chain with short and long bonds by turns it goes to a value above zero.
:::

What does the line say about colour? At $q = 15$ the band stands at 504 nm. Even a chain without an end would take light near 650 nm at the lowest, if we trust the line so far. We should not trust the exact number, because it is a guess far outside the data. But the direction is sure. The carrot family is yellow, orange and red. You will not find a blue one among its plain chains.

And how can a chain get to blue? By making the bonds equal. The dyes of Q1 do it.

::: figure fig:cfl-chain-or-ring {fig=p5-09-chain-or-ring-dye width=1}
Chains with the same number of electrons and two kinds of bonds. Measured wavelengths [@kuhn1949; @lakehead2013]. The squares have the computed colour of the light that is left, for one invented width of the bands.
:::

With 8 electrons, a chain with bonds that take turns has its band at 302 nm. A dye with equal bonds has it at 557 nm. The first substance is clear, and the second one is purple. With 10 electrons the pair is 346 and 650 nm. The number of electrons is the same, and the lengths are similar. The *pattern of the bonds* makes the difference.

## How far to trust it {#sec:cfl-how-far-to-trust}

What can you foretell for a molecule that you have never seen?

- *The direction is safe.* A longer row shifts the band to the red. A group that brings a lone pair to the end of the row makes the common cloud longer, and it does the same. A twist breaks the row, because the clouds no longer stand side by side, and it shifts the band to the blue.
- *The size is a guess.* For plain chains the straight line is right to 0.06 eV, which is 9 nm in the blue. For other molecules look for a relative that has been measured, and start from there.
- *The energy of a jump is not only the gap between two levels.* The electron that has gone up and the place that it has left attract each other, and the other electrons move too. A box knows nothing about it. Q1 goes further.

::: check chk:cfl-order-the-chains
@fig:cfl-check-chains shows four molecules as rows of double and single bonds.

1. Which of them take visible light? Use the table.
2. Two of them have the same number of double bonds, and only one is coloured. Why?
3. Put the two coloured ones in the order of their photon energy.
:::

::: figure fig:cfl-check-chains {fig=p5-09-check-order-the-chains width=1}
For the question. Short thick strokes are double bonds, and thin ones are single bonds. Each molecule is drawn as a straight row.
:::
