---
title: The same again, or another?
---

Two students find the acid in the same bottle of apple juice, in grams per litre. (The numbers are made up.) Both titrate five times.

| Student | Five results, in g/L | Mean | $s$ |
| ----- | ---------------- | --- | --- |
| Ana | 6.41, 6.43, 6.42, 6.40, 6.44 | 6.42 | 0.016 |
| Ben | 6.36, 6.47, 6.42, 6.31, 6.49 | 6.41 | 0.075 |

Ana's scatter is nearly five times smaller. Does she work better than Ben? Ask first how they did it. Ana made her base solution on Monday and did five titrations with it before lunch. Ben did one titration on each day of the week, and he made a new base solution each morning. The balance and the flask for this solution have small errors of their own, and in Ben's results they are new each day. Ana has only one solution. Whatever is wrong with it is in all five of her results, and @sec:sca-shared-push told us that $s$ does not contain it. @fig:tru-one-flask-or-five draws the two plans.

::: figure fig:tru-one-flask-or-five {fig=f3-04-one-flask-or-five width=0.85}
What the five results have in common. All results of Ana, in g/L, hang on one flask of base solution. Each result of Ben has a flask of its own.
:::

So both numbers are right, and they answer different questions. Ana's $s$ says how well a titration repeats itself within one morning. Ben's $s$ says how well the whole method repeats itself from day to day.

## Three sizes of scatter {#sec:tru-three-sizes}

What if the bottle goes to five laboratories? Each has its own people, its own balance and its own bottle of base. They report 6.21, 6.48, 6.62, 6.35 and 6.54 g/L, with $s = 0.16$ g/L. In @fig:tru-three-sizes-of-scatter you see all three groups. Nobody has made a mistake, and still the scatter grows by a factor of ten from the top to the bottom.

::: figure fig:tru-three-sizes-of-scatter {fig=f3-04-three-sizes-of-scatter width=0.9}
One bottle of juice and one method. The more may change between two results, the wider they scatter. The bar under each group reaches one standard deviation to each side of its mean. The numbers are made up.
:::

The international dictionary has names for the two ends of this row and for the middle [@jcgm2012, 2.20 to 2.25].

::: definition def:tru-conditions (Repeatability, and the wider words) {lean="none: a definition of words, with nothing to prove"}
The **repeatability** of a method is its precision when nothing changes on purpose: the same procedure, person, apparatus and place, and only a short time between the readings.

Its [intermediate precision]{.idx} is the precision in one place over a longer time. New solutions, a new calibration, another person or another balance may come in.

Its [reproducibility]{.idx} is the precision when place, person and apparatus are all different.
:::

Each of the three is a standard deviation. You compute it as in Chapter 3, and only the plan of the work is different. A real case shows the two ends. NIST sent the same chocolate to many laboratories and asked for the cadmium in it, which is a poisonous metal [@barber2020, Table 2-2]. Laboratory D012 found 0.0749, 0.0750 and 0.0771 mg/kg, and laboratory D015 found 0.068, 0.067 and 0.065. Inside each of the two the results are close, and yet the laboratories do not meet. Chapter 11 takes such tables apart.

## Hold it fast, or let it change {#sec:tru-hold-or-change}

You measure off 25 mL of the juice with a glass pipette. This one lets out 25.1 mL, 0.4 percent too much, and nobody knows it. All week you use the same pipette, and all week your results are 0.4 percent too high. Neither one morning nor five days show it, because the pipette is the same on all of them.

Now take another pipette from the drawer each day. One gives a little too much and the next one too little (@fig:tru-one-pipette-all-week). Your results scatter more than before, and it looks as if you had become careless. But their mean is now closer to the truth, and $s$ tells you how large the errors of your pipettes are.

::: figure fig:tru-one-pipette-all-week {fig=f3-04-one-pipette-all-week width=1}
Five days with one pipette, and five days with five pipettes. The dashed line is the true value, and the red-brown line is the mean. The numbers are made up.
:::

This is the rule behind the three sizes. What you hold fast can hide a bias. What you let change shows up as scatter. So the bias and the scatter of a method are not fixed once and for all. When you let more things change, you move errors from the bias, which nobody sees, into the scatter, which anybody can measure.

Should you change all things all the time, then? No. If you want to compare two juices, hold all that you can fast. The pipette is then in both results, and its error is nearly gone from the difference. If you want to state the acid of one juice, let things change, or test each piece of apparatus by itself. (How much a pipette of a certain class may be off is printed on it, and Chapter 5 uses this.)

::: example ex:tru-five-days (Five in one morning, or one on each of five days)
From the two students we know the parts. Within one morning the scatter is 0.016 g/L. Between days it is 0.075 g/L, and this holds a part from the morning too. The part of the day itself is
$$ s_\mathrm{day} = \sqrt{(\qty{0.075}{g/L})^2 - (\qty{0.016}{g/L})^2} = \qty{0.073}{g/L}. $$
Now use @eq:sca-shared-part. The mean of five titrations in one morning has the part of the day in full:
$$ \sqrt{(\qty{0.073}{g/L})^2 + \frac{(\qty{0.016}{g/L})^2}{5}} = \qty{0.073}{g/L}. $$
The mean of one titration on each of five days has a fifth of its square:
$$ \sqrt{\frac{(\qty{0.073}{g/L})^2 + (\qty{0.016}{g/L})^2}{5}} = \qty{0.033}{g/L}. $$
So five days are more than twice as good as one morning, with the same number of titrations. Had Ana stated $0.016/\sqrt{5} = 0.007$ g/L as the uncertainty of her mean, it would have been ten times too small.
:::

