---
title: A line of numbers
---

Choose two steps of the staircase, and there is a half equation between them, with its own potential. Six species make fifteen pairs. In acid and in base that is thirty half equations for one element, and one of them is the same in both. Most have their own water, their $\ce{H+}$ and their electrons.

Wendell Latimer wrote five numbers instead. He put the species in a row and a potential over each gap. The rest you can work out.

## How to read the line {#sec:fro-how-to-read}

::: definition def:fro-latimer-diagram (Latimer diagram) {lean="none: a definition, with nothing to prove"}
A **Latimer diagram** has the species of one element in a row, the highest oxidation number on the left. Over the arrow between two neighbours stands the standard reduction potential of this step, in volts. The line holds for one pH, and the pH stands beside it.
:::

@fig:fro-latimer-read shows chlorine in acid, with a guide to one of the arrows.

::: figure fig:fro-latimer-read {fig=i1-03-latimer-line-read width=1}
Chlorine at pH 0. Each arrow points to the species that has taken electrons. The small number over an atom is its oxidation number.
:::

What the line leaves out, you put back. Take the arrow with 1.630 V, from $\ce{HClO}$ to $\ce{Cl2}$.

1. *The element.* One $\ce{Cl2}$ has two atoms, so take two $\ce{HClO}$.
2. *The electrons.* Each atom goes from +1 to 0. That is one electron for each, two in all.
3. *Oxygen.* It leaves as water: two $\ce{H2O}$ on the right.
4. *Hydrogen.* There are four H on the right and two on the left. The missing two come as $\ce{H+}$.

$$ \ce{2 HClO + 2 H+ + 2 e- -> Cl2 + 2 H2O} \qquad E^\circ = \qty{1.630}{V} $$

The charges must agree now, zero on both sides, and they do. This is the check that finds most slips. In base you do the same and then replace each $\ce{H+}$ by a water that gives it, with $\ce{OH-}$ left over (@sec:ele-base).

@fig:fro-fifteen shows how much is packed into the line. All fifteen half equations are there. Five stand on it. The other ten you must compute, and here lies a trap.

::: figure fig:fro-fifteen {fig=i1-03-fifteen-equations-in-one-line width=0.95}
Six species of chlorine in acid and the fifteen steps between them, in volts. The five dark fields are on Latimer's line. The pale ones follow from the five.
:::

## When you skip a step {#sec:fro-skip}

From $\ce{HClO}$ to $\ce{Cl2}$ it is 1.630 V, from $\ce{Cl2}$ to $\ce{Cl-}$ 1.360 V. What is it from $\ce{HClO}$ to $\ce{Cl-}$ in one step?

The sum would be 2.990 V, far above every number on the line. The potential is a height for *one* electron, and here two electrons go down, one after the other. The first falls through 1.630 V and the second one through 1.360 V. For the pair, what counts is the mean, 1.495 V.

What you may add are energies. Let us write this down for any number of steps.

:::: derivation der:fro-skipped-step (Electrons are the weights) {lean="none: a sum of Gibbs energies"}
A species goes down in steps. The first takes $n_1$ electrons for each atom at the potential $E_1^\circ$, the second takes $n_2$ at $E_2^\circ$, and so on. Gibbs energies add along a way (@eq:ele-gibbs):
$$ \Delta G^\circ = -n_1FE_1^\circ - n_2FE_2^\circ - \dots $$
The direct step takes all the electrons at once, $n = n_1 + n_2 + \dots$, at a potential $E^\circ$ that we do not know. It starts and ends at the same species, so it has the same $\Delta G^\circ$:
$$ -nFE^\circ = -n_1FE_1^\circ - n_2FE_2^\circ - \dots $$
Divide by $-nF$. The Faraday constant goes, and the weights stay.
::::

