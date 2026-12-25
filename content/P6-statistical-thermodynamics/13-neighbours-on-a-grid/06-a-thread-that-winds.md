---
title: A thread that winds
---

A row has no change at one temperature. But a row can change fast enough to be useful. Your body is full of such rows.

## Wound or loose {#sec:nei-wound}

A chain of amino acids in water can be loose, or it can wind up to a helix (@sec:pep-helix). One turn has 3.6 links, and a hydrogen bond goes from each link to the fourth one after it. Take a thread of $n$ links, and let each link be *wound* or *loose*. Here are your two colours again.

::: figure fig:nei-helix {fig=p6-13-helix-and-thread width=1 interactive=p6-13-helix-and-thread}
A thread of ten links, loose and wound. Each ball is one link. In the moving figure you turn both.
:::

What does it cost to go on with a helix? The next link gives up its many loose ways and gets one hydrogen bond. Both nearly cancel. We write the factor $s$ for one more wound link, the *step*. When $s$ is larger than 1, going on pays. For most helices in water $s$ gets smaller when it gets warmer, so a helix melts.

And the start? The first hydrogen bond closes only when three links between its ends have been laid down in the right way. They give up their loose ways and get nothing. So a start costs an extra factor $a$, much smaller than 1.

::: figure fig:nei-start-dear {fig=p6-13-start-is-dear width=1}
The weight of a thread with one wound piece at one place, for $s = 1.4$. The start costs a factor of 1000. Each further link pays a little, and after 21 links the loss is made good.
:::

## Count one wound piece {#sec:nei-zipper}

::: law law:nei-zipper (The thread with one wound piece) {lean="none: a finite sum, computed in the example below"}
Suppose that a thread of $n$ links has at most *one* wound piece. A piece of $j$ links has the weight $a\,s^{\,j}$, and it has $n - j + 1$ places. So
$$ q = 1 + a\sum_{j=1}^{n}(n-j+1)\,s^{\,j}. $$ {#eq:nei-zipper}
The mean number of wound links is
$$ \frac{a}{q}\sum_{j=1}^{n} j\,(n-j+1)\,s^{\,j}. $$ {#eq:nei-wound}
:::

The 1 is the loose thread. The places are easy to count: in a thread of ten a piece of four can begin at link 1, 2, and so on to 7.

::: example ex:nei-helix (A thread of twenty)
Take $a = 1/1000$ and $s = 1$, so that going on costs nothing and pays nothing.

*Count.* The sum over all pieces is $20 + 19 + \dots + 1 = 210$, and $q = 1 + 0.210$. So $0.210/1.210 = 17$ % of the threads have a wound piece. Its mean length is 7.3 links, a third of the thread. In all $0.174\times7.3/20 = 6.4$ % of the links are wound.

*Make the step better.* A program does the other sums:

| Step $s$ | 1.0 | 1.1 | 1.2 | 1.4 |
| ---------------- | ---: | ---: | ---: | ---: |
| 20 links | 6 % | 16 % | 33 % | 69 % |
| 100 links | 28 % | 80 % | 90 % | 95 % |

*Look back.* A small change of the step, from 1.0 to 1.1, takes the long thread from mostly loose to mostly wound. The short one hardly notices it.
:::

::: figure fig:nei-long-threads {fig=p6-13-long-threads-melt-sharply width=1}
The share of wound links against the step $s$, for threads of 10, 20, 40 and 100 links with a start of 1/1000. From right to left the helix melts.
:::

Why is the long thread sharper? The start is paid once. In a long thread it has many places to happen, and many links share its cost. In a thread of ten links there are too few links to earn the start back. So short pieces cut from a protein are mostly loose in water, and long ones can stay wound.

*Where the rule fails.* In a thread of 100 there is room for two or three wound pieces, and @law:nei-zipper forbids them. With all pieces allowed the four numbers of the long thread are 35, 76, 88 and 94 %. For the short thread hardly anything changes.

*A measured start.* Our factor of 1/1000 is a round number. For threads of 14 to 50 links that consist mostly of alanine, measurements were fitted with 0.003 [@yeritsyan2022].

## A row with rare breaks {#sec:nei-same-grid}

Compare this with the row of the first section. Wound and loose are dark and light. The start $a$ is the price of the *two* ends of a piece. There two breaks cost the factor $\mathrm{e}^{-4K}$, so $a = 1/1000$ means $K = 1.7$: a cold row, in which breaks are rare. The step $s$ says which colour is better. In a row even an endless thread melts little by little. For our $a$ its share of wound links goes from 15 % at $s = 0.94$ to 84 % at 1.06. That is a small range, but there is no corner.

So neighbours can make a change sharp, even where a corner is impossible. A start that is dear and a step that is cheap are enough. This is cooperativity in a row.

::: figure fig:nei-four-stories {fig=p6-13-same-grid-four-stories width=1}
One count and four stories: what dark and light mean, what the price is, and what one sees.
:::

::: check chk:nei-thread
1. In how many places can a wound piece of 4 links lie in a thread of 10? And one of 10 links?
2. Two threads with 15 and 60 links are in the same warm water with $s = 1.05$. Which one has the larger share of wound links?
3. Suppose that a start cost nothing, $a = 1$. Would a long thread still melt more sharply than a short one? Think of the ring with $b = 1$.
:::
