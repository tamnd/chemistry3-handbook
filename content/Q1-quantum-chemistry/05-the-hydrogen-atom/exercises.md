---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up. You may use all the time: $a_0 = 52.918$ pm, $E_\mathrm{h} = 27.2114$ eV, $hc = 1239.84$ eV nm, and 13.598 eV for the price of the electron of hydrogen.

## First steps

::: exercise exr:hat-which-jump {level=1 kind=computation}
Three questions about the light of hydrogen.

- *(a)* An electron falls from $n = 5$ to $n = 3$. Which wavelength does the light have? Can you see it?
- *(b)* A line in the ultraviolet has 97.25 nm. It ends on $n = 1$. Where does it start?
- *(c)* A student finds a line at 500 nm in the light of a hydrogen lamp. Is it a line of hydrogen?
:::

::: exercise exr:hat-nodes-of-four-p {level=1 kind=computation}
The function $R(r)$ of 4p has the bracket $1 - \frac14x + \frac1{80}x^2$, with $x = r/a_0$, and in front of it a factor $x$.

- *(a)* How many nodes has the state $4\mathrm{p}_z$, and of which kinds?
- *(b)* Find the radii of the round nodes in pm.
- *(c)* Which term stands in front of the exponential for large $x$, and what does it have to do with the number 4?
:::

::: exercise exr:hat-change-the-units {level=1 kind=computation}
A program for molecules prints numbers in atomic units.

- *(a)* The bond of $\ce{N2}$ has 2.075 bohr. How many picometres is that?
- *(b)* Two forms of a molecule differ by 0.0100 hartree. How much is it in eV, and in kJ/mol?
- *(c)* What is the total energy of $\ce{He+}$ in hartree? And the average energy of the pull in it?
- *(d)* A friend writes: "The energy of the hydrogen atom is −13.6 hartree." What went wrong?
:::

::: exercise exr:hat-which-curve-is-which {level=1 kind=context views=true}
The labels have fallen off four curves of the radial distribution. Curve A has one hill, at 212 pm. Curve B has two hills, a small one at 40 pm and a large one at 277 pm. Curve C has one hill, at 53 pm. Curve D has one hill, at 476 pm. All four belong to hydrogen, and none is above $n = 3$.

- *(a)* Name the four states.
- *(b)* For curve B draw three things side by side: the cut through the cloud with its signs, the function $u$, and the level among the levels 1 to 3.
- *(c)* Two of the four states have the same energy. Which ones, and how can you tell this from the curves?
:::

## Two ideas at once

::: exercise exr:hat-three-averages {level=2 kind=derivation}
*Before you compute.* The hill of 1s is at $a_0$, and the average distance is $1.5\,a_0$. Where do you expect the root of the average of $r^2$: below the hill, between the two, or beyond both?

- *(a)* Show with @eq:hat-areas that the area under $4x^2\mathrm{e}^{-2x}$ is one.
- *(b)* Find the average of $r^2$ for 1s, and its square root in pm.
- *(c)* Half of the electron is inside 71 pm. So there are four "sizes" now. Put them in a row, and say in a few words which question each one answers.
- *(d)* How do all four change for $\ce{He+}$?
:::

::: exercise exr:hat-hill-of-two-p {level=2 kind=derivation}
In each level there is one state with the largest $\ell$, which is $n - 1$: 1s, 2p, 3d, 4f. These states have no round node.

- *(a)* Find the hill of the radial distribution of 2p.
- *(b)* Show that for $\ell = n - 1$ the function $u$ is $r^n\mathrm{e}^{-r/na_0}$, up to a factor, and that the hill is at $n^2a_0$.
- *(c)* Bohr's circles had the radii $n^2a_0$. What is the same in the two pictures, and what is not?
- *(d)* The bottom of $V_\ell$ for $\ell = 1$ is at $2a_0$ (@fig:hat-wall-from-turning). Why is the hill of 2p not there?
:::

::: exercise exr:hat-inside-the-proton {level=2 kind=estimation}
A proton has a radius of about 0.84 fm [@codata2022].

- *(a)* Estimate first, in powers of ten: which part of the electron in 1s is inside the proton? The ratio of the radii is all that you need.
- *(b)* Now compute it. Inside such a small ball $\mathrm{e}^{-2x}$ is one.
- *(c)* Do the same for 2p, as a power of the ratio only. Why is it so much less?
- *(d)* A muon has 207 times the mass of an electron. How many times more often is it inside the proton? What can one measure with it?
:::

::: exercise exr:hat-an-unknown-slice {level=2 kind=context views=true}
A drawing shows a cut through a state of hydrogen. The cut is the plane of $x$ and $z$, and the nucleus is in its middle. The function is zero on one circle with the radius 318 pm and on the whole $x$ axis. It is zero nowhere else.

- *(a)* Which state is it?
- *(b)* Draw the cut, with plus and minus.
- *(c)* What would you see in a cut in the plane of $x$ and $y$?
- *(d)* Now move the first cut away from the nucleus by 200 pm, along $y$. What is the radius of the circle? And at 400 pm?
- *(e)* Draw the radial distribution. How many hills does it have? Which node does it not show?
:::

::: exercise exr:hat-lines-of-helium {level=2 kind=computation}
In a hot gas some helium atoms have lost one electron. The one that is left makes lines, too.

- *(a)* Show that the jumps of $\ce{He+}$ from an even $n$ down to 4 have nearly the energies of the Balmer lines.
- *(b)* An astronomer sees lines at 656.20, 541.31, 486.08, 454.29 and 434.00 nm. Which jumps are they? Which of them have no partner in hydrogen?
- *(c)* The partner of the first one is at 656.47 nm in the same calculation. Why are the two not equal?
- *(d)* The nucleus of helium has 7294.3 electron masses. Compute the shift in parts in a million, and compare it with (c).
:::

