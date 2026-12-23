---
title: Problems
---

One star is a first step. Two stars need two ideas, or a drawing. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up. You may use $h^2/8m_\mathrm{e} = 0.376$ eV nm², and "a box" always means a flat box with hard walls.

## First steps

::: exercise exr:spi-allowed-numbers {level=1 kind=computation}
Somebody writes four numbers $(n, \ell, m_\ell, m_s)$ for each electron.

- *(a)* Which of these can belong to an electron: $(2, 1, 0, +\frac12)$, $(1, 1, 0, -\frac12)$, $(3, 2, -2, -\frac12)$, $(2, 0, 0, 0)$?
- *(b)* A lithium atom is given as $(1,0,0,+\frac12)$, $(1,0,0,-\frac12)$, $(1,0,0,+\frac12)$. What does the function of the three electrons look like?
- *(c)* How many electrons in one atom can have $n = 3$ and $m_s = +\frac12$?
:::

::: exercise exr:spi-ninety-degrees {level=1 kind=computation}
A beam of 2000 atoms is up along $z$.

- *(a)* How many go up along a magnet that is turned by 45°, by 90° and by 150°?
- *(b)* At which angle do nine of ten go up?
- *(c)* Compute the average of $+1$ and $-1$ for 45°, and compare it with the cosine.
:::

::: exercise exr:spi-sign-of-a-table {level=1 kind=computation}
Take the table $\begin{vmatrix} 1 & 2 & 1 \\ 0 & 1 & 3 \\ 2 & 1 & 1 \end{vmatrix}$.

- *(a)* Compute it along the top row.
- *(b)* Exchange the last two rows and compute it again.
- *(c)* Change *one row* of the table so that the value must be zero. Do it without any multiplication.
:::

::: exercise exr:spi-two-hydrogens {level=1 kind=context views=true}
Protons have a spin of one half and the minus sign, as electrons do. A hydrogen molecule has two of them. So there are two kinds of hydrogen gas, one with the spins of the protons as a singlet and one with a triplet. In a warm gas each of the four spin functions is taken equally often.

- *(a)* Draw the four spin functions, and beside them four molecules. Which share of the warm gas is of the triplet kind?
- *(b)* An exchange of the two protons is half a turn of the molecule. In the states of a turning molecule with the number 0, 2, 4, ... the function comes back with its sign after half a turn, and with 1, 3, 5, ... it changes its sign (Chapter 4). Which kind has which numbers?
- *(c)* The gas is made as cold as liquid hydrogen. Which kind can stop turning altogether?
:::

## Two ideas at once

::: exercise exr:spi-three-in-a-box {level=2 kind=computation}
*Before you compute.* Three electrons without charge sit in a box of 0.5 nm. First they may choose their spins, and then all three spins are up. In which case is the lowest energy higher, and by about which factor? Write this down first, with the unit that you will use.

- *(a)* Compute both energies.
- *(b)* How long is the second box, if its energy shall be as low as that of the first?
- *(c)* What would the energy be with the plus sign?
:::

::: exercise exr:spi-second-zero {level=2 kind=computation views=true}
Two electrons with equal spin are in the states 1 and 3 of a box. The first one is found at $0.3L$ (@fig:spi-problem-second-zero).

- *(a)* The curve of the second electron has two zeros inside the box. Which one must be there for any two orbitals?
- *(b)* Show that $\sin a\,\sin 3b - \sin 3a\,\sin b = 4\sin a\,\sin b\,(\sin^2 a - \sin^2 b)$. You need $\sin 3b = 3\sin b - 4\sin^3 b$.
- *(c)* Where does this vanish? Draw all zeros on the plane of the two electrons.
- *(d)* Would the second zero survive a small change of the box?
:::

::: figure fig:spi-problem-second-zero {fig=q1-06-problem-second-zero width=0.9}
For @exr:spi-second-zero. The chance for the second electron, when the first one was found at the line. Computed for the states 1 and 3.
:::

