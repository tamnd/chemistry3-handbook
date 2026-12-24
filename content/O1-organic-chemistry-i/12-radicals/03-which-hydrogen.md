---
title: Which Hydrogen?
---

Now to your two numbers from the opening pages. Propane has six outer hydrogen atoms and two inner ones, and 2-methylpropane has nine and one. @fig:rad-inside-outside has them all.

::: figure fig:rad-inside-outside {fig=o1-12-inside-and-outside width=1}
The hydrogen atoms of two alkanes by their kind. A primary one is on a carbon with one carbon neighbour, a secondary one on a carbon with two, and a tertiary one on a carbon with three.
:::

Chance would put 25 % of the halogen in the middle of propane. @fig:rad-chance shows what the experiment gives, in the gas at 25 °C [@reusch2023].

::: figure fig:rad-chance {fig=o1-12-chance-chlorine-bromine width=1}
Where the halogen sits in the product from propane. The first bar is pure chance. The other two are measured [@reusch2023].
:::

Chlorine gives 55 %, and bromine gives 97 %. Both choose the middle more often than chance does, and bromine takes almost nothing else. How can two atoms of one family be so different? First we need a number that says how choosy an atom is.

## A rate for each hydrogen {#sec:rad-rate-each}

The bars mix two things. One is how many hydrogens there are of each kind, and the other is how easily one of them goes. Let us take them apart.

::: derivation der:rad-share-from-hydrogens (The share from the hydrogens) {lean="none: a model with chance in it, and its rates are measured"}
A molecule has $n_1$ hydrogen atoms of the first kind, $n_2$ of the second kind, and so on. Let $s_i$ be the rate at which *one* hydrogen of the kind $i$ is taken. We count it against a primary one, so $s = 1$ for a primary hydrogen.

