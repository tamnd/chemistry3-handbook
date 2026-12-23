---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up. You may use $h^2/8m_\mathrm{e} = 0.376$ eV nm² and $hc = 1240$ eV nm all the time.

## First steps

::: exercise exr:box-left-quarter {level=1 kind=computation}
An electron is in a flat box. Look only at the left quarter of the box.

- *(a)* What would a ball give that rolls to and fro?
- *(b)* Find the chance for level 1 and for level 2 with @eq:box-chance.
- *(c)* For level 2 the answer needs no formula. Why?
:::

::: exercise exr:box-eight-electrons {level=1 kind=computation}
A flat box of 1.5 nm holds eight electrons.

- *(a)* Which levels are full?
- *(b)* Find the smallest jump, in eV.
- *(c)* Which light does it take in? What would a glass of such boxes look like?
:::

::: exercise exr:box-how-many-nodes {level=1 kind=computation}
An electron in a flat box of 2.0 nm has the energy 4.61 eV.

- *(a)* How many nodes does its function have inside the box?
- *(b)* How long is its wave?
- *(c)* Where is the node that is nearest to the left wall?
:::

::: exercise exr:box-which-dye {level=1 kind=context views=true}
The labels fell off three bottles with dyes of this chapter. One looks yellow, one purple and one blue-green.

- *(a)* For each bottle draw three things side by side: the colour that you see, the chain with its carbons between two nitrogens, and the box with its electrons in the levels.
- *(b)* A lamp gives only red light of 650 nm. Which bottle looks darkest in front of it, and why?
- *(c)* A friend writes "longest wave" on the bottle that looks most red. What is the error?
:::

## Two ideas at once

::: exercise exr:box-parabola {level=2 kind=derivation}
Somebody does not know the sine and tries the curve $\psi = Bx(L - x)$ for the lowest state of a box.

- *(a)* Which two demands of the box does it fulfil? Does it have the right number of nodes?
- *(b)* Show that it is normalized for $B^2 = 30/L^5$.
- *(c)* Find the chance of the middle third, and compare it with @ex:box-middle-third.
- *(d)* Compute the bend divided by the height in the middle, and near a wall. Why is the curve no solution of @eq:box-wave-equation?
:::

::: exercise exr:box-proton {level=2 kind=computation}
*Before you compute.* A proton takes the place of the electron in a box of 1 nm. Is its lowest energy higher or lower, and by about which factor? In which unit will you write the answer? Write this down first.

- *(a)* Compute the lowest level of a proton in 1 nm, and in 0.1 nm.
- *(b)* At room temperature a particle gets about 0.026 eV from its surroundings all the time. What does this say about the two boxes?
- *(c)* In a wall of 1 eV above its energy, how long is the tail of the proton?
:::

::: exercise exr:box-one-soft-wall {level=2 kind=computation views=true}
A well is 0.5 nm wide. Its left wall is hard, and its right wall is 5 eV high (@fig:box-problem-one-soft-wall).

- *(a)* Draw the function of the lowest state. How many nodes are inside?
- *(b)* Reflect your drawing in the hard wall, with the opposite sign. Which well do you see now, and which of its levels?
- *(c)* Read the two levels of the first well from the table in @sec:box-soft-levels, without a new computation.
:::

::: figure fig:box-problem-one-soft-wall {fig=q1-02-problem-one-soft-wall width=0.7}
For @exr:box-one-soft-wall. A well with one hard and one soft wall.
:::

::: exercise exr:box-two-boxes-joined {level=2 kind=context views=true}
Two flat boxes of 0.5 nm stand side by side, with one electron in each. The wall between them is taken away.

- *(a)* Draw the levels before and after, with the electrons.
- *(b)* By how much does the energy of the two electrons fall, if they do not push each other?
- *(c)* Two hydrogen atoms gain 4.5 eV when they form a molecule [@cox1989]. Name two things that the boxes leave out, and say for each if it makes the gain larger or smaller.
:::

::: exercise exr:box-without-the-rings {level=2 kind=data}
There is a dye with the same chain as our second one, with eight electrons. Only the two benzene rings at its ends are missing. It takes in light most strongly at 445 nm [@kuhn1949, p. 1207].

- *(a)* What does the box of @eq:box-dye-length give for it, without any extra length?
- *(b)* Which length of the box would give 445 nm? What is the extra piece?
- *(c)* Compare with the extra piece of our second dye, 121 pm. What have the two rings to do with it?
- *(d)* What does this say about the question at the end of @lab:box-the-dyes-of-kuhn?
:::

::: exercise exr:box-two-currents {level=2 kind=data}
A needle stands over a metal. When it goes up by 75 pm, the current falls to 0.21 of what it was. The numbers are invented (@fig:box-problem-two-currents).

