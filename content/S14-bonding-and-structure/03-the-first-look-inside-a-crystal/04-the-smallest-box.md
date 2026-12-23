---
title: The smallest box
---

You have a distance now, 282 pm. But a distance is not yet a structure. Which ion stands where? The Braggs found it with a box, a balance, and a second crystal.

## A box that repeats {#sec:brg-a-box-that-repeats}

Think of a wall paper with flowers. You need not describe each flower on the wall. You describe one piece, and you say: repeat it. A crystal is a wall paper in three directions. The piece is a small box, and its name is the *[unit cell]{.idx}*.

::: definition def:brg-unit-cell (Unit cell) {lean="none: a definition, with nothing to prove"}
The *unit cell* is a small box from which you can build the whole crystal, when you put copies of it side by side in all directions.
:::

@fig:brg-count-the-box shows the box of salt. The large balls are $\ce{Cl-}$ and the small ones are $\ce{Na+}$. A chloride ion stands on each corner and in the middle of each face. A sodium ion stands in the middle of each edge, and one stands in the centre.

::: figure fig:brg-count-the-box {fig=s14-03-count-the-box width=1 interactive=count-the-box}
The unit cell of rock salt, four times: with its corners lit, then its faces, its edges and its centre. This picture is wrong about the gaps: in salt the ions touch. They are drawn small so that you can see through.
:::

How many ions are in the box? If you count the balls, you get 14 chloride ions and 13 sodium ions. That cannot be right, because salt has as many of one as of the other. Where is the mistake?

## Count the shares {#sec:brg-count-the-shares}

The next box begins where this one ends. So a ball on a corner is not yours only. Look at @fig:brg-one-of-eight.

::: figure fig:brg-one-of-eight {fig=s14-03-one-of-eight width=1}
A ball on a corner belongs to eight boxes, a ball on an edge to four, and a ball on a face to two.
:::

Think of the corner of a garden where four gardens meet. The post there belongs to each of them by a quarter. In a crystal, four boxes meet at a corner below and four more above.

::: example ex:brg-count-the-cell (Count the box of salt)
How many ions of each kind belong to one unit cell of salt?

| Place | How many | Share of each | Together |
| ------------ | ------------ | ------------ | ------------ |
| $\ce{Cl-}$ on corners | 8 | 1/8 | 1 |
| $\ce{Cl-}$ on faces | 6 | 1/2 | 3 |
| $\ce{Na+}$ on edges | 12 | 1/4 | 3 |
| $\ce{Na+}$ in the centre | 1 | 1 | 1 |

That makes 4 chloride ions and 4 sodium ions. The box has four pairs, one plus for each minus, and the formula $\ce{NaCl}$ comes out.
:::

You can hold this box in your hand. Copy the net in @fig:brg-box-of-corners on stiff paper, cut it out with scissors, and fold it. On each corner of the paper box you see one eighth of a ball. Put eight such boxes together, and one whole ball is in the middle.

::: figure fig:brg-box-of-corners {fig=s14-03-box-of-corners width=1}
A net of the box of salt. Each of the six sides is the same. Fold along the thin lines, and glue the tabs.
:::

::: misconception mis:brg-box-is-a-thing (The box is a thing in the crystal)
There are no walls in salt, and no box can be taken out. The lines are drawn by us, as the lines on a map are. You may put the corner of the box on a sodium ion as well. Then the box looks different, and the count of @sec:brg-count-the-shares gives 4 and 4 again. We found no study on this mistake.
:::

::: check chk:brg-corner-atoms
A metal has a box with one atom on each corner and nothing else. How many atoms belong to one box?
:::

## The balance has the last word {#sec:brg-the-balance-has-the-last-word}

Is the box right? A picture that fits the angles is good. A second test that has nothing to do with X-rays is better. Bragg took a balance.

The edge of the box is two layers long, so it is 564 pm. In the box are four pairs. The mass of a pair is known from the table of the elements. So you can compute how heavy one cubic centimetre must be.

::: example ex:brg-density (From the box to the balance)
The edge of the cell of $\ce{NaCl}$ is 564 pm, which is $5.64 \times 10^{-8}$ cm. In it are four pairs with $22.99 + 35.45 = 58.44$ u each. One u is $1.6605 \times 10^{-24}$ g. What is the density of salt?

The mass in the box is $4 \times 58.44 \times 1.6605 \times 10^{-24} = 3.882 \times 10^{-22}$ g.

