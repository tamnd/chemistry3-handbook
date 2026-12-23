---
title: Two models, one curve
---

A sample glows after a flash of light, and the glow fades. A student fits one decay and gets $r^2 = 0.9987$. He is content. Another student says: "There are two kinds of molecule in there. One glows twice as long as the other." She fits two decays, and her curve goes even better through the points. Who is right? And how much of it can the points tell?

## Two decays that look like one {#sec:cur-two-that-look-like-one}

We can test it, because we can make the glow ourselves. Take half of the light from molecules with $k = 1$ and half from molecules with $k = 2$, both per nanosecond. The signal is $\tfrac12\mathrm{e}^{-t} + \tfrac12\mathrm{e}^{-2t}$, with 41 readings from 0 to 4 nanoseconds and no error. This is the best case that can exist. No real instrument is so good.

::: example ex:cur-two-decays (One decay for two)
We fit a single decay with a free height. The program `05-models` prints:

```text
$ go run ./F5/cmd/05-models
one decay: height 0.977  k 1.340  r2 0.9987  largest miss 0.0226
```

So the wrong model has $r^2 = 0.9987$. Its constant is 1.34, and *there is no molecule in the sample with this constant*. It is a kind of average. The largest miss is at the start, 2.3 percent of the signal.
:::

::: figure fig:cur-two-decays-one-line {fig=f5-05-two-decays-one-line width=1}
Above: the sum of two decays as points, and the best single decay. Below: what is left, drawn twenty times larger. It is a wave, and chance does not make waves.
:::

If you see the lower half of @fig:cur-two-decays-one-line, you know that one decay is not enough. With readings that are good to 0.2 percent everybody would see it. With readings that are good to 1 percent and with a trained eye you still can, because the bow goes on over many points. With 5 percent nobody can. The model did not get better in the meantime. You only see less.

So the second student was right. There are two decays, and she has the proof in her hand. But now she wants to know *which* two.

## Which two? {#sec:cur-which-two}

Let us give the program pairs of constants that are wrong, and let it choose only the two heights.

```go file=examples/F5/cmd/05-models/main.go region=pairs
slow, fast := []float64{0.9, 1, 1.1, 1.2}, []float64{1.8, 2, 2.3, 2.8}
for n := range slow {
    two := func(p []float64, t float64) float64 {
        return p[0]*math.Exp(-slow[n]*t) + p[1]*math.Exp(-fast[n]*t)
    }
    best, err := fit.Fit(two, t, y, []float64{0.5, 0.5})
    if err != nil {
        fmt.Println(err)
        return
    }
    typical := math.Sqrt(best.Sum / float64(len(t)))
    fmt.Printf("k %.1f and %.1f: heights %.2f and %.2f  typical miss %.4f\n",
        slow[n], fast[n], best.P[0], best.P[1], typical)
}
```

The *typical miss* is the root of the mean square of all misses. It has the unit of the signal, so you can compare it with the error of your instrument. This is what comes out:

```text
k 0.9 and 1.8: heights 0.36 and 0.64  typical miss 0.0008
k 1.0 and 2.0: heights 0.50 and 0.50  typical miss 0.0000
k 1.1 and 2.3: heights 0.65 and 0.35  typical miss 0.0011
k 1.2 and 2.8: heights 0.80 and 0.20  typical miss 0.0030
```

The second row is the truth. But look at the third one. Its constants are wrong by 10 and 15 percent, its heights are 65 and 35 instead of 50 and 50, and it misses the points by one part in a thousand. Even the last pair, in which one half of the molecules has shrunk to a fifth, misses by 0.3 percent. If your readings are good to 1 percent, all four pairs are the same to you.

::: figure fig:cur-pairs {fig=f5-05-pairs-that-agree width=1}
Four pairs of constants with their best heights. On the page they are one line. Below, the differences from the true curve are drawn a hundred times larger, and the grey band is an error of 1 percent.
:::

::: figure fig:cur-mix {fig=f5-05-mix-two-decays width=1 interactive=mix-two-decays}
How far can you move both constants before the curve leaves the band of the error? On the site you move them yourself, and the heights follow.
:::

The numbers of the two decays pay for each other. A little more of the slow kind, a little faster, and the sum stays where it was. It is @law:cur-tied with four numbers in place of two. The valley is so long that you can walk through half the country and stay at the same height above the lake.

What can the second student write down, then? With an error of 1 percent the computer made one simulated run for her. The single decay leaves a typical miss of 0.016 there. Two decays leave 0.012, close to the error of the instrument. So the data say: *more than one decay*. The two decays come out as $1.11 \pm 0.09$ and $2.9 \pm 0.8$, with heights of 0.71 ± 0.13 and 0.30 ± 0.13. The large ± says: *which two, I cannot tell you.* Both sentences belong into the report. If she knows one of the constants from a pure sample, she can hold it fixed, and the other three numbers become much better.

## The ladder of r² {#sec:cur-ladder}

Her curve went better through the points than his. Is that an argument? It is less than it seems. *A model with one more free number always goes at least as close to the points.* It can do all that the smaller one can, and it has one more way to bend. So $r^2$ only climbs.

::: figure fig:cur-ladder {fig=f5-05-r-square-ladder width=1}
$r^2$ for polynomials with two to eight free numbers on eight points of a decay with errors. It climbs with each number and reaches 1. The rings show how far each model misses the next reading. Mean of 100,000 simulated runs.
:::

Take it to the end. Eight points and a polynomial with eight free numbers: the curve goes through each point, $S$ is zero, and $r^2$ is exactly 1. Is this the best model of all? Let us ask it what comes next.

