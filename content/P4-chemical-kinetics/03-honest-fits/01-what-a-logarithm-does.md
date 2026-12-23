---
title: What a logarithm does
---

The first note comes from somebody who did what most of us learn. Take what is left, $c$, take its logarithm, plot it against the time, and read the slope. For an order of one the points fall on a line, and $-k$ is its slope (@eq:fas-first-order-line).

The second note comes from somebody who fitted the curve and never took a logarithm. Same readings, same law. How can the two disagree?

::: example ex:hon-four-ways (Four ways through one sheet)
All four use run 26 at 55 °C [@daniels1921]. What is left is $c = p_0 - x$. Here $x$ is what has reacted, as the paper prints it, and $p_0$ = 331.3 mmHg is the start of the paper, so it is also the end of $x$.

- *Note 1.* A line through $\ln c$, all 16 points with the same vote: $k$ = 0.0900 ± 0.0003 per minute.
- *Note 2.* The curve $c = c_0\,\mathrm{e}^{-kt}$ through $c$ itself, no logarithm, the end taken from the paper: $k$ = 0.0914 ± 0.0002 per minute.
- *Note 3.* The curve again, but the end is a number that the fit has to find: $k$ = 0.0923 ± 0.0003 per minute, with the end at 330.2 ± 0.3 mmHg.
- *Note 4.* A line through the logarithm of the raw pressure, $\ln(P_\infty - P)$, for the 12 points from 3 to 18 minutes: $k$ = 0.0973 ± 0.0007 per minute.

Each ± is the standard uncertainty that comes out of the scatter around the fit (@eq:fit-scatter and @eq:fit-slope-error).
:::

::: figure fig:hon-four-answers {fig=p4-03-four-answers width=1}
The four constants with their bars. No bar touches another one. The grey band is where this chapter ends up for this run.
:::

One of the four you can explain already. Note 4 has the pairs of $\ce{NO2}$ in it, which the gauge counts as one molecule (@sec:rat-pair). That is a mistake in the chemistry, and no statistics will repair it. The other three have the chemistry right. Their differences come from the fit, and this section takes the first one.

## The same error, twice {#sec:hon-same-error-twice}

Think of the gauge. The authors say that they read it to about 1 mmHg (page 65). This holds at the start of the run and at the end of it, because a gauge does not know how much $\ce{N2O5}$ is left. So let each value of $c$ have an uncertainty $u$ of 1 mmHg.

At 3 minutes 258.4 mmHg are left. An error of 1 mmHg is 0.4 percent of this. At 38 minutes 11.3 mmHg are left, and the same 1 mmHg is 9 percent. And a logarithm counts in percent: when a number grows by 1 percent, its logarithm grows by 0.01, wherever you are.

::: figure fig:hon-error-through-a-log {fig=p4-03-error-through-a-log width=1}
One band, seen twice. Left, a band of 4 mmHg to each side of the curve of run 26, equally wide everywhere. Right, the same band after the logarithm. It opens like a trumpet. We drew it four times as wide as the gauge deserves, so that you can see it at the start.
:::

