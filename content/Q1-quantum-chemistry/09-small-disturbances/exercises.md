---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Say the *sign* of a shift before you compute it, and write it down. Numbers without a source are made up. One hartree is 27.2114 eV, one bohr is 52.918 pm, and the box of 1 nm has the levels $n^2 \times 0.3760$ eV.

## First steps

::: exercise exr:nud-quarter-bump {level=1 kind=computation}
In a box of 1 nm the floor is raised by 0.1 eV over the whole middle *half*, from 0.25 to 0.75 nm.

- *(a)* Which of the states 1, 2 and 3 feels it most, and which least? Guess from @fig:nud-where, where the bump was narrow.
- *(b)* The share of the cloud of state $n$ on the bump is $\frac12 + \frac1\pi$ for $n = 1$, $\frac12$ for $n = 2$ and $\frac12 - \frac1{3\pi}$ for $n = 3$. Compute the three shifts in first order.
- *(c)* By how much does the step from level 1 to level 2 change, and does this line move to the red or to the blue?
- *(d)* What is the shift of a state with a high number $n$? Answer without a formula.
:::

::: exercise exr:nud-sign-of-a-shift {level=1 kind=representation views=true}
A dye has a chain with an odd number of places. The electron that takes in the light goes from level 1 to level 2. A chemist exchanges the atom in the middle, and the line moves to the red.

- *(a)* Did the new atom put a bump or a hole into the middle of the box?
- *(b)* Tell it in three pictures: the floor of the box, the clouds of the states 1 and 2 above it, and the two levels before and after.
- *(c)* In a longer dye of the same kind the step goes from level 2 to level 3. The same exchange is made. To which side does its line move?
:::

::: exercise exr:nud-argon-in-a-field {level=1 kind=computation}
*Before you compute.* An argon atom has 18 electrons, and its polarizability is 1.664 Å³. It stands in a field of $5\times10^7$ V/m. Will the middle of its cloud move by about the size of the atom, by a hundredth of it, or by less than the radius of its nucleus, about $4\times10^{-15}$ m?

- *(a)* Compute $\alpha_\mathrm{p}$ in $\mathrm{C^2\,m^2/J}$. ($4\pi\varepsilon_0 = \qty{1.1127e-10}{C^2/(J.m)}$.)
- *(b)* Compute the dipole moment, in C m and in debye. (1 D is $3.336\times10^{-30}$ C m.)
- *(c)* How far has the cloud of 18 electrons moved?
- *(d)* How much energy is it, in eV? Compare with 0.026 eV, the energy that heat has to give at room temperature.
:::

::: exercise exr:nud-dye {level=1 kind=context}
In a dye molecule ten electrons sit in a box of 1.2 nm, two in each level. The dye takes in light when an electron goes from level 5 to level 6. Now the atom in the middle is exchanged for one that attracts electrons more. The floor falls by 0.3 eV over the middle 0.1 nm.

- *(a)* Compute the step from level 5 to level 6 in the flat box, in eV, and the wavelength. (A photon of 1 eV has 1239.84 nm.)
- *(b)* The middle piece holds 14.5 percent of the cloud of state 5 and 3.0 percent of that of state 6. Why is the first number so much larger?
- *(c)* Compute both shifts in first order, and the new wavelength.
- *(d)* A friend says: "The new atom attracts electrons, so the light must have less energy." What has he forgotten?
:::

## Two ideas

::: exercise exr:nud-one-neighbour {level=2 kind=computation}
In the box of 1 nm the floor of the right half is 0.02 eV higher than that of the left half.

- *(a)* Give the first order without a computation.
- *(b)* The area $\int\psi_1\psi_2\,\mathrm{d}x$ over the right half is $-\frac{4}{3\pi}$. Compute the coupling with state 2.
- *(c)* Compute the share of state 2 and the shift in second order. To which side does the cloud lean?
- *(d)* The full sum over all neighbours is $-6.65\times10^{-5}$ eV. Is one neighbour enough here? Why does the tilt of @ex:nud-tilted-floor do better?
:::

::: exercise exr:nud-ring {level=2 kind=derivation}
An electron runs on a ring. Its states are $\mathrm{e}^{\mathrm{i}M\varphi}/\sqrt{2\pi}$, and the states with $+M$ and $-M$ have the same energy (Chapter 4). Now one place of the ring is changed: over a short arc of the angle $w$ the energy is higher by $h$ (@fig:nud-problem-ring).

