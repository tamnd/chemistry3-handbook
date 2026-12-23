---
title: Line or curve
---

A straight line is a comfortable thing. You can draw it with a ruler, and the best one comes out of a formula in one go (@der:fit-line). So chemists have always looked for ways to turn a curve into a line. For a decay the way is a logarithm: from $c = c_0\,\mathrm{e}^{-kt}$ we get $\ln c = \ln c_0 - kt$, and the slope is $-k$. Why should anybody take the trouble to fit the curve?

## What a logarithm does to an error {#sec:cur-equal-errors}

Take the dye of the opening, with $c_0 = 1$ and $k = 1$ per minute. Let each reading be wrong by 0.02, up or down. At the start this is 2 percent of the signal. After three minutes the signal itself is 0.050, and the same 0.02 is 40 percent of it.

Now take logarithms, and do it for the upper and the lower end of the error.

| $t$ in min | signal | $\ln$ of the signal | when the reading is 0.02 too high | when it is 0.02 too low |
| --: | --: | --: | --: | --: |
| 0 | 1.000 | 0 | +0.02 | −0.02 |
| 1 | 0.368 | −1 | +0.05 | −0.06 |
| 2 | 0.135 | −2 | +0.14 | −0.16 |
| 3 | 0.050 | −3 | +0.34 | −0.51 |

The error of the reading was the same in each row. On the paper with the logarithms the last point jumps about twenty times as far as the first. It also jumps farther down than up. And it sits at the end of the line, where a point has the longest lever.

::: figure fig:cur-line-of-logarithms {fig=f5-05-line-of-logarithms width=1}
The same four errors on two kinds of paper. Left they are equal. Right they grow, and the last bar is longer below than above. Computed.
:::

What does the best straight line do with this? It treats all points alike. It takes the wild points at the end as seriously as the calm ones at the start. How much this costs can be tried. A computer made 4000 simulated runs of 21 readings from 0 to 4 minutes, each reading with a chance error of 0.02. The fit of the curve gave $k = 1.000$ on average, and a single run missed this by 0.023. The line of logarithms gave 1.03, and a single run missed by 0.107, almost five times as much. In 40 percent of the runs something worse happened. A reading at the end fell below zero, and a negative number has no logarithm. The point had to be thrown away. Which points are thrown away? Only those that were too low, never those that were too high. So the rest leans to one side.

That is the answer to the guess on the first page of the chapter. The two constants do not agree, and the curve is the better way. P4 Chapter 3 shows it with a real reaction and four ways through one sheet (@ex:hon-four-ways). It also has the way to save the line: give each logarithm the weight that belongs to it (@law:hon-weight-of-a-log).

So when is the line of logarithms fair? When the error grows and shrinks with the signal. If each reading is wrong by 2 percent of *itself*, the logarithms are all wrong by 0.02, and the line treats them alike with good reason. It is also a good thing for your eyes, because a bend shows on a line much sooner than on a curve. And it gives a fine first guess for the fit of the curve. We come back to that in @sec:cur-read-from-the-plot.

## A line through something that is no line {#sec:cur-line-through-a-curve}

There is a second kind of trouble, and no logarithm is needed for it. People put a straight line through the first part of a curve, for example to get the rate at the start of a reaction. They say: it is still almost straight there. How straight is almost?

::: example ex:cur-line-through-a-curve (Three straight lines through one curve)
A dye fades with $\mathrm{e}^{-t}$, and there is no error at all in the readings. We take 11 of them in equal steps and lay the best straight line through them. We do this three times: up to 0.5 minutes, up to 1 and up to 2. The true slope at the start is −1. The program `05-line` prints for each run the line, its $r^2$, and how far the first, the middle and the last point lie above the line.

```text
$ go run ./F5/cmd/05-line
to 0.5  line 0.985 -0.785 t  r2 0.995  misses +0.015 -0.010 +0.014
to 1.0  line 0.950 -0.625 t  r2 0.981  misses +0.050 -0.031 +0.043
to 2.0  line 0.859 -0.413 t  r2 0.930  misses +0.141 -0.078 +0.103
```

Look at the first row. $r^2$ is 0.995, and many people would print this with pride. The slope is −0.785 instead of −1. It is wrong by 21 percent, although every reading was perfect. In the last row the slope is wrong by 59 percent, and $r^2$ is still 0.93.
:::

::: figure fig:cur-line-through-a-curve {fig=f5-05-line-through-a-curve width=1}
Above: one curve, three lengths of a run, three lines. Below: what is left between the points and each line. The bow is there every time. Computed with the program `05-line`.
:::

The three misses tell the story better than $r^2$ does. Plus, minus, plus. The points lie above the line at both ends and below it in the middle. If you plot all eleven, you see a bow. Chance does not make bows. Chance makes a mess of plus and minus, and a bow says that the model has the wrong shape. You have met this in F3 (@sec:fit-good-r-bad-line), and Frank Anscombe made four famous sets of numbers to show it [@anscombe1973].

So you have a rule that costs one plot. *Draw what is left over, and look at its shape before you look at any number.* A mess is good. A bow, a wave or a fan is a message.

::: figure fig:cur-check-line {fig=f5-05-check-line-fair width=1}
For the check: what is left over in three fits with a straight line. These numbers are invented.
:::

::: check chk:line-or-curve
1. @fig:cur-check-line shows what three fits left over. In which one is the straight line fair? What would you say about the other two?
2. A reading is 0.10 ± 0.02. How far can its logarithm move up, and how far down? ($\ln 1.2 = 0.18$, $\ln 0.8 = -0.22$.)
3. An instrument counts particles, and each reading is wrong by about 3 percent of itself. Is the line of logarithms fair here?
4. Somebody throws away all readings below zero before he takes logarithms. Why does this make the result wrong, and not only less precise?
:::

A curve has no formula that gives the best $k$ in one go. The program has to look for it. How does it know where to go?
