---
title: Where you start
---

The program wants a start from you, and most people type 1 for everything. It is polite, it is short, and it works surprisingly often. Then comes the day when it does not. A better start costs half a minute and a ruler.

## Read it from the plot {#sec:cur-read-from-the-plot}

What do you see in a falling curve without any computing? Three things. How high it begins. Where it ends. And how long it takes for half of the way between the two.

::: figure fig:cur-read-the-start {fig=f5-05-read-the-start width=1}
Three starting values with a ruler. The points are invented.
:::

::: definition def:cur-starting-value (Starting value) {lean="none: a definition, with nothing to prove"}
A **starting value** is the first guess for one number of a model, from which the fit begins to walk. A good one gives a curve that already looks like the points.
:::

In @fig:cur-read-the-start the points begin near 0.82 and end near 0.10. So the height of the fall is 0.72. Half of the way is at $0.10 + 0.36 = 0.46$, and the points pass this height after about 3.0 minutes. A decay of the first order has $k = \ln 2/t_{1/2}$, so the start is $0.693/3.0 = 0.23$ per minute. Three numbers, read with the eye, and none of them needs to be exact.

The mistake that costs most here is to take half of the height above zero. The points pass 0.41 after 3.7 minutes and not after 3.0. When the curve does not end at zero, you must measure from the place where it ends.

Other shapes have other handles. Here are the ones that you will meet most often.

| Shape | What you read | Starting values |
| ------------------ | -------------------------- | ------------------------------ |
| decay to an end | start, end, time for half of the way | height = start − end, $k = 0.693/t_{1/2}$ |
| peak | height, place, width at half height | the three as they are (Chapter 6) |
| law of an enzyme | the rate at high amounts, and the amount for half of it | $V$ and $K_\mathrm{M}$ |
| wave | how many times it goes up and down, and in what time | frequency = number of turns / time |
| two decays | one line of logarithms at the end, one at the start | the slow and the fast $k$ |

And there is the oldest trick of all. Take logarithms, draw the straight line, and use its slope as the start. The line of logarithms may be unfair to the points at the end, but a start need not be fair. It has to be near.

Then comes the test: *draw the curve with your starting values before you let the program walk.* If it runs roughly along the points, go. If it lies somewhere else, the program will not save you.

## The high plain {#sec:cur-high-plain}

In @sec:cur-careful the careful walk came home from $k = 20$, but from 300 it did not move at all. What is different there?

At $k = 20$ the curve falls to $\mathrm{e}^{-4} = 0.018$ at the second reading, after 0.2 minutes. That is little, but the program can feel it. At $k = 300$ it is $\mathrm{e}^{-60}$, a number with 26 zeros behind the point. Whether $k$ is 300 or 301 makes no difference that a number with sixteen digits could hold. The ground is as flat as a table. In each direction the same height, $S = 2.03$, up to the horizon.

::: figure fig:cur-flat {fig=f5-05-flat-far-away width=1}
The sum of squares for the 21 points far away from the valley. To the right of 20 there is no slope left to follow. The axis of $k$ is logarithmic.
:::

Each decay has such a plain on the side of the large constants. A curve that is over before the second reading looks the same as one that is over a thousand times earlier. So with a decay, a start that is too *small* is much better than one that is too large. Many other models have a plain too. A peak that you put at a place where no peak stands feels nothing of the real one, however long you wait.

How do you notice it? The program tells you, if you read all it prints. It made no step or only one. The uncertainty is absurdly large. Or there comes a message, as from our package with the start 5000. Some programs print nothing of this. Then only the plot helps.

## More than one valley {#sec:cur-more-than-one-valley}

Until now there was one valley. For a decay with one constant that is so. For a wave it is not, and nothing in the output warns you.

Take a wave that goes up and down once in two seconds, so its frequency is 0.5 per second. We read it four times in each second for 20 seconds, 81 points without any error. You will meet such a signal in @sec:cur-where-waves, in an instrument that is worth more than a house. The model has three numbers: the frequency and two heights, one for a sine and one for a cosine. Together the two heights give the size of the wave and the moment at which it begins.

```go file=examples/F5/cmd/05-starts/main.go region=wave
// wave has two heights, p[0] and p[1], and the frequency p[2].
func wave(p []float64, t float64) float64 {
    turn := 2 * math.Pi * p[2] * t
    return p[0]*math.Sin(turn) + p[1]*math.Cos(turn)
}
```

For each frequency we can compute the best heights and the sum of squares that is left. It gives the hills and valleys of @fig:cur-many-valleys. In the middle there is a deep and narrow valley. Left and right of it are small ones, one behind the other, each with a lowest place of its own.

::: figure fig:cur-many-valleys {fig=f5-05-many-valleys width=1}
The sum of squares for each frequency. The true one is 0.5 per second. The six rings mark lowest places that are false. Computed for 81 points of a wave without error.
:::

::: definition def:cur-false-minimum (False minimum) {lean="none: a definition, with nothing to prove"}
A **false minimum** is a place where the sum of squares is lower than everywhere near it, but not as low as at another place farther away. A fit that walks downhill can end there, and it feels the same as at the right place.
:::

