---
title: Pairs
---

Here is the list from the start of the chapter. In a hospital in Michigan ten patients got one drug on some nights and another one on others. The numbers are the hours that they slept longer than on nights without a drug, as a mean over the nights [@student1908, Illustration I]. A minus means that the patient slept less.

| Patient | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ---------------------- | ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ |
| Drug 1 | 0.7 | −1.6 | −0.2 | −1.2 | −0.1 | 3.4 | 3.7 | 0.8 | 0.0 | 2.0 |
| Drug 2 | 1.9 | 0.8 | 1.1 | 0.1 | −0.1 | 4.4 | 5.5 | 1.6 | 4.6 | 3.4 |
| 2 minus 1 | 1.2 | 2.4 | 1.3 | 1.3 | 0.0 | 1.0 | 1.8 | 0.8 | 4.6 | 1.4 |

Cushny and Peebles published the study in 1905, and Student took the numbers from them. When he copied the table he put the wrong names on the columns, and other writers copied it from him [@senn2017]. So for many years people read it as a test of two mirror images of one molecule, and the page "Predict" did so too. In truth drug 1 and drug 2 were two different drugs. The numbers are right, and we can use them. They were found by doctors in a hospital, and they say nothing about what anybody should take.

## The list as two groups {#sec:two-list-as-groups}

::: example ex:two-not-paired (Ten patients, forgotten)
Suppose that somebody gives you the two rows on two sheets of paper, without the patients. You can only treat them as two groups.

1. The means are 0.75 and 2.33 h, and the gap is 1.58 h.
2. The standard deviations are 1.79 and 2.00 h. So $u = \sqrt{1.79^2/10 + 2.00^2/10} = 0.85$ h.
3. $t = 1.58/0.85 = 1.86$.
4. @eq:two-welch gives $\nu = 17.8$, and a computer finds $P = 0.08$.
5. The range with 95 percent goes from $-0.2$ to 3.4 h.

Zero is in the range. With this much scatter, 1.6 hours can be chance.
:::

This was the question of the page "Predict". If you answered "it can be chance", you were right for the two sheets. But they are not all that is known.

## The list as ten pairs {#sec:two-list-as-pairs}

Look at the patients in @fig:two-sleep-pairs. Patient 7 sleeps much longer with both drugs. Patient 4 hardly gains with either. The dots are all over the place, but nearly every line goes up.

::: figure fig:two-sleep-pairs {fig=f3-08-sleep-pairs width=0.95 interactive=patients-apart}
The gain in sleep of ten patients, in hours, with drug 1 on the left and drug 2 on the right. (a) The dots of the two lists. (b) The same dots, with a line for each patient. Data: [@student1908].
:::

So do not compare the drugs first and forget the patients. Take the difference for each patient, and treat the ten differences as one list.

::: definition def:two-paired (Paired comparison) {lean="none: a definition of words, with nothing to prove"}
In a **paired comparison** each reading of one group has a partner in the other. You take the difference in each pair, and you test the mean of the differences against zero.
:::

This list has one mean and one $s$, and Chapter 7 told you what to do with it (@law:rep-few-readings).

::: example ex:two-student (Ten patients, remembered)
1. The mean of the ten differences is 1.58 h. It is the same as before, for the mean of differences is the difference of means.
2. Their standard deviation is $s = 1.23$ h, so $u = 1.23/\sqrt{10} = 0.389$ h.
3. $t = 1.58/0.389 = 4.06$.
4. There are ten differences with one mean, so $\nu = 9$. In that row 4.06 lies between 3.25 and 4.30, and $P$ is between 0.01 and 0.002. A computer finds 0.0028.
5. The range is $1.58 \pm 2.26 \cdot 0.389$, or from 0.7 to 2.5 h with 95 percent.

Drug 2 gave these patients more sleep, by something between 0.7 and 2.5 hours a night. @fig:two-sleep-differences puts the two ranges together.
:::

Student worked with one side of the curve only. He found odds of about 666 to one that drug 2 is better. Our $P$ gives 700 to one on that side, and the rest is the rounding of his table. So the first test of this kind still stands after more than a hundred years, only with other names on the bottles.

::: figure fig:two-sleep-differences {fig=f3-08-sleep-differences width=0.95}
The same gap by two roads. Top: the ten differences and the range of their mean. Bottom: the range that the two lists give without the patients. Both ranges have the same middle, and only one of them holds zero. Data: [@student1908].
:::

## What a pair takes away {#sec:two-what-a-pair-takes}

