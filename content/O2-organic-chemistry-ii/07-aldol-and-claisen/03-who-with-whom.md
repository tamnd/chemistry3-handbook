---
title: Who with Whom?
---

So far each molecule met one of its own sort. Now put two different ones together. The first question is how many products you get, and the second is how to get only one.

## A table with four fields {#sec:ald-count}

Take ethanal and propanal. Each of them has alpha hydrogens, so each can give. Each has a C=O with an H on it, so each can take. Write the givers at the side and the takers at the top, and you have a table with two rows and two columns.

::: derivation der:ald-count (Count the products) {lean="none: a count of pairs"}
1. *Mark the givers.* A molecule can give when it has at least one H at an alpha carbon. Let there be $g$ of them.
2. *Mark the takers.* Each aldehyde and each ketone can take. Let there be $t$ of them.
3. *Make the pairs.* Each giver can meet each taker, so there are
$$N = g \times t$$
aldols. Two partners that both do both give $2 \times 2 = 4$. When one of the two has no alpha hydrogen, $g$ falls to 1 and $N$ to 2. A mixture of three that do both gives $3 \times 3 = 9$.

The forms in space are not counted here, and a loss of water changes the products but not their number.
:::

::: figure fig:ald-four {fig=o2-07-table-of-four width=1 interactive=partner-picker}
Ethanal and propanal with a little base. The row says who gives and the column says who takes, and each field holds one product. Choose other partners and see how many fields are left.
:::

::: example ex:ald-four-products
**Four from two.** *Name the four aldols of ethanal and propanal. Which of them have the same formula?*

*Solution.* Go through the fields of @fig:ald-four.

| Giver | Taker | Aldol | Carbon atoms |
| -------- | -------- | ------------------------------ | --- |
| ethanal | ethanal | 3-hydroxybutanal | 4 |
| ethanal | propanal | 3-hydroxypentanal | 5 |
| propanal | ethanal | 3-hydroxy-2-methylbutanal | 5 |
| propanal | propanal | 3-hydroxy-2-methylpentanal | 6 |

The second and the third have both the formula $\ce{C5H10O2}$. They are isomers.

*Check.* A giver with three carbon atoms always leaves a $\ce{CH3}$ branch at C2, and one with two leaves none. In the table the branch stands in the third and the fourth row, and there propanal gives. Good.
:::

This was the question at the beginning of the chapter. Did you write four? The two that people miss are often the two where a molecule meets its own sort.

A flask with four products that all boil near each other is no use to anybody. So chemists look for pairs with fewer fields. There are three good ways.

## One that only takes {#sec:ald-only-takes}

The first way is a partner that cannot give. It has a C=O but no H at an alpha carbon (@fig:ald-only-takes).

::: figure fig:ald-only-takes {fig=o2-07-one-that-only-takes width=1}
Partners without an alpha hydrogen. Methanal has no alpha carbon at all, the second has an alpha carbon with three $\ce{CH3}$ groups, and in benzaldehyde it belongs to a ring and has no H.
:::

Methanal is the smallest of them. It is a poisonous gas that can cause cancer, and it stays on paper here. It is also the fastest taker of all, for nothing pushes its C=O and nothing is in the way.

With a partner of this sort the table has one row. Two fields are left, and the second one, the giver with itself, can be kept small. How? Keep the giver scarce. If the taker is there in plenty and the giver comes in slowly, each enolate finds a taker before it finds a second giver. This is a question of rates, and you know it from O1: the number of meetings depends on how many there are to meet.

## Make the enolate first {#sec:ald-enolate-first}

The second way uses the table of Chapter 6. The amide base turns a ketone into its enolate to the last molecule (@sec:alp-little-or-all). Now there is no giver left that could take, for an enolate is rich everywhere and no other enolate attacks it. Then comes the second partner. It meets nothing but enolate (@fig:ald-enolate-first). A word on the danger: bases of this sort catch fire with water and with moist air, and only trained people work with them.

::: figure fig:ald-enolate-first {fig=o2-07-make-the-enolate-first width=1}
Two times on one line. First all of the giver becomes an enolate, and nothing is there to take. Then the taker comes in, and one product forms.
:::

