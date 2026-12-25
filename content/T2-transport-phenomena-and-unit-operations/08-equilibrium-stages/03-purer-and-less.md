---
title: Purer and less
---

One boiling makes a mixture a bit better. So do it again. Turn the vapour into liquid, boil this liquid, take its vapour, and go on. How far do you get, and what does it cost?

## A chain of boilings {#sec:eqs-chain-of-boilings}

Begin with half and half and $\alpha = 2.5$. Boil off only a trace, so that the liquid does not change. The first vapour has $y = 0.714$. Now make liquid of this trace. A liquid with $x = 0.714$ stands in the second pot, and its first vapour has 0.862.

On the square you need no formula. Go straight up from $x$ to the curve: this is the boiling. Go across to the diagonal: this is the condensing, because the new liquid has the composition of the old vapour. Up and across, up and across, and you have a staircase (@fig:eqs-staircase-of-boiling).

::: figure fig:eqs-staircase-of-boiling {fig=t2-08-staircase-of-boiling width=1}
Five boilings, each time from the first trace of vapour. Up to the curve is a boiling, across to the diagonal is a condensing. The steps get smaller near the top, because the curve comes back to the diagonal there. Computed with $\alpha = 2.5$.
:::

There is a short formula, too. Each boiling makes the ratio of A to B larger by the factor $\alpha$. After $n$ of them the ratio is $\alpha^n$ times as large.

This answers the first question of the prediction. The ratio begins at 1. After five steps it is $2.5^5 = 97.7$, and that means a mole fraction of $97.7/98.7 = 0.990$. So **five** was right. After seven steps it is 0.998. It never becomes 1, but it comes as near as you like.

## And how much of it? {#sec:eqs-and-how-much}

A trace of a trace of a trace is nothing that you could sell. So be generous, and boil off *half* each time. That is no longer the best vapour, but there is something in the pot.

::: example ex:eqs-chain (Half of a half of a half)
Begin with 100 mol, half and half, $\alpha = 2.5$. In each pot one half of the liquid becomes vapour, and only the vapour goes on. What do you have after six pots?

Each pot is a stage as in @ex:eqs-one-stage, with a new feed.

| Pot | Vapour in mol | Mole fraction of A in it | Share of the first A that is still there |
| ---: | ---: | ---: | ---: |
| 1 | 50 | 0.613 | 61 % |
| 2 | 25 | 0.719 | 36 % |
| 3 | 12.5 | 0.809 | 20 % |
| 4 | 6.25 | 0.877 | 11 % |
| 5 | 3.13 | 0.924 | 5.8 % |
| 6 | 1.56 | 0.955 | 3.0 % |

*Look back.* Six pots have made a liquid of 95.5 percent, and it is 1.6 mol out of 100. Of each hundred molecules of A, 97 are somewhere else. They have not been destroyed. They sit in the six pots.
:::

::: figure fig:eqs-purer-and-less {fig=t2-08-purer-and-less width=1}
The table of @ex:eqs-chain as two curves. While the purity climbs, the amount falls to a half each time. Computed.
:::

This is the answer to the second question of the prediction. A chain with no way back gives purity *or* amount (@fig:eqs-purer-and-less).

## What sits in the pots {#sec:eqs-leftovers}

Look at what stays behind (@fig:eqs-side-streams-pile-up). The first pot keeps 50 mol with 39 percent of A. The second keeps 25 mol with 51 percent. The third keeps 12.5 mol with 63 percent, and then come 74, 83 and 89 percent.

::: figure fig:eqs-side-streams-pile-up {fig=t2-08-side-streams-pile-up width=1}
Six pots in a row, each with half of its feed left. The width of a bar is the amount, and the colour is the mole fraction of A. No pot is empty, and no two are alike. Computed.
:::

Would you throw these leftovers away? The second is as good as the feed was. The third is *better* than the feed. The sixth is better than the vapour of the fourth. All the A that you miss is in there.

So the fault is not the boiling. The fault is that each leftover stands in a pot of its own and nobody uses it.

::: figure fig:eqs-build-a-cascade {fig=t2-08-build-a-cascade width=1 interactive=eqs-build-a-cascade}
Stages in a row, first without a way back and then with one. On screen you add one stage after the other, and you read the purity and the moles that you boil for one mole of product. Then you open the way back.
:::

@fig:eqs-build-a-cascade shows both chains. The lower one is the subject of the next section.

::: check chk:purer-and-less
1. A mixture has the ratio one A to four B, and $\alpha = 3$. What is the ratio in the third vapour, when only a trace boils each time?
2. In @ex:eqs-chain, which leftover would you put back into which pot?
3. "After six stages I have 95 percent, so after twelve I have more than 100." What is wrong?
4. In @fig:eqs-staircase-of-boiling the third step is smaller than the first. Is the third boiling worse than the first?
:::
