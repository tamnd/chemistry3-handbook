---
title: A Ruler You Make Yourself
---

A ruler from a shop has its marks already. An instrument has none. It says 0.231, and if you ask it "0.231 of what?", it has no answer. So you show it some glasses in which you know the amount, and you write down what it says to each. From then on you can read the marks between.

## Five glasses and one with nothing {#sec:cal-five-and-blank}

This chapter has one example that goes all the way through. It is a yellow dye in water, read in a cell of 1 cm. The numbers are invented, but they are of the size that a good school or student instrument gives.

You dissolve a weighed amount of the pure dye and thin it to five glasses with 2, 4, 6, 8 and 10 mg/L. These are the *standards*. Then you make a sixth glass with everything that the others have, the same water, the same drops of buffer, and with no dye. This is the *blank*. You read all six (@fig:cal-five-standards):

| $c$ in mg/L | 0 | 2 | 4 | 6 | 8 | 10 |
| --- | --: | --: | --: | --: | --: | --: |
| $A$ | 0.001 | 0.102 | 0.199 | 0.302 | 0.401 | 0.501 |

::: figure fig:cal-five-standards {fig=a1-11-five-standards-and-a-blank width=1}
The six glasses of the calibration and the sample. The sample belongs between the standards and not at their end.
:::

@fig:cal-three-views shows why this can work at all: each molecule of dye takes away its share of the light, whoever its neighbours are. That is a promise about molecules, and the six glasses are the test of it.

::: figure fig:cal-three-views {fig=a1-11-three-views-standards width=1}
The same thing in three views. More dye makes the glass darker, more molecules stand in the way of the light, and the number goes up in equal steps.
:::

