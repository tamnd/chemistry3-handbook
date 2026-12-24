---
title: The run that tells them apart
---

You have two stories and one afternoon. Which glasses do you mix?

Most people would mix a glass, look, and mix another one that comes to mind. That is a walk without a map. You can do better, because you can compute *before* you pour what each story foretells for each mixture. Then you choose the mixture for which the two forecasts lie farthest apart.

## Where is the gap? {#sec:clo-gap}

Which knob do we turn? The vitamin C is no use: in both stories the wait grows with it in the same way. The iodide is better, with a factor of 2 against a factor of 4. The peroxide is best. One story does not feel it at all.

And how far? The more we change it, the wider the gap.

::: figure fig:clo-gap-graph {fig=p4-15-gap-between-forecasts width=1}
The wait against the peroxide for both stories, as a multiple of the wait with 3.0 mL. The bands show a scatter of 10 percent. With half the peroxide the bands are apart. With five times less they are far apart.
:::

With half the peroxide the forecasts are 1 and 2, and a scatter of 10 percent leaves room between them. With five times less they are 1 and 5.2. With ten times less, 1 and 10.9. So take a hundred times less? Then the second story waits for more than four hours. The starch sinks, the room changes its temperature, and air gets at the vitamin C. There is not even enough peroxide left to use up the vitamin C, so the glass would never turn blue. *A long gap is worth nothing if the experiment dies on the way.* Five times less is a good middle. The slow glass takes a quarter of an hour.

What about more peroxide, and not less? The bottle has 3 percent, and nobody goes above that. We are at the top already.

## The gap over the scatter {#sec:clo-gap-over-scatter}

How do you say in one number how good a plan is? The gap does not tell you, and the scatter does not either. You need both. If somebody whispers, it matters how loud the street is.

