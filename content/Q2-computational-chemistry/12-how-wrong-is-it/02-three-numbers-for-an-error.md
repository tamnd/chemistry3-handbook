---
title: Three numbers for an error
---

One molecule gives one error. Ten molecules give ten, and nobody wants to read ten numbers. In this section you make them into a few numbers that a friend can use, and you see what gets lost on the way.

## Ten errors by hand {#sec:err-four-numbers}

Here are ten of our 74 molecules. All values are Gibbs energies for the step from the gas into water, in kJ/mol.

| Molecule | Measured | Computed | $d$ |
| --- | ---: | ---: | ---: |
| ethane | 7.7 | 10.3 | +2.6 |
| hexane | 10.4 | 11.9 | +1.5 |
| ethylene | 5.4 | 9.7 | +4.4 |
| benzene | −3.8 | −3.4 | +0.4 |
| toluene | −3.8 | −3.3 | +0.5 |
| methanol | −21.3 | −14.6 | +6.7 |
| ethanol | −20.9 | −14.2 | +6.7 |
| acetone | −15.9 | −14.7 | +1.2 |
| methyl acetate | −13.1 | −16.0 | −2.9 |
| ethyl acetate | −12.3 | −15.7 | −3.4 |

It is a list of numbers about ten liquids and gases, and nobody needs to have them on the table. For two lines the last digit of $d$ is not the difference of the rounded numbers beside it, because we rounded at the end.

