---
title: Thirty copies
---

Take the cell from the beginning, with its 30 copies and its half-life of 10 minutes. What does the law of decay say about *one* of the copies?

It does not say when this copy goes. It says something about a chance: in ten minutes it goes with the chance one half. In a shorter time the chance is smaller. That is all, and it is the same for each copy, at each moment, for as long as the copy is there (@sec:fas-one-molecule-at-a-time). So we can play it.

## One step, one chance {#sec:rnd-one-step}

::: figure fig:rnd-one-step {fig=f5-10-one-step-one-chance width=1}
One step for eight copies. Each copy draws a number from the wheel. If the number is under 4, the copy goes. The chance for that is 4 of 16, or one quarter.
:::

Do a small game by hand first. There are eight copies, and in each step a copy goes with the chance one quarter. The dice are the wheel of @ex:rnd-sixteen: 6, 1, 8, 11, 10, 5, 12, 15 and so on. Four of the sixteen numbers are under 4, so "under 4" is a chance of one quarter.

*First step.* The eight copies draw 6, 1, 8, 11, 10, 5, 12, 15. Only the second is under 4. One copy goes, and seven are left.

*Second step.* The seven copies draw 14, 9, 0, 3, 2, 13, 4. Three of them are under 4. Now four copies are left.

The smooth law says $8 \times 0.75 = 6$ after the first step and 4.5 after the second. We found 7 and 4. No copy knew about the law, and still we are never far from it.

::: algorithm alg:rnd-step (Copies in steps)
1. Choose the length of a step and work out the chance that one copy goes in this time.
2. For each copy that is left, draw a number between 0 and 1.
3. If the number is smaller than the chance, the copy goes.
4. Count what is left, and write it down.
5. Go back to step 2, until the time is over.
:::

```go file=examples/F5/dice/dice.go region=steps
// Steps follows n copies. In each step every copy that is left goes with the given
// chance. It gives the copies that are left at the start and after each step.
func Steps(n, steps int, chance float64, r *rand.Rand) []int {
    left := []int{n}
    for i := 0; i < steps; i++ {
        gone := 0
        for j := 0; j < n; j++ {
            if r.Float64() < chance {
                gone++
            }
        }
        n = n - gone
        left = append(left, n)
    }
    return left
}
```

The outer round is the steps, and the inner round is the copies. The box `gone` counts those that go, and only when all have drawn a number is the count taken away from `n`. So a copy that goes in this step still draws in this step, and never after it.

## The chance in a step {#sec:rnd-chance-in-a-step}

How large is the chance for a step of one minute, when the half-life is ten minutes? The quick answer is $k\,\Delta t$: the rate constant times the length of the step. With $k = \ln 2/\qty{10}{min} = \qty{0.0693}{min^{-1}}$ this gives 6.93 percent. The right answer is a little smaller.

::: derivation der:rnd-chance-in-a-step (The chance to go in one step) {lean="none: a step in words with the law of first order, which the reader checks with numbers"}
*Step 1.* The chance to be still there after the time $\Delta t$ is e$^{-k\,\Delta t}$. This is the law of first order, read for one copy (@der:fas-first-order).

*Step 2.* A copy is still there, or it is gone. Both chances together make 1. So the chance to go is

$$ p = 1 - \mathrm{e}^{-k\,\Delta t}. $$

*Step 3.* For a short step, e$^{-k\,\Delta t}$ is nearly $1 - k\,\Delta t$, and then $p$ is nearly $k\,\Delta t$. So the quick answer is good for short steps only.
:::

Test it with a step of ten minutes. The right formula gives $1 - \mathrm{e}^{-0.693} = 0.5$, as it must be for one half-life. The quick one gives 0.693. And for a step of twenty minutes the quick one says 1.39, a chance of more than one, which is nonsense.

::: figure fig:rnd-kdt {fig=f5-10-k-times-dt-is-too-much width=1}
The chance to go in one step, against the length of the step. The straight line is the quick answer $k\,\Delta t$, and the curve is the true one. They part early, and the straight line leaves the range of chances.
:::

