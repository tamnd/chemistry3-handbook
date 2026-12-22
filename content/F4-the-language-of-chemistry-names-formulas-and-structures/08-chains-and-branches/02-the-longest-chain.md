---
title: The Longest Chain
---

It is easier to read a language than to speak it. So we begin with a finished name and take it apart. After that you will build one, and the first step is a search: where in the molecule is the chain?

## Read a name first {#sec:chn-read}

The long name on the bottle is five short messages, written without a space. @fig:chn-parts has the cuts.

::: figure fig:chn-parts {fig=f4-08-parts-of-a-name width=1}
The name of the pump's octane in five parts. Each part has its colour in the drawing too: the numbers, the three branches, and the chain.
:::

Read it from the back. *-ane* says that all bonds between carbons are single. *Pent* says that the chain has five carbons. *Methyl* is a branch with one carbon, $\ce{CH3}$; a branch takes the stem of its length and the ending *-yl*. *Tri* says that there are three such branches. And 2,2,4 says at which carbons of the chain they sit: two at the second and one at the fourth.

So the name counts eight carbons after all. Five are in the chain and three are beside it. The word "octane" on the pump counts all of them, and the word "pentane" on the bottle counts the chain. Both are right, because they answer two different questions.

Chapter 1 had this kind of name already. Here is the definition once more, because the whole chapter works with it.

::: definition def:chn-systematic-name (Systematic name) {lean="none: a convention for names, with nothing to prove"}
A **systematic name** is built by agreed rules from the structure of a molecule, so that another person can draw the structure from the name.
:::

Do not forget what the letters stand for. @fig:chn-three-views-octane has the liquid, the molecules in it, and the drawing that the name leads to.

::: figure fig:chn-three-views-octane {fig=f4-08-three-views-octane width=1}
2,2,4-Trimethylpentane in three views. The name belongs to the third one, and through it to the other two.
:::

The rules are made by people. An international union of chemists, IUPAC, agrees on them, prints them and changes them from time to time [@favre2014]. No molecule knows its name.

The test of such a name is the way back. Can you draw the molecule if you have nothing else? @fig:chn-name-to-drawing does it with the name of Bao's model.

::: figure fig:chn-name-to-drawing {fig=f4-08-name-to-drawing-steps width=1}
From 3-ethyl-2-methylpentane to the drawing. Start at the back of the name, with the chain. Then number it, and hang on the branches. The count at the end is a check: eight carbons, as in the clay.
:::

It does not matter at which end you put the number 1 when you draw. If you begin at the right, you get the mirror picture of the drawing, and that is the same molecule turned over.

Ana's chain, Bao's and Chidi's have the same atoms and different connections. There is a word for this.

::: definition def:chn-isomers (Constitutional isomers) {lean="none: a definition; two connected graphs with the same count of atoms"}
**Constitutional isomers** are molecules with the same molecular formula whose atoms are joined in a different order.
:::

The formula cannot tell isomers apart. A systematic name has to do it, and it can, because it says who is joined to whom.

## The chain goes where it goes {#sec:chn-chain}

Now build a name. The first question is always the same: which chain do you count?

::: definition def:chn-parent-chain (Parent chain) {lean="none: a convention for names; the search for the longest chain is a problem of its own"}
The **parent chain** of an alkane is the longest chain of carbons in its molecule. Its stem stands at the end of the name, before the ending, and every other carbon belongs to a branch.
:::

The longest, wherever it runs. @fig:chn-not-straight shows one molecule in three drawings. In the first, everything is as you would draw it yourself. In the second, your eye catches a neat zigzag of five carbons, and it is a trap: the chain of six turns off downwards.

::: figure fig:chn-not-straight {fig=f4-08-longest-is-not-straight width=1}
One molecule, 3-methylhexane, three times. The band covers the longest chain. A zigzag that lies level on the page has nothing to say about the molecule.
:::

