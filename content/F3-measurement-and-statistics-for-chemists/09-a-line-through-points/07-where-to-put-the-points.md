---
title: Where to put the points
---

A plastic syringe has marks from 1 to 10 mL. You fill it to a mark, press the water into a cup on a scale, and read the mass. Mass against mark is a line, and its slope tells you how true the marks are. From the first readings you know that a mass scatters by 0.058 g. You have time for ten fillings. Which marks do you take?

This is the question that you answered in *Predict*. Look at what you wrote.

## Ten readings, four plans {#sec:fit-four-plans}

You do not need to measure to find out. The formula $u_B = u/\sqrt{S_{xx}}$ has only the scatter and the places in it. So you can work it out before the first drop falls (@fig:fit-where-to-put-ten).

::: figure fig:fit-where-to-put-ten {fig=f3-09-where-to-put-ten width=1}
Four plans for ten fillings, each good to 0.058 g. The bars show the uncertainty of the slope that each plan will give. Computed with @eq:fit-slope-error.
:::

::: example ex:fit-where (Spread or at the ends?)
**Spread evenly.** One filling at each mark from 1 to 10. The mean is 5.5, and the squares of the distances are $2(0.5^2 + 1.5^2 + 2.5^2 + 3.5^2 + 4.5^2) = 82.5$ mL². So $u_B = 0.058/\sqrt{82.5} = 0.0064$ g/mL.

**Half at each end.** Five fillings at 1 mL and five at 10 mL. Each is 4.5 from the mean, so $S_{xx} = 10 \times 4.5^2 = 202.5$ mL² and $u_B = 0.058/\sqrt{202.5} = 0.0041$ g/mL.

The ends win by a factor $\sqrt{202.5/82.5} = 1.57$. To get this from the first plan you would have to take about 25 fillings in place of 10, because $u_B$ falls only with the root of their number.
:::

And the worst plan is the comfortable one, with all points in the middle of the range. It gives a slope that is more than twice as bad as the first plan, for the same work.

So the ends are the best places for a slope. Is the question settled?

## What the ends hide {#sec:fit-ends-hide}

The question in *Predict* had a condition: *you are sure that it is a line*. How would you know? With five points at 1 mL and five at 10 mL the best line goes through the two means, whatever is in between. The residuals show the scatter at both ends and nothing else. @fig:fit-ends-hide-a-curve has a curve that nobody would see.

::: figure fig:fit-ends-hide-a-curve {fig=f3-09-ends-hide-a-curve width=1}
Five made-up readings at $x = 10$ and five at $x = 20$. They come from the curve $y = x^2$, the dashed line on the right. In the middle the line is wrong by 25.
:::

The third plan of @fig:fit-where-to-put-ten is a way out. Put four at each end and two in the middle. The slope costs little: 0.0046 in place of 0.0041. For this price you get a test. If the thing is a line, the mean of the two in the middle must lie on it.

How good is this test? The mean of two readings is known to $0.058/\sqrt{2} = 0.041$ g, and the line from the eight others is known at the middle to $0.058/\sqrt{8} = 0.021$ g. Together this is 0.046 g. A bend of 0.1 g would show, and a bend of 0.03 g would not (@fig:fit-two-in-the-middle).

::: figure fig:fit-two-in-the-middle {fig=f3-09-two-in-the-middle width=1}
The mass minus the line through the two ends, for two made-up bends, drawn without scatter. The band reaches 0.046 g to each side, the uncertainty of the test in the middle. A mean that lies inside it does not speak against the line.
:::

Which plan is right depends on what you know.

- You know nothing about the shape: spread the points evenly, and look at the residuals.
- You expect a line but have not tested it: most points at the ends, some in the middle.
- Many others have tested the line in your range: go to the ends.

In all cases, take the points in a mixed order, not from small to large. Then a slow drift becomes scatter and does not look like a slope (@sec:the-order-of-the-work).

And the range itself? Make it as wide as you can, but stay where the line holds and where your unknown will lie. A calibration from 0 to 100 is a poor one for an unknown at 2.

## Unequal votes {#sec:fit-unequal-votes}

One problem is left over from the clock. Its long times scatter more than its short ones. The two runs of the smallest amount differ by 5 s and those of the largest by 33 s. But least squares gave each point the same say, and the last point stands far out on the lever. The least sure point had the largest vote.

The cure is to measure each residual by its own uncertainty $u_i$. A residual of 10 s is much for a point that is good to 5 s, and little for one that is good to 30 s. So we divide each residual by the $u_i$ of its point, and then square and add:
$$ \sum \left(\frac{d_i}{u_i}\right)^2 = \sum w_i\,d_i^2, \qquad w_i = \frac{1}{u_i^2}. $$ {#eq:fit-weights}
The number $w_i$ is the [weight]{.idx} of the point. The line with the smallest sum is the weighted best line. A point with three times the uncertainty has one ninth of the weight. @fig:fit-unequal-votes shows what this does.

::: figure fig:fit-unequal-votes {fig=f3-09-unequal-votes width=1 interactive=unequal-votes}
The five points of the clock. Left: all points have the same bar, 10 s to each side. Right: the last bar is three times as long, so the point has a ninth of the weight, and the line follows the other four. Dashed: the line of the left graph. The lengths of the bars are chosen for this picture.
:::

Nothing new has to be derived. In each sum of @der:fit-line every point brings its $w_i$ with it: the mean of the $x$ becomes $\sum w_i x_i/\sum w_i$, and in the same way for $\bar{y}$, $S_{xx}$ and $S_{xy}$. If all weights are equal, they cancel, and you get the old line back.

What are the right weights for the clock? The pairs of runs suggest that a time scatters by a fixed share of itself: the difference of two runs is between 5 and 14 percent of their mean. If each mean is good to 5 percent, the last point has 11 s and the first 2.3 s. The best line then is
$$ B = \qty{1.57}{} \pm \qty{0.07}{}\ \mathrm{s/mg}, \qquad A = -18 \pm 4\ \mathrm{s}. $$
With equal votes we had $1.44 \pm 0.09$ and $-7 \pm 9$.

The slope has moved by more than one of its uncertainties. And look at the constant. With equal votes it agreed with zero. Now, if the 5 percent are right, it is four uncertainties away from zero. The short times are sure enough to say that a line through them does not start at zero. So either the clock has a bow, or the zero of the amount is not where we think. This is the bow that we could not decide on in @sec:fit-clock-residuals, and the weights make the question sharper. They do not answer it. For that somebody would have to run the clock with less than 40 mg.

Weights are a strong tool, and they can be misused. Take them from repeated readings, or from what you know about the instrument, and fix them before you look at the line. Someone who gives a small weight to each point that lies badly can have any line.

::: check chk:where-to-put-the-points
1. You have six readings between 0 and 10, each with the scatter $u$. Find $u_B$ for even spacing (0, 2, 4, 6, 8, 10) and for three at each end.
2. A colleague calibrates with standards at 1, 2, 3, 4, 5 and 100 mg/L. Where are the votes? What happens if the standard at 100 is wrong by 3 percent?
3. Two points are good to 1 s and one is good to 2 s. What are their weights, if the first two have the weight 1?
4. Which of the plans in @fig:fit-where-to-put-ten can show you a drift of the scale, and what else must you do for it?
:::

You can now find a line, doubt it, use it and plan it. The next section collects the mistakes that nearly everybody makes on the way.