::: example ex:cur-false-valleys (Ten starts for one wave)
We start the fit from ten frequencies, always with the best heights for that frequency. The program says where each walk ends and how large $S$ is there.

```text
$ go run ./F5/cmd/05-starts
from 0.33  to 0.326  S 39.6
from 0.37  to 0.377  S 39.2
from 0.41  to 0.500  S 0.0
from 0.42  to 0.428  S 37.9
from 0.46  to 0.500  S 0.0
from 0.48  to 0.500  S 0.0
from 0.52  to 0.500  S 0.0
from 0.56  to 0.571  S 38.3
from 0.58  to 0.571  S 38.3
from 0.62  to 0.623  S 39.5
```

Four of ten find the wave. The others end in five false valleys, and each answer has three neat decimals. A flat line without any wave has $S = 40$. So a wave from a false valley is hardly better than no wave at all, and the column of $S$ shows it at once.
:::

Look at the starts 0.41 and 0.42. They are neighbours. The one that is farther away finds the right valley, because its first step was long and jumped over the ridge. The nearer one took a small step and fell into the hole beside it. So a near start is not always the better one. When there are many valleys, luck plays along.

::: figure fig:cur-ten-starts {fig=f5-05-ten-starts width=1}
Ten starts and ten ends. Blue walks reach 0.500. The others stop in a false valley. Output of the program `05-starts`.
:::

::: figure fig:cur-false-wave {fig=f5-05-false-wave width=1}
The answer 0.428 with its best heights, drawn through the points. In the first seconds the wave goes with the points, then against them, and at the end with them again.
:::

Where do the small valleys come from? In 20 seconds the true wave makes 10 turns. A wave with 0.428 makes 8.6. It gains a little by going with the points at both ends, and it pays for it in the middle. If you go to the next possible bargain, one more turn is lost, and a turn in 20 seconds is a step of $1/20 = 0.05$ in frequency. The valleys do lie 0.05 apart. A longer run makes them narrower and puts more of them side by side.

## Ten starts, one habit {#sec:cur-ten-starts}

The cure is almost too plain to print. Start from ten places. Here is the round of the program. Before each walk it fits the two heights at a fixed frequency, which can be done from anywhere, because the model is linear in them.

```go file=examples/F5/cmd/05-starts/main.go region=ten
starts := []float64{0.33, 0.37, 0.41, 0.42, 0.46, 0.48, 0.52, 0.56, 0.58, 0.62}
for _, start := range starts {
    heights := func(p []float64, t float64) float64 {
        return wave([]float64{p[0], p[1], start}, t)
    }
    first, err := fit.Fit(heights, t, y, []float64{0, 0})
    if err != nil {
        fmt.Println(err)
        continue
    }
    best, err := fit.Fit(wave, t, y, []float64{first.P[0], first.P[1], start})
    if err != nil {
        fmt.Printf("from %.2f  %v\n", start, err)
        continue
    }
    fmt.Printf("from %.2f  to %.3f  S %.1f\n", start, best.P[2], best.Sum)
}
```

`heights` is a model that is made inside the round. It remembers the frequency `start` of this round and leaves only two numbers free. This is how you hold a number fixed: write a model that does not have it.

Then compare the ten sums. The smallest one wins. If several starts end at the same lowest place, that is a good sign. If only one of them found it, take ten more.

One question remains, and it is the better one. Is the smallest $S$ small enough? You know roughly how exact your readings are. If a reading is wrong by about 0.02, a good curve leaves about $0.02^2$ for each point. For 81 points this makes $S \approx 0.03$. If the best of your ten starts has $S = 38$, all ten are lost, and the winner is only the best of the lost ones.

## Where waves are fitted {#sec:cur-where-waves}

Most chemists never fit a wave by hand, and yet they use such fits each week. The signal of an NMR instrument is a sum of many waves that fade. Chapter 7 shows another way to find their frequencies, one that looks at all of them at once and needs no start at all. That is one reason why it is loved so much. It gives the starting values, and then a fit can do the fine work.

It is worth remembering as a general plan. *First something coarse that cannot get lost, then something fine that can.* A table of $S$ at a hundred places, a plot with a ruler, a line of logarithms: all of them are coarse, and all of them are good starts.

::: figure fig:cur-check-start {fig=f5-05-check-start width=0.95}
For the check: a signal that rises to an end. The points are invented.
:::

::: check chk:where-you-start
1. The signal in @fig:cur-check-start follows $E(1 - \mathrm{e}^{-kt})$. Read starting values for $E$ and $k$.
2. For the same points, which start is more dangerous: $k$ ten times too small, or ten times too large?
3. A wave is measured for 50 seconds. How far apart do you expect the false valleys to lie?
4. Ten starts give ten different answers, and all ten sums $S$ are nearly the same and large. What do you conclude?
:::

A good start brings you to the lowest place of *your* model. It does not say that the model is the right one.