The gap is the same, and its uncertainty is less than half. Where did the rest go?

::: derivation der:two-pairs (The person drops out) {lean="none: a difference of two sums and the sum of squares, which Chapter 3 has checked"}
1. Patient $j$ has a habit of sleep $p_j$, large or small. With drug 1 the gain is the effect of drug 1, plus $p_j$, plus an error $e_j$ of that measurement. With drug 2 it is the effect of drug 2, plus the same $p_j$, plus another error $e_j'$.
2. In the difference of the two gains $p_j$ appears once with a plus and once with a minus. It drops out.
3. What is left is the difference of the drugs plus $e_j' - e_j$. So the scatter of the differences holds the two errors and nothing of the patient:
$$ s_\mathrm{diff}^2 = s_e^2 + s_e^2 = 2 s_e^2. $$ {#eq:two-pairs}
4. In the two lists the patient is still there. Each has the scatter $s_p^2 + s_e^2$.
:::

With this you can take the scatter apart, as in @fig:two-what-a-pair-removes. All squares are in h². The differences have $s_\mathrm{diff}^2 = 1.5$, so $s_e^2$ is 0.8. The two lists have the squares 3.2 and 4.0, and their mean is 3.6. What the patients add is $3.6 - 0.8 = 2.8$, so $s_p = 1.7$ h. People differ from each other by 1.7 h, and the test by groups has to carry all of that.

::: figure fig:two-what-a-pair-removes {fig=f3-08-what-a-pair-removes width=0.9}
The square of the scatter in two parts, in h². The large part comes from the patients and the small part from everything else. In the differences the first part is gone, and the second is there twice. Computed from the data of [@student1908].
:::

## A test without a curve {#sec:two-pairs-by-signs}

Does the result hang on the bell? Patient 9, with 4.6 h, does not look like a bell. Deal the cards again. This time the labels can only be exchanged within a patient, because the pairs stay together. If the two drugs were the same, each difference could as well have had the other sign.

::: example ex:two-signs (All the ways to change the signs)
There are ten differences and two signs for each, so there are $2^{10} = 1024$ ways.

A computer adds up the ten numbers for each way. The real sum is 15.8 h. Four of the 1024 ways give 15.8 or more, or $-15.8$ or less (@fig:two-all-signs). They are the real one and the one with all signs changed, each with the zero of patient 5 as $+0$ and as $-0$. So $P = 4/1024 = 0.004$.

There is an even simpler count, which you can do in your head. Leave out patient 5. The other nine all slept longer with drug 2. For nine coins to show the same side, the chance is $2/2^9 = 1/256$, or 0.004 again.
:::

Student's curve gave 0.003 and the two counts give 0.004. When three roads end at the same place, you need not argue about which is the best.

::: figure fig:two-all-signs {fig=f3-08-all-signs width=1}
The mean of the ten differences for all 1024 ways to choose their signs. The real one is at the end on the right. Data: [@student1908].
:::

## Pair or not? {#sec:two-pair-or-not}

A pair is good when the two readings share something that scatters: a person, a sample cut in two, a day, a bottle of solution. @fig:two-pair-or-group has six plans. When nothing is shared, a pair has no advantage and a small price. Ten pairs have 9 degrees of freedom, and two groups of ten have up to 18.

::: figure fig:two-pair-or-group {fig=f3-08-pair-or-group width=1}
Six plans to compare two things. In the upper row each thing on the left has its own partner on the right. In the lower row there are no partners.
:::

Make the choice before you measure, and write it down. If you wait for the numbers, you will find a pairing that suits you. And when you pair, let a coin decide in each pair which of the two comes first. In the hospital the drugs were given in a fixed order and not by lot [@senn2017]. We cannot rule out that something else changed in step with it.

Chemists pair all the time. Two methods are compared on the same twenty samples, each split in two. The rod of Chapter 4 was such a case: the second round of analyses met the same fifty spots as the first (@ex:tru-order).

::: check chk:pairs
1. Two balances weigh the same eight coins. Is this a pair or two groups? What is $\nu$?
2. Six differences are 0.3, 0.5, 0.1, 0.4, 0.6 and 0.5 mg. Find the mean, $u$ and $t$. What does the row for 5 say?
3. All six have the same sign. What $P$ does the count of coins give?
4. In a study with pairs the two lists have the same scatter as the differences. What does it tell you about the pairing?
:::

A $P$ of 0.003 sounds like a strong word. What exactly has been shown? People who use this number every day get it wrong, and the next section is about how.
