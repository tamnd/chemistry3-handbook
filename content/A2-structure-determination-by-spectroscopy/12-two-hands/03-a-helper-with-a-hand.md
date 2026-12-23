---
title: A Helper With a Hand
---

## The glove {#sec:hnd-helper}

Light needs a lot of substance, and dirt disturbs it. The proton witness needs a few milligrams and sees dirt at once. But it is blind for the hand. Can we give it one?

Try it with your own hands. A right glove goes easily on a right hand. On a left hand it fits badly: the thumb points to the wrong side. The glove has no eyes, and it does not know the word "right". It finds the difference because it has a hand itself (@fig:hnd-glove). A paper bag has none, and it takes both hands equally well.

::: figure fig:hnd-glove {fig=a2-12-glove-test width=1}
One right glove meets a right hand and a left hand. The two pairs are different things, and you can see it from outside. Below, a paper bag meets the same two hands and finds nothing.
:::

Now do it with molecules. Take a mixture of two hands, and join each molecule to a helper of which you have only one hand. Say the helper is *S*. From the *R* hand you get *R*-*S*, and from the *S* hand *S*-*S*. The mirror image of *R*-*S* is *S*-*R*, and that is not in the tube. So the two products are no mirror pair. They are [[diastereomers]]: different distances, different shielding, different lines.

::: figure fig:hnd-helper-makes-two {fig=a2-12-helper-makes-two width=1}
The two hands of butan-2-ol, each joined to one hand of the helper acid MTPA. The part of the helper is the same in both. The two products have the letters *R*,*S* and *S*,*S*. Drawn from the records of the two structures.
:::

::: definition def:hnd-chiral-derivatising-agent (Chiral helper) {lean="none: a name for a use"}
A **[[chiral-derivatising-agent|chiral helper]]** is a substance with one hand that is joined to a sample, so that the two hands of the sample become two diastereomers. In papers it is called a *chiral derivatising agent*.
:::

The best known helper is an acid with a long name, 3,3,3-trifluoro-2-methoxy-2-phenylpropanoic acid. Everybody says MTPA or *Mosher's acid*, after Harry Mosher, who used it first [@wikipediamosheracid2026]. It joins to an alcohol as an ester, and to an amine as an amide. Look at what sits on its centre: a benzene ring, a $\ce{CF3}$ group, an $\ce{OCH3}$ group and the carbon atom of the acid. There is no hydrogen on the centre. The hand of the helper stays as it is while the ester is made. The $\ce{OCH3}$ group gives one tall line in an empty place, and fluorine gives a second spectrum with hardly any other line in it.

A helper need not be joined by a bond. Some are dissolved in the same tube and hold the sample only for a moment, again and again. The two short-lived pairs are diastereomers, and the means of their shifts differ. Such a helper is a solvent or a guest with a hand.

::: pitfall
This does not work on carvone in the way of an ester: it has no OH group and no NH group to which the acid could be joined. For our two bottles one takes a tube that is filled with a solid with a hand (@sec:mir-helper), or stays with light. A method is chosen by the groups of the substance. That is one more reason to know the structure first.
:::

## One line becomes two {#sec:hnd-two-lines}

What do you see on the screen? Before the reaction the mixture had one set of lines. After it, each group has *two* lines, one from each product (@fig:hnd-one-becomes-two). How far they stand apart depends on the group. Close to the helper the difference is large, and at the far end of the molecule it may be too small to see.

::: figure fig:hnd-one-becomes-two {fig=a2-12-one-line-becomes-two width=1}
One $\ce{CH3}$ signal of an alcohol. Above, before the helper: a doublet from both hands together. Below, after it: two doublets with the areas 75 and 25. Computed; the shifts are invented for this page, and the step is 6.3 Hz.
:::

