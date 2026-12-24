---
title: The floor
---

Put a sheet of glass on a hill and ask how thick it is. You need to know where the ground is under the glass, and the glass hides it. A peak has the same trouble. You want the height that the substance gives. What you have is this height *plus* everything else that gives a signal at the same time.

::: definition def:pks-baseline (Baseline) {lean="none: a definition, with nothing to prove"}
The **baseline** is the signal that the instrument would have given at each moment without the substance of the peak. In this chapter we also call it the *floor*.
:::

Under a peak nobody can see it, for the substance was there. So each floor is a guess about something that did not happen. There are good guesses and bad ones.

::: figure fig:pks-kinds {fig=f5-06-kinds-of-floor width=1}
Four floors that are common: a level one, a sloping one, a bent one, and the tail of a large neighbour. The dashed line is the true floor, which we know here because the records are computed.
:::

## A slope {#sec:pks-slope}

Begin with the simplest case. The lamp of the detector warms up, and the signal without any substance climbs slowly and evenly. In @fig:pks-drag it goes from 4 mV to 10 mV in 30 s. On it stands a bell with 40 mV and $\sigma$ = 3 s, so its true area is 300.8 mV s.

::: figure fig:pks-drag {fig=f5-06-drag-the-floor width=1 interactive=drag-the-floor}
A peak on a floor that climbs. The floor in the picture is level at 4 mV, and the area comes out as 390.8 mV s. On the site you move the two ends of the floor.
:::

A level floor at 4 mV leaves a triangle under the peak: 30 s wide, 6 mV high at the right end. That is $\tfrac12 \times 30 \times 6 = \qty{90}{mV.s}$ too much, 30 percent. A level floor at 10 mV takes away the same triangle above, and gives 210.8. The straight line from 4 to 10 mV gives 300.8. Here the straight floor is right, since the true floor is straight.

The error of a wrong floor is an area of its own. It depends on the floor and on the limits, and not on the peak. It is 90 mV s for a peak of 300 and also for a peak of 30.

## From foot to foot {#sec:pks-foot}

The mouse of most programs draws a straight line between two points *on the signal*. You click where the peak begins and where it ends. It looks natural. But the first click is on the peak already.

::: law law:pks-floor-foot-to-foot (What a floor from foot to foot takes) {lean="none: the share inside the limits is a value of the error function, and the rest is one rectangle"}
On a level ground, a straight floor through two points of a bell, at $-a\sigma$ and $+a\sigma$ from the top, leaves the share
$$ \operatorname{erf}\!\left(\frac{a}{\sqrt2}\right) - \frac{2a}{\sqrt{2\pi}}\,\mathrm{e}^{-a^2/2} $$
of the area of the bell.
:::

The first term is what the limits hold, 95.4 percent for $a = 2$. The second one is a rectangle that lies under the straight line. Do it by hand for $a = 2$. The feet are $\mathrm{e}^{-2}$ = 0.135 of the height. The rectangle is $4\sigma$ wide, so it has $0.541\,h\sigma$. The whole bell has $2.507\,h\sigma$. The rectangle is 21.6 percent of it, and $95.4 - 21.6 = 73.9$ percent remain, with the digits that we left out.

| Feet at | the limits hold | with a floor from foot to foot |
| ---- | ---- | ------ |
| ±1.5 $\sigma$ | 86.6 % | 47.8 % |
| ±2 $\sigma$ | 95.4 % | 73.9 % |
| ±2.5 $\sigma$ | 98.8 % | 90.0 % |
| ±3 $\sigma$ | 99.7 % | 97.1 % |
| ±4 $\sigma$ | 100.0 % | 99.9 % |

::: figure fig:pks-foot-to-foot {fig=f5-06-foot-to-foot width=1}
A bell with feet at ±2 $\sigma$. The straight floor takes the blue rectangle away, and the limits cut off the two small corners.
:::

So the straight floor is more hungry than the limits. If you want it to cost less than 1 percent, the feet must stand 3.4 $\sigma$ from the top. Go out until the signal is flat, and then a little further.

## On the tail of a large one {#sec:pks-on-a-tail}

Back to the two people of the opening. Now we can say what they did.

::: example ex:pks-floor-on-a-tail (0.41 or 1.0)
A small peak has its top at 10.0 min. It is 2.0 mV high, with $\sigma$ = 0.20 min, so the true area is $2.5066 \times 2.0 \times 0.20 = \qty{1.00}{mV.min}$. It stands on the tail of a large peak. The tail is 2.0 mV high at 9.2 min, and in each 0.60 min it falls to $1/\mathrm{e}$, a bit more than a third. Both people chose the limits 9.2 and 10.8 min, which is ±4 $\sigma$. These are fine limits.

*The first one* draws a straight line from foot to foot. The feet are 2.00 mV and 0.14 mV. Under the line lie $1.6 \times (2.00 + 0.14)/2 = \qty{1.71}{mV.min}$.

*The tail* holds less, because it hangs below the straight line like a slack rope. Its area is $0.60 \times (2.00 - 0.14) = \qty{1.12}{mV.min}$ (@sec:are-end-moves).

The straight line takes 0.59 mV min too much. There remain $1.00 - 0.59 = 0.41$. That is 41 percent of the peak. *The second one* let the program continue the tail, and got 1.0.
:::

