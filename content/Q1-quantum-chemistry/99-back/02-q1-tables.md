---
title: Tables
---

These are the formulas and the numbers that come back in more than one chapter. Each formula has the condition under which it holds. Each energy of a molecule says which functions made it. If another book gives you another number, look first at its unit, and then at its zero.

## Units {#sec:q1-table-units}

The atomic units measure an atom with an atom. In these units the hydrogen atom has the size 1 and the energy −½ (@sec:hat-units).

| One | is |
| ------------------------------------ | ------------------------------------------------------------ |
| hartree, $E_\mathrm{h}$ | 27.2114 eV, or 2625.50 kJ/mol, or 219 474.6 cm⁻¹ |
| bohr, $a_0$ | 52.918 pm |
| electronvolt | 96.485 kJ/mol, or 8065.54 cm⁻¹; a photon of 1 eV has 1239.84 nm |
| unit of time, $\hbar/E_\mathrm{h}$ | 24.19 as |
| unit of the electric field | $\qty{5.142e11}{V/m}$ |
| mass of the proton | 1836.15 masses of the electron |

All of them come from the constants of 2022 [@codata2022]. An energy in kilojoules per mole is the energy of a whole mole, and an energy in electronvolts belongs to one atom or one molecule.

## Five problems with an exact answer {#sec:q1-table-exact}

Only a few problems of this volume have a short formula as their answer. Everything else is a guess that gets better and better.

| Problem | Levels | Lowest function | States with one energy | Where |
| ------------------ | ------------------------------ | -------------------- | ---------------- | ------------------ |
| box with hard walls, length $L$ | $j^2h^2/(8m_\mathrm{e}L^2)$, with $j = 1, 2, 3, \ldots$ | $\sqrt{2/L}\,\sin(\pi x/L)$ | 1 | @sec:the-flat-box |
| ring, length $L$ all around | $j^2h^2/(2m_\mathrm{e}L^2)$, with $j = 0, \pm1, \pm2, \ldots$ | the same height everywhere | 1, then 2 each | @sec:box-ring |
| two masses on a spring | $\hbar\omega(v + \tfrac12)$, with $v = 0, 1, 2, \ldots$ | a bell curve | 1 | @sec:vib-climb |
| molecule that turns, fixed length | $\hbar^2J(J + 1)/(2I)$, with $J = 0, 1, 2, \ldots$ | the same in all directions | $2J + 1$ | @sec:vib-sphere |
| one electron at one nucleus | $-Z^2E_\mathrm{h}/(2n^2)$, with $n = 1, 2, 3, \ldots$ | $\sqrt{Z^3/(\pi a_0^3)}\,\mathrm{e}^{-Zr/a_0}$ | $n^2$, or $2n^2$ with the spin | @sec:hat-all-levels |

For an electron in a box there is a short way: 0.37603 eV times $j^2$, over the square of the length in nanometres. For the ring it is four times as much.

## The six rules {#sec:q1-table-rules}

The page in @sec:ope-page left the last line free. Now you can fill it in.

| Rule | It says | Where |
| ------------ | ------------------------------------------------------------ | ------------------ |
| State | a function says all that the theory knows; the square of its length is the chance for each place | @sec:ope-one-dot |
| Operator | each thing that can be measured has an operator | @sec:ope-machine |
| Result | one measurement gives one of the eigenvalues, and nothing between them | @sec:ope-one-energy |
| Share | the chance of a result is the square of the share of its function | @sec:ope-share-area |
| Time | between measurements the state changes by $\mathrm{i}\hbar\,\partial\Psi/\partial t = \hat H\Psi$ | @sec:ope-time |
| Exchange | the function of electrons changes its sign when two of them change places | @sec:spi-exchange |

## The formulas and when they hold {#sec:q1-table-formulas}

Read the last column first. The summaries of the chapters have more formulas than this table.

