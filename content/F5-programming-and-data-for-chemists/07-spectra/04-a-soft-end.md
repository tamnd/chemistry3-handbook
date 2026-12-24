---
title: A soft end
---

Look at the foot of a line in a computed spectrum. On both sides the curve dips below zero, comes up again, dips again. Light cannot be less than none. So these feet are no colours, and no molecule made them. We made them, when we stopped the mirror.

## Where the feet come from {#sec:fou-feet}

A wave that goes on for ever has one frequency and nothing else. Our record is a wave that goes on to $L$ and then breaks off. Such a break is a sharp corner, and a sharp corner needs many waves (@sec:wav-corner). The transform finds them, because they are in the record.

::: figure fig:fou-hard-end {fig=f5-07-hard-end width=1}
Left: one colour, recorded up to $L$ and cut off. Right: its line. The first foot reaches down to −21.7 percent of the height, and the next ones go up and down and get smaller slowly.
:::

@eq:fou-line-shape gives the feet as well. The curve $\sin u/u$ has its lowest value near $u = 4.49$, and there it is $-0.217$. This number does not get smaller for a longer record. The feet only move nearer to the line.

A foot of 22 percent is a nuisance. Beside a strong line it can look like a weak one, and it can hide one that is there. What can we do about it? The trouble was the break at the end. So let the record fade out before it stops.

## Three ways to stop {#sec:fou-three-windows}

Multiply each reading by a weight. In the middle the weight is 1, and towards both ends it gets smaller. The list of weights is called a **window function**, because you look at the record through it, and the frame decides what you see at the edges. People who work with infrared spectra say *apodization*, from the Greek for "without feet" [@herres1984].

If you leave all the readings as they are, the weight is 1 everywhere and falls to 0 at the end in one step. This window is called the *box*. The *triangle* goes down along a straight line. The *window of Hann* goes down along a wave, softly at the start and softly at the end:

$$ w(x) = \tfrac12 + \tfrac12\cos\frac{\pi x}{L}. $$ {#eq:fou-hann}

It is named after Julius von Hann, who studied the weather and smoothed his tables in a similar way [@wikipediahann2026].

::: example ex:fou-windows (What each window costs)
Put one colour through each of the three windows, and measure its line.

| Window | Width at half height | Lowest or highest foot |
| --- | --- | --- |
| box | 0.603/$L$ | 21.7 % |
| triangle | 0.886/$L$ | 4.7 % |
| Hann | 1.000/$L$ | 2.7 % |

The window of Hann makes the first foot eight times smaller, and further out the difference is far larger. Four to five widths away the box still leaves feet of 3 to 4 percent, and Hann leaves 0.05. The price is a line that is $1.000/0.603 = 1.66$ times as wide.

If you want both, small feet and the old width, let the mirror go 1.66 times as far.
:::

::: figure fig:fou-three-windows {fig=f5-07-three-windows width=1}
Above: the weights of the box, of the triangle and of Hann. Below: what each makes of one sharp line. No window has the narrowest line and the smallest feet.
:::

You see why nobody can name the best window. It depends on the question.

::: figure fig:fou-small-beside-large {fig=f5-07-small-beside-large width=1}
A weak line with 2 percent of the height stands beside a strong one. With the hard end it is one foot among others. With the window of Hann it stands on level ground.
:::

Do you look for a weak line some way off from a strong one? Take a soft window. Do you want to part two lines of equal height that are close together? Take the box, or a longer record. In both cases, write down which one you took.

## Eight weights in Go {#sec:fou-hann}

Do it by hand once more. Eight readings that are all 1 get the weights 0, 0.146, 0.5, 0.854, 1, 0.854, 0.5, 0.146.

::: algorithm alg:fou-soften (Make the ends of a record soft)
1. Say how far the reading is from the middle, as a part of half the record: from −1 to 1.
2. Take the cosine of $\pi$ times this number.
3. Take half of it and add one half. This is the weight.
4. Multiply the reading by its weight.
:::

```go file=examples/F5/transform/window.go region=hann
// Hann makes both ends of a record soft. The weight is 1 in the middle
// and falls to 0 at the ends.
func Hann(readings []float64) []float64 {
    soft := []float64{}
    middle := float64(len(readings)) / 2
    for n, reading := range readings {
        away := (float64(n) - middle) / middle // from -1 to 1
        weight := 0.5 + 0.5*math.Cos(math.Pi*away)
        soft = append(soft, weight*reading)
    }
    return soft
}
```

For the first of the eight readings `away` is $-1$, the cosine is $-1$, and the weight is 0. For the third it is $-0.5$, the cosine is 0, and the weight is one half, as in our list. The function makes a new list and leaves the old one as it was. So you can still make the other spectrum too, and compare.

Where does it break? Give it a record whose burst is not in the middle. The weights then press down the burst and let one of the ends through. In a real instrument the program must look for the burst first.

## Zeros at the end {#sec:fou-zeros}

One more trick is in every spectrometer program. After the last reading it writes a row of zeros, as many as there were readings or more. Then it transforms the longer list. The new spectrum has twice as many points, and it looks far better.

::: figure fig:fou-zeros {fig=f5-07-zeros-at-the-end width=1}
Two lines that stand too close for this record. Left: the spectrum has few points. Right: the same record with zeros behind it, eight times as long. There are more points on the curve, and there is still one hill.
:::

What did the zeros bring? No light, no reading, no path difference. The transform now asks its question for more frequencies, and the answers lie on the curve that the record allows. That is useful. A line that lies between two questions no longer loses its top [@herres1984]. But the width of a line comes from $L$, and $L$ has not changed.

::: misconception mis:fou-zeros-sharpen (Zeros at the end make the lines sharper)
*The idea:* with zeros the record is longer, a longer record gives narrower lines, so the zeros raise the resolution. And the picture seems to agree.

*What is true:* the lines are drawn with more points and keep their width (@sec:fou-zeros). Two colours that had not come out of step at the last reading are not parted by zeros. If you want to part them, the mirror must go on. We know of no study that asked learners about this idea.
:::

::: figure fig:fou-check-window {fig=f5-07-check-window width=1}
For the check: the same light in three spectra, A, B and C. One was made with a box, one with the window of Hann, and one with the window of Hann and half of the record.
:::

::: check chk:a-soft-end
1. Which spectrum in @fig:fou-check-window was made in which way? What do you look at first?
2. A line is 0.5 per centimetre wide with a box. How wide does it get with the window of Hann?
3. In a spectrum there is a dip below zero beside each strong line. Name the reason, and name a cure.
4. A program offers "four times zero filling" and calls it "resolution times four". What do you answer?
:::

So far the lamp was steady and the detector was silent. A real detector hisses.