The number of molecules is in the area. Both products have the same group with the same number of hydrogens. So the two areas stand to each other as the two shares do. The excess follows from two areas $a$ and $b$:
$$ e = \frac{a - b}{a + b}. $$ {#eq:hnd-areas}

::: example ex:hnd-two-areas (A small line beside a tall one)
*The areas:* 1.00 and 0.06, for the same group of the two products. Invented.

*The shares.* The sum is 1.06. So $1.00/1.06 = 94.3\,\%$ and $0.06/1.06 = 5.7\,\%$.

*The excess.* $94.3 - 5.7 = 88.7\,\%$, about 89 %.

*A trap.* It is tempting to say "6 % of the other hand, so 94 % excess". The 6 is compared with the tall line, and not with the whole. And the excess is a difference of two shares, so the small share counts twice.
:::

::: figure fig:hnd-areas {fig=a2-12-areas-to-excess width=1 interactive=areas-to-excess}
Two lines of one group, for four shares. On the screen you slide the share, and you see the areas and the excess. Computed; the places of the lines are invented.
:::

::: check chk:hnd-two-areas
@fig:hnd-check-areas has the $\ce{OCH3}$ lines of three samples, each with the same pure helper.

1. Compute the excess of each sample.
2. In sample B the *left* line is the larger one, and in sample A the right one. What does this say about the two samples?
3. Sample C shows one line. Name two explanations.
:::

::: figure fig:hnd-check-areas {fig=a2-12-check-two-areas width=1}
Three samples for the check question. The numbers are the areas. Invented for this page.
:::

## What if the helper is not pure? {#sec:hnd-not-pure}

The helper came out of a bottle too, and its own label may say "98 % ee". Now there are four products and not two. Call the hands of the sample R and S, and those of the helper R′ and S′. The four products are RR′, SS′, RS′ and SR′.

Look for mirror pairs. RR′ and SS′ are mirror images of each other, so they have *one* set of lines. RS′ and SR′ are the other pair, with the second set. The magnet cannot part what is a mirror pair. So a little of the wrong helper makes the wrong line grow.

::: derivation der:hnd-product (The excess that you read is a product) {lean="none: four products and one line of algebra"}
Let $x$ be the share of R in the sample and $h$ the share of R′ in the helper. Suppose that each molecule of the sample takes a helper by chance, whichever comes.

1. The first set comes from RR′ and SS′. Its share is
$$ a = xh + (1 - x)(1 - h). $$
2. The second set has the rest, $b = 1 - a$. So the excess that you read is $a - b = 2a - 1$.
3. Now use the excess in place of the shares: $x = (1 + e)/2$ for the sample and $h = (1 + e_\mathrm{h})/2$ for the helper.
4. Put them in. The first product is $(1 + e)(1 + e_\mathrm{h})/4$, and the second one is $(1 - e)(1 - e_\mathrm{h})/4$. In the sum the single terms go away, and $a = (1 + e\,e_\mathrm{h})/2$ is left.
5. So the reading is
$$ e_\mathrm{read} = e \times e_\mathrm{h}. $$ {#eq:hnd-product}
:::

*Three checks.* A pure helper, $e_\mathrm{h} = 1$, gives the true excess. A helper with both hands in equal parts, $e_\mathrm{h} = 0$, gives zero for every sample: two equal lines that say nothing. And sample and helper can change places in the formula. That is why the same reaction is used to test a new helper with a pure sample.

::: example ex:hnd-helper-not-pure (Ninety, or eighty-eight?)
*The sample* has 95 to 5, so $e = 0.90$. *The helper* has 99 to 1, so $e_\mathrm{h} = 0.98$.

*By the four products.* The first set has $0.95 \times 0.99 + 0.05 \times 0.01 = 0.941$, and the second one has 0.059. The reading is $0.941 - 0.059 = 0.882$.

*By the product.* $0.90 \times 0.98 = 0.882$. The same.

*Backwards.* You read 88.2 % and know the helper: $0.882/0.98 = 0.90$. Always divide by the excess of the helper, and never by its share.
:::

::: figure fig:hnd-not-pure {fig=a2-12-helper-not-pure width=1}
What one reads against what is true, for three helpers. With a helper of 98 % excess the best reading is 98 %, even for a pure sample. Computed from @eq:hnd-product.
:::

## Four conditions {#sec:hnd-conditions}

Two areas become an excess only when four things hold. A report should say something about each of them.

1. **All of the sample has been joined.** Suppose that one hand reacts faster and the reaction is stopped early. Then the faster hand looks too common. The lines of the free alcohol must be gone.
2. **No centre has changed its hand on the way.** A centre with a hydrogen beside a $\ce{C=O}$ group can lose its hand in some reactions. MTPA has no hydrogen there.
3. **The areas are honest.** The protons need a rest between two pulses (Chapter 7), and the two lines must not lie on something else.
4. **The helper's own excess is known**, and you have divided by it.

And there is a limit. A small line drowns in the noise, or in the *satellites* of a tall one: the weak lines at both sides of each proton line that come from the 1.1 % of carbon-13. Each satellite has 0.55 % of the tall line's area. An excess of 99.9 % is a claim that this method can hardly carry.
