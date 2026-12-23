---
title: Nine Laboratories, One Serum
---

Your chart is quiet. It has been quiet for a year. Does this mean that your results are right? It means that they are the same as a year ago. If the method was 5 percent too high on the first day, the middle of the chart is 5 percent too high as well, and the chart is content with it. To see this error you have to leave the house.

## The same frozen bottles {#sec:qua-one-serum}

In the winter of 2013, NIST sent frozen serum with vitamin C to laboratories that measure vitamins in blood [@duewer2014]. Each of them got the same six samples, each used its own method, and each sent back its numbers. Nine laboratories are in the report. They have code letters and no names, because nobody should be blamed. The aim is to learn.

@fig:qua-nine shows what they found in one of the samples, S38:4. All nine measured the same liquid.

::: figure fig:qua-nine {fig=a1-14-nine-results-one-bottle width=1}
Vitamin C in one serum, as nine laboratories found it. The line is the median of all nine. Data: [@duewer2014].
:::

The mean is 58.4 µmol/L, and the results scatter around it by 6.3, or 10.8 percent. Is this bad? In Volume F3 you met a rule of thumb for this, the horn of Horwitz (@mod:man-horwitz). The serum has 10 mg of the vitamin in a litre, so the mass fraction is about $10^{-5}$, and the rule expects 11 percent. The nine do what laboratories usually do (@fig:qua-horn).

::: figure fig:qua-horn {fig=a1-14-horn-with-three-points width=1}
The horn of Horwitz as a memory, with the three questions of the first section on it. The less there is, the further good laboratories lie apart. The dot is what the nine laboratories did. Calculated from @eq:man-horwitz and from [@duewer2014].
:::

But two of them stand out. MI has 73.3 and MJ has 62.2. Are they careless? Or does something in their house push all their numbers the same way? One sample cannot tell you. The report has a clever thing for this.

## Shifted, tilted, scattered {#sec:qua-three-errors}

Suppose that a laboratory measures several samples of known content, and you draw what it finds against what is there. A perfect one lies on the diagonal. @fig:qua-errors has three that are not perfect.

::: figure fig:qua-errors {fig=a1-14-shifted-tilted-scattered width=1}
Three laboratories against the truth. The first adds the same amount to everything. The second multiplies everything by the same factor. The third is right on average and wrong each time. The numbers are invented.
:::

- *Shifted.* All results are too high, or all too low, by the same amount. A blank that nobody subtracted makes them too high.
- *Tilted.* All results are too high, or all too low, by the same *factor*. A standard that is weaker than its label makes them too high, and a recovery of less than 100 percent makes them too low.
- *Scattered.* The results are too high here and too low there. No single cause stands behind it.

