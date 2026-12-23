---
title: A peak with a tail
---

A school class walks through a market. At the entrance all children are together. At the exit most of them come in one bunch, and then, for a long time, one here and two there. They stopped at the stand with the sweets. Nobody came out earlier for it. The class got a tail, and a tail is always at the back.

Many peaks look like this. In a column, most grains let a molecule go after a moment. A few places hold it much longer. A molecule that meets such a place comes later, and none comes earlier.

::: figure fig:pks-tail-from {fig=f5-06-where-a-tail-comes-from width=1}
Molecules in a column, shown much too large and far too few. Some places on the grains hold a molecule for a longer time. The molecules that met one come out last.
:::

## Front half and back half {#sec:pks-halves}

A bell is the same on both sides of its top. To say how far a peak is from this, chemists compare the two halves near the ground.

::: definition def:pks-asymmetry (Asymmetry of a peak) {lean="none: a definition, with nothing to prove"}
Draw a level line at one tenth of the height of the peak. The **peak asymmetry** is the part of this line behind the top, divided by the part in front of the top:
$$ A_\mathrm{s} = \frac{b}{a}. $$
:::

::: figure fig:pks-front-back {fig=f5-06-front-and-back width=1}
The two halves at a tenth of the height. For this peak the asymmetry is 2.06.
:::

A bell has the asymmetry 1. Above 1 the peak has a tail, below 1 it has a slow front. There are other numbers with similar names, measured at one twentieth of the height or put together in another way. So write down which one you used.

By hand you need a ruler. The program walks. It starts at the highest reading and goes down the front until the signal is below the level. There it stands between two readings, and it takes the place on the straight line between them. Then it does the same at the back.

```go file=examples/F5/peaks/tail.go region=halves
// Halves gives the front half and the back half of a peak at a share of its height.
// Asymmetry is the back half over the front half, at the share 0.1.
func Halves(x, y []float64, from, to, share float64, floor Floor) (float64, float64, error) {
    top, err := topReading(x, y, from, to, floor)
    if err != nil {
        return 0, 0, err
    }
    above := func(i int) float64 { return y[i] - floor(x[i]) }
    level := share * above(top)
    i := top
    for i > 0 && x[i] > from && above(i) > level {
        i-- // down the front
    }
    j := top
    for j < len(x)-1 && x[j] < to && above(j) > level {
        j++ // down the back
    }
    if above(i) > level || above(j) > level {
        return 0, 0, fmt.Errorf("the signal does not fall to %v of the height on both sides", share)
    }
    front := x[i] + (x[i+1]-x[i])*(level-above(i))/(above(i+1)-above(i))
    back := x[j] - (x[j]-x[j-1])*(level-above(j))/(above(j-1)-above(j))
    return x[top] - front, back - x[top], nil
}
```

`topReading` is left out here. It is a small function that finds the number of the highest reading between the limits. Try the walk on the seven readings of @sec:pks-seven. A tenth of the height is 10 mV. On the way down the front, 14 is above it and 1 is below. So the place lies between 0 and 2 s, at $2 \times 9/13$ = 1.4 s. The top is at 6 s, and the front half is 4.6 s. The back half is the same.

## What the tail does to the numbers {#sec:pks-tail-numbers}

To see what is safe we need peaks whose truth we know. Take a bell with the width $\sigma$, and let each part of it come later by a waiting time. Short waits are common and long ones rare: their number falls to $1/\mathrm{e}$ in the time $\tau$. The result is a bell with a tail. Chemists use this shape a lot for columns [@wikipediaexgaussian2026].

::: figure fig:pks-grow {fig=f5-06-grow-a-tail width=1 interactive=grow-a-tail}
One area with a tail that grows. In the picture $\tau = \sigma$. The dashed bell has the same area and no tail. On the site you make the tail longer and read the top, the height, the asymmetry and the area.
:::

