---
title: The order of the work
---

Write the 100 results of the rod on 100 cards and shuffle them. Then lay equal cards on top of each other, and you get the grey heap in @fig:tru-list-and-order. It has one hump, a mean of 0.0678 percent and a standard deviation of 0.0030 percent. Nothing about it looks suspicious.

Now turn the cards over. On the back stands the round. You sort the cards into two heaps, and the heap of the second round lies further to the left.

::: figure fig:tru-list-and-order {fig=f3-04-list-and-order width=1 interactive=list-and-order}
The same 100 results two times. On the left they are shuffled, on the right they are sorted by round. In the moving figure you can turn the cards over and push the second round to the right until the two heaps fit. Data: [@youden1984, Table 6].
:::

What had the shuffling destroyed? Not the mean and not the standard deviation, for they do not change when the cards change places. What was lost is the time. A list of results holds more than its numbers, and the order is a part of it. When you sort a list by size, you throw this part away.

So write the readings down in the order in which they come, with the time beside them. It costs you a second for each reading. If something happens to your scale at noon, the list is the only witness.

## Heads or tails {#sec:tru-count-signs}

Before we blame the apparatus, we must hear the other side. Maybe nothing happened at all, and the second round came out lower by chance. In 38 pairs the first result is higher, in 8 the second, and in 4 both are equal. Can chance do that?

Suppose that nothing changed between the rounds. Then both results of a pair come from the same crowd, and it does not matter which of them was made first. So the first is the higher one as often as the second. That is the toss of a coin. The question now reads: if you toss a coin 46 times, how often does one side come up 38 times or more?

Before we count for 46 pairs, look at five. There all the rows fit on one page, and you can count them with a finger (@fig:tru-signs-of-five).

::: figure fig:tru-signs-of-five {fig=f3-04-signs-of-five width=1}
All $2^5 = 32$ rows of signs that five pairs can give, sorted by the number of ups. If nothing changed, each row is as likely as each other one. The two frames hold the rows with one up or fewer and those with one down or fewer. They are $6 + 6 = 12$ of 32 rows, so four against one says next to nothing.
:::

::: derivation der:tru-signs (The chance of a one-sided count)
We use only the direction of each difference and not its size.