::: law law:fro-skipped-step (The skipped step) {lean="none: it follows from the derivation in the text"}
The potential of a step that skips species is the mean of the potentials on the way, with the electrons as weights:
$$ E^\circ = \frac{n_1E_1^\circ + n_2E_2^\circ + \dots}{n_1 + n_2 + \dots}. $$ {#eq:fro-skipped}
:::

::: example ex:fro-skipped (Three steps in one)
From $\ce{ClO3-}$ to $\ce{Cl2}$ in acid the line has three steps. Chlorine goes from +5 to +3, to +1, to 0, with 2, 2 and 1 electrons at 1.157, 1.673 and 1.630 V. So
$$ E^\circ = \frac{2 \times \qty{1.157}{} + 2 \times \qty{1.673}{} + 1 \times \qty{1.630}{}}{5} = \qty{1.458}{V}. $$
Two tests come free with it. The result lies between the smallest and the largest of the three, as a mean must. And the plain mean of the three, 1.487, is a little different, because it forgets that two of the steps are worth two electrons.
:::

::: figure fig:fro-weights {fig=i1-03-weights-not-sums width=1 interactive=skip-a-step}
The skipped step of @ex:fro-skipped as a seesaw. Each step sits at its potential and is as heavy as its electrons. The beam balances at 1.458 V. On the site you choose where to start and where to land.
:::

@fig:fro-weights turns the formula into something for the eye. Heavy steps pull the balance to their side.

::: misconception mis:fro-volts-add (Volts can be added like metres)
*"From $\ce{Fe^3+}$ to $\ce{Fe^2+}$ it is +0.769 V, from $\ce{Fe^2+}$ to iron −0.409 V. So from $\ce{Fe^3+}$ to iron it is 0.360 V."*

@fig:fro-volts-add has the slip and its repair. For a cell you do subtract two potentials, and that is where the habit comes from. There both halves move the *same* electrons. Here the second step moves two electrons, and the first one only one. Go over the energies and the answer turns its sign: $(1 \times 0.769 - 2 \times 0.409)/3 = \qty{-0.016}{V}$. This is @pit:ele-do-not-double once more, and @sec:fro-height will make it visible as a slope.
:::

::: figure fig:fro-volts-add {fig=i1-03-misconception-volts-add width=0.95}
Two ways to combine two steps of iron. On the left volts are added. On the right electrons times volts are added, and the sum is divided by all the electrons.
:::

## Three elements, one family {#sec:fro-three-lines}

Put the line of chlorine over those of its neighbours in the group, and a family shows its likeness and its quarrels.

::: figure fig:fro-three-lines {fig=i1-03-three-elements-three-lines width=1}
Chlorine, bromine and iodine at pH 0, in volts. The species at +3 are not in our table for bromine and iodine, so the step from +5 to +1 has four electrons there. Data: [@wagman1982].
:::

Read @fig:fro-three-lines from the right. The last step, from the element to its ion, falls from 1.360 to 1.077 to 0.534 V. Chlorine takes an electron readily, iodine with much less push. This is the order in which they turn each other out of their salts.

On the far left the order breaks. Down the group you would expect the number of bromine between the other two, but 1.744 V is higher than 1.226 and 1.589. Perbromate takes electrons more readily than both its neighbours. Chapter 11 asks why.

How good are these numbers? They are not read from a voltmeter. A table gives Gibbs energies, and the division by $F$ gives volts. The three figures behind the point are there for the arithmetic. A real solution, where ions feel each other, can be off by some hundredths of a volt.

::: figure fig:fro-false-mean {fig=i1-03-check-false-mean width=0.9}
For the check: a page from a notebook, invented. The two numbers over the arrows are right.
:::

::: check chk:a-line-of-numbers
1. Write the half equation behind the arrow from $\ce{Cl2}$ to $\ce{Cl-}$. Why does it need no $\ce{H+}$?
2. In @fig:fro-false-mean somebody computed the step from $\ce{MnO4-}$ to $\ce{Mn^2+}$ in acid. What went wrong? What is the right number?
3. Compute $E^\circ$ from $\ce{ClO-}$ to $\ce{Cl-}$ in base, from 0.420 and 1.360 V.
4. "The mean of 1.2 V and 1.6 V is 1.4 V, so the skipped step has 1.4 V." When is this right?
:::

The line is short, and it hides something. Whether a species lasts, you can see only if you compare the number on its left with the one on its right. In 1951 Arthur Frost published a drawing where you see it at once [@dutton2021].
