---
title: Fit the curve itself
---

People took logarithms because they had a ruler. A ruler can judge a straight line and nothing else, and for a long time this was a good reason. You have a machine that adds up squares in no time. It does not care if the line is straight.

So let us stay with the readings as they are. The law says that $c = c_0\,\mathrm{e}^{-kt}$. Choose any two numbers for $c_0$ and $k$, and you have a curve. It will miss the points by some millimetres of mercury here and there. The best curve is the one that misses them least.

::: definition def:hon-sum-of-squares (Sum of squares of a curve) {lean="none: a definition, with nothing to prove"}
The readings are $c_i$ at the times $t_i$, and a law $f(t)$ has some free numbers in it. The sum of squares is
$$ Q = \sum_{i=1}^{N} \big(c_i - f(t_i)\big)^2. $$ {#eq:hon-sum-of-squares}
The best values of the free numbers are those that make $Q$ as small as it can be. When the errors of the points differ, each square gets its weight $1/u_i^2$ in front.
:::

This is the sum of F3 (@eq:fit-sum-of-squares) with a curve in the place of the line. We write $Q$ for it, because $S$ is a signal in this volume.

::: figure fig:hon-squares-under-a-curve {fig=p4-03-squares-under-a-curve width=1}
What a program adds up. Left, a bad guess: $k$ = 0.060 per minute with a start of 331 mmHg. Each gap between point and curve is the side of a square, and the squares are large. Right, the best curve: the squares are there, but no eye can see them.
:::

## A valley with one lowest place {#sec:hon-valley}

Each pair of numbers $(k, c_0)$ gives one $Q$. Think of the pairs as places on a map and of $Q$ as the height of the ground. Then the fit is a walk to the lowest place.

::: figure fig:hon-valley-of-squares {fig=p4-03-valley-of-squares width=1}
The map for run 26, with lines of equal $Q$. The lowest place is at $k$ = 0.0914 per minute and $c_0$ = 339.8 mmHg, with $Q$ = 2.8 mmHg². The valley is long and it lies at a slant. When $k$ goes up, $c_0$ must go up too, or the curve leaves the points.
:::

Two things on this map tell you something. The first is the number at the lowest place. The curve misses 16 points with a sum of 2.8, so the scatter is $\sqrt{2.8/14} = 0.45$ mmHg. That is less than the 1 mmHg of the gauge. How can a fit be better than the reading? The numbers of the paper were taken from a curve that the authors drew through their readings (page 56). A curve drawn by a careful hand is smoother than the gauge. So the points of this table have less scatter than an instrument gives, and an uncertainty that is made from their scatter is too small. Keep this in mind.

The second is the slant. The two numbers are tied to each other. In @sec:an-end-that-nobody-knows this will cost us something.

And why is $c_0$ equal to 339.8 mmHg, when the paper has 331.3 at the start? The authors started their clock when the cold bulb went into the warm bath, and they say that only differences of their times have a meaning (page 56). The fitted curve passes 331.3 at 0.28 minutes, about 17 seconds after the zero of the clock. A bulb needs some time to get warm, so this is no surprise. If you force the curve through 331.3 at the time zero, you get $k$ = 0.0885 ± 0.0004, a fifth note for the table. The residuals fall from +4 to −2 and come back, and nothing about them looks like chance. Leave the start free, unless you have measured it.

## By hand, with nine sums {#sec:hon-grid}

You can find the lowest place with a pencil. Take three values for $k$ and three for $c_0$. Compute $Q$ for the nine pairs. Mark the smallest one, and make a finer grid around it.

::: figure fig:hon-grid-by-hand {fig=p4-03-grid-by-hand width=1}
Nine sums for run 26, in mmHg². The smallest one is 2.9, in the middle. The next grid is ten times finer in $k$, and it lies around this place.
:::

Look along the row for $k$ = 0.0930. The smallest value there is at the right end, at 342. In the row for $k$ = 0.0900 it is at the left end, at 338. This is the slant again, seen in nine numbers.

It is honest work, and it takes about ten minutes with a spreadsheet. We recommend it once. After that you know what a program means when it says "converged".

::: figure fig:hon-walk-to-the-lowest {fig=p4-03-walk-to-the-lowest width=1 interactive=walk-to-the-lowest}
Move $k$ and $c_0$ yourself, and watch the curve, the gaps and the sum. Change one number until $Q$ grows again, then the other. You go down in steps, and the slant of the valley makes you turn many times.
:::

## How a program walks {#sec:hon-how-a-program-walks}

A program does not go in steps to the side. It stands somewhere, looks at the slopes of the curve, and pretends that the law is a straight line in $k$ and $c_0$ near this place. For a straight line the lowest point needs no search (@eq:fit-slope). So the program jumps there, looks again, and jumps again. From 0.050 per minute it goes to 0.0749, 0.0896, 0.0914, and there it stays. (F5 writes such a program.)

This works when the first guess is good. When it is not, strange things happen. From 0.20 per minute the same recipe jumps to −0.05, a reaction that runs backwards in time. From there it needs five more jumps to come home. From 0.25 it does not come home at all.

::: figure fig:hon-start-guess-matters {fig=p4-03-start-guess-matters width=1}
The height of the ground against $k$, with $c_0$ held at 331.3 mmHg. There is one valley and beside it a high plain. A curve with a large $k$ is zero at every reading, and then it does not matter how large $k$ is. The arrows show the jumps from 0.05 and the first jump from 0.25.
:::

Programs for sale are more careful with their jumps, and most of the time you do not see any of this. But they need a start from you. Take it from the line of logarithms: its slope is a fine first guess, and this is a good use for it. Then plot the curve with the points. A program that has lost its way prints numbers with a ± too.

::: example ex:hon-start-guess (A start from two points)
At 3 minutes 258.4 mmHg are left, and at 10 minutes 135.6. Between them the logarithm falls by $\ln(258.4/135.6)$, in $t = \qty{7}{min}$. With $c_1 = \qty{258.4}{mmHg}$ and $c_2 = \qty{135.6}{mmHg}$ the first guess is
$$ k = \frac{\ln(c_1/c_2)}{t} = \qty{0.0921}{1/min}. $$
This is less than 1 percent from the best curve.
:::

## The same thing twice {#sec:hon-same-thing-twice}

Now we can answer the question at the end of the last section. A line of logarithms with the weights $c^2$ gives 0.09136. The curve gives 0.09137. Are they the same by accident?

No. If the curve misses a point by a small $\delta$, the line of logarithms misses it by $\delta/c$. Square it and multiply by the weight $c^2$, and you have $\delta^2$. The two people add up the same squares. So the weighted line is the fit of the curve, drawn on another paper. It is right as long as the gaps are small beside $c$, and the curve needs no such condition.

What is the logarithm good for, then? Your eye. A bend that hides in a falling curve jumps out of a line. So look at the logarithm, and fit the curve.

::: check chk:fit-the-curve-itself
1. Why does the program square the gaps before it adds them?
2. A friend fits a curve to 12 readings and gets $Q$ = 40. Another friend has 60 readings and $Q$ = 150. Two numbers were free each time. Whose points lie closer to the curve?
3. Your program says $k$ = −340 per minute for a decay. What do you do next?
4. @fig:hon-check-lowest is a map of $Q$ for another run. Read the best pair. If somebody tells you that $k$ is 0.11, which $c_0$ would you take?
:::

::: figure fig:hon-check-lowest {fig=p4-03-check-lowest width=0.8}
For the check question 4. Lines of equal $Q$ for an invented run.
:::

You have the best curve of its kind. Is it the right kind?
