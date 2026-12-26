---
title: A step that chooses its length
---

You are crossing a field at night with a lamp. On the smooth grass you walk fast. Where the ground is rough you make short steps, and you do not decide this once for the whole field. Our programs have been walking with one length from the first moment to the last. In the first thousandth of a second B climbs from nothing to its highest value, and a step of 0.1 s jumps over all of it. After a day hardly anything moves, and the same step is far too careful. Who should choose?

## Once with a long step, twice with a short one {#sec:mny-two-halves}

The program can choose, if it knows how wrong a step is. It cannot compare with the right answer, because it has none. But it can do what you would do. It takes the step once as a whole, and then once more in two halves (@fig:mny-halves).

::: figure fig:mny-halves {fig=f5-08-one-and-two-halves width=1}
A decay with $kh = 1.2$, from the end. The green ring is as far below the two half steps as these are below the one long step.
:::

The long step leaves $1/2.2 = 0.455$. The two halves leave $1/1.6^2 = 0.391$. They differ by 0.064, so at least one of them is wrong by about that much. That is the first thing the program learns.

The second thing is a present. The error of this method grows with the square of the step. So one half step has a quarter of the error, and two of them have a half. If the two halves have half the error of the long step, then the way from the long step to the halves is as long as the way from the halves to the right answer. So go as far again:
$$ \qty{0.391}{} - \qty{0.064}{} = \qty{0.327}{}. $$
The right answer is 0.301. This number is nearer than both, and it cost no new step. You will work out why in @exr:mny-one-and-two.

```go file=examples/F5/network/follow.go region=halves
// twoHalves goes once with h and twice with h/2. The difference shows the error,
// and the better answer takes it away.
func (n Network) twoHalves(c []float64, h float64, tol Tolerance) ([]float64, float64) {
    one, err1 := n.End(c, h)
    half, err2 := n.End(c, h/2)
    if err1 != nil || err2 != nil {
        return nil, 100 // no answer: as good as a large error
    }
    two, err := n.End(half, h/2)
    if err != nil {
        return nil, 100
    }
    miss := 1e-6
    best := make([]float64, len(c))
    for i := range c {
        best[i] = two[i] + (two[i] - one[i])
        allowed := tol.Share*math.Abs(two[i]) + tol.Floor
        miss = max(miss, math.Abs(two[i]-one[i])/allowed)
    }
    return best, miss
}
```

The three lines of the last round are the figure. `best` goes as far again. `miss` is the difference, measured in units of what we allow. A `miss` of 1 is just good enough, and 3 is three times too wrong. The network has several substances, and the worst of them decides.

## What do you allow? {#sec:mny-tolerance}

Nobody but you can say how wrong a step may be. The program asks for it with two numbers:

```go file=examples/F5/network/follow.go region=tolerance
// A Tolerance says which error of one step we accept: a share of the amount,
// plus the floor.
type Tolerance struct {
    Share float64 // 1e-4 is one part in ten thousand
    Floor float64 // what may be wrong even where the amount is zero
}
```

Why two? With only the share, a substance that is not there yet would allow no error at all, and the program would stand still. With only the floor, you would treat A and B alike. A floor of 0.0001 is strict for A. For B it is more than all the B that there is. So take the share for what counts, and put the floor far below the smallest amount that you care for.

::: algorithm alg:mny-step-control (A step that chooses its length)
1. Take the step once as a whole and once in two halves. Call the difference, in units of what you allow, $m$.
2. If $m \le 1$, accept: go on to the better answer.
3. If $m > 1$, refuse: go back to the beginning of this step.
4. In both cases the next length is $0.9\,h/\sqrt{m}$, but never more than five times and never less than a fifth of $h$.
:::

This is **step size control**. The square root in step 4 comes from the same rule as before: half the step, a quarter of the error. If the step was four times too wrong, half its length would be just right. The 0.9 is caution. A refused step is lost work, and we would like few of them.

```go file=examples/F5/network/follow.go region=control
best, miss := n.twoHalves(c, h, tol) // miss: the error, in units of the tolerance
if miss <= 1 {
    c, now = best, now+h
    work.Steps++
} else {
    work.Refused++ // we go back to c
}
h = h * min(5, max(0.2, 0.9/math.Sqrt(miss)))
```

