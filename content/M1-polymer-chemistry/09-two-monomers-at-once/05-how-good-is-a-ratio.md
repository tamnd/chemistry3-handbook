---
title: How Good Is a Ratio?
---

Two numbers foretell the first chains, the drift and the order. That is much for two numbers. So it is fair to ask how well we know them.

## An error as large as the number {#sec:cop-large-error}

In 2020 five chemists in Ottawa joined methyl methacrylate with a styrene that has five fluorine atoms on its ring, pentafluorostyrene [@peltekoff2020]. (We did not open a hazard record of this one either. It belongs into trained hands.) They wanted a thin layer that does not conduct, for transistors. On the way they measured seven mixtures and printed the ratios:

$$ r_1 = \qty{3.50}{} \pm \qty{0.70}{} , \qquad r_2 = \qty{0.20}{} \pm \qty{0.21}{} . $$

Look at the second one. The error is as large as the number. What do you do with such a number? You could leave out the error and compute with 0.20. Many people do. Or you carry the error along.

::: example ex:cop-error (From an error to a band)
Take a mixture with 0.10 of the fluorostyrene. With 3.50 and 0.20 the first chains have
$$ F_1 = \frac{\qty{3.50}{} \times \qty{0.01}{} + \qty{0.09}{}}{\qty{3.50}{} \times \qty{0.01}{} + \qty{0.18}{} + \qty{0.20}{} \times \qty{0.81}{}} = \frac{\qty{0.125}{}}{\qty{0.377}{}} = \qty{0.33}{} . $$

*Now let* $r_2$ *move inside its error,* from 0 to 0.41. The last term below goes from 0 to 0.332. So $F_1$ goes from 0.58 down to 0.23.

*And let* $r_1$ *move too,* from 2.80 to 4.20. Then the ends are 0.22 and 0.60.

One third, says the pair without its errors. Somewhere between a fifth and three fifths, says the pair with them.
:::

::: figure fig:cop-error-band {fig=m1-09-error-becomes-a-band width=1}
The curve of the printed pair, and the band of all pairs inside the two errors. If $r_2$ were 0, the band would begin at 0.5: an end that never takes its own kind builds at most in turn.
:::

Draw it for all mixtures, and the error becomes a band (@fig:cop-error-band). On the right the band is thin. There is hardly any methyl methacrylate, so its ratio is not asked. On the left it is wide. So the question "how good is this pair?" has no single answer. It depends on *where* you use it.

Keep this pair in mind. In @sec:cop-data-lab you get the seven points themselves, and you can ask them.

## Does warmth change it? {#sec:cop-warmth}

::: figure fig:cop-three-temperatures {fig=m1-09-three-temperatures width=1}
Styrene and methyl methacrylate at three temperatures. To see anything at all, we have drawn the *difference* between chain and mixture. Computed from the ratios of the paper.
:::

Both steps of an end get faster with heat, and mostly by nearly the same factor. A ratio is a quotient, so the factor drops out for the most part. At 70, 80 and 90 °C the paper of 2026 gives 0.33 and 0.39, 0.44 and 0.44, 0.49 and 0.42 [@wakiuchi2026]. From half and half come chains with 0.49, 0.50 and 0.51 of styrene. For the maker this is the same plastic.

The authors also ask how much their numbers move when the raw data are shaken a little. At 70 °C the first ratio then lies between 0.32 and 0.41 in nine of ten trials. So the step from 0.33 to 0.44 is larger than the scatter, but not by much. And older work at 90 °C has 0.55 and 0.58, they write. A second digit after the point is often a wish.

## A line that bends the errors {#sec:cop-bent-errors}

How does one get two ratios from a handful of points? Before there were computers, one looked for a straight line. Fineman and Ross proposed one in 1950 [@finemanross1950]. Write $x$ for the quotient in the mixture and $y$ for the quotient in the chain. Then @eq:cop-quotient can be turned into

