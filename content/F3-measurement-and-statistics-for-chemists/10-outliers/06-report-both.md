---
title: Report both
---

Go back to the committee and its flour. It is the end of the day. You have 24 results on the table, one of them 28.95, and no notebook that explains it. What do you write?

Whatever you decide, three things stay true. The value was measured. You do not know why it is so high. And the person who reads your report cannot ask the flour again.

## The value stays in the table {#sec:odd-stays}

A result that is not used is still a result. It stays in the table, in its place, with a mark, and the mark leads to one line that says what was done and why. @fig:odd-line-in-the-report has an example.

::: figure fig:odd-line-in-the-report {fig=f3-10-line-in-the-report width=0.9}
A part of a table in a report. The value in brackets is not used for the mean, and the note says so. The six values are the places 14 to 19 of the flour table. Data: [@possolo2015, example E22].
:::

Three facts belong in the note: that a value was left out, by which rule, and if you have found a cause. "No cause found" is a fact too, and an honest one. Then comes the result, with the number of readings that it is made from:

*Copper in the flour: 3.21 µg/g with the standard uncertainty 0.14 µg/g, the mean of 23 of 24 results. One result, 28.95 µg/g, is not used (test of Grubbs, 5 percent). No cause was found. With it the mean is 4.28 µg/g and the uncertainty 1.08 µg/g.*

It takes four sentences, and a reader who disagrees with you can go his own way from there.

## Four ways, one flour {#sec:odd-four-ways}

How much does it matter which way you go? Try them all.

::: example ex:odd-four-ways (The flour, four times)
Give the copper in the flour by four rules, each with its standard uncertainty.

| rule | $N$ | result, µg/g | uncertainty, µg/g |
| --- | --- | --- | --- |
| keep all, mean | 24 | 4.28 | 1.08 |
| without 28.95, mean | 23 | 3.21 | 0.14 |
| without 28.95 and 5.28, mean | 22 | 3.11 | 0.11 |
| keep all, median | 24 | 3.39 | 0.13 |

The 0.13 comes from the rule for a bell. This flour is no bell, and in @lab:odd-flour a computer finds 0.19.

The mean of all 24 stands apart. The three others lie much closer together, but they do not say the same. From the lowest to the highest it is 0.27 µg/g, about twice the uncertainty that each of them states. So part of the doubt about this flour comes from the choice of the rule, and no row of the table shows it (@fig:odd-both-results). If you report only one row, the reader never learns of that part.
:::

::: figure fig:odd-both-results {fig=f3-10-both-results width=0.95}
The same 24 results after five treatments, each with one standard uncertainty. The fifth is that of NIST. Data: [@possolo2015, example E22].
:::

The figure has a fifth way. The committee itself recommended a method in which a far value keeps its vote, but the vote is limited: beyond a certain distance it pulls no harder than a nearer one would. NIST did it with the 24 results and found 3.21 µg/g, with an uncertainty of 0.14 µg/g [@possolo2015, example E22]. This is nearly what you get without the 28.95. The difference is that nobody had to decide.

When all ways agree, take the one that you had planned and mention the others in half a sentence. When they do not agree, this is your result: the answer depends on one value. Then the next step is not a calculation. The chemist weighs in a new sample.

## When the far value is the answer {#sec:odd-far-is-true}

A gold miner takes ten bags of sand from a river (@fig:odd-not-the-sample). Nine have no gold that he can find. One has a grain of 0.3 g. The median of the ten is zero, and the test of Grubbs marks the tenth bag. Should he go home?

::: figure fig:odd-not-the-sample {fig=f3-10-not-the-sample width=1}
Ten bags from one river, all numbers made up. The far value is no error. All the gold of the ten bags is in it.
:::

The miner does not ask what a typical bag looks like. He asks how much gold he gets from a thousand bags. For that the mean of all ten is the right number: 0.03 g for each bag, with a large uncertainty, since it hangs on one grain. Whoever leaves the tenth bag out reports a river without gold.

The same happens with the one well in a village that has far too much arsenic, or with the one tablet in a box that holds twice the dose. The median describes the others. For the person who drinks from that well, the far value is the one that counts. So before you choose between the mean and the median, ask what the number is for. @fig:odd-what-to-do puts all the steps of this chapter in their order.

::: figure fig:odd-what-to-do {fig=f3-10-what-to-do width=1}
What to do with a far value, in order. Calculation comes third. In every case the value stays in the table.
:::

::: check chk:report-both
1. What is missing here? "Mean of the titres: 20.13 mL. One outlier was removed."
2. You give the median and keep all values. Do you still have to mention the far one?
3. Ten samples of a lake have 2 to 4 µg of lead in a litre, and one more has 60. For which question would you use the median, and for which would you go back to the lake?
:::

You came to this chapter with three answers to choose from: strike it out, leave it in, repair it. By now you would do none of the three in silence. You would keep the 28.95 in the table, look for its cause, report the result with it and without it, and say which one you trust. And you would tell the reader what you do not know.
