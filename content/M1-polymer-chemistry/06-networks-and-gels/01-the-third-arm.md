---
title: The third arm
---

In Chapters 4 and 5 each unit had two ends. One small change makes a new kind of matter: a unit with three.

## A line or a tree {#sec:gel-line-or-tree}

Take a unit with two arms and join others to it. What do you get? A line, whatever you do. It has two free ends, and it keeps two free ends however long it grows.

Now take a unit with three arms. Join a second one to it, and count the free arms: there are four. Join a third one, and there are five. Each new unit uses up two arms, one on each side of the link, and it brings three. So the molecule gets one more free arm with each step. The larger it is, the more places it has to grow (@fig:gel-line-or-tree).

::: figure fig:gel-line-or-tree {fig=m1-06-line-or-tree width=1}
Seven units with two arms and seven units with three arms, each time joined by six links. Free arms are drawn as open ends. The line has two of them, and the tree has nine.
:::

Count it once in general. A molecule of $x$ units with $f$ arms each has $x\,f$ arms. It needs $x - 1$ links to hold together, and these use $2(x-1)$ arms. The free arms are
$$ x\,f - 2(x-1) = x(f-2) + 2. $$ {#eq:gel-free-arms}

For $f = 2$ the first part is zero, and 2 is left. For $f = 3$ there are $x + 2$. The third arm makes the whole difference.

## Counting the arms of a molecule {#sec:gel-counting-arms}

::: definition def:gel-functionality (Functionality)
The **functionality** $f$ of a molecule is the number of links that it can make to other molecules *in a given reaction*. In this chapter we also call it the number of its *arms*.
:::

The words "in a given reaction" are not there for decoration. The number of arms does not belong to the molecule. It belongs to the molecule *and* its partner. Look at the six cases of @fig:gel-count-the-arms.

::: figure fig:gel-count-the-arms {fig=m1-06-count-the-arms width=1}
Six molecules with their arms marked by dots. The line under each one names the reaction that is meant.
:::

- [Ethane-1,2-diol]{.idx} has two $\ce{OH}$ groups. With acids it makes two ester links, so $f = 2$.
- [Glycerol]{.idx} has three $\ce{OH}$ groups, and $f = 3$ in the same reaction.
- Citric acid has three acid groups. With alcohols $f = 3$. Its own $\ce{OH}$ group can react as well, and then you must say so.
- Methanol has one, $f = 1$. It is a stopper (@sec:stg-stopper).
- [Ethane-1,2-diamine]{.idx} has two nitrogen atoms. With an acid each $\ce{NH2}$ group makes one amide link, and $f = 2$. With an *epoxide* each of the two hydrogen atoms at the nitrogen can be replaced. Then the same molecule has $f = 4$.
- Styrene has no $\ce{OH}$ and no $\ce{NH2}$. But its double bond opens, and then each of the two carbon atoms has one hand free. In such a chain $f = 2$. Chapter 7 is about this reaction.

::: example ex:gel-diamine-twice (One molecule, two numbers)
You mix hexane-1,6-diamine with hexanedioic acid, and in another glass with a molecule that has two epoxide rings. In which glass can a net form?

*With the acid.* The diamine has two arms, and the acid has two. All chains are lines. This is nylon, and it can be melted.

*With the epoxide.* The diamine has four hydrogen atoms at its two nitrogen atoms, so $f = 4$. The partner has two arms. Now a net can form.

*Test.* Count links instead of atoms. In the second glass one diamine can hold four partners, and each partner holds one more diamine at its other side.
:::

## The mean number of arms {#sec:gel-mean-arms}

A mixture often has several sorts of units. Then one computes a mean:
$$ f_\mathrm{av} = \frac{\text{all arms}}{\text{all molecules}}. $$ {#eq:gel-mean-arms}

| Mixture | Molecules | Arms | $f_\mathrm{av}$ |
| ---------------------------------------- | ------ | ------ | ------ |
| a diacid and a diamine, 1 to 1 | 2 | 4 | 2 |
| glycerol and a diacid, 2 to 3 | 5 | 12 | 2.4 |
| a diamine with four N−H and a partner with two rings, 1 to 2 | 3 | 8 | 2.667 |
| a unit with three equal arms, by itself | 1 | 3 | 3 |

Table: Mixtures with as many arms of the one sort as of the other. The mean lies between the smallest and the largest number of arms.

In each line the two sorts of arms are equal in number, as in @sec:stg-left-over with $s = 1$. A mean of exactly 2 gives lines. Is a mean above 2 enough for a net? Nearly, and the next section makes this exact.

## One word for the result {#sec:gel-word-network}

::: definition def:gel-network (Polymer network)
A **polymer network** is one molecule in which many chains are tied to each other at many places, so that it goes from one wall of the vessel to the other. A place where three or more chains meet is a *knot*. A short bridge between two chains is a [cross-link]{.idx}.
:::

You see this word in three views in @fig:gel-three-views-of-a-net. The clear block on the bench holds its shape. In the middle picture its chains meet at knots, and there is a way from the left wall to the right one. At the right you see one knot from near: a small molecule with four arms, all of them used.

::: figure fig:gel-three-views-of-a-net {fig=m1-06-three-views-of-a-net width=1}
A net in three views: a block that keeps its shape, chains that meet at knots, and one knot. The way through the net from wall to wall is marked. The sizes are not to scale.
:::

A line of 1000 units is long, but it is one of countless molecules in the glass, and they slide past each other. A net is different. You cannot pull one part away without pulling the rest. This is why it does not flow.

::: figure fig:gel-check-how-many-arms {fig=m1-06-check-how-many-arms width=1}
Four molecules, A to D. A and B meet an acid. C meets an epoxide. D meets an alcohol.
:::

::: check chk:gel-the-third-arm
1. How many arms has each molecule of @fig:gel-check-how-many-arms in the reaction that is named there?
2. A tree has 100 units with three arms each. How many free arms has it?
3. Glycerol and hexanedioic acid are mixed, one molecule to one. What is $f_\mathrm{av}$? Are the two sorts of arms in balance?
4. A friend says: "Ethane-1,2-diamine has a functionality of 2." What do you ask back?
:::
