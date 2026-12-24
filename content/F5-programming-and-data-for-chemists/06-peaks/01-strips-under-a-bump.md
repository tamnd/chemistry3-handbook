---
title: Strips under a bump
---

A lamp shines through a thin glass cell, and a liquid flows through the cell. As long as the liquid is clear, the detector behind it shows zero. Then something comes that takes light away. The signal climbs, passes a top and falls back. After twelve seconds it is over. How much came by?

At each moment the height of the signal says how much is in the cell now. So a high signal for one second counts as much as half the signal for two seconds. Height times time is what adds up, and that is an area (@sec:are-peak).

## Seven readings {#sec:pks-seven}

The detector does not draw a curve. It writes down a number every two seconds:

| Time in s | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
| ---- | -- | -- | -- | -- | -- | -- | -- |
| Signal in mV | 1 | 14 | 61 | 100 | 61 | 14 | 1 |

Join the points with straight lines, and drop a line from each reading to the ground. Six strips stand there, each 2 s wide. The top of a strip is slanted, so its area is the width times the mean of its two sides. The first one has $2 \times (1 + 14)/2 = \qty{15}{mV.s}$. Take a pencil and do the other five.

You should find 15, 75, 161, 161, 75 and 15. Their sum is 502 mV s. These are readings of a bell with $h$ = 100 mV and $\sigma$ = 2 s, rounded to whole numbers, and the exact area of the bell is 501.3 mV s. Six strips, and the sum is right to one part in 700. This is better than strips deserve, and @sec:pks-step shows where the luck ends.

::: figure fig:pks-strips {fig=f5-06-strips width=1}
Twelve strips under the same bell, now with a reading every second. The number in each strip is its area in mV s.
:::

::: algorithm alg:pks-trapezoid (The area of a peak)
1. Choose two limits, a first time and a last time.
2. Choose a floor: a height for each time between the limits.
3. For each strip between the limits, take the height above the floor at its left side and at its right side.
4. The strip has its width times the mean of the two heights.
5. Add the strips. Where the signal lies below the floor, the height is negative, and it is added as it is.
:::

Steps 3 to 5 are for a machine. Steps 1 and 2 are for you. The word "choose" stands in both of them.

## Nine lines {#sec:pks-nine-lines}

First the program needs to know what a floor is. It must be able to ask: how high is the floor at this time? That is a question with a number as the answer, so a floor is a function. We give this kind of function a name of its own, and we write two floors that will be needed all the time.

```go file=examples/F5/peaks/peaks.go region=floor
// Floor gives the height of the floor at the time x.
type Floor func(x float64) float64

// Level is a floor with the same height at all times.
func Level(height float64) Floor {
    return func(x float64) float64 { return height }
}

// Line is a straight floor through two points.
func Line(x1, y1, x2, y2 float64) Floor {
    slope := (y2 - y1) / (x2 - x1)
    return func(x float64) float64 { return y1 + slope*(x-x1) }
}
```

Both `Level` and `Line` are functions that give a function back, as the scale of a plot did in Chapter 4. `Level(0)` is the ground of the pencil sum. Now the area itself:

```go file=examples/F5/peaks/peaks.go region=area
// Area adds the strips between the signal and the floor, from one limit to the other.
func Area(x, y []float64, from, to float64, floor Floor) (float64, error) {
    if err := check(x, y, from, to, floor); err != nil {
        return 0, err
    }
    sum := 0.0
    for i := 1; i < len(x); i++ {
        middle := (x[i-1] + x[i]) / 2
        if middle < from || middle > to {
            continue // this strip lies outside the limits
        }
        left := y[i-1] - floor(x[i-1])
        right := y[i] - floor(x[i])
        sum = sum + (x[i]-x[i-1])*(left+right)/2
    }
    return sum, nil
}
```

The loop begins with `i := 1`, because a strip needs the reading before it. Seven readings give six strips. For the third strip `i` is 3, `x[2]` is 4 and `x[3]` is 6. The heights are 61 and 100, and 161 is added to the sum. `continue` goes on with the next strip at once. A strip belongs to the peak when its *middle* lies between the limits, so each strip is in or out as a whole, and no strip is counted for two neighbours.