::: exercise exr:spi-magnets-in-a-row {level=2 kind=computation views=true}
Atoms are up along $z$. You want them up along $x$, a quarter turn away, and you may use as many magnets as you like. Each one lets only its upper beam pass (@fig:spi-problem-magnets-in-a-row).

- *(a)* How many of 1000 arrive with one magnet at 90°?
- *(b)* And with two, at 45° and at 90°?
- *(c)* And with six, each turned by 15° more than the one before?
- *(d)* Draw the arrow on the paper after each of the two magnets of (b). What happens to the share that is lost?
- *(e)* What do you expect for ninety magnets?
:::

::: figure fig:spi-problem-magnets-in-a-row {fig=q1-06-problem-magnets-in-a-row width=1}
For @exr:spi-magnets-in-a-row. One, two and six magnets between the same two directions. The number that arrives is left open.
:::

::: exercise exr:spi-normalize {level=2 kind=derivation}
Two orbitals $\psi_a$ and $\psi_b$ of two different atoms are normalized, but they are not at right angles. Their overlap is $S = \int\psi_a\psi_b\,\mathrm{d}\tau$.

- *(a)* Show that $\psi_a(1)\psi_b(2) \pm \psi_b(1)\psi_a(2)$ needs the factor $1/\sqrt{2(1 \pm S^2)}$.
- *(b)* What is the factor for $S = 0$ and for $S = 0.6$?
- *(c)* What happens to the minus function when $S$ goes to 1, and why did it have to be so?
:::

::: exercise exr:spi-magnesium {level=2 kind=data}
These are all twelve prices of a magnesium atom, in eV [@kramida2024]: 7.65, 15.04, 80.14, 109.27, 141.33, 186.76, 225.02, 265.92, 327.99, 367.49, 1761.80, 1962.66.

- *(a)* Where are the large jumps? Divide each price by the one before.
- *(b)* How many electrons are in the first, the second and the third level?
- *(c)* The last price needs no table. Compute it from $Z$.
- *(d)* Compute the sum of the last two from @eq:spi-all-in-1s. How good is it? Why is the relative error smaller than for helium?
:::

::: exercise exr:spi-chair {level=2 kind=estimation}
A wooden chair is 90 cm high and weighs 5 kg. Most of its mass is carbon and oxygen. One morning electrons have the plus sign.

- *(a)* Where is the hill of the cloud in a carbon atom with six electrons in 1s? In diamond two carbon nuclei are 154 pm apart.
- *(b)* We computed two such carbon atoms with all twelve electrons in one orbital. Their nuclei are 17 pm apart. How high would the chair be, if all distances shrink by the same factor?
- *(c)* What would its density be? The chair of wood has 0.6 g/cm³.
- *(d)* Is your answer to (b) an upper limit or a lower one?
:::

::: exercise exr:spi-helium-three {level=2 kind=data}
Cold helium flows through the finest holes without friction. Ordinary helium, ⁴He, does it below 2.17 K. The rare ³He has one neutron less, and it does the same only below 0.0025 K [@wikipediaheliumthree2026] (@fig:spi-problem-helium-three).

- *(a)* Count the particles with spin one half in one atom of each kind: electrons, protons and neutrons.
- *(b)* You exchange two whole atoms. Each particle in them brings a factor $-1$. Which sign do you get for ⁴He, and which one for ³He?
- *(c)* Which atoms can all go into one and the same state?
- *(d)* What could two atoms of ³He do, so that they get the sign of ⁴He? Why does this need so much more cold?
:::

::: figure fig:spi-problem-helium-three {fig=q1-06-problem-helium-three width=0.85}
For @exr:spi-helium-three. Two kinds of helium, and the temperature below which each one flows without friction [@wikipediaheliumthree2026]. Red with a plus: a proton. White: a neutron. The scale goes in factors of ten.
:::

## An evening with a problem

::: exercise exr:spi-squared-distance {level=3 kind=derivation}
The average distance of @ex:spi-average-distance came from a program. The average of the *squared* distance can be done by hand.

