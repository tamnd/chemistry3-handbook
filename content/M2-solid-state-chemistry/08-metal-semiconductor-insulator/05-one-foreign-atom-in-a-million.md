---
title: One foreign atom in a million
---

If you buy sugar with one grain of salt in a million, you call it pure. For silicon this is dirt, and it changes everything. In this section we only *count* what a foreign atom does. How somebody brings it in is a craft of factories, and it is no part of this book.

## One more, one less {#sec:mse-one-more}

Silicon has four outer electrons, and all four sit in bonds. Now let one silicon atom be replaced by phosphorus, its neighbour in the periodic table (@fig:mse-phosphorus). Phosphorus brings *five*. Four of them go into the four bonds, as before. What does the fifth do? In the full band there is no seat for it.

::: figure fig:mse-phosphorus {fig=m2-08-phosphorus-and-boron width=1}
The bonds around a foreign atom in silicon, drawn flat. Phosphorus has one electron more than the bonds can take. Boron has one too few.
:::

With boron it is the other way round. Boron stands one place to the left and brings only *three*. One of the four bonds has an empty seat. An electron from a bond close by can move over and fill it, and then the empty seat is at the neighbour. You know this walk. It is an electron hole.

An atom that brings one electron more is called a *donor*, and one that takes an electron out of the full band is called an *acceptor*. Silicon with donors conducts by electrons, and silicon with acceptors by electron holes. The crystal as a whole stays without charge in both cases, because the phosphorus atom has one proton more too, and the boron atom one less.

## A small step from the edge {#sec:mse-levels-in-gap}

Is the fifth electron free? Nearly. When it leaves, the phosphorus atom stays behind with one positive charge, and this charge pulls. But the pull is weak. Between the two lies silicon, full of electrons that move a little and take most of the pull away. So the electron is held only loosely, by a few hundredths of an electronvolt.

In the picture this is a level *in* the gap, close under the conduction band (@fig:mse-levels). For boron it is a level close above the valence band, 0.045 eV from its edge [@wikipediadoping2026]. The whole gap has 1.12 eV.

::: figure fig:mse-levels {fig=m2-08-levels-in-the-gap width=1}
Left: pure silicon. Middle: with phosphorus, a filled level lies just below the empty band. Right: with boron, an empty level lies just above the full band. The small steps are drawn larger than they are.
:::

Compare the small step with warmth. At 300 K, $k_\mathrm{B}T$ is 0.026 eV. The step is less than twice as large, and there are many more free seats in the band than foreign atoms. So at room temperature nearly every phosphorus atom has given its electron away. Steps up to about three times $k_\mathrm{B}T$ count as small in this sense [@wikipediashallowdonor2026].

This is the difference from the pure crystal. There you find one electron over the gap for five million million atoms. Here *each* foreign atom gives one, and it does not have to wait for a rare large shake.

## Count {#sec:mse-count-foreign}

::: example ex:mse-foreign (One in five million)
*Silicon holds $10^{16}$ phosphorus atoms in each cubic centimetre. Which share of the atoms is that, and what does it do to the number of electrons in the conduction band?*

*How many atoms are there?* The cell of silicon is a cube with an edge of 543.1 pm and holds eight atoms [@wikipedialatticeconstant2026]. Its volume is $(5.431 \times 10^{-8}\ \text{cm})^3 = 1.602 \times 10^{-22}$ cm³. So a cubic centimetre has $8/(1.602 \times 10^{-22}) = 5.0 \times 10^{22}$ atoms.

*The share.* $10^{16}/(5.0 \times 10^{22}) = 2.0 \times 10^{-7}$. This is one atom in five million.

*Electrons.* Each phosphorus atom gives one, so there are $10^{16}$ of them. The pure crystal has $10^{10}$ at 300 K. That is a factor of a *million*.

*Back.* Nobody would find these atoms on a balance. They change the mass of the crystal by two parts in a hundred million. For the current they are everything.
:::

Can you see one in five million? Take a book with 170 pages. On each page stand 170 rows with 170 dots. This makes $170^3 = 4{,}913{,}000$ dots. One of them, on one page, is red (@fig:mse-book).

::: figure fig:mse-book {fig=m2-08-one-in-five-million width=1}
One foreign atom in a block of 170 by 170 by 170, as one red dot in a book. The page is drawn with all its rows, and most dots run together for the eye.
:::

Now turn the question round. How clean must silicon be before it shows its *own* conductivity? The foreign atoms must be fewer than the $10^{10}$ pairs in a cubic centimetre. That is one atom in $5 \times 10^{12}$, or one person on six hundred Earths. The conductivity of "pure silicon" in @fig:mse-powers is a number for a crystal that nearly nobody ever holds in the hand. Germanium with its smaller gap makes more pairs, and there it is easier.

::: figure fig:mse-carriers-share {fig=m2-08-carriers-against-foreign-atoms width=1}
Electrons in the conduction band of silicon at 300 K against the share of phosphorus, both in powers of ten. On the left the pairs of silicon itself give the number. On the right the foreign atoms do.
:::

What about the electron holes? They become fewer. The balance of @der:mse-half holds in any crystal: the product $np$ is the same number at a given temperature, whoever brought the electrons. If $n$ goes up a million times, then $p$ goes down a million times, because each electron hole meets a million times more electrons that can fill it. So silicon with phosphorus has $10^{16}$ electrons and only $10^{4}$ electron holes in a cubic centimetre.

## Warm it {#sec:mse-warm-doped}

You have a crystal with $10^{16}$ foreign atoms and warm it from 300 to 310 K. Does it conduct twice as well?

No. The number of its own pairs does double, from $10^{10}$ to $2 \times 10^{10}$. But next to $10^{16}$ this is nothing. All foreign atoms have given their electron already, so no new carriers come. The free path gets a little shorter, and the crystal conducts a little *worse*, like a metal. Only at some hundred degrees more do its own pairs win, and then the steep line of @fig:mse-log-paper comes back.

So the sentence "it conducts better when it is warm" is about the pure solid. A crystal with *many* foreign atoms goes a step further. When they are so close that their extra electrons feel each other, the small levels run together into a band, and this band is partly full. You know what that means. Germanium with that much foreign stuff behaves as a metal. In a study of 2026 fewer than a quarter of the students expected this [@reisner2026].

::: check chk:mse-foreign
1. One silicon atom is replaced by aluminium, another one by arsenic. Which one is a donor and which one an acceptor?
2. A crystal has $10^{16}$ phosphorus atoms and $10^{16}$ boron atoms in each cubic centimetre. How well does it conduct at 300 K?
3. Carbon has four outer electrons, like silicon. What happens if one silicon atom in a million is replaced by carbon?
4. Why is diamond with boron a semiconductor at room temperature, although pure diamond is not?
:::
