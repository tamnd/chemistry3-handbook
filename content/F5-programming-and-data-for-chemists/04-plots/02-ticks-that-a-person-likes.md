---
title: Ticks that a person likes
---

You can place a point now. But whoever looks at your plot goes the other way. She sees a point and wants a number. The *ticks* are her ladder: small lines at the axis with a number at each. Where should they stand?

## Two axes for one curve {#sec:plt-ticks-two}

A program without taste divides the axis into equal parts and writes whatever comes out. In @fig:plt-good-ticks this was done on the left, with a step of 7.3 s. Nothing is wrong there. Every number stands at its right place. Now try to read the time of the blue point.

::: figure fig:plt-good-ticks {fig=f5-04-good-ticks width=1}
The same readings with ticks each 7.3 s and each 10 s. When was the blue reading taken?
:::

On the right you see it at once: half-way between 30 and 40, so 35 s. On the left the point lies a little before 36.5. Two parts of ten, perhaps, of a step of 7.3? You reach for a calculator. A good tick is one that you can count on with your head: half of it, a fifth of it, the next one, the one after that.

Which steps do people like? Look at a ruler, at the coins in your pocket, at the weights of an old balance. You find 1, 2 and 5, and then 10, 20 and 50.

::: figure fig:plt-ladder {fig=f5-04-one-two-five width=1}
The ladder of steps. It goes on for ever in both directions, and each rung is 2 or 2.5 times the one before.
:::

Why these? Between two ticks you often need a value in the middle, and you need to count along the axis without thinking. With a step of 2 you count 2, 4, 6, 8, 10. With 5 you count 5, 10, 15, 20. With a step of 3 you never meet 10 or 100. 1, 2 and 5 divide 10 without a rest, and so you always meet the tens.

## How to choose {#sec:plt-ticks-rule}

The ladder has a rung for every range. How do we find the right one? Too many ticks run into each other, and too few leave you lost between them. So we say how many we want at most, and take the smallest step that keeps to it.

::: algorithm alg:plt-ticks (Choosing ticks)
1. Say how many ticks there may be at most, $n$. For a figure in a book 5 to 8 is good.
2. Divide the range by $n$, and go down to the next power of ten.
3. Go up the ladder from there, 1, 2, 5, 10, 20 times this number, and count the ticks for each step.
4. Take the first step that needs no more than $n$ ticks.
5. The ticks are the multiples of the step that lie in the range.
:::

Notice step 5. The ticks begin at a *multiple of the step*, and not at the end of the axis. The axis may begin where the data ask for it, but the ticks stay at round numbers.

::: example ex:plt-ticks (Two ranges by hand)
*The absorbance.* The range goes from 0.0835 to 0.2217, and we want at most 8 ticks. $(0.2217 - 0.0835)/8 = 0.0173$, and the next power of ten below is 0.01. A step of 0.01 gives the ticks 0.09, 0.10 and so on to 0.22, which are 14. Too many. A step of 0.02 gives 0.10, 0.12, 0.14, 0.16, 0.18, 0.20, 0.22. These are 7, and we stop.

*A temperature.* The range goes from 273 K to 314 K, with at most 6 ticks. $41/6 = 6.8$, so we begin with 1 and find 42 ticks. A step of 2 gives 21, and a step of 5 gives 8. A step of 10 gives 280, 290, 300 and 310. Four ticks, and we stop.
:::

If you allowed 8 ticks for the temperature, you would get the step 5. There is no single right answer, and a person may choose otherwise. The rule only makes sure that whatever comes out can be read.

## The rule in Go, and a tick that got lost {#sec:plt-ticks-go}

```go file=examples/F5/plot/scale.go region=ticks
// Ticks gives the round numbers from lo to hi. It takes the smallest step
// of 1, 2, 5, 10, 20, 50 and so on that needs no more than n of them.
func Ticks(lo, hi float64, n int) []float64 {
    ticks := []float64{}
    if !(lo < hi) || n < 2 {
        return ticks
    }
    unit := math.Pow(10, math.Floor(math.Log10((hi-lo)/float64(n))))
    for _, k := range []float64{1, 2, 5, 10, 20} {
        step := k * unit
        first := math.Ceil(lo/step-1e-9) + 0 // + 0 makes 0 of -0
        last := math.Floor(hi/step + 1e-9)
        if last-first+1 <= float64(n) {
            for i := first; i <= last; i++ {
                ticks = append(ticks, i*step)
            }
            return ticks
        }
    }
    return ticks
}
```

Go through it with @alg:plt-ticks at the side. `math.Log10` is the logarithm to the base ten. `math.Floor` goes down to the next whole number, and `math.Ceil` goes up. So `unit` is the power of ten of step 2. Then `first` and `last` say which multiples of the step lie in the range. The ticks are counted before any of them is made. We print the two ranges of the example:

