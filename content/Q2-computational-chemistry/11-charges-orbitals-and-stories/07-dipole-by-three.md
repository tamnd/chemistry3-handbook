---
title: Three numbers from five rules
---

**Not yet tested by a person.** A program has done all steps of this lab. No person has done them with a calculator for the book yet.

## The question

You need charges for two jobs. The first is a force field for water. The second is one sentence in a talk about where the electrons lean. Which of the five rules do you take for each? Write down your choice now. You will test it with a number that nature knows.

::: lab lab:chg-dipole-by-three (The dipole moment from charges) {kind=data data=Q2/charges-3}

The data are in `data/Q2/charges-3`, from our own runs with B3LYP. You need the tables `places.csv`, `charges.csv` and `dipoles.csv`. For water everything stands here, so that a pocket calculator is enough. Along the middle line of the molecule both hydrogen atoms lie 59.73 pm from the oxygen atom. The table has the charge of *one hydrogen atom* in units of $e$.

| Set | Mulliken | Löwdin | intrinsic | Hirshfeld | field | cloud, D |
| -------- | ---: | ---: | ---: | ---: | ---: | ---: |
| STO-3G | 0.1785 | 0.1235 | 0.2323 | 0.1137 | 0.2922 | 1.66 |
| 6-31G* | 0.3971 | 0.3080 | 0.3386 | 0.1717 | 0.3749 | 2.09 |

1. Put the zero point on the oxygen atom. Then only the two hydrogen atoms count. Both lie at the same height along the middle line. So the dipole moment is two times the charge of a hydrogen atom times this height. With the height in pm and the charge in $e$, multiply by 0.04803 to get D.
2. Do it for each of the five rules and both sets, ten sums in all.
3. Draw the ten points on the sheet of @fig:chg-lab-dipole: across, the dipole moment of the cloud, upward, the one from the charges. On the dashed line both are equal.
4. For each rule work out the two misses, charges minus cloud, and the mean of the two without their signs.
5. Work out the misses of the two clouds from the measured value, 1.86 D.
6. *Let the program check you.* In the folder `examples` run `go run ./Q2/cmd/11-water-from-three ../data/Q2`. It prints the dipole moment from each rule for all runs that the folder holds. Seven more molecules and two larger sets are still to come.

:::

::: figure fig:chg-lab-dipole {fig=q2-11-lab-dipole-by-three width=1}
The sheet for the graph. Filled points: the measured value of water [@cccbdbdipoles2022], drawn above the value from the cloud of each run. How far one stands from the dashed line is the error of the cloud.
:::

```go file=examples/Q2/poles/poles.go region=dipole
// Dipole adds up charge times place. The charges are in e, the places in pm, and the
// result is in D.
func Dipole(q []float64, at [][3]float64) (d [3]float64) {
    for i := range q {
        for c := range d {
            d[c] += Debye * q[i] * at[i][c]
        }
    }
    return d
}
```

## What you should find {#sec:chg-lab-dipole-found}

Do your own sums first. Here are ours, in D:

| Set | cloud | Mulliken | Löwdin | intrinsic | Hirshfeld | field |
| -------- | ---: | ---: | ---: | ---: | ---: | ---: |
| STO-3G | 1.66 | 1.02 | 0.71 | 1.33 | 0.65 | 1.68 |
| 6-31G* | 2.09 | 2.28 | 1.77 | 1.94 | 0.99 | 2.15 |
| mean miss | | 0.42 | 0.64 | 0.24 | 1.06 | 0.04 |

The charges of the field stay near the line in both sets. They were made for this: a potential outside the molecule has the dipole moment in it. The charges of Hirshfeld's rule miss it by more than half of it each time. Mulliken's rule is far below the line in one set and above it in the other.

So for the force field take the charges from the field. For the sentence in the talk take no charge at all. Say that the dipole moment is 1.86 D and points to the side of the hydrogen atoms.

*Two different misses.* The points against the *cloud* test the rule. The cloud against the *measurement* tests the method and the set. A rule can be right and the cloud wrong, and then the two misses may cancel. In our table Löwdin's rule in 6-31G* gives 1.77 D, only 0.09 D from the measured value. It looks good, and it is a cloud that leans too much, cut by a rule that gives too little. If you compare the charges with the measurement in one step, you never find out.

## Change one thing

- Shift the zero point of water by 100 pm. Nothing should change. If something does, look at the sum of your three charges.
- Which charge would each hydrogen atom need to make exactly the dipole moment of the cloud? Work it out for both sets, and compare with the row of the field.
- Take the measured shape of @ex:chg-water-from-three in place of ours. How much do the ten numbers move?