- *(a)* Write $(x_1 - x_2)^2$ in three terms, and find its average for the product with names. You need $\langle x\rangle = L/2$ and $\langle x^2\rangle_j = L^2\bigl(\tfrac13 - \tfrac{1}{2\pi^2j^2}\bigr)$.
- *(b)* What does the mixed term of $\Psi_\pm^2$ add? Show that it gives $\mp 2X^2$ with $X = \int_0^L \psi_1\,x\,\psi_2\,\mathrm{d}x$.
- *(c)* For the states 1 and 2 this integral is $X = -\frac{16}{9\pi^2}L$. Compute the three averages.
- *(d)* Take the square roots and compare them with 0.27, 0.16 and 0.38. Why are they a little larger?
:::

::: exercise exr:spi-touch {level=3 kind=derivation}
Think of two particles with spin one half that push each other *only when they touch*. The push has the energy $g$ times the chance, per length, to be at the same place. So for a function of two places the energy is $g\int_0^L \Psi(x, x)^2\,\mathrm{d}x$.

- *(a)* Show that for this push $K_{ab} = J_{ab}$ for any two orbitals.
- *(b)* What are the energies of the singlet and of the triplet, in $J_{ab}$? How large is the gap?
- *(c)* Compute $J_{12}$ for the states 1 and 2 of a box, and the energy of two particles that are both in state 1.
- *(d)* A gas close to absolute zero of such atoms has all spins up. How often do its atoms collide?
:::

::: exercise exr:spi-triangle-on-a-ring {level=3 kind=computation}
Three electrons with spin up are on a ring. Their charge is switched off. They take the three lowest functions of the ring (Chapter 2): a constant, $\cos\varphi$ and $\sin\varphi$.

- *(a)* Show that the determinant is, up to a factor,
$$ D = \begin{vmatrix} 1 & \cos\varphi_1 & \sin\varphi_1 \\ 1 & \cos\varphi_2 & \sin\varphi_2 \\ 1 & \cos\varphi_3 & \sin\varphi_3 \end{vmatrix} . $$
- *(b)* Compute $D^2$ for the angles 0°, 60°, 120°, then for 0°, 90°, 180°, and for 0°, 120°, 240°.
- *(c)* Draw the triangle of the three points each time, and find its area for a ring with the radius 1. What do you notice?
- *(d)* Which arrangement is the most probable one? Nothing pushes these electrons. Where does the order come from?
:::

::: exercise exr:spi-white-dwarf {level=3 kind=estimation}
Beside the bright star Sirius stands a small one, Sirius B. It has 1.02 times the mass of the Sun, 1.02 × 1.99 × 10³⁰ kg, and a radius of 5630 km, less than that of the Earth [@wikipediasirius2026]. A star of this kind makes no heat by fusion any more, and electrons hold it up against its own weight [@wikipediawhitedwarf2026] (@fig:spi-problem-white-dwarf).

- *(a)* Compute the density. How heavy is one cubic centimetre?
- *(b)* The star is mostly carbon and oxygen, with one electron for two particles of the nuclei. How many electrons does it have? How large is the little cube that belongs to *two* of them?
- *(c)* Lock two electrons into such a cube, in the lowest state. In a cube the energies of the three directions add. How large is the energy of one electron?
- *(d)* Compare it with the 490 eV that hold the last electron of a carbon atom. Are there still atoms in this star?
- *(e)* Compare it with $m_\mathrm{e}c^2$ = 511 keV. What does this say about your formula?
:::

::: figure fig:spi-problem-white-dwarf {fig=q1-06-problem-white-dwarf width=0.9}
For @exr:spi-white-dwarf. Sirius B and the Earth, to one scale. The arrows in the cut show the weight, which pulls inward, and the electrons, which need room.
:::

::: exercise exr:spi-four-hands {level=3 kind=context}
Think of a world where the electron has *four* answers to a magnet in place of two, and still the minus sign. The orbitals and the order of the levels are as in ours.

- *(a)* How many electrons fit into one orbital? Where are the ends of the first three rows of the table?
- *(b)* Which of our elements would be the noble gases of that world?
- *(c)* Which element would be the first soft metal with one outer electron?
- *(d)* Up to how many hydrogen atoms could share one bonding orbital? What could you say about water?
:::
