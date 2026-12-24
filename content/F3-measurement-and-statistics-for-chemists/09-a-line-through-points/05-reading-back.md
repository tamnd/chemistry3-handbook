---
title: Reading back
---

Up to now we knew the $x$ and read the $y$. For the label of C05 we need the way back. The instrument gave the ratio 0.9918, and we ask for the fraction that belongs to it.

Chemists do this every day. Most instruments do not count particles. They give a voltage, a colour, a mass or a time, and something must turn this signal into an amount. So you take a few samples whose amounts you know. They are called standards. You read them, you find the line, and then you read the unknown (@fig:fit-three-views-line). The whole work is called a [calibration]{.idx}, and volume P2 did one with a phone and blue glasses (@sec:sol-known-glasses).

::: figure fig:fit-three-views-line {fig=f3-09-three-views-line width=1}
A calibration in three views. The glasses get darker, because the same volume holds more particles of dye. Four known glasses give four points, and the points give the two numbers $A$ and $B$. The numbers of particles are for the drawing only; a real glass has far more.
:::

## Across and down {#sec:fit-across}

First the line. We have five means and five fractions, and the residuals have passed the test of the last section.

::: example ex:fit-sulfur-dioxide (The label of C05)
**The line.** For the five standards $\bar{x} = 49.998$ and $S_{xx} = 260.1$, both in micromoles per mole, and
$$ y = \qty{-0.0068}{} + \qty{0.020165}{}\,x, \qquad u = \qty{0.00072}{}. $$

**Across.** The mean of 21 readings of C05 is $y_0 = 0.99179$. Go from this height across to the line (@fig:fit-sulfur-dioxide-line).

**Down.** Solve the line for $x$:
$$ x_0 = \frac{y_0 - A}{B} = \frac{\qty{0.99179}{} + \qty{0.0068}{}}{\qty{0.020165}{}} = \qty{49.52}{}. $$
C05 holds 49.52 µmol of sulfur dioxide in a mole of gas.

**Does it make sense?** The ratio of C05 is a little below that of S113, which has 50.18. The answer is a little below 50.18 too.
:::

::: figure fig:fit-sulfur-dioxide-line {fig=f3-09-sulfur-dioxide-line width=0.9}
The five gas standards, their best line, and the way back for C05. Data: [@possolo2015, example E18].
:::

The three people of the opening had 49.54, 49.54 and now 49.52. Is this a difference? You can say so only if you know how good 49.52 is.

## Two pieces of doubt {#sec:fit-two-doubts}

Two things could be wrong. The reading of C05 scatters, so you start at a wrong height. And the line itself is not known exactly, so you come down at a wrong place. In @fig:fit-read-back each of the two is a band.

::: figure fig:fit-read-back {fig=f3-09-read-back width=0.9}
The crossing point of the last figure, much enlarged. Each band reaches one uncertainty to both sides. The dashed lines show both doubts together. Data: [@possolo2015, example E18].
:::

::: derivation der:fit-read-back (The uncertainty of a value read back)
1. The line goes through the mean point, so $y_0 = \bar{y} + B(x_0 - \bar{x})$. Solve for $x_0$:
$$ x_0 = \bar{x} + \frac{y_0 - \bar{y}}{B}. $$
2. Three measured numbers stand on the right. An error of $y_0$ reaches $x_0$ divided by $B$. So the reading brings the piece $u(y_0)/B$.
3. The mean $\bar{y}$ has the uncertainty $u/\sqrt{N}$, and it brings $u/(B\sqrt{N})$.
4. If the slope is too large by one part in a hundred, the distance $x_0 - \bar{x}$ comes out too small by one part in a hundred. So the slope brings the piece $(x_0 - \bar{x})\,u_B/B$, and by @eq:fit-slope-error this is $\dfrac{u}{B}\cdot\dfrac{x_0 - \bar{x}}{\sqrt{S_{xx}}}$.
5. The reading of the unknown knows nothing of the standards, and the errors of $\bar{y}$ and $B$ are separate, as we saw for the constant. So the squares add.
:::

