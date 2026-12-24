---
title: Noise, and what smoothing costs
---

A weak line stands in a grass of noise. You can go back to the instrument and measure for another hour. Or you can press a button that says "smooth", and in a second the curve looks clean. The hour and the button do not buy the same thing.

## Sixteen scans {#sec:fou-many-scans}

The mirror goes back and forth, and each time you get a new record. The light is the same in all of them, and the noise is new each time. Add up 16 records and divide by 16. What becomes of the noise?

::: law law:fou-many-scans (Noise falls with the root of the number of scans) {lean="none: it is the law for the mean of many readings in F3 Chapter 3, used for each point of the record"}
If the noise of one scan is independent of the noise of the others, and the instrument does not drift, then the mean of $n$ scans has the noise
$$ s_n = \frac{s_1}{\sqrt n}. $$ {#eq:fou-many-scans}
The lines keep their height and their width.
:::

It is @eq:sca-mean-of-many, once for each point of the record. Sixteen scans leave a quarter of the noise, and 256 leave a sixteenth. The first quarter of an hour helps far more than the last.

::: figure fig:fou-sixteen-scans {fig=f5-07-sixteen-scans width=1}
The same weak line after 1, 16 and 256 scans. The computed noise is twice as high as the line, then half, then an eighth. The line itself does not change.
:::

There is a limit, and the law names it: the instrument must not drift. If the lamp gets weaker during the night, the hundredth scan is not a copy of the first one.

## Help from the neighbours {#sec:fou-neighbours}

And if there is only one scan? Then use this: a point of a smooth curve differs little from its neighbours. The noise of a point has nothing to do with that of its neighbours. So take the mean of five points next to each other and write it in the place of the middle one. Go one point on and do it again. To press down the noise in this way with the help of neighbours is called **smoothing**.

::: figure fig:fou-neighbours {fig=f5-07-mean-of-neighbours width=1}
Five points, one mean, one step on. The first two and the last two points have no full set of neighbours, and they fall away.
:::

Try it by hand on a small peak: $0, 0, 1, 3, 8, 3, 1, 0, 0$. The mean of the first five is $(0 + 0 + 1 + 3 + 8)/5 = 2.4$. The next ones are $3.0$, $3.2$, $3.0$ and $2.4$. The peak was 8 high, and now it is 3.2. No noise was in it. We have pressed down the peak itself.

::: algorithm alg:fou-mean (Smooth with the mean of the neighbours)
1. Choose $m$, the number of neighbours on each side.
2. Start with the first reading that has $m$ neighbours before it.
3. Add up the reading and all its neighbours, $2m + 1$ numbers.
4. Divide by $2m + 1$ and write the result into a new list.
5. Go one reading on, and stop where $m$ neighbours are missing.
:::

```go file=examples/F5/transform/smooth.go region=mean
// Mean puts the mean of a reading and its m neighbours on each side in
// the place of the reading. The first m and the last m readings fall away.
func Mean(readings []float64, m int) []float64 {
    smooth := []float64{}
    for i := m; i < len(readings)-m; i++ {
        sum := 0.0
        for k := -m; k <= m; k++ {
            sum += readings[i+k]
        }
        smooth = append(smooth, sum/float64(2*m+1))
    }
    return smooth
}
```

With our nine numbers and `m = 2` the outer loop starts at `i = 2`, at the reading 1. The inner loop adds the readings 0 to 4, and that is the sum 12 from above. It ends at `i = 6`, so five numbers come out. The means go into a new list. If they went into the old one, the next mean would use a neighbour that is already smoothed.

## A parabola through five points {#sec:fou-parabola}

The mean fails at the top of a peak, because all the neighbours there are lower. It treats the peak as if it were flat. A parabola can bend. So lay the best parabola through the five points and take its height in the middle.

::: figure fig:fou-parabola {fig=f5-07-parabola-through-five width=1}
The points 6, 9, 10, 9, 6 lie on a parabola. The parabola says 10 for the middle, and the mean says 8.
:::

You do not need to look for a parabola each time. The work leads to the same five weights in every place.

::: algorithm alg:fou-savitzky-golay (Smooth with a parabola through five points)
1. Take a reading and its two neighbours on each side.
2. Multiply the five by $-3$, $12$, $17$, $12$, $-3$.
3. Add up the products and divide by 35.
4. Write the result into a new list, and go one reading on.
:::

Test it with the figure: $-18 + 108 + 170 + 108 - 18 = 350$, and $350/35 = 10$. Our small peak gets $(-3 + 36 + 136 + 36 - 3)/35 = 5.8$ in the middle, better than 3.2 and still not 8. It is too sharp for five points.

The recipe is known by the names of Savitzky and Golay. They published it in 1964 with tables of weights for more points, in a journal of analytical chemistry. In 1972 others mended mistakes in the tables [@wikipediasavitzky2026]. Today a program computes the weights. For chemists it became a tool for every day.

## What the button costs {#sec:fou-cost}

Now measure the price. Our program makes a clean peak in the shape of a bell with $\sigma$ = 4 points, so that it is 9.4 points wide at half height. It smooths the peak, and in the same way it smooths a single 1 among zeros. The second list holds the weights, and the root of the sum of their squares says what part of the noise is left.

::: example ex:fou-smooth (Six ways to smooth one peak)
```text
$ go run ./F5/cmd/07-smooth
mean      1 points: height 1.000 area 1.000 noise 1.000
parabola  1 points: height 1.000 area 1.000 noise 1.000
mean      5 points: height 0.941 area 1.000 noise 0.447
parabola  5 points: height 0.999 area 1.000 noise 0.697
mean     11 points: height 0.758 area 1.000 noise 0.302
parabola 11 points: height 0.974 area 1.000 noise 0.455
mean     21 points: height 0.473 area 1.000 noise 0.218
parabola 21 points: height 0.827 area 1.000 noise 0.328
```

Read the first pair: with one point nothing happens. A mean of 5 points takes away more than half of the noise and 6 percent of the height. With 21 points more than half of the height is gone. The width, which the program does not print, is then 2.24 times as large as before.

The parabola is gentler. With 11 points it leaves 97 percent of the height, but also nearly half of the noise. And the area is the same in every row.
:::

::: figure fig:fou-smooth-too-much {fig=f5-07-smooth-too-much width=1 interactive=smooth-too-much}
A noisy peak and its mean over 11 points. On the site you make the mean longer and longer. The grass goes down, and then the peak sinks and gets wide.
:::

Why does the area stay? Each reading is given away in parts to its neighbours, and the parts add up to the whole. Nothing is lost, it only lies in other places. So an amount that you take from the area does not suffer, as long as the peak does not run into its neighbour. An amount from the height does.

::: figure fig:fou-same-area {fig=f5-07-same-area-less-height width=1}
The bell after the six smoothings. Three with the mean, three with the parabola. All have the same area.
:::

::: misconception mis:fou-smoothing-improves (Smoothing improves the data)
*The idea:* the smooth curve is nearer to the truth, because the noise is gone. So one should always smooth before one measures.

*What is true:* smoothing brings in no new light. It exchanges noise for width, and it gives neighbours a share of each other, so that points close together now go wrong together (@sec:fou-cost). It can help the eye. To find a height or a width you had better fit a curve to the readings themselves. We know of no study that asked learners about this idea.
:::

::: figure fig:fou-error-smooth {fig=f5-07-error-smooth-is-better width=1}
The wrong idea in a picture. Left: noisy points, and the true curve goes through the middle of them. Right: after a mean of 21 points the curve is smooth, and the top is far too low.
:::

Smoothing is no cheating, if you say what you did. "Mean of five points" takes four words. Keep the readings too, so that somebody else can choose again.

::: figure fig:fou-check-smooth {fig=f5-07-check-smooth width=1}
For the check: one computed peak with noise, and three smoothed curves A, B and C.
:::

::: check chk:noise-and-smoothing
1. In @fig:fou-check-smooth one curve is a mean of 5 points, one a mean of 21 points, and one a parabola through 21 points. Which is which?
2. One scan takes 2 s, and the noise is 0.8 percent. How long do you measure to reach 0.1 percent?
3. Smooth $2, 2, 7, 2, 2$ with five points, once with the mean and once with the parabola. What do you get for the middle?
4. You measure an amount from the area of a peak, and a colleague does it from the height. Which of you must know how the curve was smoothed?
:::

Four choices stand between the detector and the page: how long, how often, how soft, how smooth. In the lab you make all of them yourself.
