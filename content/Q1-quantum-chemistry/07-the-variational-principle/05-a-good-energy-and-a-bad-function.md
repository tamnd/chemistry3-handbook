---
title: A good energy and a bad function
---

A guess with an energy that is right to a tenth of a percent looks like a good guess. Is it? The principle has a dark side, and it is the same square that helped us. The energy forgives errors of the curve. So it does not *report* them either.

## What the energy hides {#sec:gue-what-energy-hides}

Take the sums of bells for hydrogen once more, and ask them a second question. How large is the density at the nucleus?

::: example ex:gue-wrong-at-the-nucleus (The tip that is missing)
*The right density* at the nucleus is $1/\pi$ = 0.3183 per cubic bohr.

*The best single bell.* The square of its height is $(2g/\pi)^{3/2}$. With $g$ = 0.2829 this is $0.1801^{3/2} = 0.0764$ per cubic bohr.

*The ratio* is 0.0764/0.3183 = 0.24. The energy has an error of 15 percent, and this density has an error of 76 percent.

*Two bells.* The energy is off by 2.8 percent and the density by 45 percent.

*Four bells.* The energy is off by 0.14 percent and the density still by 16 percent.
:::

::: figure fig:gue-good-energy {fig=q1-07-good-energy-bad-tail width=1}
The same functions and two questions. For one to six bells: the error of the energy and the error of the density at the nucleus, in percent, on a logarithmic scale. The energy gets good fast, and the density does not.
:::

@fig:gue-good-energy shows both errors. From one bell to six the error of the energy falls by a factor of 1400. The error of the density falls by a factor of 12. The reason is simple geometry. The tip is a tiny place. In a ball of a tenth of a bohr around the nucleus the electron is found in 0.1 percent of all cases. What the function does there hardly touches the average energy. So a method that looks only at the energy sees no reason to mend it.

The far tail is a second such place. The electron is seldom there, and the energy hardly cares. But two atoms that come near each other touch first with their tails.

And the middle can be wrong as well. Here is a case with two curves that you can compute yourself.

::: example ex:gue-two-guesses (The lower energy loses)
Two guesses for the plain box. A is $\psi_1 + 0.1\,\psi_2$ and B is $\psi_1 + 0.05\,\psi_{10}$. The electron of the true state is on the left in 50 percent of all measurements.

*The energies.* A has $(1 + 0.01 \times 4)/1.01 = 1.030$. B has $(1 + 0.0025 \times 100)/1.0025 = 1.247$. A is much better.

*The chance to be on the left.* For A it is $\tfrac12 + 2 \times 0.1 \times 0.4244/1.01 = 0.584$. For B the area under $\psi_1\psi_{10}$ on the left is 0.0643, and the chance is $\tfrac12 + 2 \times 0.05 \times 0.0643/1.0025 = 0.506$. Now B is much better.
:::

So a guess can win with its energy and lose with another question. The error of the energy goes with the square of the wrong share. The error of the place goes with the share itself (@fig:gue-two-guesses). If you choose guesses by the energy only, you know that the energy is good, and you know little more.

::: figure fig:gue-two-guesses {fig=q1-07-two-guesses width=1}
The guesses A and B for the plain box, each with the right function dashed. A leans to the left and has a good energy. B has small quick waves, stays centred, and has a bad energy.
:::

What should you do? Ask the function the question that you care about, and watch the answer while the family grows. If the density at the nucleus is still moving, it is not ready, however still the energy stands.

## The levels above {#sec:gue-higher-levels}

The matrix gives more than one energy. For two functions it gave two, for twelve it gives twelve. We used only the lowest. Do the others mean something?

They do. In the order from below, each one is a bound for the true level with the same number. The box with the step shows it in @fig:gue-next-levels: the second eigenvalue comes down to 5.1701 from above, as the lowest one comes down to 1.7658. We prove it for the second level. The proof for the others is the same with more words.

::: derivation der:gue-second-level (Why the second one is a bound too)
*Step 1.* Take the two lowest mixtures that the matrix found, with the energies $E_\mathrm{I}$ and $E_\mathrm{II}$. They have no overlap and no coupling, for the matrix is diagonal in them.

*Step 2.* Mix them once more, $\phi = a\,\phi_\mathrm{I} + b\,\phi_\mathrm{II}$. You have two numbers. Choose their ratio so that $\phi$ has *no share* of the true lowest state $\psi_1$. That is one condition, and one free ratio is enough for it.

*Step 3.* The energy of this $\phi$ is an average of the true levels from the second one on. So it is not below $E_2$.

*Step 4.* The energy of the same $\phi$ is an average of $E_\mathrm{I}$ and $E_\mathrm{II}$, because these two have no coupling. So it is not above $E_\mathrm{II}$.

*Step 5.* Together $E_2 \le E[\phi] \le E_\mathrm{II}$.
:::

::: figure fig:gue-next-levels {fig=q1-07-next-levels width=1}
All energies of the matrix for the box with the step, for 1, 2, 3, 4 and 6 blocks, below $20\,E_1$. The dashed lines are the true levels. Each column stands on the dashed lines or above them, in the right order.
:::

A bound need not be a good one. The four bells of hydrogen were tuned for the lowest state. Their second energy is +0.11 $E_\mathrm{h}$, and the next true level of this kind lies at −0.125. It is a true bound and a useless one. If you want an excited state, you must give the matrix blocks that look like it.

There is one more way up. If the state that you want has another symmetry than the lowest one, then no guess with this symmetry has any share of the lowest state. For such guesses the principle holds with the lowest level *of this symmetry* (@exr:gue-odd-state).

::: check chk:gue-hidden
1. A paper reports for a molecule an energy that is right to 0.01 percent. It uses the same function to compute how far the electrons stay from one nucleus. What do you want to see before you believe the second number?
2. In @ex:gue-two-guesses, what is the energy of $\psi_1 + 0.05\,\psi_2$, and how often is the electron on the left?
3. A matrix with three blocks gives the energies 1.8, 5.3 and 10.1. You add a fourth block. Which of these numbers can go up?
:::