- *(a)* What does the first order give for $M = 0$?
- *(b)* Show that the coupling between $M = 1$ and $M = -1$ is $\frac{h}{2\pi}\sin w$, if you count $\varphi$ from the middle of the arc.
- *(c)* Which mixtures does the changed place choose? Draw them, and compute their shifts for $h = 1$ eV and $w = 0.2$ rad.
- *(d)* One of the two shifts is nearly zero. How could you have seen this in the drawing?
:::

::: figure fig:nud-problem-ring {fig=q1-09-problem-tilted-ring width=0.8}
For @exr:nud-ring. A ring with one changed place.
:::

::: exercise exr:nud-nucleus {level=2 kind=estimation}
So far the proton was a point. A real proton is a small ball. If its charge fills a ball evenly, the radius of the ball is $R = 1.09\times10^{-15}$ m. Outside the ball nothing changes. Inside, the electron is pulled less than by a point (@fig:nud-problem-nucleus). On average the potential energy inside is higher by $0.3/R$ in hartree, with $R$ in bohr.

- *(a)* The cloud of 1s has the density $1/\pi$ at the nucleus, in $a_0^{-3}$. How often is the electron in the ball?
- *(b)* Show that the first order is $\tfrac25R^2$, and compute it in eV. Does the level go up or down?
- *(c)* A muon is a heavy brother of the electron. In an atom of a proton and a muon all lengths are 185.84 times smaller, and all energies are 185.84 times larger. How large is the shift there?
- *(d)* Why do physicists who want to know the size of the proton take the trouble to work with muons?
:::

::: figure fig:nud-problem-nucleus {fig=q1-09-problem-nucleus-with-size width=0.9}
For @exr:nud-nucleus. The potential energy of an electron near a point and near a ball with the same charge.
:::

::: exercise exr:nud-charge-near-argon {level=2 kind=computation}
An ion with one charge sits at the distance $R$ from an argon atom (@fig:nud-problem-charge). Its field at the atom is $\frac{e}{4\pi\varepsilon_0R^2}$. We treat this field as the same in the whole atom.

- *(a)* Show that the energy is $-\frac12\,\alpha'\,\frac{e^2}{4\pi\varepsilon_0}\frac{1}{R^4}$, where $\alpha' = 1.664$ Å³ is the volume of the polarizability.
- *(b)* Compute it for 400 pm, in eV and in kJ/mol. ($\frac{e^2}{4\pi\varepsilon_0} = 1.440$ eV nm.)
- *(c)* What becomes of it at the double distance?
- *(d)* Does it matter whether the ion is Na⁺ or Cl⁻? And what is doubtful about the result for 300 pm?
:::

::: figure fig:nud-problem-charge {fig=q1-09-problem-charge-near-atom width=0.9}
For @exr:nud-charge-near-argon. An ion and an atom whose cloud leans.
:::

::: exercise exr:nud-three-equal {level=2 kind=derivation}
Nine functions belong to the third level of hydrogen: 3s, three 3p and five 3d. A field $F$ along $z$ couples only functions with the same number $M$. In hartree, and up to a sign, the couplings are $3\sqrt6\,F$ between 3s and 3p with $M = 0$, $3\sqrt3\,F$ between 3p and 3d with $M = 0$, and $\tfrac92F$ between 3p and 3d for $M = 1$ and for $M = -1$.

- *(a)* Sort the nine functions into groups with the same $M$.
- *(b)* Solve the group with $M = \pm1$ and the group with $M = \pm2$.
- *(c)* Show that the group with $M = 0$ has the shifts 0 and $\pm9F$.
- *(d)* How many positions are there, and how many functions sit at each one? Check your sum.
:::

::: exercise exr:nud-two-series {level=2 kind=data}
The table has the terms of two series of this chapter. The left one is hydrogen in a field of $F = 0.05$, in hartree. The right one is the ionization energy of helium, in eV.