- *(a)* Find $\kappa$ and the length $1/\kappa$.
- *(b)* How high is the wall above the energy of the electrons?
- *(c)* The reading of the distance is 5 % too large. How wrong is the height of the wall?
:::

::: figure fig:box-problem-two-currents {fig=q1-02-problem-two-currents width=0.8}
For @exr:box-two-currents. The current of an invented needle at six distances, on a logarithmic scale.
:::

::: exercise exr:box-benzene-wire {level=2 kind=estimation}
Think of benzene as a wire that closes in itself, 0.83 nm long.

- *(a)* An electron with $j = 1$ runs around it. How long is its wave, and how fast is it?
- *(b)* How long does one round take?
- *(c)* An atom of carbon in benzene shakes to and fro in some 20 fs. How many rounds has the electron made by then? What does this mean for the picture that the electron sees the atoms at rest?
:::

## An evening with a problem

::: exercise exr:box-pencil-again {level=3 kind=computation}
A well is 1 nm wide, and its walls are only 2 eV high. Find its lowest level with a pencil.

- *(a)* Between which two numbers must it lie?
- *(b)* Use steps of 0.10 nm. Write down the rule for one step inside, at the edge, and in the wall.
- *(c)* Try 0.23 and 0.24 eV, and go out to 1.0 nm. Where is the level?
- *(d)* A computation with fine steps gives 0.229 eV. How large is your error, and what would half the step do to it?
:::

::: exercise exr:box-gap-that-stays {level=3 kind=data}
In carotene and its relatives double and single bonds do alternate. Here are the measured wavelengths of the first strong absorption, for chains with $q$ double bonds [@kuhn1949, Table I].

| $q$ | 2 | 3 | 4 | 5 | 6 | 11 | 12 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $\lambda$, nm | 217 | 260 | 302 | 346 | 369 | 451 | 475 | 504 |

- *(a)* Each double bond brings two electrons, and the box has $2q + 1$ bonds. In these chains Kuhn takes 146 pm for a single bond and 135 pm for a double bond. Use the mean of the two. Show that the jump of a flat box is $19.0\ \mathrm{eV}/(2q + 1)$. (Kuhn prints 18.8.) What does it give for $q = 2$ and for $q = 15$?
- *(b)* Plot the measured photon energy against $1/(2q + 1)$, and lay a line through the points. What does it say for a chain without end?
- *(c)* Do the same for our four dyes, against $1/N$. What is different?
- *(d)* A floor with hills and valleys holds the electrons of the highest full level in the valleys, which are the double bonds. The next level has its hills of $\psi^2$ on the single bonds. Explain with this why a gap stays.
- *(e)* Can a long chain of this kind look blue?
:::

::: figure fig:box-problem-two-chains {fig=q1-02-problem-two-chains width=0.9}
For @exr:box-gap-that-stays. The photon energy against one over the length of the chain, in bonds. Filled dots: the chains with alternating bonds. Squares: the four dyes. All measured.
:::

::: exercise exr:box-no-overlap {level=3 kind=derivation}
Take two different functions of the same flat box, with the numbers $i$ and $j$.

- *(a)* Draw the product $\psi_1\psi_2$. How large is the area under it, with its sign?
- *(b)* Show that $\int_0^L \psi_i\psi_j\,\mathrm{d}x = 0$ for all $i \neq j$.
- *(c)* Now do it without the sines. Write @eq:box-wave-equation for both functions, multiply each one with the other function, and take the difference. What must be true at the walls?
- *(d)* Does (c) also hold for the well with soft walls?
:::

::: exercise exr:box-dot-of-a-crystal {level=3 kind=context}
Tiny crystals of one and the same substance can glow in all colours, and only their size is different. Light lifts an electron and leaves a hole behind. Both are locked in the crystal, and each acts as a particle with a mass of its own. When they meet again, a photon comes out.

Take an invented substance. In a large crystal the step is 1.70 eV. The electron acts as if it had 0.13 of the mass of an electron, and the hole 0.45 of it. The crystal is a cube with hard walls and the side $a$.

- *(a)* Show that the photon has the energy $E = E_\infty + \frac{3h^2}{8m_\mathrm{e}a^2}\left(\frac{1}{0.13} + \frac{1}{0.45}\right)$ with $E_\infty = 1.70$ eV.
- *(b)* Compute the wavelength for $a$ = 3, 4, 5 and 6 nm. Which colours are these?
- *(c)* Which of the two, the electron or the hole, matters more?
- *(d)* A maker wants green light of 530 nm, and it may be wrong by 10 nm. How exactly must the size be right?
:::

::: figure fig:box-problem-quantum-dots {fig=q1-02-problem-quantum-dots width=0.97}
For @exr:box-dot-of-a-crystal. Crystals of one invented substance with four sizes, and the light that comes out of them. Computed.
:::
