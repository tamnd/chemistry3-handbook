---
title: Shuffle the labels
---

Write the fifteen weighings on fifteen cards and mix them. Now deal seven cards and call them "air". The eight that stay are "compounds". Compute the gap between the two means. @fig:two-cards-with-weights shows such a deal, and its gap is less than a tenth of the real one.

::: figure fig:two-cards-with-weights {fig=f3-08-cards-with-weights width=1}
The fifteen fillings as cards, in milligrams above 2.29 g. Top: the labels of Lord Rayleigh's list. Bottom: one deal by chance (simulated), with seven cards called "air". The colour of a card shows where its gas came from. Data: [@rayleigh1894].
:::

A dealer knows nothing about nitrogen, so chance makes the gap of a deal, and nothing else does. If the source of the gas made no difference to its weight, the labels of the list would be no better than the labels of the dealer. This gives a test without a formula. Go through every deal that is possible, and count how many of them have a gap as large as the real one.

## Six ways {#sec:two-six-ways}

Begin with a case that you can write down. The last four fillings from compounds are two from nitrous oxide and two from ammonium nitrite. The nitrous oxide gave 0.36 mg more in the mean. Is that a difference between the two compounds?

Four cards can be split into two and two in six ways, and @fig:two-six-ways has them all. The real one is the second from the top. Its gap is 0.36 mg. One split has a larger gap to the same side, and two on the other side are as large or larger. So four of the six ways give a gap of 0.36 mg or more, when you do not ask for the side. A gap that chance makes in four of six cases tells you nothing.

::: figure fig:two-six-ways {fig=f3-08-six-ways width=0.9}
All six ways to call two of four fillings "nitrous oxide". The numbers are milligrams above 2.298 g, and the bar is the gap between the two means. The row with the frame is the real one. Data: [@rayleigh1894].
:::

These two compounds could not have shown a difference by this count, however far apart they were. The best that can happen is that the two heaviest cards lie in one hand. That is one way of six, and the opposite way has the same size, so chance does it in two of six cases. With three readings in each group it is two of 20, and with four it is two of 70 (@fig:two-smallest-chance). Someone who measures each sample twice has lost this test before the work begins.

::: figure fig:two-smallest-chance {fig=f3-08-smallest-chance width=0.8}
The smallest chance that the count can give, for two groups of the same size. Below the line at 5 percent lie the plans with four or more readings in each group.
:::

## All the ways {#sec:two-all-the-ways}

For the fifteen fillings nobody writes the ways down. We count them first, and a computer goes through them.

::: derivation der:two-count (One way in 6435) {lean="none: a count of the ways to choose; the last step compares numbers of a data file, which its program checks"}
1. For the first card of the "air" there are 15 choices, for the second 14, and for the seventh 9. That makes $15 \cdot 14 \cdot 13 \cdot 12 \cdot 11 \cdot 10 \cdot 9 = 32{,}432{,}400$ rows of seven cards.
2. The order inside a hand does not matter. Seven cards can lie in $7 \cdot 6 \cdot 5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 = 5040$ orders. So there are $32{,}432{,}400/5040 = 6435$ different hands.
3. If the source makes no difference, each hand is as likely as each other.
4. The seven fillings from the air are the seven heaviest of all. So no other hand has a gap as large as 0.0106 g. The hand of the seven lightest cards has the largest gap to the other side, and it is 0.0099 g.
5. The chance of a gap of 0.0106 g or more, to either side, is one in 6435. This is 0.00016, or 0.016 percent.
:::

@fig:two-all-6435-ways has the gaps of all the hands. Two thirds of them lie within 0.0029 g of zero. Only 23 of the 6435 reach 0.0080 g. The real one stands outside, at the end, with nobody near it.

::: figure fig:two-all-6435-ways {fig=f3-08-all-6435-ways width=1 interactive=gap-or-more}
The gap for all 6435 ways to call seven of the fifteen fillings "air". Each bar counts the ways in a step of 0.0005 g. The arrow shows the one way that is Lord Rayleigh's list. Data: [@rayleigh1894].
:::

One in 6435 is hard to picture. @fig:two-one-in-6435 has one small square for each hand.

::: figure fig:two-one-in-6435 {fig=f3-08-one-in-6435 width=0.75}
There are 6435 small squares, one for each way to deal. The arrow shows the real list.
:::

This number has a name, and you meet it in nearly every paper that compares two things.

::: definition def:two-p-value (p-value) {lean="none: a definition of words, with nothing to prove"}
The **p-value** $P$ of a gap is the chance to get a gap at least as large, to either side, if the labels of the readings made no difference.
:::

The most important word of the definition is "if". You start from a world in which the two groups are the same, and you ask how often this world would show you such a gap. A small $P$ says: in that world my result would be rare. So $P$ is a statement about the cards. It is not the chance that the two gases are the same, because the count took that as given from its first line. The whole of @sec:what-the-chance-does-not-say is about this point.

## What a shuffle takes for granted {#sec:two-what-shuffle-takes}

The count is right if each reading could have had the other label. In a laboratory something can spoil that, and the date is the first thing to look at. Suppose Rayleigh had weighed all the compounds in December and all the air in January, and that his balance had gained a little each week. Then the cards would give the same small $P$, and the gap would belong to the balance.

He did not work in that way. @fig:two-fillings-by-date has the same fifteen fillings by date. He went from compounds to air, back to compounds and to air again. Each time that he changed the source, the mass jumped, and each time that he went back, it came back. No slow change of a balance does this.

::: figure fig:two-fillings-by-date {fig=f3-08-fillings-by-date width=1}
The fifteen fillings by the day of the weighing. The mass follows the source, up and down and up again. In the first days of January he weighed gas that had been treated with electricity, which is not shown. Data: [@rayleigh1894].
:::

It is better still to draw lots for the order before you begin. Then the shuffle is no longer a story that you tell about your readings. It is what you did (@ex:tru-order).

One more thing is taken for granted. The cards test the whole label and not only the mean. The two sources differ in their scatter too, by a factor of ten, as you saw in @sec:two-what-u-leaves-out. For the globe this does not matter, because no hand comes near the real one. For a smaller gap you should compare the means with a test that lets each group have its own scatter, and it comes in @sec:two-groups.

::: check chk:shuffle-the-labels
1. Two groups have three readings each. In how many ways can the labels be dealt? What is the smallest $P$, for a gap to either side?
2. The bars of @fig:two-all-6435-ways stand in heaps. What does each heap have in common? Count how many of the seven cards are true fillings from the air.
3. "$P$ is 0.00016, so the chance that both gases weigh the same is 0.016 percent." Which word of the definition did the writer forget?
4. Five samples of one flour are analysed on Monday and five of another on Tuesday. The five results of Tuesday are the five highest, so $P$ is two in 252. What else could have made the gap?
:::

Fifteen cards need 6435 deals, and twenty in two tens need 184,756. Today a computer does this while you blink. In 1908 nobody had one, and a chemist in a brewery needed answers from a handful of samples. He found a way without going through the deals.
