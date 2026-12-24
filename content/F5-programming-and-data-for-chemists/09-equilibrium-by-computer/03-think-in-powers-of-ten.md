---
title: Think in powers of ten
---

Five equations with powers in them cannot be solved with a formula. So we do what we did for one unknown in Mathematics for Chemists: guess, look how far we are off, and make a better guess (@der:num-newton).

## Guess, count, compare {#sec:eqc-guess}

A guess is five numbers, one for each stone. From them the table gives 15 amounts. We count the stones in them and compare with the totals. That is all. If there is too much calcium in the count, the guess for calcium was too high, or the guess for carbonate was, or both. So the balances pull on one another, and we move all five at the same time.

How far? In each balance we ask for the slope: by how much does the sum grow if one of the unknowns grows a little? If the sums were straight lines, one step would do. They are no straight lines, so we take the step and ask again.

It sounds as if it must work. Try it with a bottle that is so simple that the pencil is enough.

## Below zero {#sec:eqc-below-zero}

::: example ex:eqc-below-zero (A trace of a base)
A litre of pure water gets 0.3 µmol of $\ce{NaOH}$. How much $\ce{H+}$ is in it?

There is one stone, $\ce{H+}$, with the amount $h$. There are two species, $\ce{H+}$ with $h$ and $\ce{OH-}$ with $10^{-14}/h$. The total of $\ce{H+}$ is $-3 \times 10^{-7}$ mol/L, so
$$ h - \frac{10^{-14}}{h} = -3 \times 10^{-7}. $$
Guess $h = 10^{-7}$, as in pure water. The left side is then $10^{-7} - 10^{-7} = 0$. It is too high by $3 \times 10^{-7}$. The slope is $1 + 10^{-14}/h^2 = 1 + 1 = 2$. So the step is $-3 \times 10^{-7}/2 = -1.5 \times 10^{-7}$, and the new guess is
$$ h = \qty{1.0}{} \times 10^{-7} - \qty{1.5}{} \times 10^{-7} = -\qty{0.5}{} \times 10^{-7}. $$
Minus fifty billionths of a mole. We calculated without a mistake and landed at an amount that does not exist.
:::

::: figure fig:eqc-below-zero {fig=f5-09-below-zero width=0.9}
The step of @ex:eqc-below-zero. The curve is the balance of H⁺, too much above the line and too little below it. The tangent at the guess crosses zero on the wrong side. Computed.
:::

What is wrong here? Not the slope. The tangent knows nothing of chemistry. For it the amounts go on to the left of zero, as if there were a room behind the wall. A program that does not notice this goes on with the minus. In our example it walks on and stops at $h = -3.3 \times 10^{-7}$. Put this number into the balance. It fits perfectly, and it is nonsense.

## Steps in logarithms {#sec:eqc-steps-in-logs}

Now the same bottle, and the same slope. But this time we do not ask for the amount. We ask for its *power of ten*. Write $h = 10^x$ and look for $x$. Whatever $x$ is, minus seven, minus four hundred or plus three, $10^x$ is above zero. The wall is gone, because it is infinitely far away.

::: figure fig:eqc-ladder {fig=f5-09-powers-as-a-ladder width=0.8}
Amounts on a ladder. Each rung is ten times the one below it. You can climb down as long as you like, and you never come to zero. The amounts are those of the well water.
:::

What is the slope now? If the logarithm of an amount grows by 0.01, the amount grows by a factor $10^{0.01} = 1.023$, so by 2.3 percent. The number 2.303 is $\ln 10$. An amount $c$ grows by $2.303\,c$ for each unit of its logarithm (@def:lgs-ln).

::: derivation der:eqc-step-in-logs (The slope of each balance) {lean="none: the rule for the slope of a power of ten, used on a finite sum"}
Take the balance of the stone $j$, which is $f_j = \sum_i a_{ij} c_i - T_j$. Move the logarithm $x_k$ of one stone by a little, $\delta$, and leave the others.