| Formula | Number | It holds when |
| ------------------------------ | -------------- | ------------------------------ |
| $E_\mathrm{k} \approx \hbar^2/(2m_\mathrm{e}r^2)$ | @eq:col-room-price | the electron is slow; the factor in front is a choice |
| $-\frac{\hbar^2}{2m_\mathrm{e}}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + V\psi = E\psi$ | @eq:box-wave-equation | one electron, one direction, a fixed energy |
| $\kappa = \sqrt{2m_\mathrm{e}(V - E)}/\hbar$ | @eq:box-decay | a flat wall with $V$ above $E$ |
| $\langle A\rangle = \int\psi^*\hat A\psi\,\mathrm{d}x$ | @eq:ope-average | $\psi$ is normalized |
| $\hat A\psi = a\psi$ | @eq:ope-eigen | only for the own functions of $\hat A$ |
| $\Delta x\,\Delta p \ge \hbar/2$ | @eq:ope-uncertainty | every state, both along one direction |
| $1/m_\mathrm{r} = 1/m_1 + 1/m_2$ | @eq:vib-reduced-mass | two bodies, and a force between them only |
| $P(r) = r^2R(r)^2$ | @eq:hat-radial-distribution | a state that is a distance part times an angle part |
| $\Psi(\ldots2\ldots1\ldots) = -\Psi(\ldots1\ldots2\ldots)$ | @eq:spi-antisymmetry | always, for electrons |
| $E_\pm = E_0 + J_{ab} \pm K_{ab}$ | @eq:spi-j-and-k | first order, and the orbitals stay as they were |
| $E[\phi] \ge E_1$ | @eq:gue-variational | every guess that obeys the rules, with the right operator |
| $(H_{11} - E)(H_{22} - E) = (H_{12} - ES_{12})^2$ | @eq:gue-determinant | two normalized functions |
| $\mathsf{HC} = \mathsf{SCE}$ | @eq:gue-secular | any number of given functions |
| $J = \tfrac58\zeta$, in hartree | @eq:hli-five-eighths | two equal clouds $\mathrm{e}^{-2\zeta r}$ at one nucleus |
| $E = -(Z - \tfrac5{16})^2$, in hartree | @eq:hli-best | two electrons in one product with the best size |
| $E^{(1)} = \int\psi_0\hat H'\psi_0\,\mathrm{d}\tau$ | @eq:nud-first-order | the disturbance is small, and the level has one state only |
| $E^{(2)} = -\sum_j\frac{\lvert H'_{j0}\rvert^2}{E_j - E_0}$ | @eq:nud-second-order | each share is small; the sum has the free states in it |
| $E_\pm = \frac{\alpha \pm \beta}{1 \pm S}$ | @law:ion-lcao | two equal functions at two equal nuclei |
| $E_\mathrm{k} = -E$, $E_\mathrm{p} = 2E$ | @law:ion-virial | the lowest place of a curve, or parts that are far away |
| $E_\pm = \frac{Q \pm X}{1 \pm S^2}$ | @eq:pic-heitler-london | one electron at each of two equal atoms |
| $x_j = 2\cos\frac{j\pi}{N + 1}$ | @eq:huc-chain | Hückel, an open chain with equal couplings |
| $x_j = 2\cos\frac{2\pi j}{N}$ | @eq:huc-ring | Hückel, one ring with equal couplings |
| $E = 2\sum_ah_a + \sum_{ab}(2J_{ab} - K_{ab})$ | @eq:scf-energy | one determinant, all electrons in full pairs |
| $E = \sum_a(\varepsilon_a + h_a)$ | @eq:scf-half-sum | the same, and the circle has come to rest |
| $E_\mathrm{corr} = E_\mathrm{exact} - E_\mathrm{HF}$ | @eq:mis-correlation-energy | both without relativity, and with a set that is large enough |
| $E = \frac{E_1 + E_2}{2} - \sqrt{\bigl(\frac{E_2 - E_1}{2}\bigr)^2 + K_{12}^2}$ | @eq:mis-two-by-two | one pair, and two orbitals that symmetry keeps apart |

## Areas that come again {#sec:q1-table-areas}

An integral is an area, and these few do most of the work. In the last three the area is a sum over the whole space, so each shell has its $4\pi r^2$ with it.

| Area | Its value | Where you meet it |
| ------------------------------ | -------------------- | ------------------------------ |
| $\int_0^L\sin^2\frac{j\pi x}{L}\,\mathrm{d}x$ | $L/2$ | the height of the wave, @sec:box-normalize |
| $\int_0^L\sin\frac{j\pi x}{L}\sin\frac{k\pi x}{L}\,\mathrm{d}x$, with $j \ne k$ | 0 | at right angles, @sec:ope-right-angles |
| $\int_{-\infty}^{\infty}\mathrm{e}^{-ax^2}\,\mathrm{d}x$ | $\sqrt{\pi/a}$ | the bell curve, @sec:vib-bell |
| $\int_{-\infty}^{\infty}x^2\mathrm{e}^{-ax^2}\,\mathrm{d}x$ | $\frac{1}{2a}\sqrt{\pi/a}$ | the spread of a bond, @sec:vib-never-sharp |
| $\int_0^\infty x^k\mathrm{e}^{-cx}\,\mathrm{d}x$ | $k!/c^{k+1}$ | hydrogen, @eq:hat-areas |
| $\int\mathrm{e}^{-2\zeta r}\,\mathrm{d}\tau$ | $\pi/\zeta^3$ | the cloud of 1s, @sec:hli-cloud |
| $\int\mathrm{e}^{-2gr^2}\,\mathrm{d}\tau$ | $\left(\frac{\pi}{2g}\right)^{3/2}$ | one bell at a proton, @sec:gue-bell |
| $\int\phi_\mathrm{A}\phi_\mathrm{B}\,\mathrm{d}\tau$, two 1s functions with $\zeta = 1$ | $\mathrm{e}^{-R}(1 + R + R^2/3)$ | the overlap, @sec:ion-three-areas |

You can check the first line without any rule. The square of a sine is as much above one half as below it, so the area is half of the box.

## One electron and two protons {#sec:q1-table-h2plus}

The energies are in hartree, with the push of the two protons in them. An atom and a proton far away have −0.5. The distance $R$ is in bohr.

| $R$ | 1.0 | 1.5 | 2.0 | 2.5 | 3.0 | 4.0 | 6.0 |
| ---------------- | ------: | ------: | ------: | ------: | ------: | ------: | ------: |
| lowest state, exact | −0.4518 | −0.5823 | −0.6026 | −0.5938 | −0.5776 | −0.5461 | −0.5120 |
| second state, exact | +0.4352 | +0.0435 | −0.1675 | −0.2921 | −0.3681 | −0.4456 | −0.4906 |
| sum of two unchanged 1s | −0.2884 | −0.4950 | −0.5538 | −0.5648 | −0.5591 | −0.5369 | −0.5091 |

| Lowest place | Length in pm | Depth in eV |
| ---------------------------------------- | ------------: | ------------: |
| two unchanged functions | 131.9 | 1.76 |
| two functions with their best size, $\zeta = 1.238$ | 106.0 | 2.35 |
| exact | 105.7 | 2.79 |

Do not compare the last number with a table of bond energies before you have read @sec:ion-fast-and-slow. The real ion shakes in its lowest level, and this costs 0.14 eV.

## Two electrons and two protons {#sec:q1-table-h2}

Energies are in hartree with the push of the protons, in the set aug-cc-pVTZ. Two atoms far away have −1.

| $R$ in bohr | 1.0 | 1.4 | 2.0 | 3.0 | 4.0 | 6.0 | 10.0 |
| ---------------- | ------: | ------: | ------: | ------: | ------: | ------: | ------: |
| one determinant | −1.0839 | −1.1330 | −1.0912 | −0.9890 | −0.9114 | −0.8245 | −0.7676 |
| all configurations | −1.1217 | −1.1726 | −1.1367 | −1.0564 | −1.0158 | −1.0004 | −0.9997 |
| difference in eV | 1.03 | 1.08 | 1.24 | 1.83 | 2.84 | 4.79 | 6.31 |

The exact energy at 1.4 bohr is −1.1745 [@pachucki2010]. The first row does not come to −1, and @sec:pic-far-away says why.

## The two cards {#sec:q1-table-cards}

These are the numbers of @sec:scf-the-card, for the calculation with a pencil. Each function is made of three bells. In HeH⁺ function 1 sits at helium and function 2 at hydrogen. All numbers are in hartree, but the overlap has no unit.

| Integral | HeH⁺, at 1.4632 bohr | H₂, at 1.4 bohr |
| ------------------------------------ | --------------------: | --------------------: |
| $S_{12}$ | 0.4508 | 0.6593 |
| $H_{11}$ | −2.6527 | −1.1204 |
| $H_{12}$ | −1.3472 | −0.9584 |
| $H_{22}$ | −1.7318 | −1.1204 |
| $(11\vert11)$ | 1.3072 | 0.7746 |
| $(22\vert22)$ | 0.7746 | 0.7746 |
| $(11\vert22)$ | 0.6057 | 0.5697 |
| $(12\vert12)$ | 0.1773 | 0.2970 |
| $(11\vert12)$ | 0.4373 | 0.4441 |
| $(22\vert12)$ | 0.3118 | 0.4441 |
| push of the nuclei | 1.3669 | 0.7143 |
| the end, with the nuclei | −2.8607 | −1.1167 |

And these are the five rounds for HeH⁺, with the four figures of the card, as in @sec:scf-five-rounds. The calculation starts with no push at all.

| Round | Electrons at He, at the start | Energy of the electrons | With the nuclei | New level | $c_1/c_2$ |
| -------- | ----------------: | ----------------: | ------------: | ------------: | ------------: |
| 1 | no push | | | −2.6740 | 6.65 |
| 2 | 1.844 | −4.1417 | −2.7748 | −1.5045 | 2.583 |
| 3 | 1.567 | −4.2263 | −2.8595 | −1.5880 | 2.396 |
| 4 | 1.533 | −4.2274 | −2.8605 | −1.5966 | 2.382 |
| 5 | 1.530 | −4.2274 | −2.8605 | −1.5973 | 2.381 |

The end is −2.8605 here and −2.8607 in the table of the integrals. The second number comes from a program that keeps all figures of the integrals.

## Hückel numbers {#sec:q1-table-huckel}

The sums are in units of $\beta$ for all electrons of the cloud, and $\alpha$ is left out. The gain is counted against the double bonds of one drawing with lines, as if none of them had a neighbour. A lone pair or an empty place in that drawing counts zero.

| Molecule | Electrons | Sum | Gain |
| ------------------------------ | ------------: | ------------: | ------------: |
| ethene | 2 | 2 | 0 |
| allyl cation | 2 | 2.828 | 0.828 |
| butadiene | 4 | 4.472 | 0.472 |
| cyclobutadiene, square | 4 | 4 | 0 |
| trimethylenemethane, against two double bonds that no drawing can give it | 4 | 3.464 | −0.536 |
| cyclopentadienyl anion | 6 | 6.472 | 2.472 |
| benzene | 6 | 8 | 2 |
| tropylium cation | 6 | 8.988 | 2.988 |
| azulene | 10 | 13.364 | 3.364 |
| naphthalene | 10 | 13.683 | 3.683 |

A gain in this table comes out of a model. What it says about a real ring is in @sec:huc-count-the-gain, and what it does not say is in @sec:huc-what-this-number-does-not-say.
