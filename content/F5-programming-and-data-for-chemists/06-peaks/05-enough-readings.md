---
title: Enough readings
---

Rain falls on a roof, and you look out of the window once an hour. If it rains all day you will know it. A shower of ten minutes will most likely pass while you are not looking, and if you happen to see it, you may think that it rained for an hour. Between two looks you know nothing. How often must you look at a peak?

## The step {#sec:pks-step}

::: figure fig:pks-readings-on {fig=f5-06-readings-on-a-peak width=1}
One peak with 20, 6 and 3 readings between −3 and +3 $\sigma$. The straight tops of the strips are the picture that the program has of the peak.
:::

With 20 readings the strips follow the curve. With 6 the slanted tops leave gaps, and at the top a piece is missing. You would expect that the area is a few percent too small. It is not. On the two slopes below, where the curve is hollow, the straight tops lie above it, and there the strips have too much. For a bell the two errors cancel almost completely.

Almost, and only for a while. With wide steps it matters where the first reading falls. It may hit the top or miss it, and you cannot choose.

::: figure fig:pks-slide {fig=f5-06-slide-the-readings width=1}
One step of 2.5 $\sigma$, with the first reading at five places. The five areas go from 91.5 to 108.5 percent of the true one.
:::

So we ask for the worst case. The program tries 200 places for the first reading and keeps the largest error.

```go file=examples/F5/peaks/plan.go region=worst
// Worst gives the largest error of the area of a bell, as a share, for readings with
// this step. The width of the bell is 1, and the first reading comes at 200 places.
func Worst(step float64) (float64, error) {
    largest := 0.0
    exact := math.Sqrt(2 * math.Pi)
    for k := range 200 {
        x := Times(-10*step+float64(k)*step/200, 10*step+step, step)
        area, err := Area(x, Sum(x, Bell(1, 0, 1)), x[0], x[len(x)-1], Level(0))
        if err != nil {
            return 0, err
        }
        largest = max(largest, math.Abs(area/exact-1))
    }
    return largest, nil
}
```

::: example ex:pks-step (The worst error for a step)
The step is given in units of $\sigma$.

```text
$ go run ./F5/cmd/06-step
step in sigma   worst error of the area
            1   0.00 %
          1.5   0.03 %
            2   1.44 %
          2.5   8.50 %
            3   22.34 %
```

One reading in each $\sigma$ is plenty, and one in each $2\sigma$ costs 1.4 percent at worst. Then the error grows fast. A peak from foot to foot is about $6\sigma$ wide. So six readings across a peak are enough for the area, if the peak is a bell and if there is no noise.
:::

::: figure fig:pks-error-step {fig=f5-06-error-against-step width=1}
The worst error of the area against the step. Each mark on the vertical axis is a tenth of the one above it. From 2 to 1 $\sigma$ the error falls by a factor of almost three million.
:::

Why do most programs take 10 to 20 readings? For the area they are not needed. They are needed for all the rest. With six readings the highest one can miss the top by half a $\sigma$, and there the bell is 12 percent lower. The height, the time of the top, the asymmetry and the valley all need the shape. And a tail or a second peak has to be *seen* before you can treat it.

A rule for planning: find the narrowest peak that you care about, measure its width at half height, and take at least five readings in this width. That is a step of $0.5\sigma$.

## Noise in the strips {#sec:pks-strip-noise}

Each reading trembles a little. How much does the sum of the strips tremble?

::: derivation der:pks-noise-of-an-area (The noise of a sum of strips)
$N$ readings with the step $\Delta$ lie between the limits. In the sum of the strips each reading stands in two strips, with half the step in each, so it counts with the weight $\Delta$. The first and the last reading have one strip only and count with $\Delta/2$.

Each reading has the standard uncertainty $u$, and the readings tremble independently. Then the squares add. For many readings the two ends do not matter much, and
$$ u_\text{strips} = \sqrt{N}\,\Delta\,u. $$

The time between the limits is $W = N\Delta$. Put $\Delta = W/N$ in, and it reads
$$ u_\text{strips} = \frac{W u}{\sqrt{N}}. $$

A wider window makes it worse. More readings in the same window make it better, as the square root, in the way of @law:sca-mean-of-many.
:::

Look at the first form and at the area of a bell, $2.507\,h\sigma$. With $W = 6\sigma$, a step of $0.2\sigma$ and noise of 1 percent of the height there are 30 strips. The uncertainty is $\sqrt{30} \times 0.2 \times 0.01\,h\sigma = 0.011\,h\sigma$, and this is 0.44 percent of the area. The program below gets 0.43, since it counts the two ends with half a step. The area is better than each of its readings.