The first two have a formula. What is found, $x$, and what is there, $x_0$, are joined by a line:
$$ x = a + b\,x_0. $$ {#eq:qua-shift-tilt}
The shift is $a$, and the tilt is $b$. For a perfect laboratory $a$ is 0 and $b$ is 1. The third error has no formula, and that is the reason why nobody can correct it.

## Two known samples mend two errors {#sec:qua-two-controls}

A line has two unknowns, so two points are enough. Two of the six samples had a known content, 15.4 and 46.2 µmol/L. They are the control samples of the comparison. From them each laboratory gets its own $a$ and $b$, and with these you can turn @eq:qua-shift-tilt round: $x_0 = (x - a)/b$.

::: example ex:qua-two-controls (Laboratory MI comes home)
For the two controls MI found 14.6 and 58.8.

*The tilt.* What was found grows by $58.8 - 14.6 = 44.2$. What was there grows by $46.2 - 15.4 = 30.8$. So $b = 44.2/30.8 = 1.435$.

*The shift.* $a = 14.6 - 1.435\times15.4 = -7.5$ µmol/L.

*The sample.* MI found 73.3. Corrected, this is $(73.3 + 7.5)/1.435 = 56.3$ µmol/L. The median of the nine is 57.2.

The largest number of all belongs in the middle. MI was not careless at all. It has a method with a tilt of 1.44, and its scatter is small.
:::

The report did this for all nine (@fig:qua-mend). Before the correction the nine scatter by 10.8 percent, and after it by 4.2 percent. The mean goes from 58.4 to 56.5. (The report worked with more digits than it prints. In the figures and in the text below, the corrected values are those of the report. In the example above and in the table of the data lab we worked with the printed numbers, and so the last digits differ: 61.6 and 61.8 for MN, or 56.5 and 56.7 for the mean of all nine.)

::: figure fig:qua-mend {fig=a1-14-two-controls-mend width=1}
The nine results before and after the correction with two known samples. MI and MJ come home. MN goes away. Data: [@duewer2014].
:::

You can do it with your own hands in @fig:qua-knobs. There you have two knobs, one for the shift and one for the tilt. Laboratory MJ needs only one of them: the report has $a = 8.7$ and $b = 0.97$, and the printed numbers give 9.0 and 0.96. Everything that MJ measures is too high by about the same amount, seven to nine units. What does this look like to you?

::: figure fig:qua-knobs {fig=a1-14-turn-the-knobs interactive=turn-the-knobs width=1}
One laboratory, two controls and the sample. In print you see MJ before and after the shift is taken away. In the web edition you turn the two knobs until both controls lie on the diagonal, and then the sample tells you what it is. Data: [@duewer2014].
:::

## What it cannot mend {#sec:qua-cannot-mend}

Look at MN in @fig:qua-mend. Its first result was 57.7, close to all the others. After the correction it is 61.6. The cure has made it ill. Why?

There are two reasons, and @fig:qua-cannot has both of them. The first one is that a and b are not known better than the two control results from which they come. If MN had bad luck with one single control bottle, the correction carries this bad luck into each sample. The second one is the place of the sample. It has 57, and the upper control has 46. So the line is used *outside* the two points that fix it. There a small error in the tilt grows. For a sample at 57 the corrected result scatters 1.7 times as much as a single result (@exr:qua-mending-costs has the way). For a laboratory with a real tilt this is a good trade. For a laboratory that was right it is a loss.

::: figure fig:qua-cannot {fig=a1-14-what-two-controls-cannot width=1}
Two cases in which two known samples do not help. Left a sample far outside the two controls. Right a laboratory whose results are a cloud. The numbers are invented.
:::

So the letter to the laboratories asked for something better than a correction. It said between which values the two controls should come out, about 10 percent around the known value. Whoever was outside should not go on to the samples but call the institute first [@duewer2014]. MI, MJ and NM were outside with at least one control. *A correction is for an error whose cause you know and cannot remove.* All other errors you should remove.

## "0.0" or "less than 5"? {#sec:qua-not-found}

One of the six samples had no vitamin added at all. What do you write when you find nothing? The nine did it in three ways (@fig:qua-not-found).

::: figure fig:qua-not-found {fig=a1-14-not-found-in-a-table width=1}
What eight laboratories wrote about a serum without added vitamin, in µmol/L. The ninth did not measure it. Two wrote "0.0", and six wrote "less than" with a number. Data: [@duewer2014].
:::

Which one would you like to have on your table? "0.0" looks like more. It has a digit behind the point. But no method can say that there is nothing. It can say that there is less than it can see. "Less than 5.2" tells you how good the eyes of this laboratory are, and "0.0" hides it. The authors of the report say it politely: they regard "less than x" as the more informative practice [@duewer2014].

::: check chk:qua-who-is-who
@fig:qua-check-who has three laboratories, each with four known samples.

1. Name the shifted one, the tilted one and the scattered one.
2. For which of the three would you accept a correction from two controls?
3. A fourth laboratory uses a standard whose bottle says 0.1000 mol/L, while the true value is 0.0950 mol/L. Is it shifted or tilted? Are its results too high or too low?
:::

::: figure fig:qua-check-who {fig=a1-14-check-who-is-who width=1}
For the check. What was found against what was there. The diagonal is the truth. The numbers are invented.
:::
