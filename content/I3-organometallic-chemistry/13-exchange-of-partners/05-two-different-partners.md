---
title: Two Different Partners
---

So far we asked chance, and chance gave at best one half. For a double bond this can be helped, with a gas that leaves or with much of the cheap partner. Now we want to join two carbon groups by a *single* bond, R and R′, and we want R−R′ and nothing else. Can a metal do that?

## What chance would give {#sec:mts-chance}

::: example ex:mts-chance-is-not-enough (Pairs by chance)
*The question.* Two groups A and B, equally many, are set free and pair by chance. How much A−B do you get? What if there is ten times as much B?

*Equal amounts.* The four cases are AA, AB, BA, BB. So 25 % A−A, 50 % A−B, 25 % B−B.

*Ten B for one A.* An A meets a B in $10/11 = 91\ \%$ of its pairs. So nearly all A gets into A−B. But of ten B only one can. Most of the B ends as B−B, and it has to be separated and thrown away.

*The answer.* At best 50 % with equal amounts, or a heap of waste with unequal ones.
:::

For a dance with double bonds the waste could be danced again: B=B goes back into the bag. A single bond B−B does not open again on such a metal. What is joined by chance is lost.

So the metal must *know* who is who. How can one tell a metal the difference between two carbon groups that are almost the same?

## Two partners with two labels {#sec:mts-two-labels}

By giving each group another companion.

::: figure fig:mts-two-partners {fig=i3-13-two-partners-two-metals width=1}
Who brings what. The one carbon group comes with a halogen, the other one with a metal of the main groups. The metal in the middle takes each of them by another step.
:::

One group comes bound to a halogen, R−X. You know what a rich metal does with such a bond: it pushes itself in, and R and X are both on the metal (@def:oxa-oxidative-addition). The other group comes bound to a metal, R′−M, where M is magnesium, zinc, tin or boron. You know what happens here as well: the group goes over to a less polar metal, and the halogen goes the other way. This is the [[transmetalation]] of Chapter 9 (@law:slk-to-the-less-polar).

::: definition def:mts-cross-coupling (Cross-coupling) {lean="none: the name of a family of reactions"}
In a **cross-coupling** a metal catalyst joins two different carbon groups by a new bond. One group is brought by a halide R−X or a relative of it, the other one by a compound with a metal or with boron, R′−M. The sum is

$$\ce{R-X + R'-M -> R-R' + M-X}.$$
:::

The metal in the middle is mostly palladium, and in some cases nickel.

::: proposition prop:mts-three-steps-of-a-coupling (Three steps of a coupling) {lean="none: a mechanism, a model that rests on measurements"}
1. *Oxidative addition.* R−X opens on palladium(0). The count and the oxidation number go up by two.
2. *Transmetalation.* R′ comes from M to palladium, and X goes to M. The count and the oxidation number stay as they are.
3. *Reductive elimination.* R and R′, side by side on palladium, leave as R−R′. The count and the oxidation number go down by two, and palladium(0) is there again.
:::

::: figure fig:mts-wheel {fig=i3-13-wheel-of-palladium width=1}
The wheel of palladium. L is a phosphine. At each station stand the count and the oxidation number. What comes in and what goes out stands at the arrows.
:::

Go round once and count. Palladium is in group 10. With two phosphines it has $10 + 4 = 14$. With R and X it has $10 + 4 + 1 + 1 = 16$, and it is a flat square, the usual shape of palladium(II). When R′ comes in the place of X, one neighbour with 1 replaces another neighbour with 1, and it stays 16. When the two leave together, it is 14 again.

::: figure fig:mts-count {fig=i3-13-count-round-palladium width=1}
The count and the oxidation number round the wheel. In step 2 neither of them moves.
:::

And now the point. Look at what each station *accepts*. Palladium(0) has no X to give away, so it cannot take R′ from M. It takes only the partner with the halogen. Palladium(II) with R and X is poor, and a second oxidative addition would need palladium(IV). It takes only the partner with the metal. Each station has a door for one guest and none for the other. When both groups are on the metal, one of each kind is there, and only then can they leave.

::: figure fig:mts-chance-wheel {fig=i3-13-chance-against-wheel width=1}
Two ways to join A and B, with equal amounts of both. Left: pairs by chance. Right: a wheel in which each station accepts one kind of guest. The right side is the ideal case. Real flasks give some A−A and B−B as well.
:::

That is the opposite of the metathesis. There each round is a throw of a coin, and the mixture is the witness. Here the order of the steps does the sorting.

What pushes the whole? This time there is something to gain. The halogen leaves carbon for a metal that holds it tighter, such as magnesium or zinc, and a salt $\ce{M-X}$ forms. Negishi says in his lecture that this makes such couplings run downhill in most cases [@negishilecture2010]. It is the river of @sec:slk-downhill, and palladium has built a mill on it.

## Who found which step {#sec:mts-who}

Each of the three steps was known by itself before anybody saw the wheel.

::: figure fig:mts-nobel {fig=i3-13-nobel-2005-and-2010 width=1}
Two prizes on one line of years. Above the line the exchange of halves, below it the couplings [@nobelchemistry2005background; @nobelchemistry2010background].
:::

In 1968 Richard Heck let phenyl groups on palladium go into the double bond of ethene. Styrene came out, and palladium was left behind as the metal. In the same year others saw that palladium(0) opens a bond between a benzene ring and a halogen. In 1971 T. Mizoroki reported that iodobenzene and alkenes join with a palladium catalyst. In 1972 Heck put the two together, and the wheel closed [@nobelchemistry2010background]. His reaction has the first step of ours, but not the second. The group on palladium goes into an alkene, and a beta hydrogen comes back. Those are the two steps of Chapter 8 (@def:mig-migratory-insertion, @def:mig-beta-elimination).

In 1970 Akio Yamamoto had a nickel atom with two ethyl groups. When he warmed it, or gave it a neighbour that pulls electrons, butane left. That is step 3 by itself, on a complex that one could hold in the hand. In 1972 Makoto Kumada and Kohei Tamao wrote down the wheel with all three steps for nickel and magnesium. Shun-Ichi Murahashi came with palladium in 1975, Ei-ichi Negishi with zinc in 1977, T. Migita and John Stille with tin in 1977 and 1978, and Akira Suzuki with boron in 1979 [@nobelchemistry2010background].

The prize of 2010 went to Heck, Negishi and Suzuki. Why were zinc and boron worth so much when magnesium had done it before? Because magnesium attacks many other groups in a molecule, and zinc and boron do not touch them. You know the reason from Chapter 9: they are less polar. And Suzuki's boron needs a base. A boron atom with three neighbours holds its carbon group too well. With a fourth neighbour it gets a minus, and then the group goes over to palladium [@suzukilecture2010].

::: figure fig:mts-check-step {fig=i3-13-check-which-step width=1}
For @chk:mts-which-step. Four changes at one metal. The names are missing.
:::

::: check chk:mts-which-step
Each row in @fig:mts-check-step shows a metal before and after one step. L is a phosphine.

1. Give each step its name.
2. Say for each what happens to the count and to the oxidation number.
3. Which of the four does not belong to a cross-coupling?
4. In a flask with R−X and palladium there is no R′−M at all. At which station does the wheel stop?
:::

One border should be clear. This section tells *why* such a wheel works. How a chemist chooses the partners for a certain molecule is the art of another volume, O8, and no problem of this chapter asks for it.