```go file=examples/F5/peaks/plan.go region=noise
// Noise gives the standard uncertainty of an area when each reading has the
// standard uncertainty u, and the floor is known.
func Noise(x []float64, from, to, u float64) float64 {
    weight := map[int]float64{} // how much time each reading stands for
    for i := 1; i < len(x); i++ {
        middle := (x[i-1] + x[i]) / 2
        if middle < from || middle > to {
            continue
        }
        weight[i-1] = weight[i-1] + (x[i]-x[i-1])/2
        weight[i] = weight[i] + (x[i]-x[i-1])/2
    }
    squares := 0.0
    for _, w := range weight {
        squares = squares + w*w*u*u
    }
    return math.Sqrt(squares)
}
```

It is the derivation in Go: first the weight of each reading, then the sum of the squares. It also works when the steps are not even.

But we forgot something, and it is the larger part. The floor is made of readings as well.

::: example ex:pks-noise (A floor on two feet)
The floor is a straight line between two feet. If each foot is one reading, the middle of the line has the uncertainty $u/\sqrt2$. This error is the same for all strips. It does not cancel, and it counts over the whole width: $W u/\sqrt2$. If each foot is the mean of ten readings, it is $W u/\sqrt{20}$.

```text
$ go run ./F5/cmd/06-noise
step   strips   floor from 1 reading at each foot   from 10
0.05   0.22 %             1.71 %                   0.58 %
 0.1   0.31 %             1.72 %                   0.62 %
 0.2   0.43 %             1.75 %                   0.69 %
 0.5   0.68 %             1.82 %                   0.86 %
   1   0.94 %             1.93 %                   1.08 %
```

At a step of 0.2 $\sigma$ the strips give 0.43 percent. With a floor on two readings the area has 1.75 percent, four times as much.
:::

Now you see why more and more readings on the peak do not help. The first column falls, and the second one stays where it is. Ten quiet readings at each foot do more for the area than ten times as many on the top.

::: figure fig:pks-noise-strips {fig=f5-06-noise-in-strips width=1}
Twenty noisy records of one peak, and their areas with a known floor. The noise is 1 percent of the height, so you see it as a rough line. The areas scatter by less than half a percent. The records are computed.
:::

::: misconception mis:pks-smooth-first (Smooth it first, then the area is better)
*The idea:* noise makes the area bad. So take the noise away with a filter, and the area gets better.

*What is true:* the sum of the strips is a mean already, and the noise cancels in it. A running mean over nine readings, for a peak with $\sigma$ = 5 readings, leaves the area as it was. It takes 12 percent of the height away and makes the peak 14 percent wider (@sec:pks-strip-noise). It can close the valley to a neighbour. Smooth a copy for the eye, and count the area on the readings. We looked for no study on how common this idea is; it is our guess that it is common, since the button is there.
:::

## The smallest area that means anything {#sec:pks-smallest}

A program always gives a number. Put limits on an empty part of the record, and it will report an area, a small one, perhaps a negative one. When is an area a peak?

Compute the uncertainty of an area for a window with nothing in it, with the same limits and the same kind of floor. Or, better, let the instrument tell you: put the same limits on ten empty places of a blank, and look how much the ten areas scatter. Call this scatter $u_0$. Chemists take an area seriously when it is larger than about $3u_0$, and they write a number for it when it is about $10u_0$. In between you may say "there is something" and not how much. What to write for a result below the limit is in @mis:cal-not-found-is-zero.

Such a number holds for a floor of the right shape. It says nothing about a floor of the wrong shape. The 0.59 that the straight line took in @sec:pks-on-a-tail is not noise, and no number of readings makes it smaller.

## The plan for a record {#sec:pks-plan}

You are going to measure, and the peak is not there yet. What do you decide beforehand?

1. How wide is the narrowest peak that you care about? The step is a fifth of its width at half height, or less.
2. How long is the quiet part before the first peak and after the last one? Let the record run until it is flat, and then ten readings more.
3. Is there a blank? Run it with the same step and the same length.
4. How close is the nearest neighbour? Below $R_\mathrm{s}$ = 1.5 a cut costs a small peak something. A better column beats a better program.
5. Which floor, which limits? Write the rule down now, before you know the areas.

And beside each area in your notebook stand five things: the limits, the kind of floor, how it was cut from its neighbours, the number of readings, and what a second fair floor would give. Then the two people of the opening would not have to argue. They would see at once that one of them drew a straight line, and that the ground was not straight.

::: check chk:enough-readings
1. A peak has a width at half height of 3 s. Which step do you choose, and how many readings lie then between ±3 $\sigma$?
2. The noise of each reading gets half as large. What happens to the noise of the area?
3. You take four times as many readings in the same time, and the noise of each stays. What happens to the noise from the strips? And to the noise from a floor on one reading at each foot?
4. A program reports an area of 12 for a place where the ten empty windows scatter by 8. What do you write?
:::
