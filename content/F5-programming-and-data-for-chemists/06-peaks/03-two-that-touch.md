---
title: Two that touch
---

Two people walk through the same snow, one close behind the other. Where their tracks overlap, no footprint tells you whose it was first. Peaks do the same. Between two tops that stand close together, each reading is the sum of both substances, and the detector does not say how much came from which.

## Straight down from the valley {#sec:pks-cut}

The oldest way out needs one line.

::: definition def:pks-perpendicular-drop (Perpendicular drop) {lean="none: a definition, with nothing to prove"}
The **perpendicular drop** is a vertical line from the lowest reading between two peaks to the floor. Everything before the line counts for the first peak, and everything after it for the second one.
:::

People did this with a ruler, and then they cut the paper along the line and weighed the pieces. The programs of today do the same without scissors, and in most of them it is what you get if you change nothing [@forssen2026].

To say how close two peaks are, count the distance of their tops in units of $4\sigma$. Chemists call this number the *resolution* $R_\mathrm{s}$. With $R_\mathrm{s}$ = 1 the tops are $4\sigma$ apart.

::: figure fig:pks-valley-cut {fig=f5-06-valley-cut width=1}
Two peaks with $R_\mathrm{s}$ = 1, the second with a fifth of the height. The line stands at the valley. The two coloured areas are on the wrong side of it.
:::

Now look at your guess from the beginning of the chapter. The line is wrong on both sides. Behind it lies the last foot of the large peak, and the small one gets it as a present. In front of it lies the first foot of the small one, and this is lost to the large peak. Which of the two is larger?

If both peaks are the same, the line stands in the middle, and the two gifts are equal. If the second one is smaller, the valley moves. It goes *towards* the small peak, because the large slope reaches further. So the line cuts more off the small one than the large one gives back. For the peaks of @fig:pks-valley-cut the small one gets 2.8 percent of its own area as a present, and it loses 7.2 percent. It ends with 95.5 percent. (Each number is rounded from more digits: 2.76, 7.23 and 95.53.)

::: figure fig:pks-who-gives {fig=f5-06-who-gives-to-whom width=1}
The account of the small peak: what it gets, what it loses, and what is left.
:::

The program finds the valley as you do it with a finger. It goes through the readings between the two tops and remembers the lowest one.

```go file=examples/F5/peaks/cut.go region=valley
// Valley gives the time of the lowest reading between two tops.
// The times of the two tops go in.
func Valley(x, y []float64, first, second float64) (float64, error) {
    low := -1 // the number of the lowest reading; -1 says that there is none yet
    begin, end := -1, -1
    for i := range x {
        if x[i] < first || x[i] > second {
            continue
        }
        if begin < 0 {
            begin = i
        }
        end = i
        if low < 0 || y[i] < y[low] {
            low = i
        }
    }
    if low < 0 || low == begin || low == end {
        return 0, fmt.Errorf("no valley between %v and %v: the lowest reading is not inside",
            first, second)
    }
    return x[low], nil
}
```

The last `if` is the important one. If the lowest reading is the first or the last of the range, the signal goes only down or only up between the tops. Then there is no valley, and the function says so. Without this line it would give back a time, and somebody would cut there.

::: example ex:pks-drop (What the cut costs)
The first peak has the height 1. The second one has the height 1, a fifth or a twentieth, and the same width. We make the sum, cut it at the valley, and compare the area behind the cut with the true one. The program prints the share that the second peak gets.

```text
$ go run ./F5/cmd/06-cut
small/large   Rs   valley at   share of the small area
         1  0.75      1.50   100.0 %
         1  1.00      2.00   100.0 %
         1  1.25      2.50   100.0 %
         1  1.50      3.00   100.0 %
       0.2  0.75   no valley between 0 and 3: the lowest reading is not inside
       0.2  1.00      2.54   95.5 %
       0.2  1.25      2.88   99.3 %
       0.2  1.50      3.30   99.9 %
      0.05  0.75   no valley between 0 and 3: the lowest reading is not inside
      0.05  1.00      3.04   85.6 %
      0.05  1.25      3.22   97.6 %
      0.05  1.50      3.56   99.6 %
with a tail: valley at 6.60, share of the small area 176 %
```

With a distance of $R_\mathrm{s}$ = 1.5 the cut is good to half a percent even for the smallest. With 1.0 the twentieth loses a seventh of its area.
:::

::: figure fig:pks-push {fig=f5-06-push-them-together width=1 interactive=push-them-together}
Two peaks with heights 1 and 0.2 and the line from the valley. In the picture $R_\mathrm{s}$ is 1.25, and the small one gets 99.3 percent. On the site you push the peaks together and choose the small height.
:::

Two researchers from Karlstad tried this on 40,000 computed pairs of bells of one width. In 35,465 of them there was a valley. The cut was good to 1 percent in 80 percent of the cases, and it was wrong by more than 5 percent in 7 percent of them. The small peak was the one that lost. Straight lines from foot to valley and from valley to foot were wrong by more than 5 percent nearly always [@forssen2026].

So the answer to the Predict question is "too little", for two bells. Look at the last line of the output, though. There the first peak has a long tail. Now the small one gets 176 percent of its area, since the tail runs on under it and all of it counts for the small one. For small peaks on a tail another study found errors above 100 percent too [@enmark2026]. A rule for two bells is no rule for a bell on a tail.

## When the valley goes {#sec:pks-valley-goes}

Push the two peaks closer. The valley gets shallow, and at some distance it is gone, although there are still two substances.

::: figure fig:pks-valley-disappears {fig=f5-06-valley-disappears width=1}
A large and a small peak at four distances. The small one has a fifth of the height. The valley goes when $R_\mathrm{s}$ falls below 0.78.
:::