```go file=examples/F5/cmd/04-ticks/main.go region=ranges
fmt.Printf("%.2f\n", plot.Ticks(0.0835, 0.2217, 8))
fmt.Printf("%.0f\n", plot.Ticks(273, 314, 6))
```

```text
[0.10 0.12 0.14 0.16 0.18 0.20 0.22]
[280 290 300 310]
```

Two small things in the listing look odd, and both have a story. The first is `1e-9`. Take an axis from 0 to 0.3 with a step of 0.1. The last tick should be number $0.3/0.1 = 3$. We ask the machine:

```go file=examples/F5/cmd/04-ticks/main.go region=lost
hi, step := 0.3, 0.1
fmt.Println(hi/step, math.Floor(hi/step), math.Floor(hi/step+1e-9))
```

```text
2.9999999999999996 2 3
```

This is the rounding error of @sec:tst-equal, in a new place. The share is too small by a hair, `math.Floor` goes down to 2, and the tick at 0.3 is gone. The axis ends without a number, and no message comes. A thousand-millionth of a step brings the tick back, and it is far too small to invite a tick that does not belong there.

The second is `+ 0`. When we drew the first picture with this program, it wrote `-0` at the beginning of both axes. All tests were green at that moment. The machine has two zeros, one with a minus sign, and `math.Ceil` had returned the wrong one. They are *equal*, so a test that compares numbers cannot tell them apart. We found it by looking at the picture. Then we wrote the test that would have seen it, as @alg:tst-choose asks. A test sees what it compares, and an eye sees something else. Use both.

## When the numbers run over many powers of ten {#sec:plt-ticks-log}

The four solutions on your bench have 0.001, 0.01, 0.1 and 1 mol/L. On a common axis from 0 to 1, in a frame of 400 pixels, the first three stand at 0.4, 4 and 40 pixels from the end. The first two are one spot. For such a set you take an axis on which each *factor of ten* has the same length (@fig:plt-log). You have met it as the second ruler for the pH (@sec:lgs-second-ruler), and paper for it was printed long before there were screens (@sec:lgs-paper).

::: figure fig:plt-log {fig=f5-04-log-axis-ticks width=1}
A logarithmic axis from 0.001 to 1 mol/L. The ticks between the powers of ten are at 2 and 5 times the power.
:::

Our program needs no change for it. You give the scale the logarithms of the numbers, and the ends are −3 and 0. Two things are worth knowing. The ticks at 2 and 5 are not at equal distances: 0.002 stands at 0.30 of the way from 0.001 to 0.01, and 0.005 at 0.70. A person who does not see that the axis is logarithmic will read 0.0055 for the middle, and it is 0.0032. So write the ticks between, or say it in the caption. And there is no 0 on this axis. A reading of 0 has no place, and a program that leaves it out without a word has lost a sample for you.

## A number needs its unit {#sec:plt-unit}

A tick with "2" at it says nothing, as long as nobody says two of what. @fig:plt-unit has four ways to write the words at an axis, and two of them are traps.

::: figure fig:plt-unit {fig=f5-04-unit-on-the-axis width=1}
Four labels for the same axis. The second one can be read in two ways, and the two readings differ by a factor of a million.
:::

Look at the second line. Does "$c \times 10^3$ (mol/L)" mean that the numbers *have been* multiplied by a thousand? Then the 2 stands for 0.002 mol/L. Or are you asked to multiply them now? Then it is 2000 mol/L. Both ways are in use, and nobody can see which one the author had in mind. Take a unit that makes the power of ten unnecessary: mmol/L.

The fourth label, $c$ / (mmol/L), is a division. A concentration divided by its unit is a pure number, and it is this number that stands at the tick (@sec:rep-table). It is exact, and the volume on measurement uses it in tables. For somebody who does not know the rule, "$c$ in mmol/L" says the same in plain words. In this book we write it in this way.

::: figure fig:plt-check-ticks {fig=f5-04-check-ticks width=1}
For the check: three sets of ticks for the same range, from 0.4 to 9.7.
:::

::: check chk:ticks-that-a-person-likes
1. The range in @fig:plt-check-ticks goes from 0.4 to 9.7, and there may be 6 ticks at most. Which of the three sets does @alg:plt-ticks choose? What is wrong with the other two?
2. Which steps of the ladder lie between 0.03 and 3?
3. The axis of a plot begins at 0.4. Must there be a tick at 0.4? Why?
4. On an axis a label says "$m \times 10^{-3}$ (g)", and a point stands at 5. Name the two masses that this can mean, and write a label that has one meaning only.
:::