$$ \frac{x (y - 1)}{y} = r_1 \frac{x^2}{y} - r_2 . $$ {#eq:cop-line}

Call the left side $G$ and the fraction on the right $H$. Draw $G$ against $H$, lay a ruler through the points, and read $r_1$ from the slope and $r_2$ from the place where the line cuts the axis. It is neat, it needs no program, and generations of chemists have done it.

::: figure fig:cop-bent-errors {fig=m1-09-line-that-bends-errors width=1}
The seven points of 2020 on the straight line of 1950. Six sit in a corner. The seventh has a share of 0.99 in the chain. If this share is wrong by 0.01, the point can be anywhere on the bar.
:::

Now look at our seven points in this drawing (@fig:cop-bent-errors). One of them has a chain with 0.99 of the fluorostyrene. What is $y$ for it? It is $0.99/0.01 = 99$. If the true share is 0.98, then $y = 49$. A tiny error in the share, a factor of two in $y$. And because this point sits far away from the others, it holds the ruler.

We tried it. With 0.99 the line gives $r_1 = 5.4$. With 0.98 it gives 2.6, and with 0.995 it gives 11. Three answers from one point that moves by a hair.

The points are not to blame. The *drawing* is. It takes good points with small, equal errors, and stretches the errors of some of them beyond all measure. The curve in the square does not do this, because its axes are what was measured. So today one fits the curve. Tidwell and Mortimer proposed this in 1965 [@tidwellmortimer1965]. In Volume F3 the same warning stands at every line that was made straight by force.

## Are they different? {#sec:cop-are-they-different}

Two laboratories, two pairs of numbers. When do they disagree? You know the answer from Volume F3: only when the gap is larger than the doubt (@law:two-gap).

::: check chk:cop-is-it-different
::: figure fig:cop-check-is-it-different {fig=m1-09-check-is-it-different width=1}
Dibutyl itaconate with two partners. Each cross is one work, and its arms are the 95 % ranges.
:::

@fig:cop-check-is-it-different shows ratios from two works for each of two pairs [@gupta2025]. (Butyl acrylate, the partner on the left, burns and irritates the skin, the eyes and the airways [@pubchem2026].)

1. Do the two works on the left disagree?
2. And the two on the right?
3. The works on the right used 70 °C and 50 °C. Would you say that the warmth explains it? Think of @fig:cop-three-temperatures.
:::

## A step that goes back {#sec:cop-step-back}

::: figure fig:cop-itaconate {fig=m1-09-itaconate-2025 width=1}
Methyl methacrylate with dibutyl itaconate. Two published pairs of ratios, put into the simple equation, give two curves.
:::

Look at the two curves for methyl methacrylate and the itaconate (@fig:cop-itaconate). At half and half one says 0.77 and the other one says 0.58. Which is right?

Here is something that looks like an explanation. An end with an itaconate can *lose* its last unit again [@gupta2025]. Its growth runs backwards a little, as in Chapter 8. If you do not count this step, the itaconate looks as if the ends did not take it, and its ratio can come out too small. What the ratio then shows is not only the choice of the end, but the choice and the loss together. (With the step in the sum, a pair has no single curve any more. The curve then depends a little on how much monomer is in the solution. Our 0.77 is from the simple equation, without it.)

Does it fit? Take butyl acrylate with the itaconate, the pair on the left of @fig:cop-check-is-it-different. A work at 50 °C did not count the step and gave the itaconate a ratio of 0.76. Another work, at 60 and 80 °C, counted it and gave 1.26. That is the right direction.

Now our two curves. The work without the step gives the itaconate 0.71. The work with the step gives it 0.38. That is the *wrong* direction. The step back should make the number larger, and it is smaller. So it does not explain this gap. The authors looked at the warmth and at the amount of monomer too, and these do not explain it either. They write only that the ratios differ, while the mixture drifts in much the same way in both works. As far as we have read, nobody has explained it yet.

And there is one more thing that every reader of a table should know. For the step back you need a constant, and there are two published ones. With one of them the authors got 0.68 and 0.68 for butyl acrylate and the itaconate. With the other one they got 0.71 and 1.36. Both fits, they write, are reasonably good. The points could not tell the two apart.

So the same points gave two pairs of numbers, and much the same drift in two laboratories gave two pairs as well. A ratio is not a property that sits in a molecule, like its mass. It is what comes out when *points* are put through a *picture*. Change the picture, and the number changes, although not one point has moved.

## What to write down {#sec:cop-what-to-write}

::: figure fig:cop-time-line {fig=m1-09-time-line-of-copolymers width=1}
Some years of the copolymer. The scale is not even.
:::

After eighty years (@fig:cop-time-line) the ratios of the same pair still differ from book to book, and in 2025 a review went through all the ways to compute them [@zapata2025]. We have only read its title. But you can make your own list now. When you see a ratio in a table, ask:

- At what temperature, and in what solvent?
- Up to which conversion? Was the mixture still the one that was written down?
- Were the points fitted in the square, or on a line that was made straight?
- Which picture was behind it: only the last unit, the last two, a step back?
- And what is the error, in *both* ratios?
