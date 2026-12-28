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

Helgaker, Klopper, Koch and Noga studied this for water in 1997. They found the form useful for MP2 and for coupled cluster methods, from double zeta up to sets with hundreds of functions [@helgaker1997]. Two rungs give two equations, and two equations give the two unknowns.

::: derivation der:bas-two-rungs (From two rungs to the end)
*Step 1. Write both rungs.* With $E_X$ on the lower rung and $E_{X+1}$ on the next one,
$$ E_X = E_\infty + \frac{A}{X^3}, \qquad E_{X+1} = E_\infty + \frac{A}{(X+1)^3}. $$

*Step 2. Multiply each line by its cube.* Then $A$ has no factor in both:
$$ X^3E_X = X^3E_\infty + A, \qquad (X+1)^3E_{X+1} = (X+1)^3E_\infty + A. $$

*Step 3. Subtract and divide.* $A$ is gone:
$$ E_\infty = \frac{(X+1)^3E_{X+1} - X^3E_X}{(X+1)^3 - X^3}. $$ {#eq:bas-two-rungs}

*Test.* If both rungs have the same energy $E$, the formula gives $E$. If $X$ is 3, it gives $(64E_4 - 27E_3)/37$, and the two factors have the difference one, as they must.
:::

::: figure fig:bas-two-rungs {fig=q2-03-two-rungs-one-limit width=1}
What MP2 adds to the energy of water, against $1/X^3$, on two ladders. The end of a ladder is at the left edge, where $1/X^3$ is zero. Each line goes through the rungs 3 and 4, and its square is the estimate. The two squares lie almost on top of each other. The rung 2 is no part of the line, and it lies beside it. From the energies in a table of others [@cccbdbenergy2022].
:::

::: example ex:bas-limit (Water by MP2, three rungs and one end)
The table has the energy of water on three rungs, in $E_\mathrm{h}$. It comes from a table of others, each number at the structure that the level found itself [@cccbdbenergy2022]. So the last column also holds the small change of the shape from HF to MP2. In these runs MP2 lifts only the eight outer electrons.

| Set | $X$ | HF | MP2 | What MP2 adds |
| --- | --- | --- | --- | --- |
| cc-pVDZ | 2 | −76.02705 | −76.22867 | −0.20161 |
| cc-pVTZ | 3 | −76.05777 | −76.31866 | −0.26089 |
| cc-pVQZ | 4 | −76.06552 | −76.34764 | −0.28212 |

*The end from the rungs 3 and 4.*
$$ E_\infty = \frac{64 \times (\qty{-0.28212}{}) + 27 \times \qty{0.26089}{}}{37} = \qty{-0.2976}{}\ E_\mathrm{h}. $$
This is 41 kJ/mol below the rung 4. The step from 3 to 4 was 56 kJ/mol. So even after the rung 4 a large part is missing.

*A test with a second ladder.* The sets with aug in front have the same numbers $X$. Their rungs 3 and 4 give −0.26779 and −0.28524 $E_\mathrm{h}$, and the end is −0.2980. The two ends lie within 1 kJ/mol, and the two rungs 4 are 8 kJ/mol apart.

*A test with the rung 2.* With the first end, $A = 27 \times (0.2976 - 0.2609) = 0.99\ E_\mathrm{h}$. On the rung 2 the rule then says $-0.2976 + 0.99/8 = -0.174\ E_\mathrm{h}$. The table has −0.2016. The rule misses the rung 2 by 73 kJ/mol.

*Read it.* Two rungs always fit, because two points always lie on one line. Only a further number can tell you whether the rule holds. Here the end from the rungs 3 and 4 passes one test. The rung 2 does not lie on the line, so do not build an end on it.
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

The formula always gives a number. It gives one also when the rule does not hold.

Let us do this on purpose. The rule of the cube is made for the correlation part. We put the HF energies of water into it, for which we know the end: −76.0676 $E_\mathrm{h}$, with a doubt of 0.0006 (@sec:bas-trust).

::: figure fig:bas-lies {fig=q2-03-limit-that-lies width=1 interactive=cube-on-hf}
The HF energy of water against $1/X^3$. The end of the ladder is at the left edge, where $1/X^3$ is zero. Each line goes through two rungs that follow each other, and its square is the estimate. The first line comes from cc-pVDZ, which lies far outside at the upper right. The green band is where the end lies. Computed here.
:::

| Rungs | Last step, kJ/mol | The formula adds, kJ/mol | Estimate, $E_\mathrm{h}$ | Too low by, kJ/mol |
| --- | --- | --- | --- | --- |
| D and T | −79.7 | −33.6 | −76.0699 | 6 |
| T and Q | −20.1 | −14.7 | −76.0704 | 7 |
| Q and 5 | −5.9 | −6.2 | −76.0694 | 5 |

Table: The rule of the cube on the HF energies of water. Computed here.

All three estimates are too low, by 5 to 7 kJ/mol. They also agree with each other within 3 kJ/mol, and this makes the lie dangerous. Someone who sees only the three estimates would trust them. The steps give it away. By the rule of the cube the step from Q to 5 has 36 percent of the step from T to Q, or 7.2 kJ/mol. The real step is 5.9 kJ/mol. The missing part of HF falls faster than the cube says, so the formula adds something that is not there.

Three habits protect you.

- Never use a rung with $X = 2$ if you can pay for $X = 3$ and 4, and test the rule with a third rung.
- Treat HF and the correlation part apart. The two fall by different rules, and one formula for the sum mixes them.
- Give the last step and the limit side by side. Then everybody sees how much of your number was computed and how much comes from the formula.

## The rule for work {#sec:bas-one-more}

Most calculations need no limit. They need one sentence: "with one more rung the result changes by so much."

::: figure fig:bas-one-more {fig=q2-03-rule-of-one-more-rung width=1}
The rule for work. Compute the number that you want, not the energy. Go one rung higher. Compare the change with the error that you can bear.
:::

**One more rung, and see.** Three small words of this rule are easy to miss. *The number*: test the difference, the dipole moment or the angle that you need, and not the total energy. *One rung*: go up in the same family, from triple zeta to quadruple zeta, and do not jump from one family to another. *See*: write the change into your report.

If the molecule is too large for one more rung, test a small relative of it. For a chain of twelve carbon atoms, propane tells you most of what you want to know about the set.

## How far to trust it {#sec:bas-trust}

**HF for water: the end is known well.** The last three steps of the ladder of Dunning are 79.7, 20.1 and 5.9 kJ/mol. Each is less than a third of the one before. Suppose that it goes on like this. Then all the steps that are still missing add up to at most half of the last one, because $\tfrac13 + \tfrac19 + \tfrac1{27} + \dots = \tfrac12$. So the end lies between −76.06705 and −76.06817 $E_\mathrm{h}$, and we write $-76.0676 \pm 0.0006\ E_\mathrm{h}$. The doubt is 1.5 kJ/mol. It rests on a supposition, and we say so.

**A method with correlation: the end is far.** The part that such a method adds falls only with the cube. If the rule holds, 42 percent of the last step is still missing after cc-pVTZ, 73 percent after cc-pVQZ and 105 percent after cc-pV5Z. For water by MP2 the 73 percent are 41 kJ/mol (@ex:bas-limit). So for a total energy the last step is a fair measure of what is missing. In a difference most of it falls away, and this is why you test the difference.

**The end is not the truth.** For HF the dipole moment settles at 1.98 D and the measured value is 1.855 D. The limit is the best answer of the method. How good the method is, was the question of Chapter 2.

::: check chk:bas-end
1. In @fig:bas-check-stop three numbers climb the ladder. You need each of them to 2 kJ/mol. Where do you stop for each?
2. The correlation energies on the rungs 3 and 4 are −100 and −109, in some unit. Estimate the end with @eq:bas-two-rungs.
3. Why is it better to test propane in two sets than to test nothing?
:::

::: figure fig:bas-check-stop {fig=q2-03-check-where-to-stop width=1}
For question 1 of @chk:bas-end. Three numbers on four rungs. The numbers are invented.
:::
