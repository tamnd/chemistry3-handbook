---
title: Borrowed functions
---

Two water molecules hold on to each other with a hydrogen bond. How strongly? The recipe seems easy: compute the pair, compute each molecule by itself, and subtract. In a small set this recipe gives a bond that is too strong, and the reason is a loan.

## Two workers and their tools {#sec:bas-loan}

Two workers repair bicycles in two different streets. Each has only half of the tools, so each works slowly. Then they rent one room together. Suddenly both are faster. Is it because they are friends? No. Each one takes tools from the other's box.

::: figure fig:bas-borrowing {fig=q2-03-borrowing width=1}
Two workers with few tools. In one room each of them uses the box of the other. Their work gets better, and it has nothing to do with how well they like each other.
:::

Two molecules in a small set do the same. By itself, molecule A has only its own functions, and its energy is too high. In the pair the functions of B lie next to it. The electrons of A use them too, and the energy of A falls. The program adds this gain to the bond, although it has nothing to do with the bond.

::: definition def:bas-bsse (Basis set superposition error) {concept=basis-set-superposition-error lean="none: a word for an error of a calculation"}
The **basis set superposition error** is the part of a computed binding energy that comes from one molecule using the functions of the other.
:::

In a complete set there is nothing to borrow, so the error goes to zero at the end of the ladder. In a small set it can be as large as the bond itself. And it always has the same sign: it makes the pair look too strong.

::: figure fig:bas-pair {fig=q2-03-pair-of-waters width=1}
The pair of water molecules for this section. The molecule on the left gives the hydrogen atom, and the oxygen atom on the right takes it. The shape is from a well-known test set and stays the same in all runs.
:::

## Ghosts {#sec:bas-ghosts}

How do you measure the loan? Let each molecule borrow, also when the other one is not there. Take molecule A and put the functions of B beside it, at the places where the atoms of B were. But put no nuclei there and no electrons. The program calls such an atom without anything but functions a *ghost*.

::: figure fig:bas-ghosts {fig=q2-03-ghost-atoms width=1}
Three runs with the same functions. Left: the pair. Middle: the first molecule with the functions of the second. Right: the second with the functions of the first. The empty rings are ghosts: functions and nothing else.
:::

::: law law:bas-counterpoise (Take the loan off) {evidence=lab:bas-has-it-settled lean="none: a rule for a calculation"}
Compute the pair and each molecule with the functions of the whole pair, and subtract:
$$ \Delta E_\mathrm{CP} = E_{AB}^{ab} - E_A^{ab} - E_B^{ab}. $$ {#eq:bas-counterpoise}
Below stands who is there, and above whose functions are used.
:::

The name for this is the *counterpoise* correction, and it goes back to a paper of Boys and Bernardi from 1970 [@boysbernardi1970]. The plain recipe in the same signs is
$$ \Delta E_\mathrm{plain} = E_{AB}^{ab} - E_A^{a} - E_B^{b}. $$ {#eq:bas-plain}
The difference of the two is the loan.

::: example ex:bas-two-waters (The hydrogen bond in three ways)
{{TWOWATERSEX}}
:::

::: figure fig:bas-with-without {fig=q2-03-binding-with-and-without width=1}
The energy of the pair of water molecules by MP2 in eight sets, against the number of functions. Below: the plain difference. Above: with the loan taken off. The two rows come together. The triangle line is the reference value. Open circles are computed here.
:::

## Why half is often better {#sec:bas-half}

You would expect that the corrected number is the better one. Look at @fig:bas-with-without again. {{HALFTEXT}}

There are two errors in a small set, and only one of them is the loan. The other one is that the set cannot describe the attraction well. For this the clouds must lean toward each other, and it takes functions that lean and reach out. This error makes the pair too *weak*. The plain recipe has both errors, and they work against each other. The correction removes one of them, and the other one stays.

::: figure fig:bas-half {fig=q2-03-half-is-often-better width=1}
The mean of the two sums, half of the loan taken off. The same runs as in @fig:bas-with-without.
:::

So many people take the mean of the two sums. Burns, Marshall and Sherrill compared all three ways in a paper of their own [@burns2014]. The mean has no deeper reason. It works as long as the two errors are about equally large. The two sums give you something better than a mean: they tell you how far the set is from the end. If they lie 5 kJ/mol apart, do not write a number with an error of 1 kJ/mol.

There is a second case, and it is easy to miss. The two parts can belong to *one* large molecule that is folded. One end then borrows from the other, and the folded shape looks too good. No ghost helps here, because the parts are bound to each other and you cannot take one of them away. A larger set does help. Chapter 7 comes back to this with chains.

::: check chk:bas-ghost
1. @fig:bas-check-runs has a list of runs for two methanol molecules. Which of them do you need for @eq:bas-counterpoise? Which for the plain recipe?
2. Can the loan ever make the pair look too weak? Use @thm:gue-more-functions.
3. For a pair the plain sum is −24 kJ/mol and the corrected one −17 kJ/mol. What is the loan, and what is the mean?
:::

::: figure fig:bas-check-runs {fig=q2-03-check-name-the-three-runs width=0.95}
For question 1 of @chk:bas-ghost. Six runs, with the nuclei and the functions in each.
:::
