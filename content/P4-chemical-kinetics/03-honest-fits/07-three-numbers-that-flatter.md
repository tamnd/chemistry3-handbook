---
title: Three numbers that flatter
---

Each of these ideas makes a result look better than it is. We looked for studies that count how many learners hold them, in the special case of rates, and we found none. So take them as warnings from this chapter and not as a result of research. In each box, stop after the question and answer it before you read on.

::: misconception mis:hon-high-r-squared (A high r squared proves the law)
A line of logarithms has $r^2$ = 0.9994. Is the law right, and is the constant right?

You cannot know. This is the line of note 4. The number is near the top of the scale, and the constant is 6 percent wrong, because the gauge counts pairs. In @ex:hon-order-by-residual a law with $r^2$ = 0.958 misses the end by 28 mmHg. And a run that stops early gives a wrong law an even better $r^2$ (@sec:hon-too-short). Look at the residuals first, and ask what the instrument counts.
:::

::: figure fig:hon-error-r-squared {fig=p4-03-error-r-squared width=1}
Left, the line of note 4 through the raw pressure, with $r^2$ = 0.9994. Right, what is left over: a bow. The constant is 6 percent too high.
:::

::: misconception mis:hon-program-uncertainty (The number after the ± is the whole uncertainty)
Your program prints 0.0914 ± 0.0002. How sure are you of the constant?

Less than that. The program knows the points and the law that you gave it. It knows nothing of a wrong end, of the pairs, of the thermometer or of a second bulb. For run 26 the number grows from 0.0002 to 0.0006 when we tell the program about the gauge and the end (@sec:hon-write-run-26). For the constant at 55 °C it is 0.003, because the runs differ (@sec:hon-only-two).
:::

::: figure fig:hon-error-program-prints {fig=p4-03-error-program-prints width=1}
What the program sees and what it does not. Each step outwards adds something, and the uncertainty grows from 0.0002 to 0.003 per minute.
:::

::: misconception mis:hon-line-more-exact (A straight line is more exact than a curve)
Two students have the same readings. One draws a line of logarithms, and the other fits the curve. Whose constant is better?

If all readings have the same error, that of the curve. The line gives the late points too many votes (@sec:hon-who-turns-the-line). In an invented test we made 2000 runs with $k$ = 0.100 per minute, one reading every 2 minutes from minute 2 to minute 30, and an error of 2 percent of the start. The curve gave 0.100 with a standard deviation of 0.003. The plain line gave 0.102 with 0.009, three times as wide and a little off. In 17 runs a late reading fell below zero. It has no logarithm, and the line had to leave it out. A straight line is good for the eye, and that is a different job.
:::