::: example ex:rnd-fixed-step (How wrong is the quick answer?)
Suppose a program takes $k\,\Delta t$ as the chance. After $s$ steps a share of $(1 - k\,\Delta t)^s$ is left, so the program behaves like a substance with another half-life, $\Delta t \ln 2/(-\ln(1 - k\,\Delta t))$. Compare it with the true half-life $\ln 2/k$.

| $k\,\Delta t$ | Chance that is used | True chance | Error of the half-life |
| ---- | ---- | ---- | ---- |
| 0.01 | 0.0100 | 0.00995 | −0.5 percent |
| 0.1 | 0.100 | 0.0952 | −5.1 percent |
| 0.5 | 0.500 | 0.393 | −28 percent |

The rule of thumb: the half-life comes out too short by a share of about half of $k\,\Delta t$. With the true chance there is no such error at all, however long the step is.
:::

For one minute the true chance is $1 - \mathrm{e}^{-0.0693} = 0.0670$. The next program follows one cell for an hour and prints a line every ten minutes, with the smooth law beside it.

```go file=examples/F5/cmd/10-minutes/main.go region=minutes
    k := math.Ln2 / 10           // per minute
    chance := 1 - math.Exp(-k*1) // for a step of 1 minute
    left := dice.Steps(30, 60, chance, dice.New(seed))
    for t := 0; t <= 60; t = t + 10 {
        curve := 30 * math.Exp(-k*float64(t))
        fmt.Printf("%2d min: %2d left, curve %4.1f\n", t, left[t], curve)
    }
```

```text
$ go run ./F5/cmd/10-minutes
seed 10
 0 min: 30 left, curve 30.0
10 min: 14 left, curve 15.0
20 min:  8 left, curve  7.5
30 min:  5 left, curve  3.8
40 min:  2 left, curve  1.9
50 min:  2 left, curve  0.9
60 min:  1 left, curve  0.5
```

::: figure fig:rnd-stairs {fig=f5-10-stairs-and-curve width=1}
Five cells with the seeds 10 to 14, and the smooth curve. Each cell comes down on stairs of its own. The curve is none of them. It is the mean of all the cells that there could be.
:::

::: figure fig:rnd-thirty-dots {fig=f5-10-thirty-dots width=1 interactive=thirty-dots}
Five cells after ten minutes. An open ring is a copy that has gone. On the site you go through the hour minute by minute.
:::

::: pitfall pit:rnd-even-dice (Dice that are too good)
Go back to the wheel with 16 places. In one round each number comes exactly once, so exactly four of the sixteen are under 4. If a cell has 16 copies and each draws once, then in this cell exactly four go, and in the next cell too, and in all cells. The mean is right, and the scatter is zero. A short wheel is too even to be chance. A test of a random program must look at the scatter as well as at the mean.
:::

## A thousand cells {#sec:rnd-many-cells}

One cell proves nothing. But a computer can fill a thousand cells before you have turned the page. A method that draws many random cases and takes an answer from their mean and their spread is called a **Monte Carlo method**, after a town with a famous casino.

```go file=examples/F5/cmd/10-cells/main.go region=thousand
    r := dice.New(seed)
    cellsWith := make([]int, copies+1)
    counts := []float64{}
    for i := 0; i < cells; i++ {
        left := dice.Steps(copies, 1, 0.5, r)[1]
        cellsWith[left]++
        counts = append(counts, float64(left))
    }
    mean, spread := dice.MeanSpread(counts)
```

The step is now one whole half-life, so the chance is 0.5. The function `Steps` gives the copies at the start and after the step, and `[1]` takes the second of them. The output has a line for each count that came. We print it with the ends left out.

```text
$ go run ./F5/cmd/10-cells
seed 10
the first 20 cells: 15 16 10 19 15 13 16 16 17 12 17 17 13 22 14 15 14 9 16 16
mean 14.91, spread 2.78
...
13 copies left in 97 cells
14 copies left in 136 cells
15 copies left in 146 cells
16 copies left in 143 cells
17 copies left in 107 cells
...
```