By @eq:eqc-mass-action the logarithm of the amount $c_i$ moves by $a_{ik}\delta$. So $c_i$ itself changes by $2.303\, c_i\, a_{ik}\, \delta$. In the balance it stands with the factor $a_{ij}$. Add up all species:
$$ \frac{\text{change of } f_j}{\delta} = \qty{2.303}{} \sum_i a_{ij}\, a_{ik}\, c_i . $$ {#eq:eqc-slope}
The step $d_1 \ldots d_5$ is the one that would bring all five balances to zero if the slopes stayed as they are:
$$ \qty{2.303}{} \sum_k \Big( \sum_i a_{ij} a_{ik} c_i \Big)\, d_k = -f_j, \qquad j = 1 \ldots 5. $$ {#eq:eqc-step}
In words: the slope is made of the same table and the same amounts as the balance. Nothing new has to be looked up.
:::

::: figure fig:eqc-log-safe {fig=f5-09-log-is-safe width=0.9}
The same balance as in @fig:eqc-below-zero, now against the logarithm. The tangent at −7 leads to −7.65, and the answer is −7.52. No place on this axis is forbidden. Computed.
:::

In our example the slope at $x = -7$ is $2.303 \times (10^{-7} + 10^{-7}) = 4.6 \times 10^{-7}$. The step is $-3 \times 10^{-7}/(4.6 \times 10^{-7}) = -0.65$. The next guesses are $-7.651$, $-7.535$ and $-7.519$, and there it stays. The pH is 7.52, and $h = 3.0 \times 10^{-8}$ mol/L.

Look at what the two ways have in common. The step $d$ comes from the same slopes. In plain amounts the new amount is $c\,(1 + 2.303\,d)$, which is the tangent. In logarithms it is $c \times 10^{d}$. The first becomes negative as soon as $d$ is below $-0.434$. The second never does. *This is the one change of the opening question.* In our program it is one line in the last part of a step:

```go file=examples/F5/bottle/bottle.go region=first
    for _, d := range change {
        plain = append(plain, start*(1+math.Ln10*d)) // along the tangent
    }
    shorten(change, longest)
    for _, d := range change {
        logs = append(logs, start*math.Pow(10, d)) // along the ladder
    }
```

Here are both ways for the first step of the well water. All five stones begin at $10^{-7}$ mol/L.

```text
$ go run ./F5/cmd/09-zero
one step from 1e-07 mol/L
stone   plain amounts  logarithms
H+           1.04e-07    1.00e-07
Ca+2         1.52e-04    1.00e-06
CO3-2        1.60e-06    1.02e-07
PO4-3       -9.03e-09    9.98e-08
NH3          1.11e-06    1.02e-07
```

There is the phosphate below zero, $-9.03 \times 10^{-9}$ mol/L. And since four other species have a phosphate in them, they go below zero with it.

## One acid, two steps on paper {#sec:eqc-one-acid}

::: example ex:eqc-one-acid (Acetic acid, 0.10 mol/L)
The stones are $\ce{H+}$ and the ion $\ce{Ac-}$. The acid is $\ce{HAc}$ with $\lg K = 4.757$ [@harveyacpka2026]. We put in 0.10 mol/L of the acid, so both totals are 0.10.

In acid there is hardly any $\ce{OH-}$. Then both balances say the same, and $\ce{H+}$ and $\ce{Ac-}$ are equal: every $\ce{HAc}$ that breaks gives one of each. So one unknown is enough, $x = \lg[\ce{H+}]$, and
$$ f = 10^{x} + 10^{\,\qty{4.757}{} + 2x} - \qty{0.10}{}. $$
*First step.* Guess $x = -3$. Then $\ce{H+}$ is 0.00100 and $\ce{HAc}$ is $10^{-1.243} = 0.05715$. The sum is 0.05815, too small by 0.04185. The slope is $2.303 \times (0.00100 + 2 \times 0.05715) = 0.2655$. The factor 2 is there because $x$ stands twice in $\ce{HAc}$. The step is $0.04185/0.2655 = +0.158$, and the new guess is $x = -2.842$.

*Second step.* $\ce{H+}$ is 0.00144 and $\ce{HAc}$ is $10^{-0.927} = 0.1183$. The sum is 0.1197, now too large by 0.0197. The slope is 0.548, the step is $-0.036$, and $x = -2.878$.

The pH is 2.88. A third step changes it by 0.003.
:::

::: figure fig:eqc-paper-step {fig=f5-09-one-step-on-paper width=1}
The two steps as a table that you can fill with a pencil. In each row stand a guess, what it gives, the miss, the slope and the step.
:::

The program does the same with both stones. It starts lower, so it needs more steps:

```text
$ go run ./F5/cmd/09-acid
pH 2.88 after 10 steps
H+     0.00131 mol/L
Ac-    0.00131 mol/L
OH-   7.61e-12 mol/L
HAc     0.0987 mol/L
```

## Never more than one power of ten {#sec:eqc-one-power}

For the well water the slopes have a surprise. At the start there is only $10^{-7}$ mol/L of calcium, and 0.002 are wanted. The tangent is so flat there that it asks for a step of 660. Not a factor of 660. Six hundred and sixty *powers of ten*. No computer can write this number, and no bottle can hold it.

The logarithm saved us from going below zero. It does not save us from going too high. So we need a second rule, and it is a rule for hikers in fog: do not take a longer step than you can see. If the longest of the five steps is more than one power of ten, we make all five shorter by the same factor. The direction stays, and only the length changes.

```go file=examples/F5/bottle/bottle.go region=shorten
// shorten makes all changes smaller by the same factor.
// The largest one is then not longer than most.
func shorten(change []float64, most float64) {
    largest := 0.0
    for _, d := range change {
        largest = math.Max(largest, math.Abs(d))
    }
    if largest <= most {
        return
    }
    for j := range change {
        change[j] = change[j] * most / largest
    }
}
```

::: figure fig:eqc-cap {fig=f5-09-cap-the-step interactive=cap-the-step width=1}
How far the totals miss after each step, for four rules about the longest step. With one power of ten the walk arrives after 14 steps. With no rule it is lost in the first one. In the web edition you choose the rule. Computed.
:::

Why one power of ten and not two? It is a choice. With two it even takes 13 steps and with a half 17. With five it takes 16, because the steps jump too far and have to come back.

Now the program in words, and then its heart.

::: algorithm alg:eqc-walk (Find what is in the bottle)
1. Guess the logarithm of each stone.
2. Compute every species from the table, and count the stones.
3. Compare with the totals. If the miss is small enough, stop.
4. Ask the slopes how far each logarithm has to move.
5. If a step is longer than one power of ten, make all steps shorter by the same factor.
6. Move, and go back to 2.
:::

::: figure fig:eqc-code-balances {fig=f5-09-code-of-the-balances width=1}
The lines that count, and what they are in chemistry.
:::

```go file=examples/F5/bottle/table.go region=balances
// balances says for each stone how much there is too much of it,
// and how fast this grows when the lg of one of the stones grows.
func (t table) balances(x []float64) ([]float64, [][]float64) {
    tooMuch := make([]float64, len(x))
    slope := make([][]float64, len(x))
    for j, total := range t.totals {
        tooMuch[j] = -total
        slope[j] = make([]float64, len(x))
    }
    for i, c := range t.amounts(x) {
        row := t.counts[i]
        for j := range x {
            tooMuch[j] = tooMuch[j] + row[j]*c
            for k := range x {
                slope[j][k] = slope[j][k] + math.Ln10*row[j]*row[k]*c
            }
        }
    }
    return tooMuch, slope
}
```

`tooMuch[j]` begins with minus the total and then collects the stones of all species. The slope collects the same amounts, times one more number of the table. That is @eq:eqc-slope, sign for sign. The loop around it follows @alg:eqc-walk:

```go file=examples/F5/bottle/bottle.go region=walk
    misses := []float64{}
    for step := 0; step <= 100; step++ {
        misses = append(misses, t.miss(x))
        if misses[step] < 1e-9 {
            return t.result(x, misses), nil
        }
        change, err := t.step(x)
        if err != nil {
            return Result{}, err
        }
        shorten(change, longest)
        for j := range x {
            x[j] = x[j] + change[j]
        }
    }
    return Result{}, fmt.Errorf("after 100 steps the totals miss by %.2g", misses[100])
```

The method `t.step` solves the five equations of @eq:eqc-step. They are straight lines, so it is the same work as balancing a reaction with several unknowns: one unknown after the other is taken out. We do not print it here.

::: figure fig:eqc-steps {fig=f5-09-twelve-steps width=0.9}
The largest miss of the five totals, as a share, after each step for the well water. Nine steps long it looks as if nothing happens. Then each step doubles the number of right digits. Computed.
:::

Look at the last steps in @fig:eqc-steps. The miss is about one in ten, one in a hundred, one in ten thousand, one in a hundred million. This is the sign of a good step near the answer, as in @sec:num-digits-double. In the first nine steps the program only climbs, rung by rung, from $10^{-7}$ to a thousandth.

## Is there only one answer? {#sec:eqc-one-answer}

Suppose that a friend starts with another guess. Can she find a second set of 15 amounts, also with all balances at zero? Then the program would be a game of luck.

::: theorem thm:eqc-one-answer (One answer) {lean="none: told without the proof; it needs functions of several unknowns"}
If the amounts are above zero and the five totals can be made from amounts above zero at all, there is one and only one set of amounts that fulfils @eq:eqc-mass-action and @eq:eqc-totals.
:::

We do not prove it here, but you can see why it is so. For one unknown the balance only ever rises with $x$, so it crosses zero one time (@sec:num-one-crossing). For five unknowns think of a bowl. The five balances are the slopes of a surface over the five logarithms, and @eq:eqc-slope says that this surface is curved upwards in every direction. Such a bowl has at most one lowest point. There all slopes are zero, and that is our water. The bowl has to do with the free energy, which is as low as it can be when everything is at rest. In 1958 White, Johnson and Dantzig used this and looked for the lowest point itself, to find what is in complex mixtures [@white1958].

::: figure fig:eqc-check-step {fig=f5-09-check-step width=0.9}
For the check: three steps, drawn on a ladder of powers of ten.
:::

::: check chk:think-in-powers-of-ten
1. Which of the three steps in @fig:eqc-check-step does our program take as it is, and what does it do with the others?
2. The step for a stone is $d = -0.6$. The amount is $2 \times 10^{-5}$ mol/L. What is the new amount in plain amounts, and what is it in logarithms?
3. A species has the parts $a = 2$ for $\ce{H+}$ and an amount of 0.01 mol/L. How much does it add to the slope of the balance of $\ce{H+}$ for the unknown $\ce{H+}$?
4. Why does the program make all five steps shorter and not only the longest one?
:::