::: definition def:clo-gap-over-scatter (The gap over the scatter) {lean="none: a definition with one formula"}
Two stories foretell two ratios of times that differ by the factor $F$. One time scatters by the share $s$, and you measure $N$ pairs of glasses. The gap over the scatter of the plan is
$$ g = \frac{\ln F}{s\,\sqrt{2/N}}. $$ {#eq:clo-gap}
Above the line is the distance between the stories. Below is the standard error of the mean of $N$ logarithms of ratios, with the 2 for the two glasses of a pair.
:::

Why logarithms? A time that scatters by 10 percent does so whether it is long or short. On a logarithmic scale the bars get the same length (@law:hon-weight-of-a-log in Chapter 3).

How large must $g$ be? Put a story at each end of a road of length $g$. Your result falls somewhere on this road, or near its ends. If it is more than two standard errors from a story, you give the story up. With $g$ = 2 a result can sit in the middle, one step from each, and you have learned nothing. With $g$ = 4 or more there is no such place: *wherever the result falls, at least one story goes*. So we ask for 4.

This takes the scatter as known, from an earlier record. If you learn it only from four pairs, two standard errors are not enough, and the factor is 3.18 (Student, in F3). Then ask for a $g$ of 6.4 or more, twice 3.18.

::: example ex:clo-gap (One pair or many?)
Our record says that one time scatters by 5 percent. How many pairs do we need, for a gap of a factor of 5, and for a gap of 10 percent?

*A factor of 5.* $\ln 5$ = 1.61. With one pair, $g = 1.61/(0.05 \times 1.414)$ = 23. One pair is enough, and it would still be enough with a scatter of 20 percent, where $g$ is 5.7.

*A gap of 10 percent.* $\ln 1.1$ = 0.0953. With one pair $g$ is 1.3, and that decides nothing. Solve @eq:clo-gap for $N$:
$$ N = 2\left(\frac{4s}{\ln F}\right)^2 = 2\left(\frac{\qty{0.20}{}}{\qty{0.0953}{}}\right)^2 = \qty{8.8}{}, $$
so nine pairs. With a scatter of 10 percent it would be 36.

*The lesson.* A better place to look is worth more than patience. From a gap of 10 percent to a factor of 5 you save eight pairs of nine, and no better stopwatch was needed.
:::

::: figure fig:clo-pairs {fig=p4-15-one-pair-or-many width=1}
How many pairs a gap needs for $g$ = 4, for three scatters. Below one pair you are safe. A gap half as wide needs four times as many pairs.
:::

One warning. The square root works for scatter that goes up and down. It does nothing for a mistake that sits in all your glasses, such as a peroxide that has lost its strength. A hundred pairs have the same mistake a hundred times.

::: figure fig:clo-plan {fig=p4-15-plan-the-run width=1 interactive=plan-the-run}
Plan the run yourself. You choose how much less peroxide the second glass has, the scatter of one time, and the number of pairs. You see the two forecasts with their bars, and the number $g$.
:::

## Change one thing {#sec:clo-change-one}

Now the glasses. Each pair has a strong one and a thin one. They must be alike in all but the peroxide, and "alike" is work.

::: figure fig:clo-change-one {fig=p4-15-change-one-thing width=1}
Two rows of cups. Everything that must be the same comes out of the same jar. The gap in the peroxide is filled up with water, so all glasses have 15 mL.
:::

Think about the cup with vitamin C and iodine. In P2 you measured three liquids into each cup, and each time the syringe was a little off. Here is a trick that costs nothing: mix them *once*, in one jar, and fill all eight cups from it. If you had a little too much vitamin C in the jar, it is too much in both rows, by the same factor. It drops out of the ratio. The thin peroxide is made once as well, five times weaker than the strong one, and then each cup gets 3.0 mL of one or the other. You never have to measure 0.6 mL with a syringe that you can read to 0.1.

Do you see what we do here? We do not remove the errors. We put them where they cancel.

And why pairs? The two cups of a pair stand side by side and start in the same second. If the room gets warmer, both feel it. In both stories the time shrinks by the same factor, and the ratio stays. You do not have to know the activation energy.

## What else could move it? {#sec:clo-what-else}

::: figure fig:clo-what-else {fig=p4-15-what-else-could-move-it width=1}
Three things that could make a ratio where there is none, or hide one. For each there is a simple answer.
:::

- *Warmth.* If the strong cups stand in the sun and the thin ones in the shade, 5 °C make a factor of 1.5 by themselves. So let them stand in pairs, and change places from pair to pair.
- *Old peroxide.* If the bottle has only half its strength, both rows have half. The thin one still has five times less than the strong one, and in the second story the ratio still says 5. But if you take two *different* bottles, you lose this.
- *Your eyes.* You know what you hope to see. A film does not hope. Read the film with a friend who does not know which cup is which.

What you cannot cancel you must write down. It goes into the report.

## The rule before the run {#sec:clo-rule}

There is one more thing to do, and it is the hardest. Write down what you will conclude from each result *before* you mix. Afterwards everybody finds a reason to be pleased.

::: algorithm alg:clo-verdict (A verdict with a number)
1. Take the logarithm of the ratio for each pair. Compute the mean and its standard error $u$.
2. Make the 95 percent interval: the mean, plus and minus $t$ times $u$. For four pairs $t$ = 3.18. Turn both ends back into ratios.
3. Hold the interval against the two forecasts.
   - Only the first story lies in it: the second one is dead for these glasses. The first has passed a test.
   - Only the second lies in it: the first one is dead, and the second has passed.
   - Neither lies in it: both simple laws are dead. Compute $x$ with @eq:clo-ratio and test the whole law with a third row.
   - Both lie in it: the run does not decide. Say so, and plan a better one.
4. Write the verdict in one sentence with the interval, the number of pairs and the mixtures for which it holds.
:::

::: figure fig:clo-verdict {fig=p4-15-verdict-with-a-number width=1}
Four pairs, their mean and its interval, on a logarithmic scale of the ratio. The lines are the forecasts of both stories. The four points are invented.
:::

Do it with the invented points of @fig:clo-verdict. The ratios are 6.15, 5.19, 5.08 and 4.89. The mean of the logarithms is 1.669, that is a ratio of 5.31. The logarithms scatter by 0.101, so $u$ = 0.051, and the interval goes from 4.5 to 6.2. The first story foretells 1. It is dead. The second foretells 5.2. It has passed.

Say more, if you can. The lower end of the interval is 4.5, and @eq:clo-ratio makes of it $x$ = 0.14. That formula leaves out the peroxide that is used up. We counted it with a small program: then $R$ is 5.2 for $x$ = 0 and 4.5 for $x$ = 0.20. So in the strong glass *at most one $\ce{HOI}$ goes back for each five that go forward*, if the fork is the right list. You have a number on something that no eye has seen, out of a cup.

And the sentence for the report: "We mixed four pairs at 22 °C, with 176 and 35 mmol/L of peroxide and 6.4 mmol/L of iodine atoms. Five times less peroxide made the wait 5.3 times as long (95 percent: 4.5 to 6.2). This rules out a law without peroxide for these glasses. It is consistent with the order one."

::: check chk:the-run-that-tells-them-apart
1. @fig:clo-check-plan shows three plans for one afternoon. Which one decides, and what is wrong with the others?
2. Your scatter is 20 percent, and the peroxide is five times less. How large is $g$ for one pair and for four?
3. Somebody finds the interval from 0.9 to 5.9 with two pairs, and writes: "The result agrees with the law of 2025." What do you say?
:::

::: figure fig:clo-check-plan {fig=p4-15-check-plan width=1}
For question 1. Three plans for the same afternoon, with a scatter of 10 percent in one time.
:::
