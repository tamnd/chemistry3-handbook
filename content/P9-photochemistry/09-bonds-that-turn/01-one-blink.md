---
title: One Blink
---

*What is the first thing that happens when you see?* A long story follows it, with a protein, with salts that go through a wall and with a nerve. That is a matter for biochemistry. But the first step belongs to us, for it is a photochemical reaction (@sec:mea-colour-to-kilojoules has the price of its photon), and it is one of the fastest that anybody knows.

## The dye that sees {#sec:ret-dye}

The dye is called *retinal*. Your body makes it from vitamin A. It has a ring at one end, and then a chain in which single and double bonds take turns. In the dark the chain has a bend at one place, between the carbon atoms 11 and 12. So the dark form has the name 11-*cis*. The straight form is all-*trans*. Both have the formula $\ce{C20H28O}$.

::: figure fig:ret-three-views {fig=p9-09-three-views-retinal width=1}
Three views of one step. Left, an eye that reads. In the middle, the chain of the dye before and after the turn. Right, two formulas and an arrow with the sign of light, $h\nu$, beside it. Only the bond between C11 and C12 has turned.
:::

In the eye the dye does not swim about. It sits in a pocket of a large protein and is tied to it at its end, and the two together have the name *rhodopsin*. How the protein holds its dye is told in @sec:imi-turn. Here you need three facts from there:

- the dye in the pocket takes light best near 498 nm, a green with some blue in it;
- the pocket keeps the dark form bent, and a little twisted at the same bond that will turn;
- after the turn the chain is about one ångström longer, and it pushes on the walls.

::: figure fig:ret-bent-straight {fig=p9-09-bent-and-straight width=1}
The chain in the dark, and the same chain after a turn by half a circle at one bond. The places of the atoms in the dark are from the crystal of rhodopsin [@pdb1u19]. The straight form is computed: we turned one bond and moved nothing else.
:::

A turn like this has a name.

::: definition def:ret-photoisomerization (Photoisomerization) {concept=photoisomerization lean="none: a definition, with nothing to prove"}
A **photoisomerization** is a reaction in which a molecule takes a photon and becomes an isomer of itself. All atoms are still there, and their arrangement is another one. In this chapter the molecule turns by about half a circle at one double bond, from *cis* to *trans* or back.
:::

No atom has left, and no atom has come. The bonds are the same bonds as before. If you weigh the molecule, you notice nothing.

::: figure fig:ret-pocket {fig=p9-09-what-the-protein-holds width=1}
A sketch of the pocket. Before the photon the bent dye fits. After the turn it presses on the wall, and the protein gives way in many slower steps. The protein is drawn as a ring with a gap and is not to scale.
:::

## Of a hundred photons {#sec:ret-hundred}

Now the question of this volume: *of a hundred photons, how many did it?*

A group in Berkeley measured it for light between 450 and 500 nm. The event is "the bond 11-12 has turned", and the count is made for each photon that the dye has *taken*. The yield is 0.65, with a doubt of 0.01 [@kim2003]. For redder light it falls a little, by about 5 percent of itself at 570 nm [@kim2001].

A photon that is taken and turns nothing is not lost for energy, for the energy becomes warmth. But it is lost for seeing. So 65 turn and 35 come back bent.

How does one know the time? One needs a flash that is shorter than the event. In 1991 a pulse of 35 fs excited the dye, and a second one of 10 fs looked at it after a chosen delay [@schoenlein1991]. The new colour of the straight form had come up after 200 fs. In 2010 the look was finer than 20 fs, and one saw both halves of the story: first the glow of the molecule that is still turning fades, and then the absorption of the product comes up [@polli2010].

Two hundred femtoseconds. Can a glow keep up with that?

::: example ex:ret-eye (Why your eyes do not shine)
*Question.* A strong dye sends out its photon at a rate of about $2 \times 10^8$ in each second (Chapter 3 has such rates). The dye of the eye has left its excited state after about 200 fs. Of a hundred photons, how many come back as a glow?

*Plan.* A share is a rate times the time that the molecule has for it, as long as the share is small.

*Work.* $2 \times 10^8\ \mathrm{s^{-1}} \times 200 \times 10^{-15}\ \mathrm{s} = 4 \times 10^{-5}$. Of a hundred photons it is 0.004. Of a hundred *thousand*, four.

*The whole count.* Of 100,000 photons, 65,000 turn the dye, 4 shine, and the other 34,996 end as warmth in the old shape.

*Check.* The three numbers add up to 100,000. The rate of the glow is a round number and not measured for this dye, so read the result as "some in a hundred thousand".
:::

So speed is not a luxury here. The turn does not win because it has a better chance once and for all. It wins because it is first.

The volume has a rule for such numbers: a yield without its event, its wavelength and its reference is not told yet. Here is the same bond, or a neighbour of it, in three measurements.

| Light | From | To | Yield |
| :--- | :--- | :--- | ---: |
| 450 to 500 nm | the dark dye, bent at 11-12 | straight | 0.65 ± 0.01 |
| visible light, no wavelength in the summary we read | a cousin with its bend at 9-10 | straight | 0.26 ± 0.03 |
| 620 nm, some 200 to 3750 fs after a first flash | the fresh straight form | bent again | 0.15 ± 0.01 |

: Three yields in one protein, each for photons that were taken, from [@kim2003], [@boveegeurts2017] and [@smitienko2014]. We read the summaries of the papers. They do not name the reference of the measurement, so one of the four words of @sec:qyd-four-words is missing.

Look at the second row. It is the same molecule, with the same atoms, in the same protein, and only its bend sits two carbon atoms farther. It turns with less than half the yield. And look at the third. The light works in both directions! We shall need that in @sec:ret-tug.

::: check chk:ret-which-bond (Which bond has turned?)
@fig:ret-check-bond shows a chain with letters at its bonds, before and after a photon.

1. Which bond has turned?
2. Is it a single or a double bond in the dark form?
3. A friend says: "The molecule was hit so hard that it broke and closed again." Which number of this section speaks against it?
4. A dye takes 1000 photons. The yield of its turn is 0.26. How many molecules are left in the old shape, if none has turned back?
:::

::: figure fig:ret-check-bond {fig=p9-09-check-which-bond width=1}
For @chk:ret-which-bond. The chain above is the dark form, and the chain below is the form after the photon.
:::
