---
title: Count from the Right End
---

You have found the chain. Now each branch needs a place, and a place on a chain is a number. But a chain has two ends, and you could begin at either one. For 3-methylpentane it makes no difference: the third carbon of five is the middle one from both sides. For the octane of the pump it does. Who decides which end is number 1?

## Two directions {#sec:chn-directions}

::: definition def:chn-locant (Locant) {lean="none: a convention for names"}
A **locant** is the number in a name that says at which carbon of the parent chain something sits. The carbons are numbered from one end of the chain to the other, without a gap.
:::

@fig:chn-both-ways has the pump's octane with the numbers from the left and from the right. The branches do not move. Their numbers do: a branch at carbon $k$ from one end sits at carbon $6 - k$ from the other, and in a chain of $n$ carbons at $n + 1 - k$.

::: figure fig:chn-both-ways {fig=f4-08-number-both-ways width=1 interactive=locant-chooser}
One molecule, numbered in both directions. If the figure moves, change the end where the count begins, and try two longer chains as well.
:::

So we have two sets of numbers for the same branches: 2,2,4 and 2,4,4. Each branch gets its own number, and so a set with three branches has three numbers, even if two of them are equal. A person who draws from either set gets the right molecule. Then why not allow both?

Think of an index. A handbook, a database or a store room has one entry for each substance, sorted by name. If you look under 2,4,4 and the entry stands under 2,2,4, you will believe that the substance is not there. For an index each molecule should have one name, and so we need a rule that everybody applies in the same way.

## The first point of difference {#sec:chn-difference}

Write the numbers of each direction in order, from low to high. Then put the two sets under each other and compare them pair by pair, as in @fig:chn-first-difference.

::: definition def:chn-first-difference (The lower set of locants) {lean="none: a convention; the order of the sets is the order of words in a dictionary"}
Write two sets of locants, each from low to high. Go to the first place where they differ. The set with the lower number there is the lower set. The chain is numbered in the direction that gives the branches the lower set.
:::

::: figure fig:chn-first-difference {fig=f4-08-first-difference width=1}
Two sets, compared from the left. The first pair is equal, so go on. The second pair decides, and the search is over.
:::

You use this order every day. In a dictionary "bat" stands before "bee", because the second letter decides, and nobody compares the third.

::: example ex:chn-isooctane (The octane of the pump)
*Chain.* The skeleton has five ends. The longest way from end to end has five carbons: *pent*. Several ways have five, but each of them has three branches with one carbon, so all give the same name.

*Two directions.* From the left the branches sit at 2, 2 and 4. From the right they sit at 2, 4 and 4.

*Compare.* The first numbers are equal. The second numbers are 2 and 4, and 2 is lower.

*Name.* Three methyl groups are *trimethyl*, so this is 2,2,4-trimethylpentane.

*Check.* Five carbons and three carbons make eight. A pentane by its chain, an octane by its count.
:::

What is wrong with 2,4,4-trimethylpentane? Not the molecule. If you draw it, you get the right skeleton, and a program that turns names into drawings does the same. A wrong name can lead you to the right bottle. It can also hide the bottle from you, because the index has the entry under another number. Chemists do use names from outside the rules, and on the pump they use one all the time. What they must not do is look for them in the wrong place.

In a storeroom you will often find *isooctane* for this liquid. By an old habit "iso" means a chain with one methyl group beside its end, and that would be 2-methylheptane, another of the 18. The name of the pump's octane broke this habit, and it stuck [@wikipediaoctane2026].

## The sum is a trap {#sec:chn-sum}

You may hear a shorter rule: add the numbers of each direction and take the smaller sum. For our octane it works, because $2 + 2 + 4 = 8$ is less than $2 + 4 + 4 = 10$. Up to ten carbons in the whole molecule it never chooses the wrong end; we let a program compare all cases. Then you meet a molecule like the one in @fig:chn-sum-trap.

::: figure fig:chn-sum-trap {fig=f4-08-lowest-sum-trap width=1}
A chain of ten with three methyl groups. The sum of the numbers and the first difference do not agree, and the first difference is the rule.
:::

::: example ex:chn-sum-trap (Seventeen beats sixteen)
*Two directions.* From the left the branches sit at 2, 7 and 8. From the right they sit at $11 - 8 = 3$, $11 - 7 = 4$ and $11 - 2 = 9$.

*By the sum.* $2 + 7 + 8 = 17$ and $3 + 4 + 9 = 16$. The sum would choose the right end.

*By the rule.* The first numbers are 2 and 3. They differ, and 2 is lower. The left end wins at the first look, and the name is 2,7,8-trimethyldecane.
:::

Is one of the two rules better chemistry? No. Neither has anything to do with how the molecule behaves. The first difference is the rule because it was agreed on [@favre2014], and it has a practical side: you can stop as soon as two numbers differ, and you never have to add.

The rule leaves one case open. What if the two sets are equal, and different branches fight for the lower number? Take a chain of seven with an ethyl and a methyl group at carbons 3 and 4. From the other end the numbers are 4 and 5, and there is no fight. But put the two groups at 3 and 5. From both ends the set is 3,5. The next section settles this with the alphabet.

::: check chk:chn-locants
1. A chain of seven carbons has methyl groups at carbons 3, 5 and 5, counted from the left. What are the numbers from the right? Which set is right?
2. Which set is lower: 2,3,6 or 2,4,4? What does the sum say?
3. Name the molecules b, f and g of @fig:chn-ten-chains.
4. Why can the locant of a branch in an alkane never be 1?
5. Mend the name 4-methylhexane. Did it draw the right molecule?
:::