The third way costs no trick at all. The giver and the taker sit in one molecule, and we come to it below.

## Take it apart on paper {#sec:ald-cut}

Now turn the work round. Somebody shows you a molecule and asks which two partners it was made from. Until now you went forward from the partners to the product. Going back is no more difficult, for you know where the last bond lies (@fig:ald-cut-aldol).

::: figure fig:ald-cut-aldol {fig=o2-07-cut-the-aldol width=1}
An aldol, taken apart. Find C=O, count alpha and beta, and cut between them. The beta carbon with its OH becomes a C=O, and the alpha carbon gets an H.
:::

1. Find the C=O.
2. Count from it: alpha, beta. An aldol has its OH at beta.
3. Cut the bond between alpha and beta.
4. The beta side was the taker: turn its C−OH into a C=O. The alpha side was the giver: write an H at the cut.

For an enal or an enone there is one step before. Put the water back in thought: H to alpha and OH to beta. Then cut (@fig:ald-cut-enone). In practice you can cut the C=C straight through. The alpha side gets two H atoms, and the beta side gets an O.

::: figure fig:ald-cut-enone {fig=o2-07-cut-the-enone width=1}
An enone, taken apart. The cut goes through the double bond, and the beta carbon becomes the C=O of the taker.
:::

::: example ex:ald-carbons
**From the enone to the partners.** *Which two partners give pent-3-en-2-one, $\ce{CH3-CO-CH=CH-CH3}$?*

*Solution.* The C=O is C2. The alpha carbon is C3 and the beta carbon is C4, and the double bond lies between them. Cut there. The alpha side is $\ce{CH3-CO-CH3}$, acetone. The beta side is $\ce{O=CH-CH3}$, ethanal.

*Check.* $3 + 2 = 5$ carbon atoms. Now go forward: acetone gives, and ethanal takes, which it does better than a ketone. With water lost, the double bond stands at C3. Good.
:::

This way of reading a molecule backwards has a name, *retrosynthesis*, and Chapter 15 lives from it. The aldol is its best friend: whenever you see an OH at beta or a C=C beside a C=O, you have found a place to cut.

## Rings of five and six {#sec:ald-ring}

A molecule with two C=O groups can give with one end and take with the other. Then it bites its own tail, and a ring closes. Which ring? Count the atoms from the alpha carbon that attacks to the C=O carbon that is attacked, and include both.

::: figure fig:ald-ring {fig=o2-07-ring-of-five-or-six width=1}
Hexane-2,5-dione. The enolate at C1 reaches C5 and gives a ring of five atoms. The enolate at C3 could also reach C5, but the ring would have three atoms.
:::

Hexane-2,5-dione has two sorts of alpha carbon (@fig:ald-ring). From C1 to C5 there are five atoms, and the ring is good. From C3 to C5 there are three, and such a ring is strained (@def:trn-ring-strain). Both can form, but the aldol goes both ways. The strained ring opens again, and in the end the flask holds the five-membered ring. After the loss of water it is 3-methylcyclopent-2-en-1-one.

The second reason is speed. Two ends of the same molecule meet much more often than two molecules in a thin solution do. So in thin solution the ring wins against the pair, and there is the third good way to one product.

::: figure fig:ald-check-cut {fig=o2-07-check-cut-three width=1}
Three molecules for @chk:ald-partners. Each was made by an aldol reaction, with or without the loss of water.
:::

::: check chk:ald-partners
1. Cut the three molecules in @fig:ald-check-cut and name the partners.
2. How many aldols can form from propanal and 2,2-dimethylpropanal? Say which one you would like to have, and which partner you would add slowly.
3. Why does an enolate not attack a second enolate?
4. Ketones are poor takers. Which of the four fields in a table of acetone and ethanal do you expect to be nearly empty?
5. Two learners cut the same enone. One of them gets two partners with five carbon atoms together, the other one gets partners with four. The enone has five. Who has made a mistake, and how can you tell without looking at the drawing?
:::
