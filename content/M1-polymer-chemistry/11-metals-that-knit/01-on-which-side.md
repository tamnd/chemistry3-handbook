---
title: On Which Side?
---

On paper a carbon chain lies in a zigzag. Lay it on the table in front of you. Each second carbon atom carries a methyl group. The two bonds of the chain use up the plane of the table, so to speak, and the other two bonds of the atom go up toward your face and down into the wood. One of them holds the methyl group and the other one a hydrogen atom.

So at each of these atoms there is one question, with two answers. Up or down?

## Three patterns {#sec:tac-three-patterns}

Suppose first that the answer is always the same.

::: figure fig:tac-isotactic {fig=m1-11-isotactic width=1}
All on one side. Above, the chain in the plane of the page: a full wedge comes toward you. Below, the same chain seen from its edge. The hydrogen atoms are left out.
:::

This is the isotactic chain (@fig:tac-isotactic). *Isos* is Greek for "the same". The lower drawing is a comb: we look at the zigzag from its edge, so that it is a straight line, and the groups stand on it like teeth. We will use the comb all the time, because one can see a pattern in it at once.

Now let the answers go in turn: up, down, up, down.

::: figure fig:tac-syndiotactic {fig=m1-11-syndiotactic width=1}
In turn. A bond of dashes goes away from you. The open beads with a dot stand on the far side.
:::

This is the syndiotactic chain (@fig:tac-syndiotactic). It has a rule too, only another one. And if there is no rule, we get the third case (@fig:tac-atactic).

::: figure fig:tac-atactic {fig=m1-11-atactic width=1}
No pattern. This chain is one of a huge crowd. Another one of the same length would look different.
:::

::: definition def:tac-tacticity (Tacticity) {lean="none: a definition in words"}
The **tacticity** of a chain is the pattern of sides on which its units carry their groups. We draw the chain as a flat zigzag. If all groups stand on one side, the chain is *isotactic*. If they stand on the two sides in turn, it is *syndiotactic*. If there is no rule, it is *atactic*.
:::

A real chain is never exactly one of the three. "Isotactic polypropylene" means a plastic whose chains have *few* errors. How few? This will need numbers.

Not every polymer has this question. In polyethylene each carbon atom carries two hydrogen atoms, and an exchange of the two changes nothing. It is the test of Volume O1 again: if two groups are equal, there is no hand.

## Can you turn it away? {#sec:tac-turn}

Here most people stop and say: "But a chain can turn about each of its single bonds. Why don't I simply turn the wrong groups to the other side?"

It is a good objection. Try it in @fig:tac-three-chains-turn. First turn the whole chain about its long axis.

::: figure fig:tac-three-chains-turn {fig=m1-11-three-chains-turn width=1 interactive=three-chains-turn}
Three flat chains in space. Turn them round their long axis. The number tells how many groups stand in front of each chain. Lengths and angles are those of usual single bonds, and the hydrogen atoms are left out.
:::

At one angle the groups of the syndiotactic chain stand three in front and three behind. A quarter turn later all six are in front. Has the pattern gone? No. Look for the rows. The upper chain has *one* row of blue balls at every angle, and the middle one has *two*. What you see from your chair changes. What the groups do to each other does not.

"All right," you say, "but I did not mean the whole chain. I meant one bond." Then look along this bond.

::: figure fig:tac-turning {fig=m1-11-turning-does-not-help width=1}
One corner of the chain, seen along a bond. A turn takes all three groups along. Read clockwise, their order stays the same, and in the other hand it is the other order.
:::

@fig:tac-turning looks along a bond to one corner of the chain. Three things hang there besides the bond you look along: the rest of the chain, the methyl group and a hydrogen atom. Turn the bond. All three go round together, like the seats of a merry-go-round. The methyl group comes to another place, but so does the chain. Going clockwise, it is still chain, methyl, hydrogen. The other hand has chain, hydrogen, methyl.

So to bring one group to the other side, you must take it off and put it on again in the place of the hydrogen atom. That is a broken bond, and it costs far more than the warmth of a hot kitchen has to give. When the chain is finished, its pattern is finished.

This is worth a moment of thought. Other things about a chain can still change. It can coil, stretch, crystallize and melt. Its pattern cannot. It is written in while the chain grows, unit by unit, and it stays for as long as the chain exists.

## Two letters {#sec:tac-letters}

Which side is "up"? Somebody who sits on the other side of the table sees all wedges as dashes. And nobody can mark a molecule with "this side up".

So don't ask for the side. Ask *two neighbours* whether they stand on the same side or on opposite sides. This answer is the same for everybody round the table.

::: law law:tac-m-and-r (How to read m and r) {lean="none: a rule for reading a drawing"}
Two neighbours with their groups on the same side get the letter $m$. Two neighbours with their groups on opposite sides get the letter $r$. A chain of $n$ units has $n - 1$ letters.

Three neighbours have two letters. The pieces are $mm$, $mr$ and $rr$, and $rm$ is counted as $mr$, because a chain can be read from both ends. The shares of the three add up to 1. Five neighbours have four letters, and $mmmm$ means five groups on one side.
:::

::: figure fig:tac-m-or-r {fig=m1-11-m-or-r width=1}
From sides to letters, and from letters to pieces of three.
:::

Do not look for a word behind the two letters. There were two once, and the names are no longer to be used [@wikipediatacticity2026]. The $r$ here has nothing to do with the reactivity ratios $r_1$ and $r_2$ of Chapter 9, and $m$ is not a mass.

Isotactic is now $mmmmm\ldots$, and syndiotactic is $rrrrr\ldots$. That is all there is to it. An atactic chain has both letters without order.

::: remark rem:tac-both-ends (Up and down are the same chain)
Take an isotactic chain with all its groups up. Lift it off the table and flip it over, as you flip a pancake. Now all groups point down. So "all up" and "all down" are not two sorts of plastic. They are one and the same chain. This is also why isotactic polypropylene does not turn polarized light, although each unit has a hand by itself. Close to each centre the chain looks the same to the left and to the right, and only far away one end is nearer than the other.
:::

::: example ex:tac-coin-chain (The chain of the coin)
Throw a coin for each unit. The first group of a piece may stand where it falls. Each of the next four has the chance 1/2 to stand on the same side:
$$ mmmm = \left(\tfrac12\right)^4 = \tfrac{1}{16} = \qty{0.0625}{} . $$

*Pieces of three.* In the same way $mm = 1/4$ and $rr = 1/4$. The rest is $mr$, one half. These are the three shares under the sticky wax in @fig:tac-opening.

Were you near with your prediction? Most people guess more. A coin makes no order on purpose, and five in a row is already rare.
:::

::: example ex:tac-patterns (How many patterns?)
A chain has 1000 units, and each unit has two possible sides. That makes $2^{1000}$ ways. The logarithm of 2 is 0.30103, so this is about $10^{301}$. Read from the other end, each chain is counted twice, but this hardly matters: half of $10^{301}$ is still a number with 301 digits.

No two chains in your atactic wax are likely to be the same. There are not enough atoms in the world to build each pattern once. A problem asks you to show it.
:::

::: check chk:tac-patterns (Name the pattern)
::: figure fig:tac-check-patterns {fig=m1-11-check-name-the-pattern width=1}
Three chains.
:::

1. Name the pattern of A, B and C.
2. In A all groups point away from you. A friend says: "Then it is the opposite of isotactic." What do you say?
3. Write the letters under chain B.
4. How many of the pieces of three in B are $mm$?
:::
