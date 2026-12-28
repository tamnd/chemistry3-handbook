---
title: A picture from few squares
---

The orbital of a molecule is a curve in space without a formula. How do you give such a thing to a computer? You do what the photograph does. You fix the pieces first, and then you give one number for each piece.

## Fixed pieces, free numbers {#sec:bas-pieces}

For the photograph the pieces are squares, and the number of a square is its shade. For an orbital the pieces are functions, and the number of a function is its weight in the sum:
$$ \psi(\mathbf r) = c_1\chi_1(\mathbf r) + c_2\chi_2(\mathbf r) + \dots + c_K\chi_K(\mathbf r). $$ {#eq:bas-sum}
The functions $\chi_1$ to $\chi_K$ are the **basis set** (@def:scf-basis-set). They are chosen before the calculation begins, and they do not change in it. The program looks for the weights. This turns a search among all curves into a search for $K$ numbers for each orbital, and that is work for a matrix.

Squares would be poor pieces for a molecule. Near an oxygen nucleus the cloud changes within a few hundredths of an ångström, and you would need billions of them. It is better to take pieces that have nearly the right shape already. An electron near an atom of a molecule looks much like an electron of the free atom. So we put some functions on each atom that look like the shells of this atom, and we let the sum do the rest.

This is a choice and no law. You could also take waves that fill a whole box. For crystals this is the usual way, and Q4 goes there.

## Why bells? {#sec:bas-why-bells}

The function of an electron in the hydrogen atom is $\mathrm e^{-r}$, with $r$ in bohr. It has a sharp top at the nucleus, and it falls slowly far away. For a molecule such functions lead to integrals without a short formula. In 1950 Boys proposed bell curves of the form $\mathrm e^{-gr^2}$ in their place, because their integrals have formulas [@boys1950].

A single bell curve is a bad copy. A sum of some of them is a good one.

::: figure fig:bas-peak {fig=q2-03-peak-from-three-bells width=1}
The function of the hydrogen atom, dashed, and its best copies from one, two and three bell curves. Each copy is chosen so that it overlaps as much as possible with the function. Computed here.
:::

How good is a copy? Take the overlap $S$ of the copy with the function, both normalized (@eq:gue-overlap). If the copy is perfect, $S = 1$. The share that the copy misses is $1 - S^2$.

| Bells | Exponents $g$ | Weights | Share that is missed |
| --- | --- | --- | --- |
| 1 | 0.27095 | 1 | 4.3 percent |
| 2 | 0.15162; 0.85182 | 0.679; 0.430 | 0.32 percent |
| 3 | 0.10982; 0.40577; 2.22767 | 0.445; 0.535; 0.154 | 0.033 percent |

Each further bell makes the missed share about ten times smaller. The numbers of the last row are not new to you. They are the exponents and weights of STO-3G in @sec:scf-three-bells. Now you know where they come from. Hehre, Stewart and Pople used such sums in 1969 [@hehre1969], and our little search finds the same three bells again.

::: figure fig:bas-choose {fig=q2-03-choose-the-bells width=1 interactive=choose-the-bells}
Two bells for one function. You choose the two exponents. The best weights are computed for you, and you read the share that is still missed.
:::

::: example ex:bas-two-bells (Why the second bell helps so much)
*One bell misses 4.3 percent, two bells miss 0.32 percent. What does the second bell do?*

*Look at the exponents.* The single bell has 0.271. The two bells have 0.152 and 0.852. One is wider than the single bell, and the other is narrower.

*Read it.* A function with a sharp top and a long tail asks a single bell for two things at once: be narrow at the nucleus and be wide far away. Its exponent is a compromise. Two bells share the work.

*A test at the nucleus.* The function has the height $1/\sqrt\pi = 0.564$ there. A normalized bell has the height $(2g/\pi)^{3/4}$. The single bell reaches $(0.17249)^{3/4} = 0.268$, less than half. The two bells reach $0.679 \times 0.173 + 0.430 \times 0.632 = 0.389$.

*What was left out.* At the nucleus even two bells are far too low. The share that is missed is small all the same, because the top is a tiny place.
:::

## What a bell cannot do {#sec:bas-cannot}

Two places stay bad, however many bells you take. At the nucleus a bell is flat, and the true function has a corner. Far away a bell falls like $\mathrm e^{-gr^2}$, and the true function falls more slowly.

::: figure fig:bas-cannot {fig=q2-03-what-a-bell-cannot-do width=1}
Two enlarged pieces of the last figure. Left: the first 40 pm. The function has a sharp top, and the sum of three bells has a round one. Right: far from the nucleus, on a scale with equal steps for equal factors. The sum of three bells follows for a while and then falls away.
:::

Is this a disaster? It depends on the question again. The energy hardly notices, because both places hold little of the electron (@sec:gue-what-energy-hides). Differences between molecules notice it even less: the top at the oxygen nucleus is wrong by the same amount before and after a reaction. But if you ask for the density *at* the nucleus, or for the pull between two molecules whose tails touch, then these are the places that count.

## A bundle counts as one {#sec:bas-bundle}

Three bells for each function is a lot of bells. Does the computer have to find a weight for each? No. The weights inside such a sum were found once for the atom and stay fixed.

::: definition def:bas-contracted (Contracted function) {lean="none: a word for a fixed sum"}
A **contracted function** is a sum of bell curves on one nucleus whose exponents and weights are fixed before the calculation. It counts as one function.
:::

The bells in such a bundle are called **primitive** functions. The number $K$ that sets the price counts the bundles.

::: figure fig:bas-bundle {fig=q2-03-bells-in-a-bundle width=1}
A bundle in the set 6-31G: the innermost function of oxygen. Six bells with fixed weights are tied together, and the program turns one knob for all of them. The numbers are the exponents.
:::

@fig:bas-bundle shows why one does this. The electrons next to an oxygen nucleus need very narrow bells. But they do almost the same in every molecule. So their bells are tied together once and for all. The outer electrons make the bonds, and their bells stay free.

What do you save? Not the integrals over the bells: these have to be computed, all of them. You save in the matrices, where each entry stands for two bundles, and in every step that starts from the orbitals.

::: example ex:bas-bells-and-bundles (Bells and bundles in water)
*Water in 6-31G has 13 functions. How many bells are behind them?*

*Oxygen.* One bundle of six bells for the inner shell. For the outer shell there is a bundle of three bells and a single bell, once in the round form s and once in each of the three directions p. This makes $6 + 4 + 3 \times 4 = 22$ bells in $1 + 2 + 3 \times 2 = 9$ functions.

*Each hydrogen.* One bundle of three and one single bell: 4 bells in 2 functions.

*Together.* $22 + 2 \times 4 = 30$ bells and $9 + 2 \times 2 = 13$ functions.

*What it saves.* The matrix of the round trip has $13 \times 13$ places and not $30 \times 30$. A step that grows as $K^4$ costs $(30/13)^4 = 28$ times less.
:::

::: check chk:bas-bells
1. In @fig:bas-more-bells you see two copies of $\mathrm e^{-r}$. Which one has more bells? Name the two places where you see it.
2. Water has 7 functions in STO-3G. How many bells is that?
3. A friend says: "A bundle of six bells is better than one bell, so it costs six times as much memory for the matrices." What is wrong?
:::

::: figure fig:bas-more-bells {fig=q2-03-check-which-has-more-bells width=0.95}
For question 1 of @chk:bas-bells. Two copies, A and B, of the same function, which is dashed.
:::
