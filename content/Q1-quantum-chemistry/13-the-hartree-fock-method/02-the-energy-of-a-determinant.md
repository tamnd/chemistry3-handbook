---
title: The energy of a determinant
---

You know how to go round. Now you need to know what to compute on the way. This section writes the energy of a whole atom as a sum that you can check with your fingers, and it finds out what a level is worth.

## Three kinds of terms {#sec:scf-three-kinds}

Put $n$ electrons into orbitals $a$, $b$, $c$ and so on, and write the determinant of Chapter 6. The electrons can change places, and the sign changes each time. The formula for the energy of such a thing looks long. The result is short, because it only asks two questions: which electrons are there, and which pairs do they make?

- Each electron, taken by itself, has its motion and the pull of the nuclei. For an electron in orbital $a$ this is the number $h_a$. It is negative.
- Each *pair* of electrons has a push. One electron is in the cloud of $a$, the other one in the cloud of $b$, and the average push of the two clouds is $J_{ab}$. It is positive.
- Each pair *with equal spin* has a correction. The exchange of the two electrons keeps them apart, so the push is smaller than that of two clouds. The correction is $-K_{ab}$.

That is all. One rule says that a pair with opposite spins has no exchange term. The reason is in Chapter 6: the term comes from the two electrons changing places, and with different spins the result is no longer the same state.

::: figure fig:scf-terms-of-the-energy {fig=q1-13-terms-of-the-energy width=1}
Beryllium has four electrons in two orbitals. Each line joins two electrons that push each other. There are six lines, so six $J$. Two of them, drawn double, join equal spins, so there are two $K$.
:::

Count the lines in @fig:scf-terms-of-the-energy. In each orbital the two electrons make one pair, with opposite spins. Between the orbitals there are four pairs, and two of them have equal spins. If all electrons are in full pairs, this counting gives one formula.