::: definition def:err-me (Four numbers for a list of errors) {lean="none: a definition, with nothing to prove"}
For the errors $d_1, \dots, d_n$ of a method on $n$ molecules, the mean error, the mean absolute error and the root mean square error are
$$ \mathrm{ME} = \frac1n \sum d_i, \qquad \mathrm{MAE} = \frac1n \sum |d_i|, \qquad \mathrm{RMSE} = \sqrt{\frac1n \sum d_i^2} . $$ {#eq:err-four}
The fourth number is the *worst case*, the largest $|d_i|$.
:::

::: example ex:err-by-hand (Four numbers for ten molecules)
*Make the four numbers for the ten errors of the table.*

*The mean error.* Add the ten errors with their signs. The sum is 17.7, so ME $= 1.8$ kJ/mol. The program is a little too high in the mean.

*The mean absolute error.* Leave the signs away. Now the sum is 30.3, and MAE $= 3.0$ kJ/mol.

*The root mean square.* The squares are 6.8, 2.3, 19.4, 0.2, 0.3, 44.9, 44.9, 1.4, 8.4 and 11.6. Their sum is 140, the mean is 14.0, and the root of it is RMSE $= 3.7$ kJ/mol.

*The worst case* is 6.7 kJ/mol, for methanol and ethanol.

*Compare.* One method and one list, and the answers are 1.8, 3.0, 3.7 and 6.7. If a paper says "the error is about 2 kJ/mol", ask which number that is.
:::

Now you can answer the question from the start of the chapter. For all 74 molecules the mean error is 1.3 kJ/mol and the worst case is 6.7. The answer is C.

## Why they stand in this order {#sec:err-order}

The four numbers of the example grow from left to right. That is no accident.

::: law law:err-order (The order of the four numbers) {lean="none: two steps of school algebra, asked for in exr:err-order"}
For every list of errors
$$ |\mathrm{ME}| \le \mathrm{MAE} \le \mathrm{RMSE} \le \max |d_i| . $$ {#eq:err-order}
The first two are equal if all errors have the same sign. The last three are equal if all errors have the same size.
:::

Read the steps between them as messages.

- *ME and MAE far apart.* Errors of both signs cancel in the mean. A mean error near zero then says that the method is wrong in both directions, and not that it is right.
- *MAE and RMSE far apart.* A few errors are much larger than the rest, because squares make large errors count more.
- *RMSE and the worst case far apart.* There is a lonely point, and somebody should look at it.

::: misconception mis:err-mean-zero (A mean error of zero means no error)
"The mean error of the method is 0.1 kJ/mol, so it is good to 0.1 kJ/mol." It sounds right, because for a balance the mean error is what one repairs. But a program that is wrong by +20 for one half of the molecules and by −20 for the other half has a mean error of zero, too. In @sec:err-four-numbers the mean error is 1.8 kJ/mol, and no single molecule of the ten is wrong by 1.8. We expect this error from readers of tables with one column. We found no study about it.
:::

@fig:err-mean-abs-worst shows how the numbers move while the list grows. On a screen you add one molecule after the other.

::: figure fig:err-mean-abs-worst {fig=q2-12-mean-abs-worst width=1 interactive=mean-abs-worst}
The ten errors of the table as points, with three of the numbers as lines. The mean error can go down when a molecule is added, and the worst case never does.
:::

## What a good graph shows {#sec:err-points-and-line}

Many papers show a graph with the computed values against the measured ones. A perfect method puts all points on the line of equal values.

::: figure fig:err-points-and-line {fig=q2-12-points-and-line width=1}
All 74 molecules, computed against measured, with the line of equal values. The error of a molecule is its height above or below the line. Each kind has its own mark.
:::

Look at @fig:err-points-and-line for a while before you read on. The points do follow the line. But the alcohols lie above it all together, and most of the esters lie below it. No single number of @def:err-me tells you this. We come back to it in @sec:err-lists-hide.

Under such graphs you often find a correlation, a number that is 1 when the points lie on *some* rising straight line. For our 74 molecules it is 0.95. That sounds excellent. Then look at @fig:err-not-correlation.

::: figure fig:err-not-correlation {fig=q2-12-difference-not-correlation width=1}
Two methods with the same correlation, 0.95. Left, the computed values of the file. Right, an invented method that gives twice as much each time. Its mean absolute error is 11.6 and not 3.0 kJ/mol.
:::

The method on the right is invented. It takes each computed value of the file and doubles it. The correlation does not change at all, because the points still lie near a straight line. It is only another line. So a correlation tells you that a method can put the molecules in order, or nearly so. It does not tell you that its numbers are right.

::: misconception mis:err-correlation (A high correlation means a good method)
"The correlation is 0.95, so the method is good to five percent." It sounds right, because 1 looks like a full mark. But the correlation does not notice a wrong zero or a wrong scale. In @sec:err-points-and-line a method that doubles everything has the same 0.95. Ask for the MAE and the worst case, in kJ/mol. We found no study about this error among readers of computed numbers.
:::

::: figure fig:err-two-heaps {fig=q2-12-two-heaps-same-mean width=1}
Two invented methods with the same mean absolute error of 4 kJ/mol. The first is always too high by nearly the same amount. The second is wrong in both directions by any amount up to 10.
:::

Which of the two methods in @fig:err-two-heaps would you take? The first one. Its error is nearly the same each time, so you can take it off, or let it go away in a difference. With the second you can do nothing. The MAE does not tell them apart, but the ME beside it does. In the first heap ME and MAE are equal, in the second ME is zero.

## Which number do you tell a friend? {#sec:err-tell-a-friend}

Your friend has one new molecule, and she wants to know how far off her number may be. The mean absolute error is not the answer. About half of all errors are larger than it, because it is a kind of middle. In our list, 36 of 74 errors are larger than 3.0 kJ/mol.

Two chemists have looked at this with care for functionals. They took the errors per atom of nine functionals, and for each one the share of the errors that stay below the MAE lay between 63 and 76 percent [@pernot2018]. So a friend who takes the MAE for the largest error is wrong in one case of three or four. Tell her the size that 95 of 100 errors do not pass. For our list that is 6.4 kJ/mol, about twice the MAE.

There is a second lesson in the same paper. Here are five of the nine functionals. The list has the energies that take more than 200 molecules apart into atoms, and we changed the unit to kJ/mol.

| Functional | ME | MAE | Spread around the mean | From the lowest to the highest error |
| --- | ---: | ---: | ---: | ---: |
| B3LYP | +30 | 33 | 33 | 198 |
| CAM-B3LYP | +10 | **18** | 28 | 169 |
| LC-ωPBE | +12 | 21 | **27** | 173 |
| PBE0 | **−4** | 23 | 34 | 253 |
| B97-1 | +20 | 26 | 28 | **142** |

::: figure fig:err-four-winners {fig=q2-12-one-list-four-winners width=1}
Five functionals on one list, ranked by four numbers. Each of the four numbers has another winner. Data: Pernot and Savin 2018 [@pernot2018].
:::

Four columns, four winners. None of the papers behind such a table has to lie to call its own functional the best. It is enough to pick the column. So a careful paper prints more than one number, and it says before the test which one will decide.

## How many cases? {#sec:err-how-many}

An MAE comes from a list, and another list would give another MAE. How far apart would they be? We can try it. Put our 74 errors into a bag and draw lists of 5, of 15 and of 60, with replacement, a thousand of each.

::: figure fig:err-how-many {fig=q2-12-how-many-cases width=1}
The mean absolute error of 1000 lists of each size, drawn from the 74 errors. The bar holds 95 of 100 lists. With five molecules nearly anything between 1 and 5 kJ/mol can come out.
:::

With 5 molecules the MAE of 95 percent of the lists lies between 1.2 and 4.8 kJ/mol. With 15 it is 1.9 to 4.0, and with 60 it is 2.4 to 3.5. The scatter falls with the root of the number, as it did for the mean of many readings (@law:sca-mean-of-many). For errors that follow the bell there is a rule for the pencil: the MAE is uncertain by $0.76/\sqrt{n}$ of itself. For 15 cases that is about a fifth.

Many papers compare methods on 10 or 20 molecules and print the MAE with two decimals. If two methods have 3.0 and 3.4 kJ/mol on 15 molecules, nobody has a winner.

You can do all this with a program of a few lines. The first piece makes the four numbers.

```go file=examples/Q2/doubt/doubt.go region=four
// Four gives the mean error, the mean absolute error, the RMSE and the worst case.
func Four(d []float64) (me, mae, rms, worst float64) {
    n := float64(len(d))
    for _, e := range d {
        me += e / n
        mae += math.Abs(e) / n
        rms += e * e / n
        worst = max(worst, math.Abs(e))
    }
    return me, mae, math.Sqrt(rms), worst
}
```

The second piece draws again. It uses the die of F5, so that everybody gets the same lists from the same seed (@sec:cur-a-die).

```go file=examples/Q2/doubt/doubt.go region=again
// Again draws many new lists from the errors d and takes the mean absolute error of each.
// It gives the two values between which 95 of 100 of them lie.
func Again(d []float64, seed, lists int) (low, high float64) {
    die := fit.Dice(seed)
    means := []float64{}
    for range lists {
        list := []float64{}
        for _, i := range fit.Draw(len(d), die) {
            list = append(list, d[i])
        }
        _, mae, _, _ := Four(list)
        means = append(means, mae)
    }
    sort.Float64s(means)
    return means[lists/40-1], means[lists-lists/40-1]
}
```

For all 74 molecules and for each kind it prints:

```text
$ go run ./Q2/cmd/12-doubt ../data/Q2/hydration-kinds/extract/hydration.csv
kind                    n   ME  MAE RMSE worst  95 % of the MAE    next one   held
all                    74  1.3  3.0  3.7   6.7       2.5 to 3.5      1.3 ± 6.9  73 of 74
alkane                 10  1.5  1.5  1.6   2.6       1.0 to 1.9      1.5 ± 1.7  10 of 10
alkene                 10  4.2  4.2  4.2   4.6       4.0 to 4.4      4.2 ± 0.8   9 of 10
benzene with a chain    7  0.4  0.5  0.5   0.8       0.3 to 0.6      0.4 ± 0.9   6 of 7
alcohol                15  6.0  6.0  6.1   6.7       5.8 to 6.3      6.0 ± 1.1  14 of 15
ketone                 11  0.6  0.9  1.0   1.5       0.6 to 1.1      0.6 ± 1.9  10 of 11
ester                  21 -2.8  2.9  3.3   5.5       2.2 to 3.5     -2.8 ± 3.5  21 of 21
```

The columns `next one` and `held` belong to @sec:err-next-one. If you write the ten names of @ex:err-by-hand behind the file, the program takes these molecules only. Their MAE is 3.0, and other lists of ten from the same bag give 1.8 to 4.5 kJ/mol.

::: check chk:err-numbers
1. Make ME, MAE, RMSE and the worst case for the errors +4, −4, +1 and −1.
2. In @fig:err-which-number three sentences ask for a number. Which of the four fits each one?
3. A paper has ME = MAE = 5.0 kJ/mol. What do you know about the errors, and what would you do with the method?
4. Two methods have an MAE of 3.0 and 3.4 kJ/mol on the same 15 molecules. What do you need before you call the first one better?
:::

::: figure fig:err-which-number {fig=q2-12-check-which-number width=1}
Three people with three questions. Each one needs another number for the same list of errors.
:::