The mean is 14.91, close to 15. The first twenty are the cells of @fig:rnd-opening. And exactly 15 copies are left in 146 of the thousand cells: one cell in seven.

For this small question we need no computer at all. Each copy is like a coin, and for coins the chances are known (@def:cha-binomial).

::: figure fig:rnd-how-often {fig=f5-10-how-often-fifteen width=1}
How often each count comes after one half-life, for a cell that began with 30 copies. The bars are the exact chances, and the dots are the thousand cells of the program.
:::

::: example ex:rnd-fifteen (How often is it fifteen?)
Of 30 copies, exactly 15 can be left in 155,117,520 ways, and there are $2^{30}$ = 1,073,741,824 ways in all. The chance is the one divided by the other, 0.1445.

| Copies left | Chance in percent |
| ---- | ---- |
| exactly 15 | 14.4 |
| 14 or 16 | 13.5 each |
| 12 to 18 | 80.0 |
| 10 to 20 | 95.7 |
| fewer than 10 | 2.1 |

The spread is $\sqrt{30 \times 0.5 \times 0.5} = 2.74$ (@der:cha-spread), and the program found 2.78. So this is the answer to the question of the chapter: exactly 15 comes in about one cell of seven, but nearly always the count is not further than 5 from it.
:::

Say it in a sentence that you can use in the laboratory. If a law gives you a count of about $N$, and each of the things acts on its own, then a difference of up to about $\sqrt{N}$ is no news. After one half-life the scatter is even a little smaller, $\sqrt{N/2}$, because the number at the start was fixed.

## More copies, less noise {#sec:rnd-more-copies}

Why has nobody told you this in the first lesson on decay? Because there the substance came in a flask. A tenth of a millimole has $6 \times 10^{19}$ molecules. The scatter of such a count is some billions of molecules. That sounds like much, and it is a share of about one in ten billion. No balance can see it.

::: figure fig:rnd-noise {fig=f5-10-more-copies-less-noise width=1}
The share that is left, for 30, 300 and 30,000 copies, each followed for an hour in steps of one minute. Computed with the seed 10. With 30,000 copies the stairs are too fine to see, and the picture shows a smooth curve.
:::

The scatter grows with the root of the number, but the number itself grows faster. After one half-life the spread of the *share* is $0.5/\sqrt{N}$: 9 percent for 30 copies, 2.9 percent for 300, and 0.29 percent for 30,000. So the smooth law is not a different law. It is what the chance of single molecules looks like when there are many of them.

::: misconception mis:rnd-small-sample (A small sample looks like the law)
*The idea:* if half of the copies go in ten minutes, then of 30 copies 15 go, or at least 15 with a small error of measurement.

*What is true:* the count is exact. Nobody has measured badly. The 30 molecules themselves do not agree with 15, and in six cells of seven another number is left (@sec:rnd-many-cells). Amos Tversky and Daniel Kahneman gave a paper on this kind of idea the title "Belief in the law of small numbers" [@tversky1971]. We know only its title. @fig:rnd-error-half shows the wrong picture and a true one.
:::

::: figure fig:rnd-error-half {fig=f5-10-error-half-means-fifteen width=1}
Six cells after one half-life. On the left is the wrong idea, with 15 copies in each cell. On the right are six cells of the program.
:::

::: check chk:thirty-copies
1. Look at @fig:rnd-check-how-often. How likely is it that exactly 20 of the 30 copies are left? And that 20 or more are left?
2. A molecule has a half-life of 10 minutes. What is the chance that one copy goes within 20 minutes? What does the quick formula $k\,\Delta t$ say?
3. A program prints for a cell with 30 copies after one half-life the counts 15, 15, 14, 15, 15, 15. What would you ask its writer?
4. You need a share that is right to about 1 percent. Will 300 copies do?
:::

::: figure fig:rnd-check-how-often {fig=f5-10-check-how-often width=0.9}
For the first question. Each bar has its chance in percent.
:::

In all this we made the clock tick every minute, also in minutes in which nothing happened. Can a program go straight to the next event?