::: misconception mis:chn-straight (The chain is the part that is drawn straight)
Whoever takes the level part in the second drawing counts five and writes 2-ethylpentane. Now read this name back. A chain of five has an ethyl group at its second carbon. Draw it, and walk from the end of the ethyl group through the chain: ethyl has two carbons, and carbons 2, 3, 4 and 5 make four more. That is a chain of six, so the name itself shows that something longer was there. The page is flat and the person who draws has to put the lines somewhere. The molecule has neither a level nor an upright part. So let your pencil decide, as in @sec:chn-search, and not your eye.
:::

Does this mean that a bent drawing is a wrong drawing? No. All five drawings in @fig:chn-same-zigzag are hexane. Put your pencil on one end and follow the line. You pass six dots and never meet a fork. A chain can turn about each of its single bonds, and in a real liquid it does so all the time. None of the five is the "true" one.

::: figure fig:chn-same-zigzag {fig=f4-08-same-zigzag width=1}
Hexane, five times. In d the ends nearly touch, but there is no line between them. With a line it would be a ring, and another molecule.
:::

## A search that does not miss {#sec:chn-search}

In a small molecule you see the longest chain. In a larger one you need a method. Here is a slow one that is safe. Mark all ends of the skeleton. Each long chain runs from one end to another, so count the carbons on the way between each pair of ends. @fig:chn-chain-finder has four ends, and so there are six ways to walk.

::: figure fig:chn-chain-finder {fig=f4-08-chain-finder width=1 interactive=chain-finder}
A molecule with ten carbons and four ends, and the carbons on each way from end to end. If the figure moves, choose two ends, and foretell the count before you look.
:::

With ten ends there would be 45 ways, and that is a long afternoon. There is a shorter search with only two walks:

1. Start at any end and walk to the end that is farthest away.
2. From there, walk to the end that is farthest away. This second walk is a longest chain.

Try it in the figure. From B you can reach A with 4 carbons, C with 5 and D with 6. So go to D. From D the farthest end is A, with 7 carbons, and there is no longer way in the table. The method works in every molecule without a ring, whichever end you start from. One of the problems of this chapter asks you why.

## When two chains are equally long {#sec:chn-equal}

Bao's molecule has a surprise. It has two chains of five, and @fig:chn-two-equal shows both. Which one is the parent chain?

::: figure fig:chn-two-equal {fig=f4-08-two-equal-chains width=1}
One molecule and two choices. On the left a methyl and an ethyl group hang on the chain. On the right there is one group with three carbons, and it is a branch that has a branch itself.
:::

Length cannot decide, so there is a second rule [@favre2014].

::: definition def:chn-more-branches (More branches) {lean="none: a convention for names"}
If two chains have the same greatest length, the parent chain is the one with more branches on it.
:::

You can see what this is good for. More branches on the chain means smaller branches, and small branches have short names. On the left you need *methyl* and *ethyl*. On the right you would need a name for a branch with three carbons that hangs on by its middle one. Such names exist, and Section 8.4 has them, but here we can do without.

::: example ex:chn-more-branches (Bao's molecule gets its name)
*Chains.* The skeleton has four ends. The longest ways have five carbons, and all of them pass the carbon in the middle. The stem is *pent*.

*Choice.* One chain of five has two branches: one carbon at its second place and two carbons at its third place. The other chain has one branch with three carbons. Two is more than one, so the first chain is the parent chain.

*Branches.* One carbon is *methyl*, two carbons are *ethyl*.

*Name.* 3-Ethyl-2-methylpentane.

*Check.* Five and two and one make eight carbons, and the formula is $\ce{C8H18}$.
:::

The name puts ethyl before methyl, and it counts from the left end of the drawing. Both have a reason, and we have not given it yet. The numbers come next.

::: check chk:chn-chain
1. Find the longest chain in each skeleton of @fig:chn-ten-chains. How many carbons does it have?
2. Two of the ten skeletons show the same molecule, or do they? Compare c with b, and e with h.
3. Somebody names a molecule 2-ethylbutane. Draw it. What is wrong with the name?
4. Draw 3-methylpentane from its name. How many ends does the skeleton have, and how many ways lead from end to end?
:::

::: figure fig:chn-ten-chains {fig=f4-08-ten-chains width=1}
Ten skeletons for the first question of the check. Use a pencil, and mark the ends first.
:::
