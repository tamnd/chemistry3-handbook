---
title: Half the List Says "Less Than One"
---

Your series is home. Fifty lines, one for each bottle. In twenty of them there is a number. In thirty of them there is "below 1". Now somebody asks for the mean.

::: definition def:trc-censored (Value below the limit) {lean="none: a definition of a word, with nothing to prove"}
A **value below the limit** is a result that says only this: the amount is smaller than a stated number. It is written with the sign for "smaller", as in "< 1 µg/L". It is a measurement, and it is not a number.
:::

Statisticians call such data censored. The word is well chosen. Somebody painted over a line, and you know how long the line was.

## A list with gaps {#sec:trc-gaps}

::: example ex:trc-ten-values (Ten bottles, five numbers)
The ten bottles of the prediction have 2.1, 3.4, 5.0, 1.2 and 7.9 µg/L, and five times "below 1". What is the mean?

*A guess first.* You have one from the beginning of the chapter.

*The sum.* The five numbers add up to 19.6. The other five are somewhere between 0 and 1 each. If all of them are 0, the mean is $19.6/10 = 1.96$. If all are as large as they can be, it is $24.6/10 = 2.46$.

*What this means:* the mean lies between 1.96 and 2.46 µg/L. This is the whole truth, and it is not bad at all. The two friends are half a unit apart, and neither of them is right (@fig:trc-gaps).
:::

::: figure fig:trc-gaps {fig=e2-13-list-with-gaps width=1}
The ten bottles. A dot is a number. A bar says "somewhere in here". On the right are three means: with 0 for each bar, with the half, and with 1. The true mean is between the outer two. The numbers are invented.
:::

There is a worse way than both. Leave out the five that say "below 1", because they are no numbers. Then the mean is $19.6/5 = 3.9$, twice as much. You have asked only the bottles that had something to say.

And there is a middle way that looks wise. Put half the limit for each, 0.5. It gives 2.21, and in this example no great harm is done. For many years this was the usual custom in environmental chemistry. A paper that looked back at twenty years of research has a harsh word for it in its title: "fabricating data". The numbers put in this way can hide a trend that is there. They can also show one that is not [@helsel2006]. Let us see how.

## A trend made at the desk {#sec:trc-trend}

Take the two rounds once more, now with all results: 35,151 in the first round and 36,939 in the second. In the first round only 375 have a number, about one in a hundred. In the second there are 2950, one in thirteen. Somebody wants *one* number for each round, to show in a talk if the water gets better. We typed it in three ways.

| Typed in for a value below the limit | Mean of the first round, ng/L | Mean of the second round, ng/L | "The water gets ..." |
| --- | --: | --: | --- |
| zero | 0.44 | 0.62 | worse, by two fifths |
| half the limit | 10.3 | 2.5 | better, to a quarter |
| the limit | 20.2 | 4.3 | better, to a fifth |

The bottles are the same in all three rows. The direction of the arrow depends on the person at the keyboard (@fig:trc-trend).

::: figure fig:trc-trend {fig=e2-13-trend-that-is-none width=1}
Two rounds and three rules for the values below the limit. With zeros the mean rises, and with half the limit it falls. Neither is a finding about water. The bars show what comes from numbers that were measured and what was typed in. Computed from measured data [@epaucmr2026].
:::

Look at the size of the parts. In the row with half the limit, 10.3 of the first round is $20/2$, with a little added. This is no mean of the water. It is the limit in a disguise. And it falls because the *limit* fell.

What may one do? The water statisticians of the American geological survey give an honest way that everybody can use. Read both rounds with the *worse* ruler. All that is below 20 ng/L counts as "below 20", in both. You lose much. But a trend that is left can be believed [@usgsstatistics2020]. In the first round 1.07 percent of the results were at 20 ng/L or more, and in the second 0.25 percent. So the high values have become rarer. About the low ones the first round says nothing, and nobody can make it speak.

## What you may say {#sec:trc-allowed}

With gaps in the list there is still much that you can say without inventing a number.

- *A range for the mean.* Compute it twice, once with zeros and once with the limit. Give both.
- *The median.* Sort the list. If fewer than half of the values are below the limit, the one in the middle is a number, and it is right whatever the hidden ones are. If more than half are hidden, the median is "below the limit", and this is right too.
- *A share above a line.* "Two of ten bottles had 5 µg/L or more." The line must lie at the limit or above it.
- *The highest value.* It is there in every list that has a number at all.

There are finer ways, which use the shape of the hill to guess what is under the paint. They need more values and a program, and they belong to statistics.

Now a warning about rules. A law must say what counts, so that two judges come to the same answer. The American rule for PFAS in drinking water says: for the yearly mean, a value below 4.0 ng/L counts as zero. The agency gives an example. A place has 2.0, 3.0, 5.0 and 2.0 in the four quarters of a year. By the rule one computes with 0, 0, 5.0 and 0, and the mean is 1.3 [@epapfasrule2024]. The plain mean of the four numbers is 3.0. Both are below the limit of 4.0, so here nothing hangs on it.

The rule is not a mistake. It says: nobody shall be punished for a number that the laboratory cannot stand behind. But a mean by a rule of law is a different thing from the best guess about the water. When you read "1.3", ask which of the two it is.

::: check chk:trc-gaps
A list has eight values in µg/L: < 2, 3, < 2, 6, 4, < 2, 9 and 5.

1. Between which two numbers is the mean?
2. What is the median?
3. A second list from the next year has the limit 0.5, and in it are 1.1, 0.8, 3, 6, 4, < 0.5, 9 and 5. Somebody says: "With zeros the mean went from 3.4 to 3.6. The water got worse." What do you answer?
4. What can you compare in the two lists without inventing a number?
:::