::: figure fig:pks-floor-on-tail {fig=f5-06-floor-on-a-tail width=1}
The small peak on the tail, enlarged. The straight floor cuts through the peak. The piece between the two floors is larger than what the straight floor leaves over.
:::

The program does the same with three floors. A floor is a function, so a tail can be a floor just as well as a line.

```go file=examples/F5/cmd/06-floors/main.go region=floors
straight := peaks.Line(9.2, left, 10.8, right)
level := peaks.Level(right)
tail := func(x float64) float64 { return left * math.Exp(-(x-9.2)/0.6) }
for _, floor := range []peaks.Floor{straight, level, tail} {
    area, err := peaks.Area(x, y, 9.2, 10.8, floor)
    if err != nil {
        fmt.Println(err)
        return
    }
    fmt.Printf("%7.2f", area)
}
```

```text
$ go run ./F5/cmd/06-floors
   0.41   1.90   1.00   height 2, feet 2.001 and 0.140, times 9.20 and 10.80
  -0.49   0.99   0.10   height 0.2, feet 2.000 and 0.139, times 9.20 and 10.80
```

Three floors, three areas: 0.41, 1.90 and 1.00. The level floor at the right foot counts most of the tail as if it were peak.

Now look at the second line. We made the small peak ten times smaller and changed nothing else. The straight floor still takes 0.59 away, and there was only 0.10 to take from. The "area" is −0.49. A negative amount of a substance does not exist, so here you see at once that something is wrong. With the higher peak nothing warned you.

::: figure fig:pks-negative {fig=f5-06-negative-area width=1}
The peak with a tenth of the height. The straight floor lies above the signal over most of the way, and the sum is below zero.
:::

::: pitfall pit:pks-looks-right (It looks right)
A straight line from foot to foot touches the curve at both ends and looks tidy. A floor that bends looks as if somebody had invented it. The eye likes the straight line, but the eye has no idea what the large peak does under the small one. Ask what the signal would do without the substance, and not which line looks tidy.
:::

## Ask the instrument {#sec:pks-ask}

The best floor is not drawn. It is measured. Run the same solvent through the same column with everything in it but the substance. That is a blank, as in @def:tru-blank, only that now it is a whole record. Subtract it reading by reading.

::: figure fig:pks-without-sample {fig=f5-06-run-without-sample width=1}
Two records from one laboratory, from 3 to 7 min. The upper one has 0.1 mg/mL of a furan. The lower one is the blank: 1 mg/mL of the sugar from which the furan is made, in the same solvent, and no furan. Both stand on nearly the same long tail of the solvent. Data: Fischer and others 2023 [@fischer2023].
:::

In @fig:pks-without-sample the tail of the solvent is nearly the same in both runs, and the peak at 4.9 min is only in one. So the blank tells us what lies under the peak. The peaks before 4 min are not our concern. They come from other things in the two solutions, and they are over when the furan comes. A blank costs time, and it does not know everything: the column may have changed since then, and a sample from a river has more in it than the blank. But it is a floor for which you can give a reason.

If there is no blank, look for quiet places. Before and after the peaks there are parts of the record where nothing comes. Take the mean of ten or more readings in each, and draw the floor through these means. With two quiet places it is a line. With more it is a chain of lines, or a curve fitted as in Chapter 5.

::: figure fig:pks-quiet {fig=f5-06-floor-from-quiet-places width=1}
A floor that drifts, found from four quiet places. The peaks were left out of the fit. The record is computed.
:::

Here is an order that works.

1. A blank, run on the same day.
2. A curve through quiet places on both sides, if the ground is smooth.
3. The tail of the neighbour, continued under the small peak.
4. A straight line, but only between places where the signal has come to rest.

And if two fair floors give two areas, the difference is a part of the result. Write it beside the area. An area of 1.00 where a second fair floor gives 0.93 is not known better than to about 7 percent, even if the program prints six digits.

::: misconception mis:pks-i-see-the-floor (I can see where the floor is)
*The idea:* you only have to look closely, and then it is clear where the peak begins.

*What is true:* what you see depends on the scale of the picture. Make the picture ten times higher, and the peak begins earlier and ends later (@fig:pks-draw-by-hand). A person who knows the wanted result sees the floor where it helps. Write down the rule for the floor before you look at the area, and use the same rule for the sample and for the standards (@sec:pks-ask).
:::

::: figure fig:pks-draw-by-hand {fig=f5-06-error-draw-by-hand width=1}
One peak at two scales. On the left it seems to begin at 8 s. On the right, with the height ten times larger, it begins at 4 s.
:::

::: figure fig:pks-check-floor {fig=f5-06-check-floor width=1}
For the check: one record and three floors.
:::

::: check chk:the-floor
1. Which floor in @fig:pks-check-floor would you defend, and with which sentence?
2. A floor is 0.5 mV too low under a peak that is 40 s wide between its limits. How much area is added? What share is it for a peak of 2000 mV s, and for one of 50?
3. You put the feet of a straight floor at ±2 $\sigma$, both for the sample and for the standard. Both are bells of the same width. Is the ratio of the areas wrong?
4. Why can an area be negative, and what does it tell you?
:::
