---
title: To the end of the ladder
---

No computer can use infinitely many functions. But if the steps of a ladder follow a rule, two steps are enough to guess where it ends.

## Two rungs, one limit {#sec:bas-end}

::: definition def:bas-limit (Basis set limit) {concept=basis-set-limit lean="none: a limit of computed numbers; the text says what is assumed"}
The **basis set limit** of a method is the number that its results approach when the set grows without end.
:::

Give the steps of Dunning's ladder a number: $X = 2$ for cc-pVDZ, 3 for cc-pVTZ, 4 for cc-pVQZ, 5 for cc-pV5Z. The number of functions grows about as $X^3$ (@exr:bas-count-cube). And how fast does the error fall?

::: law law:bas-limit (The last part falls as one over the cube) {evidence=lab:bas-has-it-settled lean="none: a rule found by computing; the text says where it fails"}
For methods like MP2 and CCSD(T) the missing part of the correlation energy falls about as $1/X^3$:
$$ E_X = E_\infty + \frac{A}{X^3}. $$ {#eq:bas-cube}
For the HF energy the missing part falls much faster.
:::

Helgaker, Klopper, Koch and Noga studied this for water in 1997 [@helgaker1997]. Two rungs give two equations, and two equations give the two unknowns.

::: derivation der:bas-two-rungs (From two rungs to the end)
*Step 1. Write both rungs.* With $E_X$ on the lower rung and $E_{X+1}$ on the next one,
$$ E_X = E_\infty + \frac{A}{X^3}, \qquad E_{X+1} = E_\infty + \frac{A}{(X+1)^3}. $$

*Step 2. Multiply each line by its cube.* Then $A$ has no factor in both:
$$ X^3E_X = X^3E_\infty + A, \qquad (X+1)^3E_{X+1} = (X+1)^3E_\infty + A. $$

*Step 3. Subtract and divide.* $A$ is gone:
$$ E_\infty = \frac{(X+1)^3E_{X+1} - X^3E_X}{(X+1)^3 - X^3}. $$ {#eq:bas-two-rungs}

*Test.* If both rungs have the same energy $E$, the formula gives $E$. If $X$ is 3, it gives $(64E_4 - 27E_3)/37$, and the two factors have the difference one, as they must.
:::

::: figure fig:bas-two-rungs {fig=q2-03-two-rungs-one-limit width=1 interactive=two-rungs-one-limit}
The correlation energy of water by MP2 against $1/X^3$. The end of the ladder is at the left edge, where $1/X^3$ is zero. A line through two rungs meets the edge at the estimate. Computed here in cc-pVDZ to cc-pV5Z.
:::

::: example ex:bas-limit (The MP2 energy of water)
{{LIMITEX}}
:::

Six lines of a program do the same.

```go file=examples/Q2/sets/sets.go region=limit
// Limit is the end of the ladder from two rungs that follow each other,
// if the missing part falls as one over the cube of the rung.
func Limit(rung float64, lower float64, upper float64) float64 {
    a := rung * rung * rung
    b := (rung + 1) * (rung + 1) * (rung + 1)
    return (b*upper - a*lower) / (b - a)
}
```

## A limit that lies {#sec:bas-lies}

The formula always gives a number. It gives one also when the rule does not hold yet.

::: figure fig:bas-lies {fig=q2-03-limit-that-lies width=1}
The same points, and a line through the first two rungs only. {{LIESCAP}}
:::

{{LIESTEXT}}

Three habits protect you.

- Never use a rung with $X = 2$ if you can pay for $X = 3$ and 4.
- Treat HF and the correlation part apart. The two fall by different rules, and one formula for the sum mixes them.
- Give the last step and the limit side by side. If the formula moves the number by more than the last rung did, do not believe it.

## The rule for work {#sec:bas-one-more}

Most calculations need no limit. They need one sentence: "with one more rung the result changes by so much."

::: figure fig:bas-one-more {fig=q2-03-rule-of-one-more-rung width=1}
The rule for work. Compute the number that you want, not the energy. Go one rung higher. Compare the change with the error that you can bear.
:::

**One more rung, and see.** Three small words of this rule are easy to miss. *The number*: test the difference, the dipole moment or the angle that you need, and not the total energy. *One rung*: go up in the same family, from triple zeta to quadruple zeta, and do not jump from one family to another. *See*: write the change into your report.

If the molecule is too large for one more rung, test a small relative of it. For a chain of twelve carbon atoms, propane tells you most of what you want to know about the set.

## How far to trust it {#sec:bas-trust}

**HF for water: the end is known well.** The last three steps of the ladder of Dunning are 79.7, 20.1 and 5.9 kJ/mol. Each is less than a third of the one before. Suppose that it goes on like this. Then all the steps that are still missing add up to at most half of the last one, because $\tfrac13 + \tfrac19 + \tfrac1{27} + \dots = \tfrac12$. So the end lies between −76.06705 and −76.06817 $E_\mathrm{h}$, and we write $-76.0676 \pm 0.0006\ E_\mathrm{h}$. The doubt is 1.5 kJ/mol. It rests on a supposition, and we say so.

**A method with correlation: the end is far.** {{TRUSTMP2}}

**The end is not the truth.** For HF the dipole moment settles at 1.98 D and the measured value is 1.855 D. The limit is the best answer of the method. How good the method is, was the question of Chapter 2.

::: check chk:bas-end
1. In @fig:bas-check-stop three numbers climb the ladder. You need each of them to 2 kJ/mol. Where do you stop for each?
2. The correlation energies on the rungs 3 and 4 are −100 and −109, in some unit. Estimate the end with @eq:bas-two-rungs.
3. Why is it better to test propane in two sets than to test nothing?
:::

::: figure fig:bas-check-stop {fig=q2-03-check-where-to-stop width=1}
For question 1 of @chk:bas-end. Three numbers on four rungs. The numbers are invented.
:::