For two equal peaks the valley lasts down to $R_\mathrm{s}$ = 0.5. The smaller one of them is, the earlier it goes: at 0.78 for a fifth and at 0.91 for a twentieth. What is left is a *shoulder*, a place where the slope is less steep for a while. And under a trace with one smooth top there may still be two substances. The record cannot tell you that there is only one. It can only say that it does not need a second one.

## Two bells at once {#sec:pks-two-bells}

There is a way that needs no valley. It needs knowledge instead. Say you ran each substance on its own, so you know when its top comes and how wide it is. Then only two numbers are missing, the two heights.

Take two bells with one width, with their tops $2\sigma$ apart. This is $R_\mathrm{s}$ = 0.5. At the top of the first one the signal is 102.7, and at the top of the second one it is 33.5. A bell has fallen to $\mathrm{e}^{-2}$ = 0.1353 of its height when you are $2\sigma$ away. So each top holds its own height and 0.1353 of the other one:

$$ h_1 + \qty{0.1353}{}\,h_2 = \qty{102.7}{}, \qquad \qty{0.1353}{}\,h_1 + h_2 = \qty{33.5}{}. $$

Take 0.1353 times the first line away from the second. On the left there remains $(1 - 0.0183)\,h_2$, and on the right $33.5 - 13.9 = 19.6$. So $h_2$ = 20.0, and then $h_1 = 102.7 - 2.7 = 100.0$. If you had read the height at the second top and believed it, you would have had 33.5 in place of 20.

::: figure fig:pks-two-bells {fig=f5-06-two-bells-at-once width=1}
A record with noise, the two bells that fit it, and below what is left over. Nothing is left but noise. The record is computed.
:::

Two readings are enough for two heights. But each reading has noise, and there are 29 of them. The program uses all of them. It looks for the two heights that make the sum of the squares of the leftovers as small as possible (@law:prp-squares).

```go file=examples/F5/peaks/cut.go region=two
// TwoHeights finds how often the shapes a and b must be taken so that their sum
// comes as close as possible to the signal y.
func TwoHeights(y, a, b []float64) (float64, float64, error) {
    aa, ab, bb, ay, by := 0.0, 0.0, 0.0, 0.0, 0.0
    for i := range y {
        aa = aa + a[i]*a[i]
        ab = ab + a[i]*b[i]
        bb = bb + b[i]*b[i]
        ay = ay + a[i]*y[i]
        by = by + b[i]*y[i]
    }
    apart := aa*bb - ab*ab
    if apart < 1e-9*aa*bb {
        return 0, 0, fmt.Errorf("the two shapes are the same, and no signal can tell them apart")
    }
    return (ay*bb - by*ab) / apart, (by*aa - ay*ab) / apart, nil
}
```

The five sums do the work of our two lines. `ab` is the overlap, the part of 0.1353. `apart` is the part of $1 - 0.0183$: it is zero when the two shapes are the same, and then there is nothing to solve.

```text
$ go run ./F5/cmd/06-two
signal at the two tops: 102.71 and 33.53
no valley between 0 and 2: the lowest reading is not inside
heights 100.00 and 20.00
second shape 0.1 late: 100.82 and 19.68
second shape 0.2 late: 101.59 and 19.33
the two shapes are the same, and no signal can tell them apart
```

No valley, and both heights are right. Then we break it. We tell the program that the second bell comes 0.1 $\sigma$ later than it does. It does not complain. It gives 19.68, and with 0.2 $\sigma$ 19.33. The answer is as good as what you know about the places and the shapes, and the program cannot know that for you.

## One bell too many {#sec:pks-one-too-many}

If two bells work, why not three? Every bell more makes the leftovers smaller. That is arithmetic and not chemistry, as with the extra terms of a curve in Chapter 5.

::: figure fig:pks-three-bells {fig=f5-06-three-bells-or-two width=1}
The same record with two bells and with three. The third one is so small that it only follows the noise. The record is computed from two.
:::

Two questions protect you. Do the leftovers of the smaller model look like noise, with plus and minus in no order (@def:fit-residual)? Then stop. And is there a reason for the next bell that does not come from this record: a run with one substance, another detector, another column? A substance that lives only in a fit is not found.

## Down, or along the tail {#sec:pks-skim}

A small peak on a tail has three ways to be cut, and @fig:pks-skim shows them for the pair from the end of the output. The tail falls to $1/\mathrm{e}$ in $2\sigma$, and the small peak has a twentieth of the area.

::: figure fig:pks-skim {fig=f5-06-skim-the-shoulder width=1}
One small peak on a tail, cut in three ways. Straight down from the valley it gets 176 percent. A tail continued from the valley gives 62 percent, and a tail continued from a place before the small peak begins gives 100.
:::

Straight down is 76 percent too much. To continue the tail is the right idea, but where does it start? At the valley the signal is not tail only. More than a quarter of it is the small peak already. A tail drawn through that point is too high, and 38 percent get lost. If the tail starts $4\sigma$ before the small top, where the signal is all tail, the answer is right to a tenth of a percent. In a real record you do not know the shape of the tail so well. But the order of the three is the same: first find the place where the neighbour is by itself.

::: figure fig:pks-check-valley {fig=f5-06-check-valley width=1}
For the check: four pairs of peaks, each cut at the valley.
:::

::: check chk:two-that-touch
1. In @fig:pks-check-valley, which small peak has the largest error, and in which direction?
2. Two equal peaks have $R_\mathrm{s}$ = 0.75. Are the areas from the cut right? Why?
3. A second bell is $2\sigma$ behind the first. The signals at the two places are 50.0 and 50.0. What are the heights?
4. A friend fits five bells to a bump with one top and says there are five substances. What do you ask?
:::
