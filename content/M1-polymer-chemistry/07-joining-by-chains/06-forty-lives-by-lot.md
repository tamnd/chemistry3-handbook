---
title: Forty Lives by Lot
---

**Not yet tested by a person.** The numbers below come from a program and from a sum. No one has done this lab for us yet.

## The question {#sec:rdc-lab-question}

You hold a bag of dead chains and nothing else. Can you see in it whether the chains ended one by one or in pairs?

::: lab lab:rdc-life-by-dice (A life by dice) {kind=activity kit=kitchen materials="paper 2 pieces, dice 1 piece"}

One die is one growing chain. You need an hour, or half of it with a partner. No child under six and no animal is in the room, no die goes into a mouth, and you count the dice before and after. Without a die, use the digits in @fig:rdc-lab-digits from the left to the right.

**The rules.**

1. *A start.* The chain has no unit yet.
2. *A throw* is one unit. With 1 to 5 the chain has got this unit and lives on. With a 6 it has got the unit too, and then it dies.
3. *The length* is the number of the throws, the one with the 6 included.

**Your work.**

1. Guess first: how long will the mean chain be? What will be the most common length?
2. Make forty lives. Write their lengths in a row, in the order in which they come.
3. Compute the number average. Then square each length, add the squares, and divide by the number of units. This is the mass average. Divide the two to get Đ.
4. Now all chains end by joining. Add the first length and the second, the third and the fourth, and so on. You have twenty chains.
5. Compute both averages and Đ again.
6. Draw two rows of bars, one for the forty and one for the twenty.

:::

::: figure fig:rdc-dice-life {fig=m1-07-dice-life width=1}
The first five lives of the printed list. Each square is a throw, and a 6 ends the row.
:::

::: figure fig:rdc-lab-digits {fig=m1-07-lab-digits width=1}
Throws of a die for a reader without one: 241 of them, and they are enough for forty lives. A program drew them.
:::

::: figure fig:rdc-lab-sheet {fig=m1-07-lab-sheet-of-lives width=1}
A sheet for the lengths. Each row takes two lives and their sum.
:::

## What we found {#sec:rdc-lab-found}

Do your own work first. This is what the printed list gives.

| | Forty lives | Twenty pairs | The law, forty | The law, pairs |
| --- | --- | --- | --- | --- |
| units | 241 | 241 | | |
| $X_\mathrm{n}$ | 6.03 | 12.05 | 6 | 12 |
| $X_\mathrm{w}$ | 11.59 | 18.81 | 11 | 17 |
| Đ | 1.92 | 1.56 | 1.83 | 1.42 |

The mean doubles. It must, because we only joined what was there. The news is Đ. It *falls*. If you join two chains by lot, a short one often gets a longer one as its partner. Two short ones together are rare, and so are two long ones. The sums are more alike than the parts.

Your numbers will be different. In nine of ten such labs the mean lies between 4.7 and 7.5, the Đ of the forty between 1.5 and 2.2, and the Đ of the pairs between 1.2 and 1.65. We let a program play it 20,000 times. So the two ranges overlap, and forty lives can mislead you. But in one and the same lab the pairs nearly always have the smaller Đ. In a gram of plastic there are $10^{19}$ chains, and nothing scatters.

*What was the most common length?* One unit. It is hard to believe, and it is the same crowd that you know from Chapter 5.

## The crowd of Flory again {#sec:rdc-flory-again}

Look at what the die does. At each throw the chain grows with the chance 5/6 or it dies. In Chapter 5 a walker went along a finished chain, and at each unit he asked: is there a link to the next one? The chance was $p$. Here the chain asks at each unit: do I grow, or do I die? The chance is

$$ q = \frac{k_\mathrm{p}[\mathrm{M}]}{k_\mathrm{p}[\mathrm{M}] + 2k_\mathrm{t}[\mathrm{M}\bullet]} = \frac{\nu}{1 + \nu} . $$ {#eq:rdc-chance}

The question is another one, and the sum is the same. So the curve is the same (@fig:rdc-flory-again), with $q$ in the place of $p$. There is one large difference. In step growth $p$ is the share of the work that is done, and it must be 0.99 before the chains are long. Here $q$ is near 1 from the first second on.

::: figure fig:rdc-flory-again {fig=m1-07-flory-again width=1}
The share of the mass in chains of each length, for chains that end one by one with $q = 0.98$. This is the curve of Chapter 5 with $p = 0.98$. Computed.
:::

For chains that end one by one Đ goes to 2 when they are long. For pairs it goes to 1.5. If the share $\lambda$ of the deaths hands over a hydrogen atom, it is something between them:

$$ \text{Đ} = \frac{(3 - \lambda)(1 + \lambda)}{2} . $$ {#eq:rdc-width}

::: figure fig:rdc-pairs-narrower {fig=m1-07-pairs-are-narrower width=1}
The dispersity of long chains against the share $\lambda$ of the deaths that hand over a hydrogen atom. The two marks are styrene and methyl methacrylate. Computed.
:::

This gives 1.60 for styrene and 1.93 for methyl methacrylate. Do not expect to find them in a real flask after a day. While the monomer gets less, the chains that are made get shorter, and a mixture of long and short ones is wider. A sample of a factory often has a Đ of 2 to 5, or more. The 1.5 belongs to one moment.
