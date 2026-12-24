---
title: From a list to equations
---

A mechanism is a list. "A becomes B. Two B meet, and one of them becomes C." You can read such a list to a friend over the telephone. To compute with it, you have to turn it into rate equations, and with three steps you do this by hand. With twenty-four it takes an evening, and you will have forgotten one minus sign. Can the program do it from the list?

## Three lines that we shall keep {#sec:mny-three-lines}

Here is the list for most of this chapter. A, B and C are invented, and no substance is known that does this. We count each of them as a share of the A at the start, so all three have no unit.

```text
A -> B ; 0.04
2 B -> B + C ; 3e7
B + C -> A + C ; 1e4
```

Behind each step stands its rate constant. `3e7` is how a program writes $3 \times 10^7$. The first step is slow: 0.04 per second, so a typical A waits 25 seconds. The other two are fast.

Chemists did not choose these three numbers for their beauty. The list is a known test for programs, because its constants lie so far apart. The library SUNDIALS, which was written for equations of this kind, has it among its examples [@sundialsroberts2026]. A program that gets through this list has shown something.

## The left side says how fast {#sec:mny-left-side}

Take the second step, `2 B -> B + C`. Two things are asked of it. How often does it happen? And what does it change?

::: figure fig:mny-left-side {fig=f5-08-order-from-the-left-side width=1}
Count the discs on the left. Each of them puts one factor into the rate.
:::

How often is a matter of who must meet. For the first step one A is enough, and twice as many A give twice as many steps. For the second step two B must meet. With twice as many B, each B meets others twice as often, and there are twice as many of them to do so. That makes four times. So the rate is $3 \times 10^7\, b\, b$, with $b$ written twice, once for each disc in @fig:mny-left-side. The third step needs one B and one C, and its rate is $10^4\, b\, c$.

You know this rule as the law for a single step, one that happens as it is written (@law:fas-rate-law). It would be wrong for the sum of a whole reaction. A list of steps is the place where it is right.

What the step changes you find by counting both sides. Two B are taken and one B is given back, so B changes by −1 and not by −2. C changes by +1. A is not touched.

::: figure fig:mny-table {fig=f5-08-list-to-table width=1}
Each line becomes a row of the table: what is given, minus what is taken. A point stands for zero.
:::

The table in @fig:mny-table is all that the program needs to know about chemistry. In books its numbers are called $\nu_{ij}$, the change of substance $i$ in step $j$. Notice that the two answers come from different places. The rate looks only at the left side. The change needs both.

::: algorithm alg:mny-network (From a list of steps to slopes)
1. Write a row for each step: what it gives, minus what it takes.
2. Compute the rate of each step: its constant, times the amount of each particle on the left side.
3. Set the slope of each substance to zero.
4. Go through the steps. Add to each slope: change in this step, times rate of this step.
:::

