---
title: An interval for the next one
---

All numbers so far looked back, at molecules that somebody has measured. But you compute because nobody has measured yours. In this section you turn a list of old errors into an interval for a new molecule, and you find out how often such an interval holds.

## Where will the next one fall? {#sec:err-next-one}

You take the same bus every day and write down how late it is. After three weeks a friend asks, "How late will it be tomorrow?" You would not answer with the mean and nothing else. You would say, "Between two and nine minutes, I should think." Your list tells you where the middle is and how wide the range must be.

For a method the list has the errors $d_1 \dots d_n$. Take their mean and their standard deviation $s$ (@def:sca-standard-deviation). The new error will scatter round the middle, and the middle itself is not known exactly, because it comes from $n$ cases only.

::: law law:err-next (An interval for the next error) {lean="none: a statement about a model of chance, with a number from the table of Student"}
Let the $n$ old errors and the new one be drawn from the same bag, and let the bag have the form of a bell. Then in 95 of 100 cases the new error lies in
$$ \mathrm{ME} \;\pm\; t\, s\, \sqrt{1 + \frac1n} . $$ {#eq:err-next}
The factor $t$ is 2.6 for $n = 6$, 2.3 for $n = 10$, 2.1 for $n = 15$ and 2.0 for more than 60 cases.
:::

::: derivation der:err-next (Why one plus one over n) {lean="none: the sum of two separate variances, by law:prp-squares"}
1. The new error differs from the middle of the bag by a chance step with the variance $s^2$.
2. The mean of the $n$ old errors differs from the middle of the bag, too. Its variance is $s^2/n$ (@law:sca-mean-of-many).
3. The two steps have nothing to do with each other. So the variance of the new error, counted from the mean of the old ones, is $s^2 + s^2/n = s^2(1 + 1/n)$.
4. For a bell, 95 of 100 cases lie within two standard deviations. The factor $t$ is a little larger, because $s$ is also known from $n$ cases only.
:::

Now compare the two pieces of step 3. The part $s^2/n$ falls when the list grows. The part $s^2$ stays. A list of a million molecules would tell you the mean error to the last digit, and your next molecule would still fall where it likes.

::: example ex:err-next (Ethanol, as if nobody had measured it)
*The program gives −14.2 kJ/mol for ethanol. We have the errors of 14 other alcohols, with the mean +5.98 and $s = 0.49$ kJ/mol. What do we say about ethanol?*

*The interval for the error.* For 14 cases $t = 2.16$, so $2.16 \times 0.49 \times \sqrt{1 + 1/14} = 1.10$. The error should be $+6.0 \pm 1.1$ kJ/mol.

*The interval for the energy.* The error is computed minus measured, so we subtract it: $-14.2 - 6.0 = -20.2$, with $\pm 1.1$ kJ/mol.

*Compare.* The table has −20.9 for ethanol. That is inside. Without the list we would have said −14.2, and nobody would have warned us.
:::

## Does it hold? {#sec:err-does-it-hold}

An interval is a promise, and a promise can be tested. Take one molecule out of the list, make the interval from the others, and look if the one that you took out is inside. Do this for each molecule and count.

```go file=examples/Q2/doubt/doubt.go region=leave
// Leave takes out one error after the other, makes the range from the others,
// and counts how often the range holds the one that was left out.
func Leave(d []float64, t float64) int {
    held := 0
    for i, e := range d {
        others := append(append([]float64{}, d[:i]...), d[i+1:]...)
        middle, half := Next(others, t)
        if math.Abs(e-middle) <= half {
            held++
        }
    }
    return held
}
```

::: figure fig:err-holds {fig=q2-12-interval-that-holds width=1}
Each point is the error of one molecule. The bar behind it is the interval that the others of its kind give. Four molecules of the 74 lie outside their bar.
:::

Of the 74 intervals 70 hold. That is 95 of 100, as promised. With one interval for the whole list, $+1.3 \pm 6.9$ kJ/mol, 73 of 74 hold. So both are honest. But for an alcohol the interval of its own kind is six times as narrow, and only that one is of much use.

Look at the four that fell outside: pent-1-ene, hexylbenzene, decan-1-ol and decan-2-one. Three of them stand at or near the end of their series, with the longest chains. The error drifts slowly with the length, and at the end it has drifted out of the bar. The bag was not the same bag any more. The formula cannot see that. A graph can.

And now the warning. Make the interval from the ten alkanes, $+1.5 \pm 1.7$, and use it for the other kinds. It holds for none of the ten alkenes and for none of the 15 alcohols. For the esters it holds in 3 of 21 cases. The formula did nothing wrong. We broke its first condition.

## A bar that is too short {#sec:err-short-bar}

You will see another bar in many papers. It is $t\,s/\sqrt n$, the uncertainty of the *mean* error. For our list it is ±0.8 kJ/mol, and "$1.3 \pm 0.8$" looks fine. What happens if a reader takes this for the range of the next molecule?

::: figure fig:err-short-bar {fig=q2-12-error-mean-is-the-next width=1}
A wrong bar, shown on purpose. The narrow band is the uncertainty of the mean error, ±0.8 kJ/mol, and only 17 of the 74 molecules lie in it. The wide band, ±6.9 kJ/mol, is the right one for a new molecule. Here it holds all 74, because each of them helped to make it. In the test above each molecule was left out in its turn, and there 73 of 74 held.
:::

Then he is wrong for 57 of 74 molecules. The narrow bar in @fig:err-short-bar is no mistake of arithmetic. It answers another question, "How well do we know the mean?" So when you read "x ± y", ask first what y is.

::: figure fig:err-draw-again {fig=q2-12-draw-again width=1 interactive=draw-again}
Drawing again: 1000 new lists from the 74 errors, and the mean absolute error of each. The bar holds the middle 950 of them, from 2.5 to 3.5 kJ/mol. On a screen each step draws one more list.
:::

The same is true for the drawing of @sec:err-how-many. If you draw new lists from the old one (@def:cur-bootstrap), the scatter in @fig:err-draw-again belongs to the *mean absolute error*. It says that another list of 74 would have given 2.5 to 3.5 kJ/mol. It does not say that a molecule is wrong by at most 3.5. The interval for the next one comes from `Next`, and it is this short:

```go file=examples/Q2/doubt/doubt.go region=next
// Next gives the middle and the half width of a range for the error of a new molecule.
// The number t is Student's factor for len(d)-1 free distances.
func Next(d []float64, t float64) (middle, half float64) {
    mean, s := fit.Scatter(d)
    return mean, t * s * math.Sqrt(1+1/float64(len(d)))
}
```

## The bar of a difference, the bar of a constant {#sec:err-bar-moves-on}

Often the energy is only a step on the way. What becomes of its bar?

*In a difference.* You want to know how much more an alcohol A likes water than an alcohol B. The mean error of the kind goes out, because both have it. The scatter does not. By @law:err-difference with $r = 0$ for what is left, the half width of the difference is $\sqrt2$ times the one of a single error, $2.145 \times 0.512 \times \sqrt 2 = 1.55$ kJ/mol, or about 1.6. If the computed difference is 1.0 kJ/mol, you cannot say which one likes water more.

::: figure fig:err-difference-bar {fig=q2-12-error-bar-of-a-difference width=1}
Two alcohols with their bars, and the bar of the difference below them. It reaches over zero, so the order of the two is open.
:::

*In a constant.* An equilibrium constant is $e^{-\Delta G/RT}$. An error that is added to $\Delta G$ *multiplies* the constant. At 298 K, 4 kJ/mol is a factor of 5, and 5.7 kJ/mol is a factor of ten.

::: figure fig:err-constant-bar {fig=q2-12-error-bar-in-a-constant width=1}
The error of a Gibbs energy as the factor by which a constant can be wrong, at 298 K, with powers of ten. The points are three numbers that you know from this chapter.
:::

People in this field like to say that a method has "chemical accuracy" if its error is about 1 kcal/mol, 4.2 kJ/mol. The name sounds as if chemistry were satisfied then. @fig:err-constant-bar shows what it means: the constant is right within a factor of 5.4.

## A sentence with five parts {#sec:err-five-parts}

How do you write it down? Here is one sentence for ethanol.

*The Gibbs energy for the step of ethanol from the gas into water is −20.2 ± 1.1 kJ/mol at 298 K; the interval should hold the measured value in 95 of 100 cases; it was computed with a force field and moving water; the interval comes from the errors of 14 other unbranched alcohols, whose mean of +6.0 was taken off; and it says nothing about other kinds of molecules.*

The sentence is long, and each part answers a question of the reader. *How much, with unit and temperature? What does the ± mean? Which method? From which list? Where does it end?* If you leave out the second part, the number after the ± is decoration.

::: check chk:err-interval
1. In @fig:err-what-is-y five papers write "x ± y". What does y mean in each of them, and which one can you use for a new molecule?
2. A list has the mean error −2.0, $s = 1.5$ kJ/mol and $n = 10$. A new molecule of the same kind has the computed energy −30.0 kJ/mol. Write the interval.
3. A colleague enlarges the list from 10 to 1000 molecules of the same kind. How does the interval for the next one change?
4. Why does the interval from the alkanes fail for the alcohols, although all numbers in it are right?
:::

::: figure fig:err-what-is-y {fig=q2-12-check-what-does-y-mean width=1}
Five times "±", and five different meanings.
:::
