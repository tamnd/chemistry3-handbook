---
title: One end too many
---

The chemist of the opening has a good day. Her reaction runs to the last end: $p = 1$. Is the chain now without limit?

It is, if both sorts of ends were there in exactly equal numbers. With two monomers this is never so. One of them has two acid groups, the other one has two amine groups, and somebody weighed them. A balance has an error, a powder holds some water, and a bottle is 99 percent pure.

## Who is left over {#sec:stg-left-over}

Give 10 molecules with two acid groups to 11 molecules with two amine groups. Let everything react that can. The acid ends are used up first, all 20 of them. Of the 22 amine ends two are left. Each chain now ends with an amine at both sides (@fig:stg-both-ends-the-same-kind). Two amines do not join, so the growth is over.

::: figure fig:stg-both-ends-the-same-kind {fig=m1-04-both-ends-the-same-kind width=1}
Filled ends are acid and open ends are amine. Top: ten of each make a chain with two different ends, and it can go on. Bottom: with one amine molecule too many, both ends are open ones, and nothing fits any more.
:::

Eleven and ten make 21 units in one chain, and no patience makes it longer. How does this look for a smaller slip?

We need a number for the [balance]{.idx} of the ends. Call it $s$: the number of the ends that are fewer, divided by the number of the other ends. It is 1 when they are equal, and smaller in all other cases. Most books write $r$ for it. We keep $r$ for another use in Chapter 9.

::: derivation der:stg-balance (The mean length with a slip on the balance) {lean="none: a count of ends"}
*Start.* There are $N_\mathrm{A}$ ends of the scarce sort and $N_\mathrm{B}$ of the other one, with $N_\mathrm{A} = sN_\mathrm{B}$. Each unit has two ends, so there are $\tfrac12(N_\mathrm{A} + N_\mathrm{B}) = \tfrac12N_\mathrm{B}(1 + s)$ units.

*Links.* A share $p$ of the *scarce* ends has reacted. Each link takes one end of each sort. So $psN_\mathrm{B}$ ends are gone on each side.

*Free ends.* What is left is
$$ (sN_\mathrm{B} - psN_\mathrm{B}) + (N_\mathrm{B} - psN_\mathrm{B}) = N_\mathrm{B}(1 + s - 2sp). $$