::: law law:scf-energy (The energy of full pairs) {evidence=lab:scf-by-hand lean="none: a count of pairs; the average over a determinant is planned for the Lean phase"}
If each orbital has two electrons, the energy of the determinant is
$$ E = 2\sum_a h_a + \sum_{ab}\left(2J_{ab} - K_{ab}\right). $$ {#eq:scf-energy}
The second sum runs over all $a$ and all $b$, and $K_{aa}$ is the same number as $J_{aa}$. For a molecule, add the push of the nuclei.
:::

Test it with one orbital. The second sum has a single term, $2J_{11} - K_{11} = J_{11}$. So $E = 2h_1 + J_{11}$: two electrons, one pair. This is the sum of Chapters 8 and 11.

What do $J$ and $K$ look like? Both are the push between two clouds of charge. For $J_{12}$ these are the two clouds that you know. For $K_{12}$ take the *product* of the two orbitals, a cloud with plus and minus parts, and let it push itself. Where one of the orbitals is small, the product is small too. Therefore $K$ is large only for orbitals that share the same room (@fig:scf-coulomb-and-exchange).

::: figure fig:scf-coulomb-and-exchange {fig=q1-13-coulomb-and-exchange width=1}
The two kinds of push for the 1s and the 2s orbital of beryllium, from simple functions of one exponent each. Top: the two clouds lie in different places and push with $J_{12}$. Bottom: the product of the two orbitals is small everywhere, and its push on itself, $K_{12}$, is about twenty times smaller. With the right functions of the atom the two numbers are 0.481 and 0.025 $E_\mathrm{h}$.
:::

::: example ex:scf-three-atoms (Helium, lithium, beryllium)
*Do these few terms make the energy of an atom?* The numbers are from one determinant with a large set of functions, in $E_\mathrm{h}$.

*Helium, two electrons.* $h_1 = -1.9437$ and $J_{11} = 1.0258$. There is one pair.
$$ 2 \cdot (\qty{-1.9437}{}) + \qty{1.0258}{} = -\qty{2.8616}{} $$
With still more functions it is −2.8617, the number of Chapter 8.

*Lithium, three electrons, 1s↑ 1s↓ 2s↑.* The three pairs are 1s with 1s, and 2s with each of the two 1s. One of the last two has equal spins. $h_1 = -4.4431$, $h_2 = -0.8274$, $J_{11} = 1.6499$, $J_{12} = 0.3227$, $K_{12} = 0.0143$.
$$ -\qty{8.8863}{} - \qty{0.8274}{} + \qty{1.6499}{} + \qty{0.6454}{} - \qty{0.0143}{} = -\qty{7.4327}{} $$

*Beryllium, four electrons.* $h_1 = -7.9421$, $h_2 = -1.5890$, $J_{11} = 2.2730$, $J_{22} = 0.3432$, $J_{12} = 0.4809$, $K_{12} = 0.0254$.
$$ -\qty{15.8842}{} - \qty{3.1779}{} + \qty{2.2730}{} + \qty{0.3432}{} + \qty{1.9236}{} - \qty{0.0507}{} = -\qty{14.5730}{} $$

*Check.* The measured energies, from all ionization energies of each atom, are −2.9034, −7.4780 and −14.6684 [@kramida2024]. The sums miss 1.4 percent for helium and less for the others, and they lie above the measured values.
:::

::: figure fig:scf-helium-lithium-beryllium {fig=q1-13-helium-lithium-beryllium-sums width=1}
How many terms of each kind the three atoms have. The sums of @ex:scf-three-atoms have one number for each square.
:::

## The Fock matrix {#sec:scf-fock-matrix}

In Chapter 7 you looked for the best mixture of fixed functions, and the condition for it was $\mathsf{HC} = \mathsf{SCE}$. There $\mathsf H$ was a table of fixed numbers. Now the energy has a part that depends on the orbital *four* times, twice for each of the two clouds. What becomes of the condition?

::: derivation der:scf-fock (The push enters the matrix once) {lean="none: a derivative of a quotient; planned for the Lean phase"}
Take one full pair in the orbital $\psi = \sum_\mu c_\mu\phi_\mu$. If $\psi$ is not normalized, its energy is
$$ E = \frac{2A}{D} + \frac{B}{D^2}, \qquad D = \sum_{\mu\nu}c_\mu c_\nu S_{\mu\nu}, \quad A = \sum_{\mu\nu}c_\mu c_\nu H_{\mu\nu}, $$
and $B$ is the push of the cloud $\psi^2$ on itself. Now change $c_\mu$ a little and leave the rest. $D$ changes by $2\sum_\nu S_{\mu\nu}c_\nu$ and $A$ by $2\sum_\nu H_{\mu\nu}c_\nu$. In $B$ the coefficient stands four times. So $B$ changes by $4\sum_\nu J_{\mu\nu}c_\nu$, where $J_{\mu\nu}$ is the push of the cloud $\psi^2$ on the product $\phi_\mu\phi_\nu$. At the best place the energy does not change. Set $D = 1$ after the derivative:
$$ 4\sum_\nu H_{\mu\nu}c_\nu + 4\sum_\nu J_{\mu\nu}c_\nu - (4A + 4B)\sum_\nu S_{\mu\nu}c_\nu = 0. $$
Divide by 4. With $F_{\mu\nu} = H_{\mu\nu} + J_{\mu\nu}$ and $\varepsilon = A + B$, this is $\sum_\nu F_{\mu\nu}c_\nu = \varepsilon\sum_\nu S_{\mu\nu}c_\nu$ for each $\mu$.
:::

So the form of the equation stays, and the table $\mathsf H$ gets a new name, because it has the push in it. It is the *Fock matrix*, after Vladimir Fock.

::: law law:scf-roothaan (The equation of the orbitals) {evidence=lab:scf-by-hand lean="none: der:scf-fock for one pair; the general case is planned for the Lean phase"}
The best orbitals that can be mixed from the given functions fulfil
$$ \mathsf{F}\,\mathsf{C} = \mathsf{S}\,\mathsf{C}\,\mathsf{E}, $$ {#eq:scf-roothaan}
where $\mathsf F$ is made from the orbitals themselves.
:::

It looks like the equation of Chapter 7. It is not the same, because $\mathsf F$ contains $\mathsf C$. That is the circle of @sec:scf-round-trip again, now in a form that a pencil can walk. In books it has the names of Clemens Roothaan and George Hall, who found it in 1951, each for himself [@wikipediaroothaan2026; @hall1951].

How do you build $\mathsf F$? You need to know how much of each product $\phi_\lambda\phi_\sigma$ is in the clouds. This is a table too.

::: definition def:scf-density-matrix (Density matrix) {concept=density-matrix lean="none: a sum of products of coefficients"}
For full pairs, the **density matrix** has the elements
$$ P_{\lambda\sigma} = 2\sum_a c_{\lambda a}c_{\sigma a}. $$ {#eq:scf-density}
The cloud of all electrons is $\sum_{\lambda\sigma}P_{\lambda\sigma}\phi_\lambda\phi_\sigma$.
:::

If you have read Chapter 12, you have seen these sums as charge and bond order. There the functions did not overlap. Here they do, and so the number of electrons is $\sum P_{\lambda\sigma}S_{\lambda\sigma}$.

::: law law:scf-fock (The Fock matrix) {evidence=lab:scf-by-hand lean="none: a sum over products of functions, from der:scf-fock"}
For full pairs,
$$ F_{\mu\nu} = H_{\mu\nu} + \sum_{\lambda\sigma}P_{\lambda\sigma}\left[(\mu\nu|\sigma\lambda) - \tfrac12(\mu\lambda|\sigma\nu)\right]. $$ {#eq:scf-fock}
Here $(\mu\nu|\sigma\lambda)$ is the push between the cloud $\phi_\mu\phi_\nu$ of electron 1 and the cloud $\phi_\sigma\phi_\lambda$ of electron 2.
:::

Read it slowly, from left to right (@fig:scf-build-the-fock-matrix). First the energy with no other electron. Then the push of the whole cloud. Then half of the exchange is taken away, only half of it because only half of the electrons have your spin.

::: figure fig:scf-build-the-fock-matrix {fig=q1-13-build-the-fock-matrix width=1}
The Fock matrix for two functions, as a sum of tables. The numbers are those of the first cloud of $\ce{HeH+}$, which you will compute in @sec:scf-five-rounds. The darker a square, the larger the number.
:::

::: remark rem:scf-own-push (Do you push yourself?)
The sum in @eq:scf-fock runs over all electrons, the one that you look at included. Nobody pushes himself. But the exchange sum has the electron with itself too, and there $K_{aa} = J_{aa}$ removes the mistake to the last figure. In helium the push of two electrons, $2J$, minus the exchange, $J$, leaves the push of one. This cancelling is a good side of the method. Q4 has methods where it is not complete.
:::

## What is a level worth? {#sec:scf-price}

The solution of @eq:scf-roothaan gives coefficients and also numbers $\varepsilon$, the energies of the orbitals. What do they mean?

For helium you have just seen it: $\varepsilon = A + B = h_1 + J_{11}$. That is the energy of *one* electron by itself, plus the push that it gets from the other one. In the same way, for full pairs, $\varepsilon_a = h_a + \sum_b(2J_{ab} - K_{ab})$. The level has the *whole* push that electron $a$ feels.

Now take one electron away, and let all others stay as they are. What disappears from the energy? Its $h_a$, and each pair that had it as a member. This is just $\varepsilon_a$.

::: law law:scf-koopmans (The price of an electron) {concept=koopmans-theorem evidence=lab:scf-the-price-of-an-electron lean="none: a count of terms; planned for the Lean phase"}
If one electron leaves the orbital $a$ and all orbitals stay as they were, the energy rises by $-\varepsilon_a$.
:::

This is **Koopmans' theorem**, from a paper of 1934 by Tjalling Koopmans. He later went over to economics and got the Nobel Prize there [@wikipediakoopmans2026]. A theorem about prices was not a bad start.

::: example ex:scf-prices (Three prices)
*What does it cost to take the first electron?* The levels are from one determinant and a large set of functions, the prices from measured spectra [@kramida2024].

| Atom | Orbital | $-\varepsilon$ in $E_\mathrm{h}$ | in eV | Measured, in $E_\mathrm{h}$ | in eV |
| --- | --- | --- | --- | --- | --- |
| He | 1s | 0.918 | 25.0 | 0.904 | 24.6 |
| Be | 2s | 0.309 | 8.4 | 0.343 | 9.3 |
| Ne | 2p | 0.850 | 23.1 | 0.792 | 21.6 |

*The misses* are 2, 10 and 7 percent, and they go in both directions.
:::

Why is this so good? The theorem has two errors, and they pull against each other. First, the electrons that stay do not stay as they were. One of the pushes is gone, so their cloud shrinks, and the ion is lower than the theorem says. This makes the true price *smaller*. For helium it is 0.056 $E_\mathrm{h}$. Second, an average cloud misses the way in which electrons keep out of each other's way. The atom has one more pair than the ion, so it loses more by this. The true atom lies lower than the computed one, and this makes the true price *larger*. For helium it is 0.042 $E_\mathrm{h}$. Together they nearly cancel. For beryllium the second error is the larger one, and for neon the first (@fig:scf-price-of-an-electron).

::: figure fig:scf-price-of-an-electron {fig=q1-13-price-of-an-electron width=1}
Three ways to the price of the first electron. Grey: the level, with fixed orbitals. Blue: the ion computed anew, with orbitals of its own. Black: measured. The second step always goes down, and the third always goes up.
:::

The theorem speaks of an electron that *leaves*. Take care with the levels that no electron uses. Such a level has the push of all the electrons in it, so it tells about an electron that comes from outside and not about one that climbs.

::: remark rem:scf-measured (What an instrument sees)
You will read that an experiment "measured the orbitals" of a molecule. An instrument measures the energy of electrons that come out, or how many come out in each direction. This is a difference between two states of the *whole* molecule, one with all electrons and one without this electron. Often one level and one price belong together well, and then an orbital is a good name for the peak. The orbital itself is a function in a model. No instrument has shown one, and two models can have different orbitals and the same energy.
:::

## The levels do not add up {#sec:scf-levels-do-not-add-up}

If $\varepsilon$ is the energy of an electron in the atom, the atom must be the sum of its levels. It sounds right, and it is wrong.

::: law law:scf-not-a-sum (The sum counts the push twice) {evidence=lab:scf-by-hand lean="none: from the counts in law:scf-energy"}
The sum of the levels, one for each electron, has each push twice. For full pairs the energy is
$$ E = \sum_a\left(\varepsilon_a + h_a\right). $$ {#eq:scf-half-sum}
:::

The reason is in the word "each". Electron 1 has the push of electron 2 in its level. Electron 2 has the same push in its own. The pair has it once. In @eq:scf-half-sum half of the push is taken away again: two electrons in $a$ have the sum $2\varepsilon_a$, and $\varepsilon_a + h_a$ has the push only half as often.

With helium: $2 \cdot (-0.9179) = -1.8358$ $E_\mathrm{h}$ is the sum of the levels, and −2.8616 is the energy. The two differ by 1.0258, and this is $J_{11}$ (@fig:scf-levels-count-twice).

::: figure fig:scf-levels-count-twice {fig=q1-13-levels-count-twice width=1}
The sum of the levels and the energy for helium and beryllium. The gap is the whole push of the electrons, counted once too often.
:::

This has a use that you will like: you know the energy as soon as you know the levels and the $h_a$. In the lab this is one line of work for each round.

::: check chk:scf-terms
1. @fig:scf-check-terms has an atom with four electrons in three orbitals. How many $J$ and how many $K$ are in its energy?
2. For beryllium, compute $\varepsilon_2$ from the numbers of @ex:scf-three-atoms. Compare it with the table in @ex:scf-prices.
3. Which of the three terms $h$, $J$ and $K$ would change if all electrons had no charge, but the nucleus still pulled them?
4. A program prints the levels −0.9179 for helium, twice. A friend says that the atom has the energy −1.84 $E_\mathrm{h}$. The measured price for taking *both* electrons away is 2.90 $E_\mathrm{h}$. What do you tell the friend?
:::

::: figure fig:scf-check-terms {fig=q1-13-check-two-kinds-of-terms width=0.7}
For question 1 of @chk:scf-terms. Four electrons in three orbitals.
:::
