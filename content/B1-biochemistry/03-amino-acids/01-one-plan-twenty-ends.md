---
title: One plan, twenty ends
---

Twenty molecules are too many to learn and few enough to understand. The trick is to see how much of each one you know already.

## Draw it once {#sec:ami-common-part}

Look at the four molecules of @fig:ami-common. They are glycine, alanine, serine and lysine. Cover the coloured part of each drawing with a finger. What is left is the same four times: a carbon atom in the middle, a nitrogen on one side, a carbon with two oxygens on the other, and one hydrogen.

::: figure fig:ami-common {fig=b1-03-field-common-part width=1}
Four amino acids at pH 7. The dark part is the same in all of them. The part in colour is the side chain, and it is the only thing that differs.
:::

The carbon in the middle has a name of its own, *the α carbon* (say "alpha carbon"). It has four bonds, and so it has four neighbours: the group with nitrogen, the group with the two oxygens, one H, and one more thing. The fourth neighbour is where all the difference is. It is called the *side chain*, and old books write R for it.

::: definition def:ami-amino-acid (Amino acid and side chain) {lean="none: a definition"}
An **amino acid** of a protein is a molecule with an amino group and a carboxylic acid group on the same carbon atom, the α carbon. The third neighbour of this carbon is a hydrogen atom. The fourth neighbour is the **side chain**, and each of the twenty kinds has its own.
:::

The names come from the two groups, *amino* and *acid*. At pH 7 neither of them looks like its name, as you will see in a moment. One member of the family bends the rule. In *proline* the side chain turns back and holds on to the nitrogen, so that the two form a ring of five atoms. All the others keep to the plan.

::: figure fig:ami-build {fig=b1-03-build-one-in-steps width=1}
How to draw an amino acid in four steps. A carbon atom. Its four partners. The proton that goes from the acid to the nitrogen. Then the side chain, here the $\ce{CH2OH}$ of serine.
:::

So here is your way to draw any of the twenty (@fig:ami-build). Draw the α carbon. Write $\ce{H3N+}$ on its left and $\ce{COO-}$ on its right. Put the H below it and the side chain above. You never have to learn a whole amino acid again. You learn a side chain, and the smallest of them is one single atom.

::: figure fig:ami-pick {fig=b1-03-pick-a-side-chain width=0.8 interactive=pick-a-side-chain}
One amino acid in space, with its α carbon in the middle. The places are the ideal ones of the Chemical Component Dictionary, one shape of many [@wwpdbccd2026]. In the reader you change the side chain step by step and turn the molecule. In print, @fig:ami-build shows the same plan on paper.
:::

## Two charges at once {#sec:ami-two-charges}

The bottle says $\ce{H2N-CH2-COOH}$. There is something strange about this formula. On its left is a base, and on its right is an acid. They sit in the same molecule, two bonds apart, and they are in water, where protons go from hand to hand all day. Can both stay as they are?

Put numbers to it. Each group is a case for the share of @eq:pro-share. The acid group of glycine has a $\mathrm{p}K_\mathrm{a}$ of 2.35, and the group with nitrogen has 9.78 [@wikipediaproteinogenic2026]. A group *with* its proton has the share $1/(1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}})$.

::: example ex:ami-glycine-form (Which form is in the glass?)
Glycine is in water at pH 7.0. Which share of the molecules has a COOH? Which share has an NH$_2$?

*Solution.* The acid group: pH 7.0 is $7.0 - 2.35 = 4.65$ units above its $\mathrm{p}K_\mathrm{a}$. The share that still has its proton is
$$ \frac{1}{1 + 10^{\qty{4.65}{}}} = \qty{2.2}{} \times 10^{-5}, $$
which is 0.0022 percent. The nitrogen: pH 7.0 is 2.78 units *below* its $\mathrm{p}K_\mathrm{a}$. The share that has lost its proton is
$$ \frac{1}{1 + 10^{\qty{9.78}{} - \qty{7.0}{}}} = \qty{1.7}{} \times 10^{-3}, $$
which is 0.17 percent.

*Check.* Take 100,000 molecules. Two of them have a COOH, and 166 have an NH$_2$. All the others, 99,832, have $\ce{COO-}$ and $\ce{NH3+}$ at once.
:::

So the formula on the bottle is wrong for nearly every molecule in the glass. The proton has moved from the acid to the base, inside the family, and the molecule carries a plus and a minus at the same time (@fig:ami-shares). As a whole it is neutral.

::: figure fig:ami-shares {fig=b1-03-why-both-charges width=1}
The forms of glycine at each pH. Between pH 4 and pH 8 almost everything is the form with both charges. The form without any charge is too rare for this scale: its line lies on the axis. Computed from the two $\mathrm{p}K_\mathrm{a}$ values.
:::

::: definition def:ami-zwitterion (Zwitterion) {lean="none: a definition"}
A **zwitterion** is a molecule with a positive and a negative charge in different places and with no charge as a whole. *Zwitter* is a German word for something that is two things at once.
:::

How rare is the molecule of the bottle, with *no* charge at all? The two shares above do not answer this. They say how many have a COOH, and most of these have an $\ce{NH3+}$ beside it. But the question has been studied. For $\ce{^+H3N-CH2-COO-}$ and $\ce{H2N-CH2-COOH}$ in water at 25 °C, the difference in free energy is about 30.4 kJ/mol [@zwitterion2005]. By @eq:far-gibbs-constant this is a ratio of
$$ e^{\qty{30.4}{}/\qty{2.479}{}} = \qty{2.1}{} \times 10^{5}. $$
There are 210,000 zwitterions for one molecule as on the bottle, or about *five in a million*. If you guessed "more than a hundred thousand times", you were right.

Here comes a thing that surprises even good students. This ratio is *the same at every pH*. To go from the one form to the other, no proton has to come from the water or go into it. It only has to change its place in the molecule. At pH 1 the two forms together are one molecule in 23, and at pH 13 fewer than one in a thousand. But there are always 210,000 of the one for each of the other.

What do the two charges do to the substance? They make it a kind of salt with both ions in one molecule. In the crystal the plus of each molecule lies beside the minus of its neighbours. So glycine is a hard white solid that does not melt before it breaks down at about 233 °C, and 250 g of it dissolve in a litre of water at 25 °C [@wikipediaglycine2026]. For comparison, think of acetic acid. It has nearly the same size and only one of the two groups, and it is a liquid in a warm room.

::: check chk:one-plan-twenty-ends
1. In @fig:ami-check-common there are three amino acids. Draw a ring around the common part of each one.
2. A side chain is $\ce{CH(CH3)2}$. Write the whole amino acid as it is at pH 7.
3. At which pH has exactly half of the glycine a COOH? What is the charge on the nitrogen of nearly all the molecules there?
4. A friend says: "At pH 1 there is much acid, so there I find $\ce{H2N-CH2-COOH}$ at last." Which half of the formula is right?
:::

::: figure fig:ami-check-common {fig=b1-03-check-common-part width=1}
For check question 1. Three amino acids at pH 7, drawn in three directions.
:::