::: definition def:cal-calibration-line (Calibration line) {lean="none: a definition of a word, with nothing to prove"}
A **calibration line** is the line, or the curve, that gives the signal of an instrument for each concentration of one substance. It is found from standards, that is, from samples whose concentration is known. For a straight one,
$$ A = A_0 + B\,c . $$ {#eq:cal-line}
The *slope* $B$ says how much signal one unit of concentration gives. The constant $A_0$ is the signal of a sample with nothing in it.
:::

The best line through the six points has $B = 0.0500$ L/mg and $A_0 = 0.0010$, and the points scatter around it with $s = 0.0012$. A sample with $A = 0.231$ has
$$ c = \frac{\qty{0.231}{} - \qty{0.001}{}}{\qty{0.0500}{}\ \mathrm{L/mg}} = \qty{4.60}{}\ \mathrm{mg/L} . $$

Does the blank deserve a place in the table? It is tempting to say "no dye, no signal" and to nail the line to zero. But the glass with nothing is a glass like the others. Its cell has a scratch, its buffer has a faint colour, and its reading scatters too. So the blank is a *point* of the calibration and not a law. If somebody forces the line through zero when the empty glass reads 0.020, the low samples pay for it. One of the problems shows how much (@exr:cal-find-the-lie).

## In which order? {#sec:cal-order}

You have six glasses on the table. It is natural to read them from the thin one to the strong one. It also keeps the cell clean. And it is a trap.

Suppose that the lamp of the instrument gets warm, and each reading comes out 0.002 higher than the one before. We take six perfect glasses, with no other error at all. Read in the order 0, 2, 4, 6, 8, 10, they give the points of a line with the slope 0.051. The line is 2 percent too steep, and *no point lies off it*. The drift and the dye went up together, and nobody can tell them apart.

Read the same glasses in the order 6, 0, 10, 4, 2, 8. Now the slope is 0.0501, which is wrong by only 0.3 percent. The points scatter with 0.0041, more than three times as much as the 0.0012 of our real set. This is good news. The drift can no longer pretend to be dye. It shows itself as a mess, and a mess makes you ask (@fig:cal-order).

::: figure fig:cal-order {fig=a1-11-order-by-chance width=1}
A drift of 0.002 for each reading. Left, the glasses were read in the order of their strength. Right, in a mixed order. Above the line, below what is left of each point. Computed.
:::

The institute whose data you will meet in the next section says the same about its own experiment. The loads were put on in rising order, and so it is hard to see whether there was a drift [@nistloadcell2012]. Mix the order. Draw it with a die or with cards, and not by feeling. And after the last glass, read the first one again.

## One bottle or a staircase {#sec:cal-dilution}

There are two ways to make the five glasses. In the first way each glass gets its own portion from one strong stock solution. In the second way you walk down a staircase: half of the first glass becomes the second, half of the second becomes the third. @fig:cal-dilution shows both.

::: figure fig:cal-dilution {fig=a1-11-one-big-dilution-or-many width=1}
Two ways to thin a stock solution. An error at the red step reaches one glass on the left and all glasses below it on the right.
:::

On the staircase each step has its own small error, and each glass inherits the errors of all steps above it. If one step is good to 0.5 percent, the fifth glass is good to $\sqrt{5} \times 0.5 = 1.1$ percent. With one portion for each glass, every glass has 0.5 percent. So take portions from one stock when you can. Use the staircase when you must go down by a factor of 1000, because nobody can take a thousandth of a glass with a good pipette in one step.

One error is the same in both ways, and it is the worst one. If the stock itself is 3 percent too strong, all glasses are 3 percent too strong. The points still lie on a perfect line, and nothing on the sheet of paper gives you a hint. There is only one help against it: a second stock, weighed on another day or by another person, and one glass of it among the others. If this glass does not lie on the line, one of the two stocks is wrong.

::: check chk:cal-drift
1. A drift makes each reading 0.002 *lower* than the one before. The glasses are read from thin to strong. Is the slope too large or too small? And if they are read from strong to thin?
2. A friend pipettes the 6 mg/L glass badly. What does it do to the line, and can you see it?
3. The balance shows all masses 1 percent too high. Can you see this in the points?
:::

## Where to put the glasses {#sec:cal-where}

Volume F3 gave the uncertainty of a value read back (F3, @sec:fit-read-back). With the letters of this chapter it is
$$ u(c) = \frac{s}{B}\sqrt{\frac{1}{M} + \frac{1}{N} + \frac{(c - \bar{c})^2}{S_{cc}}} . $$ {#eq:cal-read-back}
Here $N$ is the number of points on the line, $M$ is the number of readings of the sample, $\bar{c}$ is the mean concentration of the standards and $S_{cc} = \sum_i (c_i - \bar{c})^2$ says how far they are spread. You choose three of these before you make the first glass, and @fig:cal-place shows what your choice does.

::: figure fig:cal-place {fig=a1-11-place-the-points interactive=place-the-points width=1}
Six glasses between a lowest and a highest one, and the band in which a sample is read back. The scatter is ten times as large as in the example, so that you can see it. In print you see two plans. In the web edition you move the ends and the sample.
:::

Three things come out of it.

- *The sample belongs between the standards.* At 4.60 mg/L, read once, $u(c) = 0.026$ mg/L. At 10 mg/L it is 0.030, and at 20 mg/L, twice as far as the last glass, it is 0.050.
- *A wide range holds the line better than a narrow one.* The spread $S_{cc}$ stands under the line.
- *The formula trusts you.* It believes that the line goes on being a line. This is why reaching beyond the last glass is much worse than 0.050 sounds. If the real curve bends after 10 mg/L, the formula knows nothing about it (@fig:cal-bracket).

::: figure fig:cal-bracket {fig=a1-11-bracket-not-reach width=1}
Two samples on one line. The one between the glasses is safe. For the other one nobody has tested the line, and here the real curve has left it. Computed.
:::

What do you do with a sample that is too strong? You thin it, with a factor that you know, until it lies between the glasses. Then you multiply the result by the factor.

How many glasses? For a new method the guide for medicines asks for at least five concentrations across the range [@fdaq2r22024]. If the line is straight, two would do for the slope, but two points always lie on a line. All glasses beyond two have one job: they give the line a chance to fail. So spread them evenly while you still ask whether it is a line. When you know that it is one, put more of them at the ends (F3, @sec:fit-ends-hide).

::: check chk:cal-plans
@fig:cal-check-plans shows three plans for the same work. The sample will have about 6 mg/L, and nobody knows yet whether the line is straight.

1. Which plan would you take, and what is wrong with the other two?
2. In which plan would you never notice a bend?
3. What would you add to the best plan if you had time for two more readings?
:::

::: figure fig:cal-check-plans {fig=a1-11-check-plan-the-points width=1}
For the check. Three plans with six readings each. The grey bar is where the sample is expected.
:::

You have a ruler now. Is it straight?