## Every sample two times {#sec:tru-duplicates}

Many laboratories analyse each sample two times. One such pair, a [duplicate]{.idx}, says little about the scatter. But over a month there are many pairs, and each belongs to another sample. Can we get one $s$ from pairs whose true values all differ? In @fig:tru-pairs-of-many-samples the way is already visible: look at the differences and not at the results.

::: figure fig:tru-pairs-of-many-samples {fig=f3-04-pairs-of-many-samples width=0.85}
Twelve simulated samples, each analysed two times. (a) The two results of a sample lie close together, and the samples lie far apart. (b) The first result minus the second, on a scale that is five times as wide. The samples are gone, and what is left is scatter round zero.
:::

::: derivation der:tru-duplicates (One standard deviation from many pairs)
Each single result scatters with the standard deviation $\sigma$. There are $N$ pairs, and $d$ is the first result of a pair minus the second.

1. In $d$ the true value of the sample cancels. What is left is the difference of two errors.
2. The two errors do not know of each other, so by @eq:sca-squares-add their squares add, also in a difference. So $d$ has the standard deviation $\sqrt{\sigma^2 + \sigma^2} = \sqrt{2}\,\sigma$.
3. If nothing changed between the first and the second result, the mean of $d$ is zero. Then the mean of $d^2$ is $2\sigma^2$.
4. From $N$ pairs our best value for $\sigma$ is
$$ s = \sqrt{\frac{d_1^2 + d_2^2 + \dots + d_N^2}{2N}}. $$ {#eq:tru-duplicates}
:::

::: lean der:tru-duplicates
**A computer checked this.** Lean let the true values of the samples differ as they like, and checked that the sum of the squares of the differences, divided by $2N$, is $\sigma^2$ on the average. Three things went in as they are. Each result scatters by the same $\sigma$. Nothing changed between the first result and the second. And the two results of a pair do not depend on each other. The trap that follows breaks the last one.
:::

::: example ex:tru-duplicates (The 50 pairs of the rod)
We count in thousandths of a percent again. The squares of the 50 differences add up to 896, so
$$ s = \sqrt{\frac{896}{2 \cdot 50}} = \qty{2.99}{}. $$
But step 3 does not hold here. The mean of $d$ is not zero, it is 2.20. So 2.99 holds the scatter and the shift as well. If we take the shift off first, we use the standard deviation of the 50 differences, which is 3.65:
$$ s = \frac{\qty{3.65}{}}{\sqrt{2}} = \qty{2.58}{}. $$
A single analysis scatters by 0.0026 percent inside a round, and by 0.0030 percent if you do not know which round it comes from.
:::

Now the trap. The formula takes any pairs, also pairs that are no real repeats. If you weigh one portion, dissolve it, and read the colour of the solution two times, then the two results share the weighing, the flask and the solution. They agree nicely, and @fig:tru-duplicates-lie shows what this is worth.

::: figure fig:tru-duplicates-lie {fig=f3-04-duplicates-lie width=1}
Simulated differences of pairs for 20 juices, in g/L. On the left both titrations came one after the other, on the right with a week and a new base solution between them. The scatter within a morning and from day to day is that of the two students.
:::

A pair shows only what was new the second time. So begin a duplicate as early in the work as you can, with a new portion from the bottle. Best of all, let somebody else put it among the samples under another name. If you know that the last result was 6.42, you will read the scale a little in its favour, and you will not notice it.

## What to ask a report {#sec:tru-ask-a-report}

A label or a paper says "6.42 ± 0.02 g/L". Before you use the second number, ask two things. Is it the scatter of a single result or the uncertainty of a mean? You know this question from Chapter 3. The new one is: what was allowed to change?

| What the report says | What its $s$ holds | What can still hide |
| -------------- | -------------- | -------------- |
| five readings one after the other | the reading | the sample, the solution, the day, the method |
| five portions, one morning | the reading and the portions | the solution, the day, the method |
| one portion on each of five days | the solution and the day too | the apparatus that never changed, the method |
| one portion in each of five laboratories | nearly all of it | what the method does wrong everywhere |

Look at the last line. Even five laboratories do not promise trueness. If all of them take nitrogen from the air, all of them weigh the argon too.

And when you write a report yourself, add the half sentence that makes your $s$ useful: "five portions, one morning, one base solution". It costs you ten words, and without it nobody can tell Ana from Ben.

::: check chk:the-same-again-or-another
1. A nurse takes your blood pressure three times in five minutes, and the values agree. Your doctor asks for values from seven mornings. Which scatter does each of them see?
2. You want to know which of two brands of vinegar has more acid. Do you use one pipette for both or two different ones? Why?
3. Five samples were analysed two times. The differences are 0.02, $-0.01$, 0.03, $-0.02$ and 0.00 g/L. Find $s$ for a single result.
4. A seller writes that his meter for blood sugar has "a repeatability of 2 percent". What does he not say?
:::
