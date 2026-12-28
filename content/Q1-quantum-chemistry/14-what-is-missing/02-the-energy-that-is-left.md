---
title: The energy that is left
---

What the method leaves out needs a name and a number. The name is old. The number is small in one way of looking and large in another.

## A name for the rest {#sec:mis-definition}

Three energies belong to every atom and every molecule.

- The energy of the best single determinant, with so many functions that more of them change nothing. This is the *limit* of the method, and @sec:scf-never has shown how it is reached.
- The exact energy of the same equation, without relativity.
- The energy that nature has, with relativity and all.

The first decision of Chapter 13, one average cloud for each electron, is to blame for the distance between the first and the second. So this distance gets the name.

::: definition def:mis-correlation-energy (Correlation energy) {concept=correlation-energy lean="none: a difference of two energies"}
The **correlation energy** of an atom or a molecule is
$$ E_\mathrm{corr} = E_\mathrm{exact} - E_\mathrm{HF} . $$ {#eq:mis-correlation-energy}
Here $E_\mathrm{exact}$ is the exact energy without relativity, and $E_\mathrm{HF}$ is the lowest energy that one determinant can reach with any set of functions. $E_\mathrm{corr}$ is never positive. We often call its size *the rest*.
:::

Why is it never positive? The best determinant is one function among all functions, and the variational principle puts the exact energy below every one of them (@law:gue-variational).

::: example ex:mis-helium-rest (The rest of helium)
*The question.* How large is the rest of a helium atom, in hartree, in electronvolts, and as a share of the whole?

*The numbers.* The limit of one determinant is $-2.8617\ E_\mathrm{h}$, and the exact energy is $-2.9037\ E_\mathrm{h}$ (@sec:hli-correlation).

*The calculation.*
$$ E_\mathrm{corr} = -\qty{2.9037}{} + \qty{2.8617}{} = -\qty{0.0420}{}\ E_\mathrm{h} = -\qty{1.14}{}\ \text{eV} . $$
As a share this is $0.0420/2.9037 = 1.4$ percent.

*Does it make sense?* For $\ce{H2}$ the rest is $0.041\ E_\mathrm{h}$ (@sec:scf-never). That is also one pair of electrons in a small space, and it is nearly the same number.
:::

The word *correlation* is well chosen. Two things are correlated when the one tells you something about the other. Wet streets and open umbrellas are. In the determinant the places of two electrons with opposite spin are not, and in nature they are.

## Count the pairs {#sec:mis-count-pairs}

Helium has one pair, and its rest is 1.1 eV. Neon has five, and its rest is 10.7 eV. Is there a rule?

::: figure fig:mis-rest-for-each-pair {fig=q1-14-rest-for-each-pair width=1}
The rest of the atoms from helium to neon against half the number of their electrons, computed with coupled clusters and a large set. The two lines have a slope of 1 and of 2 eV for each pair.
:::

There is one, and it is rough (@fig:mis-rest-for-each-pair). *Each pair costs between 1 and 2 eV*. A pair by itself has about 1.1 eV. In a crowded atom like neon an electron has to avoid the electrons of the other pairs, too, and then the share of each pair goes up to 2.1 eV.

Two details of the figure are worth a look. From helium to lithium the rest hardly grows, because the third electron is far away from the other two. From lithium to beryllium it jumps by 1.35 eV. The new electron completes a second pair, and this pair has empty 2p orbitals close by. Chapter 13 has promised that we come back to beryllium, and we do in @sec:mis-must-decide.

Electrons of equal spin have a small rest as well. But the minus sign keeps them apart already, for nothing (@sec:spi-hold-one). So most of the rest belongs to opposite spins.

## One percent is a bond {#sec:mis-one-percent}

Now the question of the start. How large is the rest of $\ce{N2}$? The molecule has 14 electrons, seven pairs. By the rule we expect 7 to 14 eV. A better number comes from things that you know already.

Two nitrogen atoms have a rest of 5.1 eV each. The bond costs 9.9 eV, and one determinant has only 5.2 of them when the set is large. The missing 4.7 eV must be extra rest of the molecule. So the rest of $\ce{N2}$ is about
$$ 2 \times \qty{5.1}{} + \qty{4.7}{} = 15\ \text{eV} . $$

And how much is the whole? The molecule has $-109.5\ E_\mathrm{h}$, or 2981 eV. So the rest is 0.5 percent. A student who gets 99.5 percent in an examination does not ask for the missing half point. But the bond is only 0.33 percent of the same total energy, and the rest is one and a half times as large as the bond (@fig:mis-one-percent-is-a-bond).

::: figure fig:mis-one-percent-is-a-bond {fig=q1-14-one-percent-is-a-bond width=1}
Left, the whole energy of $\ce{N2}$, with the rest as a thin strip. Right, only the strip, 200 times as high, beside the bond on the same scale.
:::

This is the trouble of the whole trade. Molecules are heavy with energy that nobody asks for. Most of it holds the inner electrons at their nuclei. Chemistry lives in the last percent, and the errors live there, too. It is like weighing the captain by weighing the ship with him and without him.

## Why it does not cancel {#sec:mis-does-not-cancel}

Weighing the ship twice would work, if the error of the scales were the same both times. It is so for a length, as you have seen. It is not so for a bond.

Count the pairs of $\ce{N2}$ and of its two atoms. A nitrogen atom has two pairs, in 1s and in 2s, and three single electrons in 2p with equal spin. When the atoms meet, the three singles of one atom make three pairs with those of the other one. The molecule has seven pairs, and the atoms have four together (@fig:mis-rest-does-not-cancel). The three new pairs cost 4.7 eV, or 1.6 eV for each.

::: figure fig:mis-rest-does-not-cancel {fig=q1-14-rest-does-not-cancel width=1}
Two nitrogen atoms and the molecule, by one determinant and in truth. The molecule has three pairs more, and so it falls by more when the rest is put in.
:::

Try the same with the others.

| Molecule | New pairs | Missing in the bond | For each new pair |
| --- | --- | --- | --- |
| $\ce{H2}$ | 1 | 1.1 eV | 1.1 eV |
| $\ce{HF}$ | 1 | 2.0 eV | 2.0 eV |
| $\ce{CO}$ | 2 | 3.7 eV | 1.9 eV |
| $\ce{N2}$ | 3 | 4.9 eV | 1.6 eV |
| $\ce{F2}$ | 1 | 3.3 eV | 3.3 eV |

The third column is the measured bond minus the one of @ex:mis-four-bonds, computed before the rounding. (For $\ce{CO}$, count again: the carbon atom has two single electrons, the oxygen atom has two, and this gives two new pairs.) Four of the molecules follow the rule. Fluorine does not. It has one new pair and misses 3 eV. Something else must be going on there, and @sec:mis-fluorine has it.

So you can say in advance when one determinant will do well. Compare two states with *equal numbers of pairs* and of similar kinds, and most of the rest goes away. Break a pair, and it stays.

::: example ex:mis-which-cancels (Two reactions)
*The question.* Which of these energies can one determinant give better?
$$ \ce{C2H6 -> 2 CH3} \qquad\text{or}\qquad \ce{CH4 + CD4 -> CH3D + CD3H} $$

*Count.* On the left of the first one there are nine pairs. The two pieces have four pairs each and one single electron. One pair is broken, so expect an error of 1 to 2 eV. The computed one is 1.3 eV. In the second one every bond on the left has a partner of the same kind on the right. The pairs do not even notice. The error is zero.

*In between* are reactions such as $\ce{C2H6 + H2 -> 2 CH4}$. The number of pairs is ten on both sides, but one $\ce{C-C}$ and one $\ce{H-H}$ become two $\ce{C-H}$. The computed error is 0.13 eV. That is ten times better than 1.3 eV, and it is still too much for many a question.
:::

::: check chk:mis-rest
1. A water molecule has five pairs. Guess its rest, in eV, with the rule. Then compare with 10.2 eV, which careful calculations give.
2. Look at @fig:mis-check-rest. For each of the five questions say whether one determinant is a safe adviser.
3. Why is the correlation energy defined with the exact energy *without* relativity, and not with the measured one?
4. A program finds a correlation energy of $+0.01\ E_\mathrm{h}$. What do you say?
:::

::: figure fig:mis-check-rest {fig=q1-14-check-rest width=0.95}
For question 2. Five things that a chemist may ask for.
:::