::: figure fig:pks-strip-code {fig=f5-06-strip-code width=1}
The lines of the program that add, and what each of them does with the third strip.
:::

The whole program is in the folder `examples/F5/peaks` of the repository of this book. Now run it with the seven readings.

```go file=examples/F5/cmd/06-strips/main.go region=strips
time := []float64{0, 2, 4, 6, 8, 10, 12}       // s
signal := []float64{1, 14, 61, 100, 61, 14, 1} // mV
area, err := peaks.Area(time, signal, 0, 12, peaks.Level(0))
if err != nil {
    fmt.Println(err)
    return
}
fmt.Printf("area %.1f mV s\n", area)
```

```text
$ go run ./F5/cmd/06-strips
area 502.0 mV s
found the limits 0 and 15, and the record goes from 0 to 12
reading 4: found time 3 after 4, and the times must grow
```

The first line is the pencil sum. The other two come from breaking it. We asked for the area up to 15 s, where there are no readings. Then we put a wrong time into the table. In both cases a program without the function `check` would print an area, and it would look like any other. In the second case it would add a strip with a negative width and say nothing.

## Where does it end? {#sec:pks-limits}

A bell never reaches zero. It gets lower and lower on both sides, for ever. The limits cut something off, wherever you put them. How much?

::: example ex:pks-limits (What the limits hold)
A bell is cut at the same distance on both sides of its top. Which share of the area lies between the cuts? The program does it with thin strips, 0.01 $\sigma$ wide, and with the bell of height 1 and width 1.

| Limits | inside |
| ---- | ------ |
| ±1 $\sigma$ | 68.3 % |
| ±1.5 $\sigma$ | 86.6 % |
| ±2 $\sigma$ | 95.4 % |
| ±2.5 $\sigma$ | 98.8 % |
| ±3 $\sigma$ | 99.7 % |

You need not know $\sigma$ in seconds beforehand. Measure the width of the peak at half its height and divide it by 2.355 (@sec:are-gauss). For the seven readings the width is about 4.7 s, so $\sigma$ is 2 s. Limits that lose less than 1 percent stand 2.6 $\sigma$ away from the top, here 5.2 s on each side.
:::

::: figure fig:pks-share-inside {fig=f5-06-share-inside width=1}
Four pairs of limits, what they hold, and what they leave outside.
:::

A peak that looks finished at ±2 $\sigma$ is not. There the signal is still at 13.5 percent of its height, and 4.6 percent of the area lies outside. At ±3 $\sigma$ it is at 1.1 percent of the height. On a screen that shows the whole peak you would hardly see it.

::: figure fig:pks-move-the-limits {fig=f5-06-move-the-limits width=1 interactive=move-the-limits}
A bell with limits at −1.5 and +2.5 $\sigma$. The share between them is 92.7 percent. On the site you move each limit and read the share.
:::

Should the limits then be as far away as possible? No. Outside the peak there is nothing to win, but the readings there have noise, and a floor that is a little wrong is wrong for a longer time. @sec:pks-strip-noise puts a number on this. For a bell, 3 $\sigma$ on each side is a good place, and a peak with a tail needs more room at the back (@sec:pks-tail-limits).

::: misconception mis:pks-area-measured (The instrument measured the area)
*The idea:* the area stands in the report of the instrument with five digits. So it was measured, like the temperature.

*What is true:* the readings were measured. The area is computed from the readings, two limits and a floor, and a person or a set of rules chose the last three. For this peak the choice of limits can take away 0.3 or 4.6 percent (@sec:pks-limits), and the next section shows that the floor can take more than half. We looked for a study on how often learners think so, and found none.
:::

::: figure fig:pks-area-is-given {fig=f5-06-error-area-is-given width=1}
The wrong idea and the true way. Between the readings and the number stand two choices, and the report should name them.
:::

::: figure fig:pks-check-limits {fig=f5-06-check-limits width=1}
For the check: one bell and three pairs of limits.
:::

::: check chk:strips-under-a-bump
1. In @fig:pks-check-limits, which pairs of limits lose less than 1 percent of the area?
2. A record has 40 readings. How many strips has it?
3. A peak has a width of 9.4 s at half height, and its top is at 200 s. Where do you put the limits, if you may lose 0.3 percent?
4. In `Area`, what would happen if the loop began with `i := 0`?
:::
