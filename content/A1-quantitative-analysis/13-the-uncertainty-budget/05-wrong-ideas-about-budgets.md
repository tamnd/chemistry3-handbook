---
title: Three Wrong Ideas about Budgets
---

Volume F3 has two wrong ideas about budgets: that errors always add up (@mis:bud-all-add), and that a better scale always helps (@mis:bud-better-scale). In a laboratory both come back in new clothes, and a third one comes with them.

::: misconception mis:ubg-more-readings (More readings make everything better)
*"Our result is not good enough. So we measure fifty tablets, and then it will be."* What happens?

The line of the repeats falls from 0.40 to 0.13 percent. The total goes from 0.79 to 0.69 and stays there. The iodine is the same in each of the fifty runs, and so are the marks of the burette and the eye of the person (@sec:ubg-salesman). If the number on the bottle is 0.3 percent too high, then all fifty results are 0.3 percent too high, and they agree about it wonderfully.

Andy Buffler, Saalih Allie and Fred Lubben described how first-year students in physics think about repeated readings [@buffler2001]. (We read the abstract only.) Some look for the one right reading, and others see the readings as a set. To see them as a set is a real step forward. The next step is to ask what the whole set has in common, because no reading in it can tell you that.
:::

::: misconception mis:ubg-worst-case (The honest bar is the straight sum)
*"I add all the errors without squares. Then I am on the safe side, and nobody can blame me."*

Look at @fig:ubg-error-straight. Four people push a cart. If each of them pushes in a direction of his own, the cart goes a little way. It goes the full way only if all four push the same way, and each of them hard. For the tablet the straight sum is 1.4 percent, and only one analysis in 800 has all four errors on one side and each of them large (@ex:ubg-straight-sum in @sec:ubg-dice).

A bar that is too wide is not honest either. The straight sum gives 1.4 percent, which is 7 mg, and with $k = 2$ it is 14 mg. A customer who hears "±14 mg" throws away tablets that were fine, or buys a dearer analysis that is not needed. If you want to be surer, take a larger factor $k$ and say which one. Then the reader can take it back.

We looked for a study that counts how many learners add this way, and found none. So we cannot tell you how common the idea is.
:::

::: figure fig:ubg-error-straight {fig=a1-13-error-add-them-straight width=1}
Four errors as arrows. On the left all go the same way, and their lengths add. On the right each has its own direction, as in most analyses, and the end lies much nearer to the start.
:::

::: misconception mis:ubg-more-digits (More digits, more truth)
*"The new instrument shows 496.0387 mg. The old one showed 496. So the new one is nearer to the truth."*

The digits come from the display, and the truth has to come from somewhere else (@fig:ubg-error-digits). You know the 77 students of Valencia from Chapter 3 (@mis:std-no-standard). Many of them saw the instrument as a black box that is exact by itself. Its calibration was mostly not mentioned [@domenech2010].

How do you find out how many digits mean something? Compute $U$ first, round it to one or two digits, and then cut the result at the same place. For the tablet $U$ is 8 mg, and so the result ends at the milligram: 496 ± 8 mg (@sec:ubg-compare). The four digits behind the point are still true about the display. They tell you nothing about the tablet.
:::

::: figure fig:ubg-error-digits {fig=a1-13-error-more-digits width=1}
A display with seven digits, and the bar of the same result. The four digits behind the point are so small that no pen could draw them on this scale.
:::
