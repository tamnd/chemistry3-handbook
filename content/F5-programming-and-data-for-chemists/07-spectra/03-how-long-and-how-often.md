---
title: How long, and how often
---

Two people measure the same gas with the same instrument. One finds a smooth hill, and the other finds thirty sharp lines on the same place of the axis. Nobody made a mistake. One of them let the mirror go two millimetres, and the other one two centimetres.

## The length parts the lines {#sec:fou-length}

@fig:fou-cut-shorter shows what they did. It is one record, used three times. First we take all of it, then a quarter, then a twelfth.

::: figure fig:fou-cut-shorter {fig=f5-07-cut-shorter width=1}
One computed record of seven lines that stand 4 per centimetre apart. Left: how much of it we keep. Right: the spectrum. With $L$ = 1.2 cm there are seven sharp lines, with 0.3 cm there are seven hills that touch, and with 0.1 cm only one broad hill is left.
:::

You know the reason from @sec:fou-beat. Two colours start in step at zero. If they differ by 4 per centimetre, they are out of step at $1/8$ of a centimetre and in step again at $1/4$. A record that ends long before that has seen one wave that gets smaller, and no beat. The difference between the two was never recorded, and no program can bring it back.

How wide does one line get? We can compute it.

::: derivation der:fou-length-and-line (The width that the length allows) {lean="none: the integral of a cosine, and one equation solved by trying numbers"}
A single colour with the wavenumber $\tilde\nu_0$ is recorded from $-L$ to $L$. We ask with a wave that is wrong by $\delta$. As in @sec:fou-multiply-and-add we multiply and take the mean. The product of the two waves has a slow part, $\cos(2\pi\delta x)$, and a fast part that cancels. The mean of the slow part from $-L$ to $L$ is
$$ \frac{1}{2L}\int_{-L}^{L}\cos(2\pi\delta x)\,\mathrm{d}x = \frac{\sin(2\pi\delta L)}{2\pi\delta L}. $$ {#eq:fou-line-shape}
It is 1 for $\delta = 0$, at the top of the line. It is zero for the first time when the angle $2\pi\delta L$ is $\pi$, that is for $\delta = 1/(2L)$.

Where is it one half? Try some angles $u$ in $\sin u/u$: for 1.8 it is 0.541, for 1.9 it is 0.498, and for 1.895 it is 0.500. So $\delta = 1.895/(2\pi L) = 0.302/L$. The line goes as far to the other side, and its full width at half height is
$$ \text{width} = \frac{\qty{0.603}{}}{L}. $$ {#eq:fou-width}
:::

Twice the length, half the width. The colour itself had no width at all. What you see is the shape that the record gives to every line, and you never see a line that is narrower than that. A line can be wider, if the molecules make it so.

::: figure fig:fou-two-lines {fig=f5-07-two-lines-part width=1}
Two lines of equal height, 1 per centimetre apart, for four lengths of the record. At $L$ = 0.4 cm and at 0.6 cm they are one hill. At 0.8 cm there is a dip between them, and at 1.2 cm they stand apart.
:::

As a rule of thumb the instruments give $1/L$ as their resolution: 0.25 cm of path difference for 4 per centimetre, 2 cm for 0.5. The longest ones go 10 m for 0.001 [@wikipediaftir2026]. The mirror itself moves half as far.

## The step sets the fastest wave {#sec:fou-step}

Now the other choice. How often must you read? In the opening you wrote down what happens to a wave of 90 turns in a second that is read 100 times.

::: example ex:fou-looks-slow (Fast waves that look slow)
From one reading to the next, the wave with 90 turns makes $90/100$ of a turn. An arrow that goes 0.9 of a turn forwards ends at the same place as one that goes 0.1 of a turn back. So the points lie on a wave with 10 turns, and it runs backwards.

A wave with 60 turns goes 0.6 forwards or 0.4 back, and it looks like 40. One with 130 turns goes 1.3 forwards. The full turn leaves no trace, and it looks like 30.

The recipe: take away 100, the whole rate, until what is left lies between $-50$ and $+50$.
:::

::: figure fig:fou-slow-that-is-fast {fig=f5-07-slow-that-is-fast width=1}
A wave of 90 turns per second (pale) and 100 readings in a second, of which the first fifth is drawn. The line through the points makes 10 turns per second.
:::

If you wrote 10 at the start, well done. Does the transform fall into the same trap? We let four waves run through it and print the question that got the largest answer.

```go file=examples/F5/cmd/07-slow/main.go region=main
func main() {
    for _, turns := range []float64{30, 60, 90, 130} {
        y := []complex128{}
        for n := 0; n < 100; n++ { // 100 readings in one second
            t := float64(n) / 100
            y = append(y, complex(math.Cos(2*math.Pi*turns*t), 0))
        }
        numbers := transform.Forward(y)
        best := 0
        for j := 0; j <= 50; j++ { // the second half is a mirror
            if cmplx.Abs(numbers[j]) > cmplx.Abs(numbers[best]) {
                best = j
            }
        }
        fmt.Println(turns, "turns per second look like", best)
    }
}
```

```text
$ go run ./F5/cmd/07-slow
30 turns per second look like 30
60 turns per second look like 40
90 turns per second look like 10
130 turns per second look like 30
```

The first wave is slow enough and keeps its name. The other three get a wrong one. For the loop over `j` think of a jury that has seen the tallest person so far and compares each new one with that one. No message appears, and none can, because the program sees only the 100 numbers. They are the same for 90 turns and for 10.

::: law law:fou-half-the-rate (Half the rate) {lean="none: a full turn leaves an arrow as it is, which is one line of the library Mathlib"}
A wave keeps its place in the spectrum only if it is slower than half the rate of reading. A faster one appears at a slower place, and the readings do not show that this has happened. For a step $\Delta x$ between the readings, the half rate is $1/(2\Delta x)$.
:::

The false place is called **aliasing**, after *alias*, another name. The half rate has the name of Harry Nyquist, as you know from @sec:wav-points.

::: figure fig:fou-read-too-seldom {fig=f5-07-read-too-seldom width=1 interactive=read-too-seldom}
A wave of 9 turns per second, read 10 times in a second. The line through the points makes one turn, backwards. On the site you change the rate from 4 to 40 readings in a second and see where the wave comes to rest.
:::

What happens in a spectrum? Its axis ends at the half rate. A line that lies beyond the end does not fall off the page. The page is folded there, like a sheet of paper, and the line stands as far inside the fold as it should stand outside. @fig:fou-folded shows one.

::: figure fig:fou-folded {fig=f5-07-folded-line width=1}
The axis is folded at the half rate, 1975 per centimetre, because this record was read at each fourth wave of the red light. A line at 2350 appears at 1601, where a careless reader looks for another substance.
:::

What helps? Look at the light before you read it. In a spectrometer an optical filter in front of the detector takes the fast colours away, or an electronic one behind it does [@herres1984]. After the readings are made, it is too late. But you can find out whether a line is false: read again with another step. A true line stays at its place, and a false one jumps.

## Plan a record {#sec:fou-plan}

With these two rules you can plan a measurement before you touch the instrument.

::: example ex:fou-mirror (From a wish to a count of readings)
*The step.* One reading for each wave of the red light means $\Delta x = \qty{632.8}{nm} = \qty{6.328e-5}{cm}$. The half rate is $1/(2 \times (6.328 \times 10^{-5})) = \qty{7901}{cm^{-1}}$. The stretching of bonds to hydrogen lies below 4000, so there is room enough.

*The length.* You want lines with a width of 2 per centimetre. In the next section we choose a soft end for the record, and with it a line has the width $1/L$. So $L = 1/2 = \qty{0.5}{cm}$. The mirror moves 2.5 mm.

*The number.* On one side of the burst there are $0.5/(6.328 \times 10^{-5}) = 7901$ readings. The table has two more wishes.

| Width of a line, cm⁻¹ | $L$, cm | Way of the mirror, mm | Readings on one side |
| --- | --- | --- | --- |
| 2 | 0.5 | 2.5 | 7901 |
| 0.5 | 2 | 10 | 31,606 |
| 0.25 | 4 | 20 | 63,211 |

Each line that is half as wide costs twice the way, twice the readings, and twice the time for one scan.
:::

Notice who decides what. The length has nothing to say about the fastest wave, and the step has nothing to say about the width of a line. People mix them up all the time. If two lines will not part, more readings on the same length do not help. If a line stands at a false place, a longer record only makes it a sharper false line.

::: figure fig:fou-check-alias {fig=f5-07-check-alias width=1}
For the check: two spectra of one lamp. They were read with two different steps, and the axis of each ends at its half rate.
:::

::: check chk:how-long-and-how-often
1. In @fig:fou-check-alias one line is not real. Which one? Where does it belong?
2. You read 40 times in a second. Where do waves with 15, 25, 38 and 42 turns per second appear?
3. Two lines are 2 per centimetre apart. How long must $L$ be, about, so that you can see two lines? Which way does the mirror go?
4. A record has 4000 readings on each side at each wave of the red light. A friend proposes to read twice as often on the same way. What gets better, and what stays the same?
:::

All these lines had a clean shape in our drawings. Cut a real record off at $L$, and something ugly grows at the feet of each line.