::: example ex:pks-tail (Which number is safe?)
The area is always 100, and $\sigma$ is 1. The program gives the peak a longer and longer tail and measures it. "Height x width" is the quick way to an area without strips: $1.0645\,h\,w_{1/2}$ with the width at half height, which is right for a bell (@der:are-gauss).

```text
$ go run ./F5/cmd/06-tail
tail   top at   height   asymmetry   height x width   area
   0     0.00    39.89        1.00            100.0  100.0
 0.5     0.43    36.40        1.09             99.2  100.0
   1     0.70    31.28        1.36             96.3  100.0
   2     1.02    23.76        2.06             90.7  100.0
   3     1.21    19.06        2.77             87.3  100.0
```

With $\tau = 2\sigma$ the height has lost 40 percent, and the quick way misses 9 percent. The strips do not care about the shape. They give 100 each time.
:::

The top moves, too. Nothing about the substance has changed, and yet the peak seems to come later, by 0.7 $\sigma$ when $\tau = \sigma$. If you know a substance by the time of its top, a column that gets old will confuse you.

::: figure fig:pks-top-moves {fig=f5-06-top-moves width=1}
The place of the top against the length of the tail. On the right, the tops lie on the old bell: a peak with a tail has its top where it crosses the bell without a tail.
:::

::: figure fig:pks-height-or-area {fig=f5-06-height-or-area width=1}
Five peaks with one amount. Each is wider than the one before. The heights fall from 39.9 to 16.0, and each area is 100.
:::

Why do people use heights at all? The height needs one reading and hardly any limits. For a small peak that sits close to a large one, the height often suffers less than the area, since the neighbour reaches the top less than it reaches the foot. A height is fair if the shape is the same in the sample and in the standards. Then the factor between height and area is the same, and it drops out. So the rule is not "area good, height bad". It is this: the area forgives a change of the shape, and the height forgives a bad floor and a near neighbour.

## Room for the tail {#sec:pks-tail-limits}

The area is safe only if all of it lies between the limits. A tail needs room.

| $\tau$ | from $3\sigma$ before the top to $3\sigma$ behind it | to $6\sigma$ behind it | 99 percent are reached at |
| ---- | ------ | ---- | ---- |
| 0.5 $\sigma$ | 99.1 % | 99.8 % | 2.8 $\sigma$ |
| 1 $\sigma$ | 95.6 % | 99.5 % | 4.4 $\sigma$ |
| 2 $\sigma$ | 84.4 % | 96.2 % | 8.4 $\sigma$ |
| 3 $\sigma$ | 73.6 % | 90.0 % | 12.8 $\sigma$ |

And now both errors of this chapter work together. If you stop at $3\sigma$ behind the top and draw a straight floor from foot to foot there, a tail with $\tau = 2\sigma$ leaves you 59 percent. The limit cuts the tail off, and the floor takes what stands on it.

::: pitfall pit:pks-limits-by-eye (The tail is thin, so it is little)
A tail is low, and the eye says that it holds nearly nothing. But it is long. With $\tau = 2\sigma$ the part more than $3\sigma$ behind the top is never higher than a third of the top, and it holds 15 percent of the area.
:::

Look again at the blank in @fig:pks-without-sample. A tail can also come from something that is not your substance. Then more room only gives you more of the other one. You decide by looking at a blank and not by the length of the tail.

::: figure fig:pks-check-tail {fig=f5-06-check-tail width=1}
For the check: a peak on squared paper, with a line at a tenth of the height.
:::

::: check chk:a-peak-with-a-tail
1. Read the asymmetry of the peak in @fig:pks-check-tail.
2. A column gets old, and all peaks get longer tails. Which of these stay, if the limits are wide enough: top time, height, area?
3. The peaks of your sample and of your standards have the same shape. A neighbour stands close. Would you take the height or the area?
4. Say that sticky places are the only thing that spoils the shape. Can a peak then have a slow front and no tail? Give the reason.
:::