| Order in $F$ | Hydrogen, $E_\mathrm{h}$ | Order in the push | Helium, eV |
| -------- | -------- | -------- | -------- |
| 0 | −0.500000 | 0 | +54.42 |
| 2 | −0.005625 | 1 | −34.01 |
| 4 | −0.000347 | 2 | +4.29 |
| 6 | −0.000077 | 3 | −0.12 |

- *(a)* Add up both series step by step.
- *(b)* Divide each term by the one before it. In which series does the ratio fall, and in which one does it begin to rise?
- *(c)* Which of the two will you trust to go on, and why? Use @sec:nud-turns-bad.
- *(d)* The left sum gives −0.50605. What does this number *not* say about a hydrogen atom in such a field?
:::

## An evening each

::: exercise exr:nud-best-guess {level=3 kind=derivation}
Find the polarizability of hydrogen with the tool of Chapter 7. Take the trial function $\phi = (1 + cz)\,\psi_0$ with one knob $c$, in bohr and hartree.

- *(a)* Show that the overlap of $\phi$ with itself is $1 + c^2$.
- *(b)* Show that the energy lies above $-\tfrac12$ by $\frac{\frac12c^2 + 2cF}{1 + c^2}$.
- *(c)* Find the best $c$ for a small field and the polarizability. How many percent of the right value is it?
- *(d)* Can a trial function ever give a polarizability of 1s that is too *large*? What would you add to $\phi$ to come nearer?
:::

::: exercise exr:nud-fit {level=3 kind=data}
A program has solved the hydrogen atom in a field with a large matrix. It gives these energies.

| $F$ | $E/E_\mathrm{h}$ |
| -------- | -------- |
| 0.002 | −0.50000900 |
| 0.004 | −0.50003601 |
| 0.006 | −0.50008107 |
| 0.008 | −0.50014423 |
| 0.010 | −0.50022556 |
| 0.020 | −0.50090922 |

- *(a)* You want the polarizability and also the next coefficient of the series. What would you plot against what, so that you get a straight line? Try it before you read on.
- *(b)* Compute $(E + \tfrac12)/F^2$ for the six fields and plot it against $F^2$.
- *(c)* Read the intercept and the slope. Compare with @eq:nud-long-series.
- *(d)* The last point does not lie on the line of the others. Which way does it lie, and why?
- *(e)* The first point is of no use for the slope. Why?
:::

::: exercise exr:nud-spring {level=3 kind=derivation}
A particle on a spring has the energy $\frac12k_\mathrm{f}x^2$. Now a constant force $f$ pulls at it, $\hat H' = -fx$.

- *(a)* Find the exact shift of all levels. (Write $\frac12k_\mathrm{f}x^2 - fx$ as a square and a rest.)
- *(b)* The lowest state is coupled by $x$ to the next state only, and the coupling area is $\sqrt{\hbar/2m\omega}$. Compute the second order, and compare.
- *(c)* An electron on a spring in an electric field: what is its polarizability?
- *(d)* Which force constant must the spring have, so that it is as soft as a hydrogen atom? Give it in N/m.
- *(e)* For the spring the series stops after the second order. For hydrogen it never stops. Say in words what is different.
:::

::: exercise exr:nud-why-second-fails {level=3 kind=representation views=true}
Three levels lie at 0, 0 and 1 eV. Each of them is coupled to each other one by 0.1 eV.

- *(a)* Try the second order for the first level. Which part of the sum fails?
- *(b)* Translate this part of the formula into a picture with levels and arrows, and into one sentence without a symbol.
- *(c)* Mix the two equal levels first. Which two mixtures do you get, at which energies, and what are their couplings to the third level?
- *(d)* Now use the second order for the third level. Give all three energies. A computer finds −0.1000, 0.0783 and 1.0217 eV.
- *(e)* Draw the three levels before the coupling, after the first step and after the second step.
:::

::: exercise exr:nud-tear-off {level=3 kind=estimation}
How strong must a field be to tear the electron out of hydrogen? On the side where the field lowers the energy, the electron has the potential energy $-\frac1r - Fr$, in bohr and hartree.

- *(a)* This curve has a highest point. Where is it, and how high?
- *(b)* At which field does the highest point come down to the first level, $-\tfrac12$? Give the field in V/m, and the place.
- *(c)* Do the same for the second level, and for a level $n$.
- *(d)* Name two things that this estimate leaves out. In which direction does each of them move the answer?
:::