::: exercise exr:hat-fifty {level=2 kind=context}
Between the stars there are hydrogen atoms with $n = 50$, and in the laboratory they can be made with lasers (@fig:hat-problem-large-atoms).

- *(a)* How large is the state with $\ell = 49$? Compare it with 1s, and with something that you know.
- *(b)* How much energy holds the electron? Compare it with 26 meV, which is about what a neighbour in a gas at room temperature has to give.
- *(c)* The atom falls from $n = 51$ to $n = 50$. Which wavelength does it send out, and which kind of radiation is it?
- *(d)* How many states has this level, without the spin?
- *(e)* Why does nobody find such an atom in a glass of water?
:::

::: figure fig:hat-problem-large-atoms {fig=q1-05-problem-large-atoms width=0.9}
For @exr:hat-fifty. The hill of the radial distribution for the states with $\ell = n - 1$, against $n$.
:::

## An evening's work

::: exercise exr:hat-right-angle {level=3 kind=derivation}
Two states of one atom with different energies have a zero overlap (Chapter 3). For s states this means that the area under $R_1R_2\,r^2$ is zero. Find 2s from this and nothing else.

- *(a)* Take $R = (1 + cx)\,\mathrm{e}^{-x/2}$, with $x = r/a_0$. Which $c$ makes the overlap with 1s zero?
- *(b)* Compare it with @ex:hat-two-s. There we asked something else. Do the two demands agree?
- *(c)* Find the factor in front that makes the area under $P(r)$ one.
- *(d)* Why must 2s have a node, by this argument and with no calculation at all?
- *(e)* Do we have to ask that 2p has a zero overlap with 1s?
:::

::: exercise exr:hat-half-rule {level=3 kind=derivation}
The average of $1/r$ tells the average energy of the pull.

- *(a)* Compute $\langle 1/x\rangle$ for 1s, 2s and 2p, with $x = r/a_0$.
- *(b)* Compare the results with $1/n^2$. What is the average energy of the pull in each state, in hartree?
- *(c)* What is left for the energy of motion? Write the half rule of Chapter 1 in one line.
- *(d)* 2s and 2p have different clouds. Yet both averages agree. Use this to explain why the inner hill of 2s does not make it lower than 2p.
- *(e)* The nucleus becomes $\ce{He^{2+}}$. How do the three energies change?
:::

::: exercise exr:hat-two-p-by-pencil {level=3 kind=computation}
Find the energy of 2p with the pencil and with large steps of 100 pm. The rule is that of Chapter 2: the new change of height is the old change plus $0.2625\,(V_\ell - E) \times$ height, with the energies in eV.

- *(a)* Compute $V_\ell$ for $\ell = 1$ at 100, 200 and so on to 700 pm.
- *(b)* Begin with the heights 0 and 1.000 at 0 and 100 pm. Go to 800 pm with $E = -4.0$ eV, and again with $E = -3.6$ eV.
- *(c)* Which one is too low, and which one too high? Guess the level from the two last heights.
- *(d)* The exact value is −3.40 eV. Our steps are twice as long as the Bohr radius. Where does the coarse pencil do the worst work, and what would you change?
:::

::: exercise exr:hat-two-unknown-nuclei {level=3 kind=data}
@lab:hat-the-heavy-line ended with a question. Can you find *both* masses from the light?

- *(a)* Use @eq:hat-mass-factor to show that $\lambda/\lambda_\infty - 1 = m_\mathrm{e}/m_\mathrm{N}$, where $\lambda_\infty$ is the wavelength for a nucleus that does not move.
- *(b)* For $n = 4$ the constants of nature give $\lambda_\infty = 486.0091$ nm. Compute it yourself from $E_\mathrm{h}$ and $hc = 1239.84198$ eV nm.
- *(c)* The measured lines are 486.2691 nm and 486.1358 nm [@kramida2024]. Find the mass of each nucleus in electron masses.
- *(d)* The masses from the trap are 1836.15 and 3670.48 [@codata2022]. By how many percent is each of yours wrong? Why is the heavier one worse?
- *(e)* Compute the ratio of your two masses. Why is it better than the masses themselves?
:::

::: exercise exr:hat-rings-on-a-screen {level=3 kind=context views=true}
In the experiment of @sec:hat-seen-node hydrogen atoms were in a field of 808 V/cm, and electrons from states near $n = 30$ landed on a screen [@stodolna2013]. @fig:hat-problem-measured-orbital has four patterns. We computed them from the functions of hydrogen, for the numbers $n_1$ = 0, 1, 2 and 3. They are not the pictures of the experiment.

- *(a)* Count the dark circles, and give each pattern its $n_1$.
- *(b)* In a field the levels are sorted by $n_1$, $n_2$ and $m_\ell$, with $n_1 + n_2 + |m_\ell| + 1 = n$. Find $n_2$ for the four patterns, with $m_\ell = 0$ and $n = 30$.
- *(c)* Show for $n = 3$ that this way of sorting gives nine states, too.
- *(d)* Compare the field with the pull of the proton at the distance $30^2a_0$, in V/cm.
- *(e)* On the side where the field pulls, the potential energy is $-1.440/r - Fr$, in eV and nm. It has a pass with the height $-2\sqrt{1.440\,F}$. Can an electron with $n = 30$ leave over the pass?
- *(f)* Draw three things side by side for $n_1 = 2$: the rings on the screen, the wave from the middle of the screen outward, and the potential energy of (e) with the level.
:::

::: figure fig:hat-problem-measured-orbital {fig=q1-05-problem-measured-orbital width=1}
For @exr:hat-rings-on-a-screen. Four patterns on a screen, computed. Bright means many electrons.
:::
