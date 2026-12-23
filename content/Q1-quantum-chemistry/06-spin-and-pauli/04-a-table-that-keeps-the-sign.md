---
title: A table that keeps the sign
---

For two electrons you can write the minus function by hand. For lithium with three electrons there are already six ways to hand out the names, and each needs its sign. For the ten electrons of water there are 3 628 800. Nobody writes that down. Is there a machine that makes the signs for us?

There is one, and you know it from F1.

## Two rows {#sec:spi-two-rows}

Look again at the minus function. Two products, one with plus, one with minus. The determinant of two rows has the same form (@eq:eig-determinant). Give each electron a row and each state a column:
$$ \Psi_- = \frac{1}{\sqrt2}\begin{vmatrix} \psi_a(1) & \psi_b(1) \\ \psi_a(2) & \psi_b(2) \end{vmatrix} = \frac{1}{\sqrt2}\bigl[\psi_a(1)\,\psi_b(2) - \psi_b(1)\,\psi_a(2)\bigr] . $$ {#eq:spi-det-two}

::: figure fig:spi-determinant-of-two {fig=q1-06-determinant-of-two width=0.85}
A row for each electron and a column for each state. One diagonal has the plus sign and the other one the minus sign.
:::

An exchange of the two electrons is now an exchange of two rows. In question 3 of the start you saw what this does to a determinant: it changes the sign. So the sign is built in.

## Three rows {#sec:spi-three-rows}

F1 has the determinant for two rows only. Here is the rule for three. Go along the top row. Take each number times the small determinant that is left when you cross out its row and its column. Give them the signs plus, minus, plus:
$$ \begin{vmatrix} a & b & c \\ d & e & f \\ g & h & i \end{vmatrix} = a\begin{vmatrix} e & f \\ h & i \end{vmatrix} - b\begin{vmatrix} d & f \\ g & i \end{vmatrix} + c\begin{vmatrix} d & e \\ g & h \end{vmatrix} . $$ {#eq:spi-det-three}
For four rows you do the same with plus, minus, plus, minus and with determinants of three rows, and so on.

Try it once with numbers.
$$ \begin{vmatrix} 2 & 1 & 0 \\ 1 & 3 & 1 \\ 0 & 1 & 2 \end{vmatrix} = 2\,(6 - 1) - 1\,(2 - 0) + 0 = 8 . $$
Now exchange the first two rows and compute again: $1\,(2 - 0) - 3\,(4 - 0) + 1\,(2 - 0) = -8$. The sign has changed.

This holds for any two rows and for any size. It holds for two columns, too. One thing follows at once.

::: example ex:spi-two-rows-equal (Two equal rows)
A determinant has two equal rows. What is its value?

Exchange the two. The table looks the same, so its value $D$ is the same. But an exchange changes the sign. So $D = -D$, and $D = 0$. Test it: $\begin{vmatrix} 2 & 1 & 0 \\ 2 & 1 & 0 \\ 0 & 1 & 2 \end{vmatrix} = 2\,(2 - 0) - 1\,(4 - 0) + 0 = 0$.
:::

::: figure fig:spi-rows-and-columns {fig=q1-06-rows-and-columns width=1}
Exchange two rows and the sign changes. Two equal rows give zero, and so do two equal columns. Below each one stands what it means for electrons.
:::

For electrons the two zeros mean two different things (@fig:spi-rows-and-columns).

- *Two equal columns* are two electrons in the same state. The function is zero everywhere: there is no such state. This is the Pauli principle.
- *Two equal rows* are two electrons with equal spin at the same place. The function is zero *there*: this is the hole of @sec:spi-hold-one.

One table has both of them, and you do not have to remember to put them in.

::: definition def:spi-slater (Slater determinant)
$N$ electrons are in $N$ different states $\psi_a, \psi_b, \ldots$, each with its spin. The **Slater determinant** of these states is
$$ \Psi = \frac{1}{\sqrt{N!}}\begin{vmatrix} \psi_a(1) & \psi_b(1) & \cdots \\ \psi_a(2) & \psi_b(2) & \cdots \\ \vdots & \vdots & \ddots \end{vmatrix} . $$ {#eq:spi-slater}
It has $N!$ products, one for each way to hand out the $N$ electrons. The factor in front makes it normalized when the states are normalized and at right angles to each other.
:::

For lithium we choose the states 1s↑, 1s↓ and 2s↑. The top row is $1s(1){\uparrow}$, $1s(1){\downarrow}$, $2s(1){\uparrow}$, and the rows below have the numbers 2 and 3. Now try to put the third electron into 1s as well. There are only two spins, so its column would be a copy of one that stands there already, and everything is zero. The question of the opening has its answer here: the third electron *would have to be a copy*, and copies cancel.

Choose the states yourself in @fig:spi-fill-the-determinant.

::: figure fig:spi-fill-the-determinant {fig=q1-06-fill-the-determinant width=1 interactive=fill-the-determinant}
You choose a state for each of three electrons. The determinant is computed at three fixed places. As soon as two columns are equal, it is zero. The printed page shows one choice that works and one that does not.
:::

## What one determinant promises {#sec:spi-what-it-promises}

A determinant keeps the sign. It promises nothing more. Take helium in its lowest state, with 1s↑ and 1s↓. Write out the two products, and you find
$$ \Psi = \psi_{1s}(1)\,\psi_{1s}(2) \times \tfrac{1}{\sqrt2}(\uparrow\downarrow - \downarrow\uparrow) . $$ {#eq:spi-helium-ground}
The spins form the singlet. The places form a simple product, like that of two dice. So if you find one electron on the left of the nucleus, the other one is still found left and right equally often. Two electrons that push each other should not behave so. They should avoid each other a little, whatever their spin is. One determinant does not know this (@fig:spi-what-one-determinant-promises).

::: figure fig:spi-what-one-determinant-promises {fig=q1-06-what-one-determinant-promises width=1}
What is in one determinant and what is not. Left: electrons of equal spin have a hole. Right: electrons of opposite spin meet as if they had no charge, and only the average push is counted.
:::

There is a second thing that it does not do. Put one electron into 1s↑ and one into 2s↓ and write their determinant. It is neither the singlet nor the triplet. It is a mixture with half of each, because ↑↓ by itself is not one of the four functions of @eq:spi-spin-functions. A real level of helium with these two orbitals needs *two* determinants. For the states with ↑↑ or ↓↓ one is enough.

And yet nearly all calculations for molecules begin with one determinant. The function of a molecule is unknown, and a table of $N$ states is something that a computer can keep. How to find the best states for the table is the work of Chapter 13. What is missing after that has a chapter of its own, Chapter 14.

::: remark
**The computer does not write out the sum.** The 42 electrons of benzene would give $42!$ products, about $1.4 \times 10^{51}$. But you can bring a table to a triangle by subtracting rows from each other, and then its value is one product along the diagonal. This takes some 25 000 steps, and a phone does it before you can blink.
:::

::: check chk:spi-determinant
1. Which of the four tables in @fig:spi-check-determinant are zero? You do not have to multiply anything.
2. Write the top row of a determinant for beryllium with its four electrons in 1s and 2s.
3. You exchange electron 1 and electron 2, and after that electron 2 and electron 3. What happens to the sign?
4. A friend writes the states 1s↑, 1s↓, 2s↑ and 2s↑ for an ion with four electrons. What does the determinant tell him?
:::

::: figure fig:spi-check-determinant {fig=q1-06-check-determinant width=1}
For question 1. Four tables of three rows.
:::