In one line, with $r_j$ for the rate of step $j$, this is
$$ \frac{\mathrm{d}c_i}{\mathrm{d}t} = \sum_j \nu_{ij}\, r_j. $$ {#eq:mny-slopes}

Think of tanks and pipes (@fig:mny-tanks). Each substance is a tank, and each step is a pipe with a pump. The rate says how fast the pump runs. The table says from which tank to which tank the pipe leads. The slope of a tank is all that flows in minus all that flows out.

::: figure fig:mny-tanks {fig=f5-08-tanks-and-pipes width=1}
The three steps as pumps, at the moment of the example below. The tank of B is tiny, and yet much goes through it.
:::

::: example ex:mny-three-by-hand (One round through the list)
At some moment $a = 0.9$, $b = 2 \times 10^{-5}$ and $c = 0.1$. How fast does each amount change?

*The rates.* $r_1 = 0.04 \times 0.9 = 0.036$. $r_2 = 3 \times 10^7 \times 2 \times 10^{-5} \times 2 \times 10^{-5} = 0.012$. $r_3 = 10^4 \times 2 \times 10^{-5} \times 0.1 = 0.020$. All are shares per second.

*The slopes.* A loses in step 1 and gains in step 3: $-0.036 + 0.020 = -0.016$. B gains in step 1 and loses in the other two: $0.036 - 0.012 - 0.020 = +0.004$. C gains in step 2: $+0.012$.

*A check.* $-0.016 + 0.004 + 0.012 = 0$. What A loses, B and C get.

Now look at B again. Its slope is 0.004 per second, and there are only 0.00002 of it. At this pace B would double in 0.005 seconds. A would need nearly a minute to disappear. Keep these two times in mind.
:::

## The same in Go {#sec:mny-in-go}

The program must keep the list somewhere. This is the type for it:

```go file=examples/F5/network/network.go region=type
// A Network is a list of steps. Step j has place j in the last four tables.
type Network struct {
    Names  []string    // the substances
    Left   [][]int     // Left[j]: the particles that step j takes, as places in Names
    Change [][]float64 // Change[j][i]: how many of substance i one step j makes
    K      []float64   // the rate constants
    Sun    [][]float64 // Sun[j]: three numbers when step j needs light, or none
}
```

The whole program is in the folder `examples/F5/network` of the repository of this book. One thing is new. `[][]float64` is a slice of slices, and this is how Go keeps a table: a list of rows, and each row is a list of numbers. `Change[1][2]` is the number in row 1 and column 2, both counted from 0. For our list it is the +1 of C in the second step. Forget `Sun` for now; it is for the last section.

`Left` for the second step is `[1 1]`, because B has the place 1 and stands there twice. So the rates need no table of powers. The program goes through the particles and multiplies:

```go file=examples/F5/network/rate.go region=rates
// Rates gives the rate of each step for the concentrations c.
func (n Network) Rates(c []float64) []float64 {
    rates := make([]float64, len(n.K))
    for j, k := range n.K {
        rates[j] = k
        for _, i := range n.Left[j] {
            rates[j] = rates[j] * c[i]
        }
    }
    return rates
}
```

And here is the heart of the chapter, steps 3 and 4 of @alg:mny-network:

```go file=examples/F5/network/rate.go region=slopes
// Slopes gives how fast each concentration changes.
func (n Network) Slopes(c []float64) []float64 {
    slopes := make([]float64, len(c))
    for j, rate := range n.Rates(c) {
        for i, change := range n.Change[j] {
            slopes[i] = slopes[i] + change*rate
        }
    }
    return slopes
}
```

::: figure fig:mny-loop {fig=f5-08-one-loop width=1}
Six lines of `Slopes`, stopped in the round for the second step. For the program this is step 1, because it counts from 0.
:::

Read it with your finger in @fig:mny-loop. The outer round takes one step after the other. The inner round goes along the row and adds. No line knows that there are three substances, and none knows what B is. A list with twenty-four steps runs through the same lines.

We ask the program for the moment of the example. The command stands in one line, and you give it from the folder `examples`:

```text
go run ./F5/cmd/08-list F5/data/08-robertson.txt A=0.9 B=2e-5 C=0.1
```

```text
step        A        B        C
   1       -1       +1        .   rate 0.036
   2        .       -1       +1   rate 0.012
   3       +1       -1        .   rate 0.02
slope  -0.016    0.004    0.012
```

The table and the slopes are those of our own round by hand. That is a small test, but a good one, since you did not use the program for it (@sec:tst-which).

::: figure fig:mny-write-the-steps {fig=f5-08-write-the-steps width=1 interactive=write-the-steps}
Three steps, their table, and forty seconds of A, B and C. On the website you can switch each step off. What will happen to B without the second step?
:::

## What must stay {#sec:mny-must-stay}

Look along the rows of the table. In each row the numbers add up to zero. So whatever a step does, A + B + C does not change. It does not matter how fast the step is.

::: law law:mny-atoms-stay (What each step keeps, the run keeps) {lean="none: one line of algebra, given below"}
Give each substance a weight, for example the number of its nitrogen atoms. If this weight is the same on both sides of each step, then the weighted sum of all amounts stays the same through the whole run. This is true for any rate constants, and for any rates.
:::

The reason is @eq:mny-slopes. Call the weights $w_i$. The slope of the sum is $\sum_i w_i \sum_j \nu_{ij} r_j = \sum_j r_j \sum_i w_i \nu_{ij}$. The last sum is what one step does to the weight, and it is zero. So the rates can be anything.

This law is a gift, and it is a trap. It is a gift, because you have a test that needs no right answer: add up and look. It is a trap, because a sum that stays says nothing about the constants. Somebody writes 0.4 for 0.04, and A + B + C is still 1.

**Break it.** Change one character in the list. The second line becomes `B -> B + C`, so the 2 is gone. The program runs without a message. What is wrong now? The step takes one B and gives it back, so B changes by 0. C comes from nothing, and the sum climbs. The test of the sum finds this at once. Now try another change: `B -> C ; 3e7`. This row adds up to zero, too. The rate has only one factor $b$, so C is made far too fast. At 40 seconds A stands at 0.20 instead of 0.72, and the sum is 1 as it should be. For such a fault you need a second kind of test, such as a rate that you computed by hand.

::: figure fig:mny-check-table {fig=f5-08-check-table width=1}
For the check: three steps and their table. One number is wrong.
:::

::: check chk:from-a-list-to-equations
1. Which number in the table of @fig:mny-check-table is wrong? What should stand there?
2. Write the rate of each of these three steps, with $k_1$, $k_2$ and $k_3$.
3. A step is written as `A + X -> B + X`. What is the change of X, and does X stand in the rate?
4. In the list of @sec:mny-three-lines all constants are doubled. Does A + B + C stay? Do the curves stay?
:::
