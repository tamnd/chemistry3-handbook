---
title: Count the molecules
---

Volume O2 showed how one link forms. An acid group meets an amine or an alcohol, and a molecule of water leaves (@sec:acy-nylon). In this chapter the link is always the same one. We ask what happens when it forms a hundred times.

::: figure fig:stg-one-link-one-water {fig=m1-04-one-link-one-water width=1}
One link. Each partner has a second end, and it stays free. The atoms that leave as water are marked.
:::

## One end or two {#sec:stg-one-end-or-two}

Look at the two sides of @fig:stg-two-ends-or-one. Ethanol has one alcohol group and ethanoic acid has one acid group. When they have joined, the product has no end that can go on. The story is over after one step.

Now take partners with two groups each. The product of the first step again has two ends. So it can join again, and the product of this step can, too.

::: figure fig:stg-two-ends-or-one {fig=m1-04-two-ends-or-one width=1}
Left: partners with one group each. After one link nothing is left that can join. Right: partners with two groups each. After each link two ends are still free.
:::

Which molecule comes next? This is the point where most people go wrong. They see one chain that eats one small molecule after another. But an acid group does not know what hangs at its other side. It joins with any alcohol group that it meets, at a single molecule, at a short chain or at a long one.

::: definition def:stg-step-growth (Step growth) {lean="none: a definition"}
In a **step-growth polymerization** any two molecules can join when an end of the one fits an end of the other. Single molecules, short chains and long chains all take part in the same way.
:::

Two words help from now on. A [unit]{.idx} is what one [[monomer>|monomer]] becomes in the chain. And we also count a single molecule as a "chain" of one unit. This sounds odd, and it makes the counting easy.

In nylon 6,6 two monomers take turns, so one repeat unit of the formula holds two units. Watch this factor of two. More than one book has lost it.

## Each link costs one molecule {#sec:stg-each-link}

Put 20 molecules on the table. Make one link. How many molecules are there now? Nineteen, because two have become one. Make another link, and there are eighteen. It does not matter whether the link joins two single molecules or two long chains (@fig:stg-each-link-one-molecule-less).

::: figure fig:stg-each-link-one-molecule-less {fig=m1-04-each-link-one-molecule-less width=1}
The same 20 units with 0, 5, 10 and 15 links. The molecules that are left are 20, 15, 10 and 5. The water that leaves is not drawn.
:::

| Links | Molecules left | Units in a chain, mean |
| --- | --- | --- |
| 0 | 20 | 1 |
| 5 | 15 | 1.33 |
| 10 | 10 | 2 |
| 15 | 5 | 4 |
| 18 | 2 | 10 |
| 19 | 1 | 20 |

Table: Twenty units on the table. The first ten links bring the mean from 1 to 2. The last link brings it from 10 to 20.

The whole chapter is in this table. The water is not counted among the molecules, because it leaves.

::: derivation der:stg-count-the-molecules (The mean length from the links) {lean="none: a count of pieces and links; main text says when it holds"}
*Start.* There are $N_0$ molecules, and each one has two ends that can join. That makes $2N_0$ ends. The two sorts of ends are there in equal numbers.

*Links.* A share $p$ of the ends has reacted. That is $2N_0p$ ends. A link uses two of them, so there are $N_0p$ links.

