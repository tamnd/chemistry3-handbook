---
title: A typical distance
---

Take a small case first, so that you can do all of it by hand. The first round at spots 1 to 5 of bar 5 gave 0.069, 0.071, 0.068, 0.071 and 0.066 percent. In this section we call them the first five results of bar 5. Their sum is 0.345, so their mean is 0.069 percent. We write $x_1, x_2, \dots, x_N$ for $N$ readings and $\bar{x}$ for their mean:
$$ \bar{x} = \frac{x_1 + x_2 + \dots + x_N}{N}. $$ {#eq:sca-mean}
Many books write $n$ for the number of readings. In chemistry $n$ is the amount of substance, so this book takes $N$.

## The mean is a balance point {#sec:sca-balance-point}

Put five equal weights on a light ruler, one at each reading. Where must the knife edge stand, so that the ruler does not tip? At the mean, as in @fig:sca-balance-point. A weight far out pulls more than a weight close by, and at the mean the pulls to the left and to the right are equal.

::: figure fig:sca-balance-point {fig=f3-03-balance-point width=1 interactive=balance-point}
The mean as a balance point. Top: the first five results of bar 5 [@youden1984, Table 6]. Bottom: suppose that one 0.071 had been misread as 0.081. The mean moves by one fifth of the 0.010, to 0.071 percent. Numbers in percent.
:::

The lower ruler shows how much one reading can do. A shift of 0.010 percent in one of five readings moves the mean by a fifth of it. With 100 readings it is a hundredth. The lone 0.082 of the rod is 0.014 percent away from the others' mean, and it lifts the mean of the 100 by only 0.00014 percent.

## Distances with a sign do not help {#sec:sca-distances}

Now for the width. How far is a reading from the mean? For the five the distances are 0, $+0.002$, $-0.001$, $+0.002$ and $-0.003$ percent, as in @fig:sca-distances. You could take their mean and call it the typical distance. Try it: the sum is zero.

::: figure fig:sca-distances {fig=f3-03-distances width=0.8}
Five results of bar 5 and their distances from the mean, in percent. The arrows to the right have the lengths 2 and 2, those to the left 1 and 3, in thousandths. Data: [@youden1984, Table 6].
:::

That is no accident of these five. It is what the balance point means: each list of numbers has the sum of the distances
$$ \sum_{i=1}^{N} (x_i - \bar{x}) = \sum_{i=1}^{N} x_i - N\,\bar{x} = 0. $$ {#eq:sca-sum-of-distances}
The sign has to go. You could drop it, and then the mean distance of the five is 0.0016 percent. That is a fair measure of width, and some people use it. Chemists take another way. They square each distance, which also removes the sign, take a mean of the squares, and draw the root at the end. Why the detour? Because squares add when scatters come together, and plain distances do not. Two sections further on, this will tell us how many readings to take. For now, take the squares on trust and see where they lead.

@fig:sca-squares-of-distances draws the detour. Count in thousandths of a percent, so that the numbers are small. The areas are 0, 4, 1, 4 and 9, together 18. Share them out, and look for the square with the mean area. Its side is a distance again: 2.12 thousandths of a percent.

::: figure fig:sca-squares-of-distances {fig=f3-03-squares-of-distances width=1}
From squares back to a distance. The side of each square is the distance of one result from the mean, in thousandths of a percent. The five areas add to 18. The last square has one fourth of that, and its side is the standard deviation $s$.
:::

But look at the picture again. There are five results, and the 18 is divided by 4. Is that a mistake? It is on purpose, and the reason comes in a moment. First the definition.

::: definition def:sca-standard-deviation (Standard deviation) {lean="none: a definition, with nothing to prove"}
Take $N$ readings of the same kind, at least two, with the mean $\bar{x}$. Their **standard deviation** is
$$ s = \sqrt{\frac{\sum_{i=1}^{N} (x_i - \bar{x})^2}{N - 1}}. $$ {#eq:sca-standard-deviation}
It has the unit of the readings. It says how far one more reading of the same kind lies from the mean, as a typical distance.
:::

The number under the root, $s^2$, is called the [variance]{.idx}. The definition is the one of the guide to uncertainty that laboratories share [@jcgm2008, clause 4.2.2].

::: example ex:sca-five-by-hand (Five results by hand)
How wide do the first five results of bar 5 scatter?

The mean is
$$ \bar{x} = \frac{\qty{0.069}{%} + \qty{0.071}{%} + \qty{0.068}{%} + \qty{0.071}{%} + \qty{0.066}{%}}{5} = \qty{0.0690}{%}. $$
The squares of the distances are 0, 4, 1, 4 and 9, in units of $(0.001\ \%)^2$, and their sum is 18. So
$$ s = \sqrt{\frac{18}{4}} \times \qty{0.001}{%} = \qty{0.00212}{%}. $$
Does it make sense? The five distances are 0, 1, 2, 2 and 3 thousandths. A typical one of 2.1 is neither the smallest nor the largest. If your $s$ comes out larger than the largest distance, compute it again. For five readings it can never be more than 1.12 times as large, and for two 1.41 times.
:::

## Why divide by one less {#sec:sca-one-less}

If you want the mean of five squares, you divide by five. So why four? The reason is that we do not know the true mean. We have only the mean of our own sample, and it lies a little too close to its own readings.

@fig:sca-sample-mean-is-too-near shows it with the five results. Measure the distances not from 0.069 but from some other value $a$, and add the squares. The sum is smallest when $a$ is the mean of the five. For every other value it is larger. The best guess of the true value that we have is the mean of all 100 results, 0.0678 percent. From there the sum is 25.7 and not 18.

::: figure fig:sca-sample-mean-is-too-near {fig=f3-03-sample-mean-is-too-near width=0.8}
Every sample lies closest to its own mean. The curve is the sum of the five squared distances from a value $a$, in units of $(0.001\ \%)^2$. The dots are the five results. Data: [@youden1984, Table 6].
:::

So the sum of squares about the own mean is too small on the average. Dividing by a smaller number makes up for it. But is $N - 1$ the right amount? To test that, we need a case where the true answer is known. So let us build a world so small that we can write down all that can happen.

::: derivation der:sca-n-minus-one (A world with two values)
In this world each reading is 0 or 1, and both are equally likely. The true mean is $\frac{1}{2}$. Each reading is $\frac{1}{2}$ away from it, so the true mean square of the distance is $\frac{1}{4}$. Now take samples of two readings, and forget that you know the truth. @fig:sca-two-value-world shows all of it.

1. There are four samples, 00, 01, 10 and 11, and all are equally likely.
2. Their own means are 0, $\frac{1}{2}$, $\frac{1}{2}$ and 1.
3. In 00 and 11 both readings lie on their own mean, so the sum of the squares is 0. In 01 and 10 each reading is $\frac{1}{2}$ away, so the sum is $\frac{1}{4} + \frac{1}{4} = \frac{1}{2}$.
4. Divide each sum by $N = 2$, and take the average over the four samples: $\frac{1}{4}\left(0 + \frac{1}{4} + \frac{1}{4} + 0\right) = \frac{1}{8}$. This is half of the true $\frac{1}{4}$.
5. Divide by $N - 1 = 1$ instead: $\frac{1}{4}\left(0 + \frac{1}{2} + \frac{1}{2} + 0\right) = \frac{1}{4}$. This is right.
:::

::: lean der:sca-n-minus-one
**A computer checked this.** Lean checked more than this small world. Take two readings or more, all with the same true mean and the same standard deviation $\sigma$, and let no two of them depend on each other. Then the sum of the squares, divided by $N - 1$, is $\sigma^2$ on the average. The form of the scatter does not matter. Lean cannot see whether your own readings depend on each other.
:::

::: figure fig:sca-two-value-world {fig=f3-03-two-value-world width=1}
All four samples of two in the world of 0 and 1. The true mean square is one quarter. Only the last column finds it, on the average.
:::

Look at the sample 00. It says that nothing scatters at all, and in this world it turns up one time in four. A single small sample can be far off, whatever you divide by. The promise of $N - 1$ holds only on the average over many samples, and it holds for $s^2$.

A small world is an example and not a proof. The result is true for each number $N$ and each kind of scatter, as long as one reading does not know of the other. A problem at the end of the chapter does the same in the next larger world. The thought behind the general proof is short. The $N$ distances add to zero, by @eq:sca-sum-of-distances. When you know $N - 1$ of them, you know the last one too (@fig:sca-last-distance). So only $N - 1$ of them bring something new, and one reading has been spent on finding the mean.

::: figure fig:sca-last-distance {fig=f3-03-last-distance width=0.8}
The five distances of @fig:sca-distances, one after the other. The first four can be anything. The fifth has to close the way back to zero. Data: [@youden1984, Table 6].
:::

This also says what you can learn from a single reading. With $N = 1$ the formula asks for 0 divided by 0, and it gives no answer. One reading tells you nothing about its own scatter.

A spreadsheet has both versions. In LibreOffice Calc and in Excel, `STDEV.S` divides by $N - 1$ and `STDEV.P` by $N$. For readings take `STDEV.S`. And keep two things apart: $s$ is what you compute from your sample. The value that endless readings would give has its own letter in many books, $\sigma$, and nobody ever sees it.

## All one hundred {#sec:sca-all-one-hundred}

::: example ex:sca-magnesium (The scatter of the rod)
Nobody adds 100 squares by hand. A spreadsheet gives, for the 100 results of the rod, the sum of the results as \qty{6.776}{%} and the sum of the squared distances as 912.24 in units of $(0.001\ \%)^2$. So
$$ \bar{x} = \frac{\qty{6.776}{%}}{100} = \qty{0.06776}{%}, \qquad s = \sqrt{\frac{\qty{912.24}{}}{99}} \times \qty{0.001}{%} = \qty{0.00304}{%}. $$
What does the 0.003 tell you? Go one $s$ to each side of the mean: from 0.0647 to 0.0708 percent. The results 0.065 to 0.070 lie inside, and there are 74 of them. Go two $s$ to each side, from 0.0617 to 0.0738 percent, and 97 results are inside. Outside are only 0.075, 0.076 and 0.082.
:::

About three quarters within one $s$ and nearly all within two: that is what "typical distance" means here. It is not the largest distance. A reading that is one and a half $s$ away from the mean is nothing unusual. @fig:sca-three-views puts one result back into its crowd.

::: figure fig:sca-three-views {fig=f3-03-three-views-scatter width=1}
One result in three views. (a) A spot on the metal and the number that the analysis gave. (b) The crowd of the 100 results; each dot is a reading and not a particle. (c) The result, the mean and the standard deviation as numbers, and as a line. The red-brown dot is the same result in all three. The piece of metal is a drawing.
:::

The five results had $s = 0.0021$ percent, and the hundred have 0.0030. Same rod, same chemist, same method. So $s$ scatters too, and @sec:sca-one-less warned us of that. How far to trust an $s$ from a few readings is a question of its own, and @sec:how-well-do-you-know-s takes it up.

::: pitfall pit:sca-s-is-not-the-error (What $s$ does not say)
A small $s$ says that the readings lie close to each other. It does not say that they lie close to the truth. If the chemist's standard was wrong by a tenth, all 100 results are wrong by a tenth, and $s$ looks as good as before. Chapter 4 is about this.
:::

::: check chk:a-typical-distance
1. Four weighings give 5.02, 5.04, 5.03 and 5.07 g. Find $\bar{x}$ and $s$.
2. Each reading of a list gets 10 mg added. What happens to $\bar{x}$, and what happens to $s$?
3. All readings are changed from grams to milligrams. What happens to $s$?
4. Somebody finds $s = 0.05$ mL for readings that lie between 10.01 and 10.05 mL. Can that be right?
:::

One question is still open. About three quarters of the results lay within one $s$. Is that a law, or is it a feature of this rod?