*Chains.* Two free ends make one chain. So there are half as many chains, and
$$ X_\mathrm{n} = \frac{\text{units}}{\text{chains}} = \frac{1+s}{1+s-2sp}. $$ {#eq:stg-balance}
:::

Test it at both ends. For $s = 1$ it gives $2/(2 - 2p) = 1/(1 - p)$, as it must. And for $p = 1$ it gives the longest mean that the slip allows:
$$ X_\mathrm{n} = \frac{1+s}{1-s}. $$ {#eq:stg-longest}

The 20 ends against 22 have $s = 0.909$, and $1.909/0.091 = 21$. This is the chain that we counted.

| Balance $s$ | Longest mean, $p = 1$ | Mean at $p = 0.99$ | Mean at $p = 0.95$ |
| --- | --- | --- | --- |
| 1 | no limit | 100 | 20 |
| 0.999 | 1999 | 95 | 19.8 |
| 0.99 | 199 | 67 | 18.3 |
| 0.98 | 99 | 50 | 16.8 |
| 0.95 | 39 | 28 | 13.4 |

Table: What a slip costs. In the last column the slip hardly shows. It shows when the reaction goes far.

## Two losses that add {#sec:stg-losses-add}

The table has a simple rule inside. Turn @eq:stg-balance upside down. One divided by the length is the number of *chains for each unit*. And chains for each unit can be added:
$$ \frac{1}{X_\mathrm{n}} = 1 - \frac{2sp}{1+s} \approx (1-p) + \frac{1-s}{2}. $$ {#eq:stg-add}

The first part is the reaction that has not gone to its end. The second one is the slip. The approximation is good when both parts are small.

::: example ex:stg-one-percent-more (One percent more)
Somebody weighs in one percent too much of the amine, so $s = 0.99$. The reaction runs to 99 percent of the acid ends. How long are the chains?

*By the equation.* $X_\mathrm{n} = 1.99/(1.99 - 2\times0.99\times0.99) = 1.99/0.0298 = 67$.

*By the rule.* $0.010 + 0.005 = 0.015$ chains for each unit, and $1/0.015 = 67$.

Without the slip it would be 100 units. When the reaction goes on to 99.9 percent, the two parts are 0.001 and 0.005, and the mean is 166. Now nearly all of the loss is the slip.
:::

The rule tells a chemist where to work. If the first part is the large one, she must wait. If the second one is the large one, waiting is useless, and she needs a better balance.

::: figure fig:stg-price-of-a-slip {fig=m1-04-price-of-a-slip width=1 interactive=one-end-too-many}
Mean length against the free ends of the scarce sort, for five balances. Each curve follows the straight line for a while and then stays below its own ceiling. Computed.
:::

In @fig:stg-price-of-a-slip you see where a slip begins to hurt: when the free share of the scarce ends falls to half of the share of ends too many.

## A salt that counts {#sec:stg-salt}

How can anybody weigh two powders so well that the ends agree to one in a thousand? For nylon 6,6 there is an answer from a first-year course. One monomer is an acid and the other one is a base. Put together in water they make a salt. In this salt each [hexanedioic acid]{.idx} has given two protons to one [hexane-1,6-diamine]{.idx} (@fig:stg-salt-with-two-ends).

::: figure fig:stg-salt-with-two-ends {fig=m1-04-salt-with-two-ends width=1}
The two monomers of nylon 6,6 as ions of one salt. Six carbon atoms are in each. The charges must be equal, and so the ends are equal.
:::

A salt has no charge as a whole. So a pure crystal of it has one acid molecule for each amine molecule, and the balance is right without any weighing. In the first form of the process the salt was isolated and then heated, and it became nylon [@wikipedianylon662026]. The ions do the counting.

## A stopper on purpose {#sec:stg-stopper}

A slip is not always an accident. Longer is not always better: a melt of long chains is so thick that no machine can press it through a fine hole. And chains with free ends of both sorts go on growing each time when they are melted. So one often wants a length that stays.

The means is a [stopper]{.idx}, a molecule with one end only. When it joins a chain, it closes this side for good.

::: figure fig:stg-one-ended-guest {fig=m1-04-one-ended-guest width=1}
Three guests with one end each among 60 units. When all ends that can join have joined, there are three chains. Each guest has closed one of them.
:::

Count again by pieces and links. Take $N_0$ units with equal ends and add $N'$ guests. In the end each end of the scarce sort has found a partner, and this makes $N_0$ links. There were $N_0 + N'$ pieces. What is left is $N_0 + N' - N_0 = N'$ molecules. So there are as many chains as guests:
$$ X_\mathrm{n} = \frac{N_0 + N'}{N'} \approx \frac{N_0}{N'}. $$ {#eq:stg-stopper}

One guest for 150 units, and the mean stays near 150, however long one waits. The guest is counted as a piece of its chain here. Nature adds guests, too. A little alcohol with one $\ce{OH}$ group in the diol does the same thing, and nobody has asked for it.

::: figure fig:stg-check-which-end {fig=m1-04-check-which-end width=0.9}
Three flasks after the reaction, when nothing can join any more. Filled ends are acid, open ends are amine, and a crossed square is a guest with one end.
:::

::: check chk:stg-one-end-too-many
1. Look at @fig:stg-check-which-end. In which flask was there too much acid, in which one too much amine, and in which one was there a guest?
2. A slip of $s = 0.97$: what is the longest mean? What is it at $p = 0.99$, by the rule of @eq:stg-add?
3. A chemist finds a mean of 60 units after 6 hours, 62 after 12 hours and 62 after 24 hours. Should she wait longer?
4. Why does the salt of nylon help with the balance and not with the conversion?
:::