All hydrogens of one kind are alike, and each of them can be hit. So the kind $i$ is taken at a rate that goes with $n_i s_i$. All kinds together go with the sum of these products. The share $x_i$ of the kind $i$ in the product is its part of the sum:
$$ x_i = \frac{n_i\,s_i}{n_1 s_1 + n_2 s_2 + \dots}. $$ {#eq:rad-share}
Now read it the other way round. For two kinds, divide the two shares by each other, and the sum cancels:
$$ \frac{s_2}{s_1} = \frac{x_2/n_2}{x_1/n_1}. $$ {#eq:rad-rate}
Two things are taken for granted here. The products do not change into each other later, and only a small part of the alkane has reacted. If much of it has, the products lose hydrogens too, as in @sec:rad-more.
:::

::: example ex:rad-propane
**From a share to a rate, and back.** *Chlorine and propane give 45 % 1-chloropropane and 55 % 2-chloropropane. How much faster is one secondary hydrogen taken than one primary one?*

*Solution.* The six primary hydrogens share 45 %, which is 7.5 % for each. The two secondary ones share 55 %, which is 27.5 % for each. By @eq:rad-rate the rate is $27.5/7.5 = 3.7$ times as large.

From other alkanes come nearly the same numbers, and one textbook gives 3.8 for a secondary and 5 for a tertiary hydrogen [@liu2021]. Put 3.8 into @eq:rad-share. The two products are $6 \times 1 = 6$ and $2 \times 3.8 = 7.6$, with the sum 13.6. So the shares are $6/13.6 = 44\ \%$ and $7.6/13.6 = 56\ \%$.

*Check.* Measured are 45 and 55. One percent is about as near as such a measurement goes.
:::

::: example ex:rad-two-methylpropane
**One against nine.** *2-Methylpropane has nine primary hydrogen atoms and one tertiary one. Which chloride is the main product?*

*Solution.* The products are $9 \times 1 = 9$ and $1 \times 5 = 5$, with the sum 14. This gives $9/14 = 64\ \%$ 1-chloro-2-methylpropane and $5/14 = 36\ \%$ 2-chloro-2-methylpropane.

*Check.* A lecture at Yale gives 64 and 36 as the yields [@mcbride2011]. It names no experiment, so its numbers can come from the same count as ours. The tertiary hydrogen is the one that goes most easily, and still the *primary* chloride is the main product. Nine slow ones win against one fast one.
:::

@fig:rad-share-area shows such a sum as a picture. The width of a block is the number of hydrogens, its height is the rate for each, and its area is the share.

::: figure fig:rad-share-area {fig=o1-12-share-from-hydrogens width=1 interactive=share-from-hydrogens}
Shares as areas, for chlorine and three alkanes. The number below a block counts the hydrogens, and the number above it is its share in percent. The rates are 1 for primary, 3.8 for secondary and 5 for tertiary hydrogens [@liu2021].
:::

::: example ex:rad-choosy
**How choosy is bromine?** *Bromine and propane give 3 % 1-bromopropane and 97 % 2-bromopropane. What is the rate for a secondary hydrogen?*

*Solution.* Each primary hydrogen has $3/6 = 0.5\ \%$, and each secondary one has $97/2 = 48.5\ \%$. The rate is $48.5/0.5 = 97$. Chlorine had 3.7.

*Check.* Be careful with this number. The 3 % is rounded, and it could be 2.5 or 3.5. Then the rate would be 117 or 83. Say "about a hundred", and nobody can blame you. For a tertiary hydrogen the numbers from 2-methylpropane are 1 % and 99 % [@liu2021], and that gives a rate of several hundred up to more than a thousand.
:::

## Hasty and choosy {#sec:rad-hasty}

Why is bromine so much more choosy? The two atoms take the same hydrogens from the same molecule and leave the same two radicals. The secondary radical costs 10 kJ/mol less than the primary one, and this is so for both halogens.

The difference is where the pass lies. Chapter 7 has prepared this (@mod:hil-hammond). Take the bond energies of propane, 423 and 413. With chlorine the first step goes down, by 9 or by 19 kJ/mol. With bromine it climbs, by 57 or by 47. Now look at @fig:rad-early-late.

::: figure fig:rad-early-late {fig=o1-12-early-chlorine-late-bromine width=1}
The first step on propane, twice, with one scale. The numbers at the ends are in kJ/mol and come from bond energies. The solid line is a primary hydrogen, and the dashed line is a secondary one. The heights of the passes are drawn. Only their distances, 4 for chlorine and 9 for bromine, are from [@malik2026].
:::

A step that goes down has an early pass. When the chlorine atom is on the pass, the C−H bond is still nearly whole, and almost nothing of the radical is there yet. So it matters little which radical it will be. A step that climbs has a late pass. When the bromine atom is on the pass, the C−H bond is nearly broken, and the radical is almost there. What makes the radical cheaper makes this pass lower too.

The numbers say the same. The two radicals differ by 10 kJ/mol. Of these 10, the passes with chlorine feel 4, and the passes with bromine feel 9 [@malik2026]. In Chapter 7 you met this part as the place of the pass (@sec:hil-two-curves): 0.4 is before the middle, and 0.9 is almost at the end.

Do these passes give the measured rates? @eq:hil-ratio turns a difference between two passes into a ratio. At 25 °C, 4 kJ/mol gives $\mathrm{e}^{4/2.48} = 5$, and 9 kJ/mol gives $\mathrm{e}^{9/2.48} = 38$. Measured were 3.7 and about 100. So the picture has the right order and the right size, but not the right digits. If you go back from the shares, you find 3.2 and 11.3 kJ/mol. The second one is more than the 10 kJ/mol between the radicals. No pass can feel more than all of it in this simple picture, so take the parts 0.4 and 0.9 as a guide and not as a measurement. A mistake of 2 kJ/mol in a pass is small, and it still changes the ratio by a factor of more than two.

There is a price for being choosy. The first pass with methane is 17 kJ/mol high for chlorine and 75 for bromine [@malik2026]. So bromine is slow, and chlorine is fast. But slow is not the *reason* for the choice. The reason is the late pass, and the slowness comes from the same climb.

## Beside a double bond {#sec:rad-beside}

One place is better than a tertiary one. The C−H bond beside a double bond costs only 372 kJ/mol, and @fig:rad-lies-lower shows why.

::: figure fig:rad-lies-lower {fig=o1-12-radical-lies-lower width=1}
Left: the radical of propene has two drawings. Right: what four kinds of C−H bonds cost. The scale begins at 360, so that the steps can be seen. Data: Table 1 of [@blanksby2003].
:::

Take one hydrogen atom from the methyl group of propene. The single electron is then beside the double bond, and you can draw the molecule in two ways: with the dot on the left end or with the dot on the right end. No atom moves between the two drawings. As in P1, Chapter 10, neither of them is the truth. The molecule is one thing, and its single electron is spread over both ends. An electron with more room has less energy, and so the radical is cheap to make.

A benzene ring next door does the same, and there the C−H bond costs 376. So a bromine atom takes a hydrogen beside a double bond or beside a ring before any other. You will need this place again. The chains of sunflower oil have carbon atoms with a double bond on *both* sides, and this is where the oil begins to go bad (Section 12.5).

## A page that cannot be right {#sec:rad-printed}

We looked for the shares of 2-methylpropane with chlorine on four open pages for students and in one open lecture. The four pages print 35 % of the primary and 65 % of the tertiary chloride [@reusch2023; @clark2024; @morsch2019; @potsdamradicals2026]. The lecture has it the other way round, with 64 % and 36 % [@mcbride2011]. Who is right?

You have no gas and no lamp here, but you have @eq:rad-rate. Take the four pages at their word. Then the tertiary hydrogen has 65 %, and each of the nine others has $35/9 = 3.9\ \%$. The rate would be $65/3.9 = 16.7$. But the same pages, or their neighbours, say that a tertiary hydrogen goes about five times as easily as a primary one. The same count for the lecture gives $36/(64/9) = 5.1$. @fig:rad-printed has both beside the count with the rate 5.

::: figure fig:rad-printed {fig=o1-12-a-printed-exchange width=1}
Two ways to print one measurement, and the count with the rates 1 and 5. The last column has the rate for the one middle hydrogen that follows from each row.
:::

So the two numbers were exchanged on the four pages. They have the same words, and it seems that one page was the pattern for the others. Four against one is not a vote here. One line of arithmetic counts more than four pages that say the same. To be honest: we have not opened the paper with the first measurement. What we can say is that 65 % of the tertiary chloride does not agree with the rate 5, and that 36 % does.

::: check chk:rad-main-bromide
1. @fig:rad-check-bromide has four molecules. Which is the main product with one bromine atom in each case?
2. For one of the four you do not need any rate. Which one, and why?
3. A chemist needs pure 2-bromo-2-methylpropane, and another one needs pure 1-chloro-2-methylpropane. For whom is a radical chain a good way?
4. Fluorine is even hastier than chlorine. The first step on methane goes down by 131 kJ/mol. Which shares do you expect with propane?
:::

::: figure fig:rad-check-bromide {fig=o1-12-check-main-bromide width=1}
Four molecules for the check questions.
:::
