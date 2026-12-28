---
title: Three numbers from five rules
---

**Not yet tested by a person.** A program has done all steps of this lab. No person has done them with a calculator for the book yet.

## The question

You need charges for two jobs. The first is a force field for formaldehyde and water. The second is one sentence in a talk about where the electrons lean. Which of the five rules do you take for each? Write down your choice now. You will test it with a number that nature knows.

::: lab lab:chg-dipole-by-three (The dipole moment from charges) {kind=data data=Q2/charges-3}

The data are in `data/Q2/charges-3`, from our own runs with B3LYP/def2-TZVP. You need the tables `places.csv`, `charges.csv` and `dipoles.csv`. For two molecules everything stands here, so that a pocket calculator is enough.

@@labtable@@

1. *Water.* Put the zero point on the oxygen atom. Then only the two hydrogen atoms count. Both lie at the same height along the middle line. So the dipole moment is two times the charge of a hydrogen atom times this height. With the height in pm and the charge in $e$, multiply by 0.04803 to get D.
2. Do it for each of the five rules.
3. *Formaldehyde.* The middle line goes through carbon and oxygen. Put the zero point on the carbon atom. Add up charge times place for the oxygen atom and the two hydrogen atoms, and mind the signs of the places.
4. Draw the points: across, the dipole moment of the cloud, upward, the one from the charges. Draw the line on which both are equal.
5. *All six molecules.* Let the program of the book do the rest, `go run ./Q2/cmd/11-water-from-three ../data/Q2`. It prints the dipole moment from each rule for water, formaldehyde, methanol, ammonia, dimethyl ether and acetone. Add the points to your graph. (Dimethyl ether and acetone catch fire easily [@pubchem2026]. You need only their numbers.)
6. Work out for each rule the mean of the six misses, without their signs.

:::

::: figure fig:chg-lab-dipole {fig=q2-11-lab-dipole-by-three width=1}
The sheet for the graph. Filled points: the measured values [@cccbdbdipoles2022], each drawn above the value from the cloud of our run. How far one stands from the dashed line is the error of the cloud.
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

@@labfound@@

*Two different misses.* The points against the *cloud* test the rule. The cloud against the *measurement* tests the method and the set. A rule can be right and the cloud wrong, and then the two misses may cancel. If you compare the charges with the measurement in one step, you never find out.

## Change one thing

- Take the charges from another set in `charges.csv`. Which rule moves most? Does its dipole moment move as well?
- Shift the zero point of water by 100 pm. Nothing should change. If something does, look at the sum of your three charges.
- Take propane. All five rules give a small dipole moment. Do they agree about the carbon atoms?
