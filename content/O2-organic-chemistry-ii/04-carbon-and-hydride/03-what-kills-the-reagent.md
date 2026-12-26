---
title: What Kills the Reagent
---

One drop of water fell into the glass. Did the reagent wait for its aldehyde?

It did not. A carbon atom that brings a pair is a nucleophile, but it is also a base, and a strong one. For a base a proton of water is a much nearer goal than the carbon atom of an aldehyde. The product is methane, a gas that burns.

$$ \ce{CH3MgBr + H2O -> CH4 + HOMgBr} $$ {#eq:gri-with-water}

## How far does it go? {#sec:gri-dry}

You can compute the size of this with one line. O1 has a box for it: a proton goes from the stronger acid to the base of the weaker acid, and the constant is ten to the difference of the two p$K_\mathrm{a}$ values (@der:whe-k-from-two-pka).

::: derivation der:gri-dry-glass {lean="none: the difference of two numbers from tables"}
**Why the glass must be dry.** Treat the reagent as if its carbon atom were a carbanion $\ce{R-}$. The acid is water, and the acid of the other side is the alkane R-H. The reaction is $\ce{H2O + R- <=> HO- + RH}$, and its constant is

$$ K = \frac{K_\mathrm{a}(\ce{H2O})}{K_\mathrm{a}(\ce{RH})} = 10^{\,\mathrm{p}K_\mathrm{a}(\ce{RH}) - \mathrm{p}K_\mathrm{a}(\ce{H2O})}. $$ {#eq:gri-dry-glass}

*Where it ends.* The reagent is not a free carbanion. The metal holds the pair in part, so the true constant is smaller. It would have to be smaller by about forty powers of ten to change the answer.
:::

::: example ex:gri-water
**A number with 42 zeros.** *Water has a p$K_\mathrm{a}$ of 14.00, and methane one of about 56 [@wikipediacarbanion2026]. How large is the constant of the methyl group with water?*

*Solution.* By @eq:gri-dry-glass it is $K = 10^{56 - 14} = 10^{42}$.

*How sure is this?* The 56 is an estimate, for nobody can measure such a weak acid in water. Suppose that it is wrong by 4 units and should be 60. Then the constant is $10^{46}$. The two differ by a factor of 10,000, and the answer is the same: at the end no reagent is left as long as there is water.

*Check.* One mole has $6 \times 10^{23}$ molecules. With equal amounts of reagent and water, about 600 molecules of a whole mole would stay. With one mole of water to spare, not even one would. A number like this means "all of it", and nothing finer.
:::

So the answer to the question on the first page is the third one. The reagent is gone before the aldehyde comes.

::: figure fig:gri-carbon-acids {fig=o2-04-ladder-of-carbon-acids width=1}
Five acids on one ladder. The higher an acid stands, the more tightly it holds its proton. The base of a high step takes a proton from each acid below it. Methane stands at the top, so its base takes a proton from all the others.
:::

@fig:gri-carbon-acids says more than this. The base of methane takes a proton from *each* of the lower steps. So water is only one of many enemies. An alcohol is one, an amine with N-H is one, and so is each acid.

## But why is the proton first? {#sec:gri-proton-first}

Be careful here. The constant tells you how far a reaction goes, and it does not tell you how fast. Perhaps the way to the aldehyde is even faster? We calculated both ways for one reagent in the gas, without a solvent.

::: figure fig:gri-water-wins {fig=o2-04-water-wins width=1}
Two partners for one methyl reagent, water and acetone. The depths of the two valleys are calculated. The two passes are drawn without a number, and the only thing that we know about them is their order.
:::

@fig:gri-water-wins has a surprise. The way to the alcohol goes down as well, by about 170 kJ/mol, and the way to methane by about 140. Both are deep, so the depth cannot be the reason. The reason is the height of the pass. A proton on an oxygen atom sits outside and is easy to reach. It moves from one atom to another with hardly any hill. The carbon atom of C=O has two groups at its sides, and three atoms must change their places there. So the proton is faster [@wikipediagrignardreagent2026].

This is the thought of @sec:hil-far-and-fast: far and fast are two questions. In this case the proton wins the second one.

## Groups that it cannot meet {#sec:gri-cannot-meet}

Now you can read the drawing of a molecule and say whether the reagent can live beside it. @fig:gri-cannot-meet has the list.

::: figure fig:gri-cannot-meet {fig=o2-04-groups-it-cannot-meet width=1}
What stands in the way of a rich carbon atom. The upper row gives it a proton. The lower row takes the pair at a C=O group. The groups on the right leave it in peace.
:::

The list has two kinds of groups, and they do different things.

- *Groups with a proton on O or N.* OH, NH and COOH give the proton away, and the reagent becomes an alkane.
- *Groups with their own C=O.* They are partners. The reagent joins them, wanted or not.

An ether has neither, and so an ether can be the liquid in which the reagent lives. A C=C bond has neither too. And one more group is quiet: an acetal. It has two oxygen atoms, but no proton on them and no C=O. This is the coat from Chapter 2. If a molecule has a C=O group that must not take part, then it wears its coat while the reagent is there.

Here is the hardest case. Suppose that the group with the proton sits *in the same molecule* as the metal. Then the reagent does not need a stranger to end it. The molecule $\ce{HO-CH2CH2-MgBr}$ is easy to draw. It cannot exist, because one of its ends gives a proton to the other end of its neighbour.

Air is an enemy as well. Oxygen reacts with the bond between carbon and metal, and carbon dioxide is a partner, as you saw in @sec:gri-co2. So the reagent stands under a gas that does nothing with it.

::: misconception mis:gri-one-reagent-one-job
"A Grignard reagent is for making alcohols from C=O groups, so it will find the C=O group in this molecule." A list of reactions sorted by reagents invites this thought. We know of no study that asked learners about it. A reagent does not read the plan. It meets all groups of the molecule, and the fastest step wins. So look first for a proton on O or N, then for a second C=O group, and only then for the partner that you have in mind (@sec:gri-cannot-meet).
:::

## Lyon, 1900 {#sec:gri-story}

::: figure fig:gri-story {fig=o2-04-victor-grignard-1900 width=1}
Three steps on the way to the reagent: zinc, then magnesium with everything together, then magnesium first and the partner later. The third one gave a reagent that worked again and again.
:::

Compounds of carbon and a metal are older than the reagent of this chapter. In 1849 Edward Frankland joined carbon with zinc. Such substances burn in air by themselves. In Lyon, Philippe Barbier tried magnesium in 1898. He brought the ketone, the haloalkane and the metal together. Once it worked, but the results were erratic, and he gave the problem to a student [@grignard1912].

The student was Victor Grignard, the son of a sailmaker [@wikipediagrignard2026]. His idea sounds small: do one thing after the other. First let the metal and the haloalkane react. Only then bring the partner. In this way the reagent was a substance of its own that could be made in advance. In 1900 he published it. In 1912 he shared the Nobel Prize in Chemistry, and in his lecture he said that water decomposes the compound "with violence" [@grignard1912].

Notice what the change did. In the work of Barbier the metal had to react while the ketone was already there. Grignard separated the two steps in time. In this chapter you do the same each time when you write "then water".

By 1935, when he died, chemists had written about 6000 papers with his reagent [@wikipediagrignard2026].

::: check chk:gri-will-it-live
1. @fig:gri-check-live has four bromides. In each one a chemist wants to put magnesium between carbon and bromine. Which of the four reagents can live?
2. For each one that cannot, say what happens: does it get a proton, or does it join a C=O group?
3. One of the two bad ones with C=O could be saved with a coat. Which one, and what is the coat?
4. Ammonia has a p$K_\mathrm{a}$ of 35. Compute the constant for the methyl group with ammonia.
:::

::: figure fig:gri-check-live {fig=o2-04-check-will-it-live width=1}
Four bromides that shall carry the metal.
:::