::: law law:hon-weight-of-a-log (The error and the weight of a logarithm) {evidence=lab:hon-one-table-three-answers lean="none: the slope of the logarithm, and the weight of F3"}
A reading $c$ has the uncertainty $u$, and $u$ is small beside $c$. Then its logarithm has the uncertainty
$$ u(\ln c) = \frac{u}{c}, $$ {#eq:hon-error-of-a-log}
and in a line of logarithms the point has earned the weight
$$ w = \frac{c^2}{u^2}. $$ {#eq:hon-weight-of-a-log}
:::

::: derivation der:hon-weight-of-a-log (Where the square comes from) {lean="none: one derivative and one definition"}
A small change $\delta$ in $c$ changes $\ln c$ by the slope of the logarithm times $\delta$, and this slope is $1/c$. So $u$ becomes $u/c$. In a fit a point with the uncertainty $u_i$ has the weight $1/u_i^2$ (@eq:fit-weights). Put $u/c$ into the place of $u_i$, and the weight is $c^2/u^2$.
:::

What does this do in run 26? Between 3 and 38 minutes $c$ falls from 258.4 to 11.3 mmHg, by a factor of 23. The weight falls by the square of it, by a factor of 523. In the first note the last point had one vote, the same as the first point. It has earned one vote in five hundred.

## Who turns the line? {#sec:hon-who-turns-the-line}

You may say: one point among sixteen, what harm can it do? Look at where it stands. In a line of least squares the slope is a sum over the readings, and each reading has a number of votes that grows with its distance from the middle of the times (@eq:fit-votes). The middle of our 16 times is 14.25 minutes. The last point lies 23.75 minutes away from it, further than any other. So it holds the longest lever.

It moves the slope by 0.0153 per minute for each unit of the logarithm. An error of 1 mmHg changes its logarithm by 0.0885. Multiply the two: $k$ changes by 0.00135 per minute, or 1.5 percent, from *one* reading that is wrong by the width of a line on the gauge. The first point has an error of 1 mmHg too. It moves $k$ by 0.00003.

So the answer to the question on the opening pages is: too many votes, and far too many. The points near the end shout. They have a long lever and the largest error, and the plain line of logarithms asks nobody how sure they are.

::: figure fig:hon-last-points-shout {fig=p4-03-last-points-shout width=1}
What is left over after two lines through the logarithms of run 26. Left, equal votes: $k$ = 0.0900, and the line bends to the last point at the cost of its neighbours. Right, earned votes: $k$ = 0.0914. The line passes through the early points, and the last one may lie where it lies.
:::

The cure is short. Give each point the weight $c^2$ and draw the line again. (The $u$ is the same for all points, and a common factor changes nothing in the place of the line.) The slope becomes 0.0914 ± 0.0002 per minute. That is the number of note 2, to all the digits that are printed. The two people did not disagree about the reaction. They disagreed about votes, and nobody had told them that there was an election.

::: figure fig:hon-weight-by-hand {fig=p4-03-weight-by-hand width=1 interactive=weight-by-hand}
Give the late points more votes or fewer, and watch the constant. At the power 0 all points have the same weight. At the power 2 each has the weight $c^2$ that it has earned. Beyond 2 the first few points decide everything.
:::

## Look at the size of a point {#sec:hon-size-of-a-point}

There is a habit that helps. Draw each point as large as its weight. Then your eye sees what the fit sees.

::: figure fig:hon-weights-as-size {fig=p4-03-weights-as-size width=1}
The logarithm of what is left in run 26. The area of each dot is its earned weight. The first six dots have 78 percent of all the weight, and the last four together have 1 percent. The last of all is a dust grain, and we drew a ring round it.
:::

Do not read this as "late points are useless". In a line of logarithms with a *known* end they say little about $k$. They say much about something else, and that is the end itself. We come back to them in @sec:an-end-that-nobody-knows.

## When the plain line is right {#sec:hon-plain-line-right}

Nothing here speaks against the logarithm as such. It speaks against equal votes for unequal errors. So ask first: what kind of error does my instrument have?

Some errors come in percent. You measure volumes with a syringe that is wrong by 2 percent of what it holds, or you dilute each sample and lose a small part of it. Then $u = a\,c$ with a fixed $a$, and @eq:hon-error-of-a-log gives $u(\ln c) = a$, the same for all points. Now the plain line of logarithms with equal votes is the honest one, and a curve through $c$ with equal votes would be wrong.

::: figure fig:hon-when-the-log-is-right {fig=p4-03-when-the-log-is-right width=1}
Two instruments and two fits. The question at the top decides, and only you can answer it, because you know the instrument.
:::

Many instruments have both kinds. A photometer has a noise that is always there and a second part that grows with the signal. For them F3 has a rule with two terms, and @exr:hon-error-in-percent finds the weight.

::: pitfall pit:hon-log-of-noise (A logarithm of noise)
Near the end of a run the reading can jump below zero. A negative number has no logarithm, and the sheet shows an error. Some people delete the row. But the rows that jumped *up* stay, so the tail that is left lies too high, and $k$ comes out too small. The logarithm did not only hide an error here. It chose the points for you.
:::

::: check chk:what-a-logarithm-does
1. A reading of 50 has an uncertainty of 1. What is the uncertainty of its logarithm, and what is it for a reading of 5?
2. In a run with $u$ the same for all points, one point has twice the $c$ of another. How do their weights compare in a line of logarithms?
3. A balance shows each mass with an error of 3 percent. Which fit do you choose?
4. @fig:hon-check-which-weights shows one run with three sets of weights, drawn as sizes. The error of the signal is the same for all points. Which picture is right?
:::

::: figure fig:hon-check-which-weights {fig=p4-03-check-which-weights width=1}
For the check question 4. The same six points on a line of logarithms, with three ideas about their weight. Invented numbers.
:::

If the weights undo what the logarithm did, why take the logarithm at all?
