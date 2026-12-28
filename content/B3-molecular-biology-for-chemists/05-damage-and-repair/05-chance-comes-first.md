---
title: Chance comes first
---

Repair is good and not perfect. Some damage meets a copying machine first, and some letters are copied wrongly without any damage. So the text of a cell changes now and then. Now comes the old question. *Does a cell change because it must, or was it changed before?*

## Two stories {#sec:dmg-two-stories}

In the 1940s people saw this. A glass full of bacteria meets a phage, a virus that attacks only bacteria. The glass, cloudy with cells, turns clear. But a few cells live on, and the phage does nothing to their daughters either. Something in these cells is different for good.

Two stories explain it. In the first the phage itself is the cause. Each cell that meets it has a small chance to change, as an answer. In the second the change came earlier, at some copying, when there was no phage at all. The test did not make these cells. It showed them.

How do you tell the two apart? You cannot look earlier, for looking *is* the test. Both stories say that a few cells live. It seems that no count can decide. In 1943 Salvador Luria and Max Delbrück found a way. It uses not the number of these cells but how much the number *scatters* [@luria1943; @greenspan2024].

## Follow the family tree {#sec:dmg-family-tree}

Do not begin with one glass. Begin with many small ones, each with a few cells, and let each grow by itself. Then test them all.

::: figure fig:dmg-before-or-after {fig=b3-05-before-or-after width=1}
Two family trees of cells. Above, a change comes early, and all daughters have it. Below, cells change only in the last row, when the test comes.
:::

*Story one: at the test.* The changes come in the last row only, each cell for itself. In each glass there are many cells and a small chance, so each glass has about the same number: a few more here, a few less there.

*Story two: before the test.* Now the time matters. If a cell changes in the first round of doubling, half of the glass comes from it. If it changes in the last round, it is one cell. Early changes are rare, for there are few cells then. So most glasses have few or none, and now and then one glass has a great crowd.

::: derivation der:dmg-early-weighs (Why early changes scatter) {lean="none: a sum over rounds with the approximation of a small chance"}
Start with one cell and let it double $n$ times. In round $g$ there are $2^g$ new cells. Let each of them change with the small chance $p$.

*The mean.* In round $g$ one expects $p\,2^g$ changes. Each of them leaves $2^{n-g}$ cells in the last row. The product is $p\,2^n$, and $g$ has gone out. So each round gives the same share, and all $n$ rounds together give
$$ \text{mean} = n\,p\,2^n . $$

*The scatter.* For rare events that do not know of one another, the variance of their number is the mean, here $p\,2^g$ (@sec:ctl-poisson). If each event counts $2^{n-g}$ times, the variance grows by the square of it:
$$ \text{variance} = \sum_{g=1}^{n} p\,2^g \times 2^{2(n-g)} = p\,2^{n} \sum_{g=1}^{n} 2^{n-g} = p\,2^n\,(2^n - 1) . $$

*Compare.* The ratio is
$$ \frac{\text{variance}}{\text{mean}} = \frac{2^n - 1}{n} . $$ {#eq:dmg-early-scatter}
For changes in the last row only, the variance is the mean, and the ratio is 1. For $n = 6$ it is 10.5, and for $n = 10$ it is 102.
:::

::: example ex:dmg-two-scatters (Two sets of cultures)
A program let 20 cultures grow from one cell to 64, twice. Both times the chance was set so that the expected mean is 4. These are the numbers of changed cells.

*First set:* 6, 4, 1, 0, 2, 2, 0, 3, 3, 16, 4, 26, 3, 0, 0, 1, 8, 0, 21, 8.

*Second set:* 5, 6, 4, 5, 2, 7, 1, 5, 5, 3, 4, 7, 3, 2, 7, 2, 5, 5, 9, 5.

The means are 5.4 and 4.6. That does not tell much. The variances are 51 and 3.9. In the first set it is nine times the mean, and in the second about as large as the mean. So the first set changed *before* the test, and the second one *at* it. The empty cultures say the same: five of 20 against none.
:::

::: figure fig:dmg-two-scatters {fig=b3-05-two-scatters width=1 interactive=two-scatters}
The two sets of the example. Each column is one culture. The numbers come from a program and were invented for this page.
:::

## What was found in 1943 {#sec:dmg-found-in-1943}

::: experiment xp:dmg-cultures (Many small cultures against one large one)
First came the control. Ten samples were taken from *one* large culture and counted. They must scatter only by chance. In three such experiments the variances were 15, 27 and 3.8.

Then came the small cultures, each grown by itself. Their variances lay between 40.8 and 3498. Most often a culture had no surviving cell at all, and a few cultures had hundreds [@greenspan2024].
:::

It was the scatter of the second story. The cells that lived had not learned anything from the phage. They were there before it came. The change was a mutation, and it fell on a cell by chance, as a letter falls off its sugar by chance.

::: law law:dmg-chance-before-need (Chance before need) {evidence=xp:dmg-cultures lean="none: a statement about an experiment with living cells"}
In the cultures of 1943 the changes came before the test and without regard to it. The test did not bring them about. It showed which cells already had them.
:::

What does the law not say? It does not say that all letters change equally often. A C with a methyl group changes more often than others, and in the dark no T joins its neighbour. It does not say that the *number* of changes is the same under all conditions either. Later experiments with cells that starve began a debate about this, and it has not ended in one sentence [@wikipedialuriadelbruck2026]. "By chance" means one thing only: *whether a change would be useful has no part in whether it comes.*

Put the pieces together. Water, oxygen and light work at places that have no idea of a meaning. Repair works at shapes. The copying machine works at pairs. At no point does a molecule in this chapter know what the text is good for. How could a need come in?