If the unknown is read $M$ times, and each reading is as good as one point of the line, then $u(y_0) = u/\sqrt{M}$, and
$$ u(x_0) = \frac{u}{B}\sqrt{\frac{1}{M} + \frac{1}{N} + \frac{(x_0 - \bar{x})^2}{S_{xx}}}. $$ {#eq:fit-read-back}
With $M = 1$ this is the formula that volume P2 used for its blue glass (@eq:sol-read-back).

::: lean der:fit-read-back
**A computer checked this.** Lean checked how small errors of $y_0$, $\bar{y}$ and $B$ move $x_0$, and that the squares of their pieces add up to @eq:fit-read-back. These things went in as they are: the $x$ of the standards have no error, each reading has the same uncertainty $u$, and no two readings depend on each other. The formula is for small errors. If the slope itself is hardly known, it is too kind, and the statement says nothing about that case.
:::

For C05 we take the pieces one by one, because its 21 readings have their own scatter, 0.0015.

- *The reading.* $u(y_0) = 0.0015/\sqrt{21} = 0.00033$, and divided by $B$ it is 0.016 µmol/mol.
- *The line.* C05 lies only 0.48 from the mean of the standards, so the last term is next to nothing. What stays is $0.00072/(0.020165\sqrt{5}) = 0.016$ µmol/mol.

The two happen to be equal. Together they give $\sqrt{0.016^2 + 0.016^2} = 0.023$. So the result is
$$ x_0 = \qty{49.521}{} \pm \qty{0.023}{}\ \mu\mathrm{mol/mol}. $$

Now the three people can compare. The two neighbours gave 49.54, and this is less than one uncertainty away. Their number was not wrong. But they could not know how good it was, and the one with five standards can.

## The best place is the middle {#sec:fit-trumpet}

The last term in @eq:fit-read-back grows with the distance from the mean of the standards. You see what it does in @fig:fit-read-back-trumpet.

::: figure fig:fit-read-back-trumpet {fig=f3-09-read-back-trumpet width=0.9}
The uncertainty of a value read back, against its place. The numbers $u$, $B$ and $S_{xx}$ are those of the gas standards. "One reading" is a reading as good as the mean of ten runs. Computed with @eq:fit-read-back.
:::

In the middle the line brings a doubt of 0.016, at the last standards 0.027, and at 30 or 70 it is 0.047. Beyond the last standard there is a second danger, and no formula shows it. No point tells you if the line goes on straight there. The blue glasses of P2 do not: above a certain strength the line bends (@sec:sol-too-dark). So put your standards on both sides of the unknown. If the unknown is too strong, dilute it and read it again.

## One more standard, or one more reading? {#sec:fit-one-more}

You have half an hour left. Do you make more standards, or do you read the unknown again? @eq:fit-read-back answers it, and @fig:fit-more-standards-or-more-readings shows the pieces.

::: figure fig:fit-more-standards-or-more-readings {fig=f3-09-more-standards-or-more-readings width=1}
What stands under the root of @eq:fit-read-back for four plans. The standards are evenly spaced. The unknown lies at their middle, and in the last plan at the last standard. The number after each bar is the root of its length.
:::

Someone with five standards who reads the unknown once has $1 + \frac{1}{5}$ under the root. Five more standards make it $1 + \frac{1}{10}$, and the uncertainty falls by only 4 percent. Five more readings of the unknown make it $\frac{1}{6} + \frac{1}{5}$, and it falls by 45 percent. The largest piece is the one to work on. This is the rule for squares that add, and you know it from @sec:sca-squares-add.

But do not go on for ever. When an unknown in the middle has been read as often as there are standards, the two pieces are equal, and further readings help less and less. And there are errors that no reading shows.

## What the label says {#sec:fit-label}

The label of C05 says 49.52 µmol/mol, the same number as ours. But NIST gives it a range from 49.13 to 49.91, for 95 cases in 100 [@possolo2015, example E18]. This is 0.39 to each side, and two of our uncertainties are only 0.046. Did we make a mistake?

We answered a smaller question. Our 0.023 says how well the ratio of that week was read back on that line. A label must hold for years. Gas in a cylinder changes slowly, and from experience NIST gives this a standard uncertainty of 0.19 µmol/mol. It is the largest piece by far (@fig:fit-pieces-of-the-label). No reading of that week can show it, and no formula of this chapter knows about it.

::: figure fig:fit-pieces-of-the-label {fig=f3-09-pieces-of-the-label width=1}
The pieces of doubt of C05, each as one standard uncertainty. The squares add, so the two small pieces are nearly lost beside the large one. The piece of the shelf: [@possolo2015, example E18].
:::

So the third person writes 49.52 on the label, and most of the $\pm 0.40$ beside it comes from the shelf and not from the line.

::: check chk:reading-back
1. The line of a colour meter is $y = 0.02 + 0.10\,x$, with $x$ in mg/L. An unknown gives $y_0 = 0.42$ with $u(y_0) = 0.005$. Find $x_0$ and the piece of its uncertainty that comes from the reading.
2. Five standards stand at 2, 4, 6, 8 and 10 mg/L, with $u = 0.01$ and $B = 0.05$ L/mg. Find $u(x_0)$ for one reading of an unknown at 6 mg/L, and at 12 mg/L. What else speaks against the second one?
3. You read the unknown a hundred times. Which piece of the doubt stays?
4. Your unknown gives a higher signal than your highest standard. What do you do?
:::

Many people would have asked for another number first. The spreadsheet writes it beside the line without being asked: $r^2$.