1. The 4 equal pairs speak for neither side, so we leave them out. There remain 46 pairs.
2. If nothing changed, each pair goes down or up with the chance $\frac12$, and no pair knows of the others. So each row of 46 signs is equally likely. There are $2^{46} = 70{,}368{,}744{,}177{,}664$ rows.
3. How many of these rows have 8 ups or fewer? There is one row without any up, there are 46 rows with one up, $46 \cdot 45/2 = 1035$ rows with two, and so on up to eight. The sum is 325,374,515.
4. A count of 38 ups and 8 downs would have made us equally suspicious. So we take these rows too, and that doubles the number.
5. The chance is the share of these rows among all rows:
$$ P = \frac{2 \cdot \qty{325374515}{}}{2^{46}} = \qty{9.2e-6}{}. $$ {#eq:tru-signs}
:::

::: lean der:tru-signs
**A computer checked this.** Lean counted the rows. Of all rows of 46 signs, $2 \cdot 325{,}374{,}515$ have 8 ups or fewer, or 38 ups or more. This is less than one row in 100,000. That each row is equally likely went in as it is. It is what we mean by "nothing changed", and the count puts it to the test.
:::

That is about once in 108,000 rods. @fig:tru-forty-six-tosses shows how far out the rod lies. Chance could do it, but nobody would bet on it. So we give up the idea that nothing changed.

::: figure fig:tru-forty-six-tosses {fig=f3-04-forty-six-tosses width=0.85}
How often a coin shows heads in 46 tosses. Nearly all cases lie between 13 and 33. At 38 the bar is there, but it is too low to be seen.
:::

Youden counts in another way. He gives half of the equal pairs to each side and gets 40 against 10 [@youden1984]. Then the chance is $2.4\times10^{-5}$, a little larger, and the decision is the same.

The count of signs needs no bell curve and no standard deviation, and you can do it in your head while you work. How one-sided must it be? With few pairs it can never say much. Of 6 pairs, all 6 must agree, and even that happens by chance once in 32 times. The table has the limits for more pairs. They are the smallest counts whose chance is below 5 percent.

| Pairs that are not equal | One side has at least | Chance if nothing changed |
| -------- | -------- | -------- |
| 6 | 6 | 3.1 % |
| 8 | 8 | 0.8 % |
| 10 | 9 | 2.1 % |
| 16 | 13 | 2.1 % |
| 24 | 18 | 2.3 % |
| 32 | 23 | 2.0 % |

The limit of 5 percent is a habit and not a law of nature. Count signs on many good days, and now and then one of them looks bad by chance. Chapter 8 is about such limits and what they are worth.

## How large is the shift? {#sec:tru-size-of-shift}

The signs say that something changed. They do not say how much, because we threw the sizes away. So take the 50 differences, first result minus second. @fig:tru-fifty-differences shows them. They scatter, as they should, but they do not scatter round zero.

::: figure fig:tru-fifty-differences {fig=f3-04-fifty-differences width=0.85}
The 50 differences between the first and the second result of the same spot. The bar under the axis is the mean with its standard uncertainty. Data: [@youden1984, Table 6].
:::

::: example ex:tru-order (A shift and its uncertainty)
We count in thousandths of a percent of magnesium. The 50 differences have the mean 2.20 and the standard deviation 3.65. By @law:sca-mean-of-many the mean of 50 has the standard uncertainty
$$ u = \frac{\qty{3.65}{}}{\sqrt{50}} = \qty{0.52}{}. $$
So the shift is $2.20 \pm 0.52$, or $0.0022 \pm 0.0005$ percent of magnesium. It is $2.20/0.52 = 4.2$ times its own uncertainty away from zero. The signs and the sizes agree: chance is a bad explanation.
:::

We never asked how much magnesium spot 7 of bar 20 has. Each spot is compared only with itself, and its true value goes out of the difference. That is why we can see a shift of 0.0022 percent although we do not know a single true value.

What had changed? The metal did not lose magnesium while it lay in the drawer. Youden writes only that a small shift in the apparatus or in its surroundings may be behind it. He does not know more, and neither do we. And we still cannot say which of the two rounds is nearer to the truth.

## What saved the rod {#sec:tru-plan}

The chemists wanted to know something else, by the way. Is the metal the same at all spots? Only then is it good as a standard for other laboratories. Does the shift spoil the answer?

It could have. Suppose they had planned the work like this. In the first round, analyse spots 1 to 5 of each bar, each of them two times. In the second round, do the same with spots 6 to 10. That is also 100 analyses with two for each spot, and the work is easier to keep in order. But now the shift falls on spots 6 to 10 only. They would seem to have 0.0022 percent less magnesium than the others, and the metal would get the blame (@fig:tru-two-plans).

::: figure fig:tru-two-plans {fig=f3-04-two-plans width=1}
One bar of a metal that is the same everywhere, and an apparatus that shifts by 0.0022 percent between the rounds. On the left each spot is in each round. On the right each spot is done two times in one round. The scatter is left out.
:::

In the real plan each round had all the spots. So the shift lowers one result of every spot, and in the comparison of the spots it goes away. The people who made this plan did not know that there would be a shift. They only made sure that no spot would suffer more than the others.

Things that you want to compare belong in the same round. You test a fertiliser on ten pots. If you water and measure the five pots with fertiliser on Monday and the five others on Friday, then the weather of the week is in your difference.

## A zero that walks {#sec:tru-drift}

The rod shows us a step, from the first round to the second. A slow walk is another kind of change. A balance gets warmer while you work, and its zero creeps up by a little from one weighing to the next. That is a [drift]{.idx}.

You want to know how much heavier steel ball B is than steel ball A. The balance shows 20.04 g for A and then 20.17 g for B. Is B heavier by 0.13 g? You put A on the pan once more, and now it shows 20.10 g. The same ball has gained 0.06 g while you did two weighings.

Do not be annoyed. The second weighing of A is what you needed. If the zero walked evenly, then in the middle of the time ball A would have shown the mean of its two values, 20.07 g. And in the middle of the time B was on the pan. @fig:tru-drift-a-b-a shows it.

::: figure fig:tru-drift-a-b-a {fig=f3-04-drift-a-b-a width=0.8 interactive=drift-a-b-a}
Weigh A, then B, then A again. The line leads through the two values of A and shows what A would have given at the moment of B. In the moving figure you can change the speed of the drift. The numbers are made up.
:::

::: derivation der:tru-drift (A, B and A again) {lean="none: a mean and a difference of three displays"}
The zero is wrong by $z$ at the first weighing, and it moves by the same step $g$ from each weighing to the next.

1. The three displays are $R_1 = m_\mathrm{A} + z$, then $R_2 = m_\mathrm{B} + z + g$, then $R_3 = m_\mathrm{A} + z + 2g$.
2. The mean of the two weighings of A is $\dfrac{R_1 + R_3}{2} = m_\mathrm{A} + z + g$. It holds the same $z + g$ as $R_2$.
3. Take the mean from $R_2$, and the zero and its walk are both gone:
$$ m_\mathrm{B} - m_\mathrm{A} = R_2 - \frac{R_1 + R_3}{2}. $$ {#eq:tru-drift}
:::

::: example ex:tru-drift (Two steel balls)
With the three displays,
$$ m_\mathrm{B} - m_\mathrm{A} = \qty{20.17}{g} - \frac{\qty{20.04}{g} + \qty{20.10}{g}}{2} = \qty{0.10}{g}. $$
The first two displays by themselves gave 0.13 g, and that is 30 percent too much. The walk is $g = 0.06/2 = 0.03$ g for each weighing.
:::

The formula asks for two things. The drift must be steady, and the three weighings must follow at equal distances in time. If you drink a cup of tea between the second and the third, the middle is no longer in the middle.

## Three weeks with a glass globe {#sec:tru-globe}

Lord Rayleigh could not work so fast. In the autumn of 1892 he filled his globe with air to find its mass, about 2.4 g, and he was after a tenth of a milligram. He weighed the globe without air and then with air, and between two weighings lay a day or more. In that time the zero of his balance could go anywhere.

So he weighed the globe empty, full, empty, full, for three weeks [@rayleigh1893]. In @fig:tru-globe-walks you see both rows of weighings. The weights lay on the side of the globe, so the empty globe needed more of them than the full one.

::: figure fig:tru-globe-walks {fig=f3-04-globe-walks width=1}
The weights that Rayleigh had to add to the globe in 1892, in milligrams above a fixed value: 2.9080 g for the empty globe and 0.5320 g for the full one. Between 4 and 7 October the tap of the globe got new grease. Data: [@rayleigh1893].
:::

If nothing changed, the brown dots would lie on one level line. They walk up and down by up to 0.7 mg, and after 4 October they jump by more than one. In between, the tap of the globe got new grease. But look at the blue dots. They jump too. The change is in the empty weighings and in the full ones, so it goes out of the difference.

Rayleigh compared each full globe with the mean of the empty weighing before it and the one after it. That is A, B, A. How much did this help? With his table we can try cheaper ways. Someone in a hurry would have weighed the empty globe one time, at the start, and used that number for three weeks. @fig:tru-globe-three-ways has the result.

::: figure fig:tru-globe-three-ways {fig=f3-04-globe-three-ways width=0.9}
The mass of the air in the globe, computed in three ways from the same table. Each dot is one filling. Data: [@rayleigh1893].
:::

With a single empty weighing the seven results scatter by 0.81 mg. With the last empty weighing before each filling it is 0.33 mg, and with both neighbours only 0.16 mg. The balance was the same, the globe was the same and the hands were the same. The scatter is five times smaller because of the order of the work.

Two details are worth a look. After the last filling, on 15 October, he had no later weighing of the empty globe, and he says so. And in the paper of 1894 one filling, that of 1 January, stands out as too heavy. He explains part of it: again, the empty weighing afterwards is missing [@rayleigh1894].

## Mix the order {#sec:tru-mix}

A, B, A is good for two things. What if you have eight samples, four of the kind A and four of the kind B, and an apparatus that creeps up by 0.2 mg with each measurement? The convenient order is AAAABBBB. Then all B come late, and B looks heavier by 0.8 mg even if A and B are the same.

Change the kinds, ABABABAB, and only 0.2 mg is left, since each B still comes one place after its A. Now turn the second and the third pair round: ABBABAAB. The four A have the places 1, 4, 6 and 7, and the four B the places 2, 3, 5 and 8. Both sets of places add up to 18. So a steady drift gives both kinds the same, and nothing is left (@fig:tru-order-mixed).

::: figure fig:tru-order-mixed {fig=f3-04-order-mixed width=1}
Eight measurements while the zero rises by the same step each time. The staircase is the error of each measurement. On the right is the false difference between the means of B and A.
:::

But who tells you that the drift is steady? Maybe the room is cold in the morning, warm at noon and cold again in the evening. A clever pattern helps against the drift that you had in mind when you made it. Against all others there is a simple way. Write the samples on cards, shuffle the cards, and work in the order in which they come. That is called [randomisation]{.idx}.

The drift is still there after that. But now it hits A and B without a plan, so it no longer pushes one of them up. It has turned from a bias into scatter. And scatter is the better enemy: you can see it in your readings, and it gets smaller when you repeat the work.

::: check chk:the-order-of-the-work
1. Somebody gives you ten readings, sorted from the smallest to the largest. Which question of this section can you no longer ask?
2. Eight closed jars of honey are weighed on two days. On the second day seven of them are lighter and one is heavier. Is that enough to say that something changed?
3. A balance shows 5.012 g for A, 5.030 g for B and 5.008 g for A. How much heavier is B, and in which direction does the zero walk?
4. You compare two brands of paper towel, five sheets of each, and you have one jug of water that gets warmer during the afternoon. In which order do you test the ten sheets?
:::