*Molecules.* Each link has made one molecule out of two. So the number of molecules is
$$ N = N_0 - N_0p = N_0(1 - p). $$ {#eq:stg-molecules}

*Mean.* The $N_0$ units are still there, spread over $N$ chains. The mean is units divided by chains:
$$ X_\mathrm{n} = \frac{N_0}{N} = \frac{1}{1-p}. $$ {#eq:stg-carothers}
:::

The letter $p$ is the [conversion]{.idx}: the share of the ends that have reacted. It is no pressure. Wallace Carothers wrote down this kind of count for the first long chains made on purpose, and the equation has his name [@wikipediacarotherseq2026].

::: law law:stg-carothers (Carothers equation) {lean="none: follows from the count of links"}
When all molecules have two ends that can join, and both sorts of ends are there in equal numbers, the mean number of units in a chain is $X_\mathrm{n} = 1/(1-p)$. This is the **Carothers equation**. It holds as long as no chain closes to a ring.
:::

Why the last sentence? A chain can bite its own tail. This link uses two ends and makes no molecule less. Rings of five or six atoms form easily. The units of nylon and polyester are too long or too stiff for this, so only a small part of the links goes into larger rings. We leave them out.

There is a second way to the same result, and it is often the better one. *Count the ends.* Each open chain has two ends that have not reacted. With 1000 units and 20 free ends you have 10 chains, so the mean is 100 units. You need no conversion for this. A chemist who can measure the free ends of a sample knows the mean length.

So what about the prediction? Of 100 possible links 90 have formed. Then 10 molecules are left, and they share 100 units. The mean is 10, answer C. Whoever said A thinks of a single chain that has grown 90 times. But most links joined pieces that were small.

::: figure fig:stg-who-joins-whom {fig=m1-04-who-joins-whom width=1}
One crowd of 100 units after 50, 80, 90 and 95 links. Each square is one unit, and squares in a row are one chain. A program chose the free ends that join by chance. Simulated.
:::

In @fig:stg-who-joins-whom you see the same crowd four times. After 50 links there are pairs and threes and still many single units. After 80 links the single units are nearly gone, and yet no chain is long. The long chains come at the very end, when chains join with chains.

## Four numbers {#sec:stg-four-numbers}

A length in units becomes a molar mass when you multiply it by the mean mass of one unit, $M_0$. For nylon 6,6 the repeat unit has 226.32 g/mol and holds two units, so $M_0 = \qty{113.16}{g/mol}$. The polyester of bottles and jackets is PET, and it has 192.17 g/mol for two units, so $M_0 = \qty{96.09}{g/mol}$.

::: example ex:stg-four-conversions (Four conversions)
How long are the chains at 90, 95, 99 and 99.5 percent?

| $p$ | $1 - p$ | $X_\mathrm{n}$ | $M_\mathrm{n}$ of nylon 6,6, g/mol | $M_\mathrm{n}$ of PET, g/mol |
| --- | --- | --- | --- | --- |
| 0.90 | 0.10 | 10 | 1132 | 961 |
| 0.95 | 0.05 | 20 | 2263 | 1922 |
| 0.99 | 0.01 | 100 | 11,316 | 9609 |
| 0.995 | 0.005 | 200 | 22,632 | 19,217 |

The end groups are left out. At 200 units they are less than a tenth of a percent of the mass.
:::

Now you can answer the opening question. At 95 percent the mean chain has 20 units. At 99.5 percent it has 200. The last four and a half percent made the chains ten times longer.

How long must a chain be for a thread? In 1930 the group of Carothers made a polyester of about 12,000 g/mol. Its melt could be pulled into threads, and their earlier polyesters had stayed near 4000 [@wikipediacarothers2026]. Take the 12,000 as a mark on the road and not as a border. For nylon it means about 106 units, or a conversion of 99.1 percent.

The averages of Chapter 3 come back here. $M_\mathrm{n}$ is the [[number-average-molar-mass>|number average]] of this sample. The Carothers equation says nothing about how the lengths are spread around it. This is the question of Chapter 5.

::: figure fig:stg-check-how-many-molecules {fig=m1-04-check-how-many-molecules width=0.9}
A small crowd for the first question. Each square is one unit, and neighbours in a row are joined.
:::

::: check chk:stg-count-the-molecules
1. Look at @fig:stg-check-how-many-molecules. How many units, molecules and links are there? What is $p$, and what is the mean length?
2. In a flask with 1000 units there are 1000 free ends. What is the mean length? What is $p$?
3. A chain of 30 units joins with a chain of 50. In another corner two single molecules join. Which of the two events changes the mean length of the sample more?
4. Somebody adds a drop of ethanol to the flask. Why do the chains get shorter in the end, although an ethanol molecule is small?
:::