::: figure fig:mny-refused {fig=f5-08-refused-step width=1}
One refused step from the run of the next section. The program was at 7.8 millionths of a second, and B was still climbing.
:::

## Four days in 285 steps {#sec:mny-four-days}

Now let it run. We allow one part in a thousand and ask for seven moments, up to 400,000 seconds.

```text
go run ./F5/cmd/08-long 1e-3
```

```text
    0.4 s  A 0.985173  B 3.3864e-05  C 0.014793
      4 s  A 0.905538  B 2.2407e-05  C 0.094440
     40 s  A 0.715926  B 9.1894e-06  C 0.284065
    400 s  A 0.450677  B 3.2249e-06  C 0.549320
   4000 s  A 0.183335  B 8.9503e-07  C 0.816664
  40000 s  A 0.039021  B 1.6234e-07  C 0.960979
 400000 s  A 0.004943  B 1.9871e-08  C 0.995057
285 steps, 3 refused; the next step would have 17164 s
```

The first step of this run was less than a thousand-millionth of a second long. The next one, after the end, would be nearly five hours. With steps of Euler the longest safe length at the end is 0.0002 s, because C has grown and step 3 is faster than ever. To go to 400,000 seconds in this way would take about two thousand million steps.

::: figure fig:mny-longer {fig=f5-08-steps-get-longer width=1}
The length of each sixth step, for a tolerance of $10^{-4}$. The program started with tiny steps, felt its way through the first millisecond, and then let go.
:::

Look at the dent in @fig:mny-longer. Between a hundred-thousandth and a thousandth of a second the steps get *shorter* again. Nobody told the program that something happens there. It is the time in which B climbs and bends into its calm line. A program that feels its error finds such a place by itself. So @fig:mny-longer is also a map: where are things happening in this reaction?

## What the tolerance does not promise {#sec:mny-not-promised}

You asked for one part in a thousand. Is the answer right to one part in a thousand? At 40 seconds A is 0.715926, and it should be 0.715827. That is one part in seven thousand, so better than we asked. At 400,000 seconds it is 0.004943 instead of 0.004938. That is one part in a thousand.

Do not take this as a promise. The tolerance is for *one step*. There were 285 steps, and their errors add up or cancel, as the reaction likes. In our case the reaction is kind. Its fast part forgets, and all roads lead to C. A reaction that swings remembers each small error in its rhythm. So a tolerance is a wish, and the answer has an error of its own.

| Tolerance | Steps | Refused | A at 400,000 s is wrong by |
| ---: | ---: | ---: | ---: |
| $10^{-1}$ | 45 | 0 | 3.7 % |
| $10^{-2}$ | 102 | 3 | 0.80 % |
| $10^{-3}$ | 285 | 3 | 0.10 % |
| $10^{-4}$ | 867 | 4 | 0.011 % |
| $10^{-5}$ | 2712 | 3 | 0.0012 % |

How do you find the error when you do not know the right answer? You do what the program does with each step, but for the whole run. Run it again with a tolerance ten times smaller. The digits that stay are good, and the others are not. In a report, write the tolerance beside the result.

::: figure fig:mny-turn {fig=f5-08-turn-the-tolerance width=1 interactive=turn-the-tolerance}
Each dot is a step, for the tolerance $10^{-3}$. On the website you turn the tolerance. How much more work does each new digit cost?
:::

**Break it.** Change one number in the file of `08-long`: set the floor to 1. Then an error as large as all the A at the start is allowed. What do you expect? The program rushes. It takes 26 steps in place of 285 and refuses none. Since each step looks at its end, the amounts still fall and rise calmly. But at 400,000 seconds A is 0.005567, and that is 13 percent too much. No message appears. A tolerance that is too kind breaks nothing, and this is what makes it dangerous.

::: figure fig:mny-check-tolerance {fig=f5-08-check-tolerance width=1}
For the check: the work and the error of three runs.
:::

::: check chk:a-step-that-chooses-its-length
1. Read @fig:mny-check-tolerance. How many steps does each run take, and how large is its error? Which run would you take for a figure in a report?
2. A step of 2 s has $m = 9$. Is it accepted? How long is the next one?
3. For one substance the whole step gives 0.80 and the two halves give 0.74. What does the program take as the better answer?
4. Why does the table say more about this *reaction* than about the tolerance in general?
:::