::: example ex:cur-next-point (The next reading)
Eight readings of $\mathrm{e}^{-t}$, from $t = 0$ to 1.75 in steps of 0.25, each with a chance error of 0.02. We fit a polynomial and ask it for the value at $t = 2.5$. The right one is 0.082. The table has the typical miss of this forecast, and the mean $r^2$ on the eight points.

| model | free numbers | mean $r^2$ | miss at $t = 2.5$ |
| ---------------- | --: | --: | --: |
| polynomial, degree 1 | 2 | 0.939 | 0.34 |
| degree 2 | 3 | 0.995 | 0.19 |
| degree 3 | 4 | 0.997 | 0.20 |
| degree 5 | 6 | 0.999 | 2.3 |
| degree 7 | 8 | 1 | 67 |
| $\mathrm{e}^{-kt}$ | 1 | 0.995 | 0.005 |

The forecast of the "perfect" model is wrong by 67, for a signal that never leaves the range from 0 to 1. The law of the decay has one free number, and it misses by 0.005.
:::

::: figure fig:cur-next-point {fig=f5-05-next-point width=1 interactive=next-point}
Five polynomials on the same eight points. Where the points are, all of them are good. Behind the last point they part. The readings are simulated.
:::

What did the eight numbers of the last polynomial learn? The errors. Each point is a little too high or too low by chance, and the curve bent itself to follow every one of these accidents. Next time the accidents will be different.

::: definition def:cur-overfitting (Overfitting) {lean="none: a definition, with nothing to prove"}
**Overfitting** is to give a model so many free numbers that it follows the errors of the points. It goes closer to the points that it has seen, and farther from those that it has not.
:::

::: misconception mis:cur-higher-r2 (The higher r² shows the better model)
*The idea:* $r^2$ says how good a model is, so the model with the higher one is the right one. With 0.999 there can be no doubt.

*What is true:* $r^2$ says how much of the scatter of the points a model takes away. A model with more free numbers always takes away at least as much. And for data that fall or rise strongly, even a wrong shape comes near 1. Andrej-Nikolai Spiess and Natalie Neumeyer computed thousands of curves whose true model they knew, and fitted them with the true and with wrong models. $r^2$ often changed only in the third to the fifth digit, while other measures showed a much larger difference [@spiess2010]. Look at the shape of what is left over, compare the typical miss with the error of your readings, and count the free numbers (@sec:cur-ladder).
:::

::: figure fig:cur-error-high-r {fig=f5-05-error-high-r width=1}
The wrong idea and what stands behind it. Both fits have $r^2$ above 0.998. What is left over tells them apart.
:::

## Keep some points back {#sec:cur-keep-back}

There is a fair test, and it is as old as school. The one who learned the answers by heart does well with the old questions. So ask a new one.

Put some of your points away before you fit. Fit the models to the rest. Then look how far each model misses the points that it never saw. The one that followed the accidents will fail there. This works with any model, and you need no theory for it.

::: figure fig:cur-keep-back {fig=f5-05-keep-some-back width=1}
Points to fit and points to test. The model never sees the points on the right before it has given its answer.
:::

It has a price. You fit with fewer points, and you have to choose the test points before you know the result. People who look first and then choose are cheating themselves. When you have several runs, it is best to keep back a whole run, because the points of one run share their mistakes. We need this thought in the next section.

And if you have only ten points? Then compare the typical miss with what you know about the error, and be modest. If two models are equally good, say so and give both. If one of them has a reason in chemistry and the other is only a bendy curve, prefer the reason.

## How long should a run be? {#sec:cur-how-long}

Often the model is right and the data are the trouble. They were taken at times when they could not say much. This can be computed before anybody switches on an instrument.

::: example ex:cur-how-long (Where to stop a run)
We plan 21 readings in equal steps, each with an error of 1 percent of the start. The height is not known. The table has the uncertainty of $k$ in percent, for runs up to $kt = 0.5$, 1, 2 and 4. In the first row we know where the signal ends, for example at zero. In the second row the end is a free number as well.

| the end is | $kt = 0.5$ | 1 | 2 | 4 |
| -- | --: | --: | --: | --: |
| known | 1.9 | 1.2 | 1.0 | 1.2 |
| free | 27 | 8.7 | 3.5 | 2.0 |

With a known end a run of one or two $1/k$ is enough. With a free end, a run that stops at $kt = 0.5$ is almost worthless: 27 percent. In the first half of a fall, the points cannot know whether the curve is slow and goes far down, or fast and ends soon.
:::

Look down the first column. The readings are the same and the instrument is the same. One number that you did not know made the result fourteen times worse. So measure the end if you can, or wait for it. It is the cheapest way to a better constant, and no program can do it for you afterwards.

::: figure fig:cur-check-models {fig=f5-05-check-models width=1}
For the check: the same readings with two models. Invented, with an error of 0.02 for each reading.
:::

::: check chk:two-models-one-curve
1. In @fig:cur-check-models the first model has two free numbers and a typical miss of 0.021. The second has five and a typical miss of 0.018. The error of a reading is 0.02. Which model do the data allow, and which would you use?
2. Two decays with $k = 1.00$ and $k = 1.05$ are mixed. What will a program find, and what can you say?
3. A model with one more free number has a *smaller* $r^2$ on the same points. What happened?
4. You want $k$ to 2 percent. You have a run up to $kt = 0.5$, and the end is not known. Which one extra reading helps most?
:::

All the numbers after a ± until now had one thing in common. The program made them, from points of a single series. Is that enough?
