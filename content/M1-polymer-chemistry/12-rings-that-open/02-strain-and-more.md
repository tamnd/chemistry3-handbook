---
title: Strain, and more than strain
---

You have your list from the prediction. Now let us look at the numbers, and then at the place where the numbers stop to help.

## Five rings with one double bond {#sec:rop-five-rings}

We take rings with a double bond, for in @sec:double-bonds-change-partners they will open exactly there. Their strain cannot be read from an instrument. One measures or computes the heat of formation of the ring and compares it with an open chain of the same groups. A review of 2023 on plastics that go back to their monomers has the five values [@plummer2023depolymerization]. It gives them in kilocalories.

::: example ex:rop-strain-of-five (Five numbers in our units)
**From kcal to kJ.** *The review gives 54.5, 30.6, 6.8, 2.5 and 7.4 kcal/mol for the rings with 3, 4, 5, 6 and 8 carbon atoms. Convert them. The relatives of the ring of five have ceilings from 50 to 100 °C. Estimate the ceiling of the ring of six, if the loss of freedom is the same.*

*Solution.* With 4.184 kJ for each kcal you get 228, 128, 28.5, 10.5 and 31.0 kJ/mol.

At the ceiling the heat has just paid for the freedom, $T_\mathrm{c} = \Delta H/\Delta S$. With the same $\Delta S$ the ceiling goes with the heat, and we take the strain for the heat. The ring of six has $10.5/28.5 = 0.37$ of the strain of the ring of five. From 323 K and 373 K we get 119 K and 137 K. This is lower than −130 °C.

*Check.* At such a temperature nothing moves in a flask, and no catalyst works. The review says of this ring only that its strain is too low for a polymerization. Our estimate says the same with a number. It is rough, for the loss of freedom of the two rings need not be equal.
:::

::: figure fig:rop-strain-of-five {fig=m1-12-strain-of-five-rings width=1}
The ring strain of five rings with one double bond, computed values from a review [@plummer2023depolymerization]. The ring of three stands far above the others, and the ring of six has the least.
:::

Was your order 3, 4, 5, 6, 8? Then the ring of eight has surprised you. The strain falls from three to six and rises again. The small rings pay for bent angles. The ring of six has room for good angles and good distances. In the ring of eight the angles are too wide, and hydrogen atoms look at each other across the ring. This is the same story as for the rings without a double bond in O1 (@fig:trn-strain-bars).

::: figure fig:rop-five-in-space {fig=m1-12-five-rings-in-space width=1}
The five rings in space, from a computed model. The number is the angle of the ring at a carbon atom of the double bond. Such an atom likes about 120° and in an open chain a little more.
:::

::: pitfall pit:rop-which-yardstick (Strain compared with what?)
Another review of the same subject gives 8.2 kcal/mol for the ring of eight and 5.2 for the ring of five [@monomerdesign2025], against 7.4 and 6.8 above. Has somebody made an error? Not at all. Strain is a difference between a ring and an open chain, and each author chooses the open chain and the way to compute. So compare values from *one* list only, and never the ring of one book with the ring of another.
:::

## Which of them open? {#sec:rop-which-open}

The rings of three and four have so much strain that they open with great force, and nobody expects them to come back. The ring of eight opens well too. The ring of five opens when it is cold enough and closes again when it is warm. The ring of six does not form long chains.

So far strain is a good prophet, and the picture "a ring opens because it is strained" is not wrong. But now take two rings that have an oxygen atom in the ring and a C=O group beside it. Such a cyclic ester has the name *lactone*. γ-Butyrolactone is a ring of five, and δ-valerolactone is a ring of six.

What would you say? In the rings with only CH₂ groups the ring of five has 27 kJ/mol of strain and the ring of six has nearly none. So the lactone of five should open and the lactone of six should not.

It is the other way round. The ring of six gives off 12.2 kJ/mol when it opens, and at 1 mol/L it grows up to a ceiling of about 155 °C [@olsen2016thermodynamic]. The ring of five gives off 5.4 kJ/mol [@monomerdesign2025], and for a long time it was called a ring that cannot be polymerized. In the cold and at a high concentration it does open [@plummer2023depolymerization].

::: figure fig:rop-strain-is-not-all {fig=m1-12-strain-is-not-all width=1}
Six rings and what they do. The third column has the strain, or the heat that the opening gives off. The number of atoms by itself foretells nothing.
:::

What has happened? An ester group is flat. The carbon atom of the C=O group, its two oxygen atoms and its neighbours like to lie in one plane. In a ring of five this costs little, for that ring is nearly flat anyway. In our computed model the ester bond is turned by only 2° out of the plane. In a ring of six the same demand spoils the comfortable chair, and the ester bond is still turned by 24°. So the famous "ring of six has no strain" is a sentence about cyclohexane and not about the number six.

## The rule, with both hands {#sec:rop-the-rule}

::: law law:rop-strain (Strain is the fuel, and three more things decide) {lean="none: a rule from experience"}
The strain of a ring gives nearly all of the heat of its opening. For long chains this heat must pay for the freedom that the ring loses: $\Delta H$ must lie below $T\Delta S$ at the temperature and the concentration of the flask. And the ring needs a bond that the end of a chain can attack.
:::

Look at the three things one by one.

**The freedom.** When styrene grows, each monomer loses about 104 J/(mol K), counted from the pure liquid (@sec:cei-size-of-the-loss). δ-Valerolactone loses only 9.5, counted in the same way [@olsen2016thermodynamic]. Why so little? A free ring can move everywhere in the liquid, and in the chain it no longer can. But the ring was stiff, and the opened unit can turn at each of its bonds. It loses one kind of freedom and wins another. So a ring can grow with a heat that would be much too small for a double bond.

**The concentration.** At 1 mol/L the same ring loses 28.6 J/(mol K). In a thin solution there is more room to lose. You know this from Chapter 8.

**A bond to attack.** Cyclopropane has 115 kJ/mol of strain and lies quietly in its bottle for years. Nothing in it invites the end of a chain. A C=O group beside an O or an N does, and a double bond does it for a metal.

::: figure fig:rop-norbornene {fig=m1-12-norbornene width=0.8}
Norbornene, a ring of six with a bridge, from a computed model. The bridge holds the ring in a boat. A paper of 2024 gives about 67 kJ/mol for its strain [@norbornene2024], and does not say how the number was found. So it does not stand in @fig:rop-strain-of-five.
:::

Norbornene shows once more what the number six is worth. It is cyclohexene with one more carbon atom as a bridge, and this bridge makes the strain about six times as large, although the two numbers come from two lists. In the laboratory it is a favourite, for it opens quickly and almost to the end.

::: check chk:strain-and-more
1. Why has the ring of eight more strain than the ring of six?
2. @fig:rop-check-which-opens shows four rings. Which of them can form long chains at 25 °C and 1 mol/L? For which of them does the number of atoms lead you astray?
3. Cyclopropane has much more strain than δ-valerolactone. Why does the lactone grow and cyclopropane does not?
4. Why does the opening of a ring cost less freedom than the growth of styrene?
:::

::: figure fig:rop-check-which-opens {fig=m1-12-check-which-opens width=1}
For the check question 2. Four rings, A to D, with the heat that each opening gives off, or the strain.
:::
