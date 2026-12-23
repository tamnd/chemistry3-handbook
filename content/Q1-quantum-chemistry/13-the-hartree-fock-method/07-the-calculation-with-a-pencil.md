---
title: The calculation with a pencil
---

**Not yet tested by a person.** The numbers of the comparison come from a small program that rounds as you do, to five decimals after each line. No one has done these pages with a pencil for us yet.

## The question {#sec:scf-lab-work}

What is the energy of $\ce{HeH+}$ at 1.4632 bohr, and how many rounds do you need for it?

First two guesses, on paper. After which round will nothing change any more in the third decimal? ______ How many of the two electrons will sit at the helium in the end? ______

::: lab lab:scf-by-hand (Five rounds for a molecule) {kind=activity materials=none}

You need the card of @fig:scf-card-of-heh, a calculator with a key for the square root, and the page of @fig:scf-lab-notebook-page, which you copy by hand five times. Plan two hours, with a pause. Each round after the second goes faster.

::: figure fig:scf-lab-notebook-page {fig=q1-13-lab-notebook-page width=1}
The empty page for one round. The numbers in the grey fields come from the round before, and those at the right edge are the checks.
:::

**Before you begin.** Compute the fixed numbers once: $1 - S^2$, the bracket $(11|22) - \tfrac12(12|12)$, the bracket $\tfrac32(12|12) - \tfrac12(11|22)$, and the push of the nuclei.

**Write five decimals.** The card has four, but each round subtracts numbers of nearly the same size. If you write four, the last figure of the energy jumps up and down from round to round, and you cannot see the end.

**Each round.**

1. Copy $P_{11}$, $P_{12}$ and $P_{22}$ from the last page. In round 1 all three are zero.
2. *Check.* $P_{11} + 2P_{12}S + P_{22}$ is the number of electrons. From round 2 on it must be 2.000.
3. Compute $F_{11}$, $F_{22}$ and $F_{12}$ (@eq:scf-f11, @eq:scf-f22, @eq:scf-f12).
4. Compute the energy of the electrons (@eq:scf-energy-from-p), and add the nuclei.
5. Write the square equation (@eq:scf-quadratic), and find its *lower* solution.
6. Compute $k$, $c_2$ and $c_1$ (@eq:scf-ratio).
7. *Check.* Put $c_1$, $c_2$ and $\varepsilon$ into the second line of the equation: $F_{12}c_1 + F_{22}c_2$ and $\varepsilon(Sc_1 + c_2)$ must agree to about 0.0001. Step 6 used the first line only, so this is a real test.
8. Compute the new $P$, and turn the page.

Stop when the energy with the nuclei changes by less than 0.0002 $E_\mathrm{h}$.

**Then change one thing.** Begin again with both electrons at the helium: $P_{11} = 2$ and the others zero. Do two rounds. How near are you now?

:::

## Compare {#sec:scf-lab-compare}

Do your own work first. This is what our program got with five decimals.

| Round | $P_{11}$ | $P_{12}$ | $P_{22}$ | $F_{11}$ | $F_{12}$ | $F_{22}$ | with the nuclei | $\varepsilon$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 0 | −2.65270 | −1.34720 | −1.73180 | | −2.67401 |
| 2 | 1.72694 | 0.25961 | 0.03903 | −1.39026 | −0.97310 | −0.74282 | −2.7748 | −1.50444 |
| 3 | 1.33423 | 0.51659 | 0.20002 | −1.45132 | −1.04335 | −0.80340 | −2.8595 | −1.58801 |
| 4 | 1.28987 | 0.53840 | 0.22473 | −1.45800 | −1.05000 | −0.80996 | −2.8605 | −1.59663 |
| 5 | 1.28641 | 0.54002 | 0.22669 | −1.45854 | −1.05051 | −0.81049 | −2.8605 | −1.59731 |

Your last figure may differ by a few units. If a number differs in the second decimal, look in this order. Did you take the lower solution? Is the minus sign before $F_{12}$ in step 6? Did you use half of $P_{11}$ in $F_{11}$ and the whole $P_{11}$ in $F_{22}$?

**The end.** −2.8605 $E_\mathrm{h}$, after four energies. With all figures in the integrals it is −2.8607. The difference of 0.0002 $E_\mathrm{h}$, or 0.5 kJ/mol, comes from the four decimals of the card. The rounding on your page changes the last decimal only.

**The electrons.** 1.530 at the helium and 0.470 at the hydrogen.

**The second start.** The first page has $F_{11} = -1.3455$ and $\varepsilon \approx -1.438$, and the second page the energy −2.856. After two rounds from no push you were at −2.775. So a better guess saves you one round.

**What this lab leaves out.** You used the distance 1.4632 bohr and did not look for the best one. You used one function at each atom. And you have the average cloud in each number. How far you are from the truth you know from @sec:scf-never: about 0.12 $E_\mathrm{h}$.