The volume of the box is $(5.64 \times 10^{-8})^3 = 1.794 \times 10^{-22}$ cm³.

The density is
$$ \frac{\qty{3.882e-22}{}}{\qty{1.794e-22}{}} = \qty{2.16}{}\ \mathrm{g/cm^3}. $$
A balance and a measuring cylinder give 2.17 g/cm³ [@pubchemsalt2026].
:::

With two pairs in the box the density would be 1.08 g/cm³, and with eight pairs 4.33 g/cm³. No other whole number fits. @fig:brg-density-closes-the-case shows the way from the box to the grain.

::: figure fig:brg-density-closes-the-case {fig=s14-03-density-closes-the-case width=1}
From one box to a cube of 1 mm. The picture is wrong about the scale: a cube of 1 mm has almost two million boxes along each edge.
:::

One point must be said openly. In 1912 nobody knew the wavelength of the rays. So Bragg had to go this way *backwards*. He took the density from the balance and the count from his picture, and he got the edge of the box. With the edge and the angle he got the wavelength. Then salt can no longer be the test, because it was used up. The test is the next crystal: one wavelength must fit all of them.

It did. The angles of $\ce{NaCl}$ and $\ce{KCl}$ say that the layers of $\ce{KCl}$ are 1.116 times as far apart. The balance and the masses say 1.117. You compute it in @exr:brg-density-of-kcl.

## Why is one simpler? {#sec:brg-why-is-one-simpler}

Now to your letter from the start. $\ce{NaCl}$ and $\ce{KCl}$ have the same structure. But the picture of $\ce{KCl}$ had fewer spots, and it was easier to read. The answer is C. This was the riddle that led Bragg to the right structure [@bragg1922].

Cut a corner off the cube, and look at the layers below the cut. In this direction they alternate: a layer with chloride ions only, then a layer with sodium ions only, then chloride again. @fig:brg-kcl-looks-simpler has the curves for both crystals.

::: figure fig:brg-kcl-looks-simpler {fig=s14-03-kcl-looks-simpler width=1}
The two crystals, turned with the cut corner in front, for rays of 110 pm. The angles are computed. The heights come from a simple rule of ours, and they show only strong, weak and nothing.
:::

At the first angle, one chloride layer and the next chloride layer are in step. The metal layer stands half way between them, so it is late by half a wave. It works against the others. How well it does so depends on how strongly an ion throws X-rays back.

It is the *electrons* of an ion that do this. @fig:brg-eighteen-and-eighteen counts them. The ion $\ce{Cl-}$ has 18 electrons and $\ce{Na+}$ has 10. The metal layer takes away some of the beam, and a weak peak is left. But $\ce{K+}$ has 18 electrons, as many as $\ce{Cl-}$. Now the metal layer takes away *all* of it. The peak is missing.

::: figure fig:brg-eighteen-and-eighteen {fig=s14-03-eighteen-and-eighteen width=1}
Three ions with their electrons in shells. For X-rays the one in the middle and the one on the right look almost the same.
:::

Do real crystals agree? In the lists of 1953 the first peak of $\ce{NaCl}$ is the one from the cut corner. It is weak, 13 when the strongest peak is set to 100 [@swanson1953]. The list of $\ce{KCl}$ has no such line at all [@swanson1953a].

For the rays, potassium chloride is a crystal of equal balls, and its picture is simpler. In salt the balls differ, and more spots appear. So the spots tell two things. The *angles* say how far apart the layers are. The *strength* says which ions stand in them.

The son thought of the weights of the atoms at that time, and not yet of electrons. Potassium and chlorine are close in weight too, 39 and 35, so his reason worked [@bragg1922].

::: check chk:brg-which-other-salt
You may choose between $\ce{NaF}$ and $\ce{KF}$, both with the structure of rock salt. In which of the two do the peaks of the cut corner almost vanish? Count the electrons.
:::

## No molecules in salt {#sec:brg-no-molecules-in-salt}

Perhaps you still think of salt as molecules, each with one sodium and one chlorine. Then look at @fig:brg-count-the-box again, at the ion in the centre. It has six neighbours, all at the same distance of 282 pm. Which one is its partner? None of them, or all six.

Bragg said it in his lecture: the atoms in salt are not joined into molecules [@bragg1922]. That is why Chapter 2 calls $\ce{NaCl}$ a formula and not a molecule. The formula gives the ratio, one to one. The crystal goes on until the grain ends.
