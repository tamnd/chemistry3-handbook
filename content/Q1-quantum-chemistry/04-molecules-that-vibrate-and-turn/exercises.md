---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up. You may use these all the time: 1 cm⁻¹ is 0.01196 kJ/mol, $k_\mathrm{B}T$ at 25 °C is 207.2 cm⁻¹, and $\hbar/(4\pi c)$ in the units u, pm and cm⁻¹ is 168,576, so that $R^2 = 168{,}576/(m_\mathrm{r}\tilde B)$ for a turning molecule.

## First steps

::: exercise exr:vib-spring-of-oxygen {level=1 kind=computation}
The first step of $\ce{O2}$ is 1556 cm⁻¹, and an oxygen atom has 15.995 u.

- *(a)* How long does one swing take?
- *(b)* Find the force constant, as if the bond were a perfect spring.
- *(c)* Is it nearer to that of $\ce{N2}$ or to that of $\ce{F2}$ in @fig:vib-table-of-bonds? What do you know about the bonds of the three?
:::

::: exercise exr:vib-nitrogen-at-rest {level=1 kind=computation}
The constants of $\ce{N2}$ are 2358.6 and 14.3 cm⁻¹ [@huberherzberg2026].

- *(a)* How high is the lowest level above the bottom of the valley, in cm⁻¹ and in kJ/mol?
- *(b)* How many molecules are on the second rung for each one on the lowest, at 25 °C and in a flame of 3,000 K?
:::

::: exercise exr:vib-which-is-which {level=1 kind=computation}
Four kinds of hydrogen chloride have their first lines at 2886, 2884, 2091 and 1739 cm⁻¹. The molecules are $\ce{H^{35}Cl}$, $\ce{H^{37}Cl}$, $\ce{D^{35}Cl}$ and $\ce{T^{35}Cl}$. The mass of T is 3.016 u.

- *(a)* Which line belongs to which? Guess first.
- *(b)* Check your guess with the reduced masses.
- *(c)* Why does a change of the chlorine move the line so little?
:::

::: exercise exr:vib-cloud-between-stars {level=1 kind=data}
Between the stars there are cold clouds of hydrogen with a little $\ce{CO}$ in them. The hydrogen cannot be seen, and astronomers follow the lines of the $\ce{CO}$ [@wikipediamolecularcloud2026]. A telescope counts 1.50 molecules with $J = 1$ for each one with $J = 0$. The number is invented.

- *(a)* The first line of $\ce{CO}$ has the frequency 115.27 GHz. Which temperature has $k_\mathrm{B}T = h\nu$?
- *(b)* How cold is the cloud? (@fig:vib-problem-interstellar-co lets you check.)
- *(c)* How many molecules with $J = 2$ do you expect for each one with $J = 1$?
:::

::: figure fig:vib-problem-interstellar-co {fig=q1-04-problem-interstellar-co width=0.95}
For @exr:vib-cloud-between-stars. The number of $\ce{CO}$ molecules in one level for each molecule in the level below, against the temperature. Computed.
:::

## Two ideas at once

::: exercise exr:vib-half-and-half {level=2 kind=derivation}
In the lowest state of a spring the energy is $\tfrac12\hbar\omega$. How much of it is motion, and how much sits in the spring?

- *(a)* The bell curve $\psi_0^2$ has the spread $\Delta x = b/\sqrt2$. Compute the average energy of the spring.
- *(b)* Compute the average energy of motion from @eq:vib-bend-of-bell, without a subtraction.
- *(c)* The state $v = 1$ has the function $q\,\mathrm{e}^{-q^2/2}$. Show that the average of $q^2$ is $\tfrac32$ there. You may use $\int q^4\mathrm{e}^{-q^2}\mathrm{d}q = \tfrac32\int q^2\mathrm{e}^{-q^2}\mathrm{d}q$ over the whole line. What does this say about the two halves?
:::

::: exercise exr:vib-two-chlorides {level=2 kind=data}
The first two lines of turning $\ce{H^{35}Cl}$ lie at 20.88 and 41.74 cm⁻¹, and those of $\ce{D^{35}Cl}$ at 10.78 and 21.56. (Computed from measured constants [@huberherzberg2026].) The reduced masses are 0.9796 and 1.9044 u.

- *(a)* Find the length of both bonds.
- *(b)* The electrons make the same valley for both. So why are your two lengths not the same? Which one is nearer to the lowest point of the valley, at 127.46 pm?
- *(c)* In the table of lines you see that $2 \times 20.88$ is 41.76 and not 41.74. What is this?
:::

::: exercise exr:vib-hydrogen-or-deuterium {level=2 kind=context views=true}
In the slow step of a reaction a C−H bond breaks. Its line lies at 2900 cm⁻¹. In a second bottle the same molecule has D in place of this H. At the top of the hill the bond is so loose that its own shaking hardly counts.

- *(a)* Draw three things side by side: what somebody sees who watches both bottles, the two molecules on their way, and the energy curve with the two starting levels.
- *(b)* Where do you expect the line of the C−D bond? Take only the carbon atom as the partner, with 12 u.
- *(c)* By which factor is the first bottle faster at 25 °C? And at 227 °C?
- *(d)* An experiment finds the factor 1.1. What do you conclude?
:::

::: exercise exr:vib-hill {level=2 kind=derivation}
The share of a level is proportional to $(2J+1)\,\mathrm{e}^{-aJ(J+1)}$ with $a = \hbar^2/(2Ik_\mathrm{B}T)$.

- *(a)* Take $J$ as a number with any value. Show that the hill lies at $J_\mathrm{max} = \sqrt{1/(2a)} - \tfrac12$.
- *(b)* Where is the hill for $\ce{HCl}$ at 25 °C? The constant $\hbar^2/(2I)$ is 10.44 cm⁻¹.
- *(c)* For many levels the sum of all shares is close to $1/a$. Show that the height of the hill is $\sqrt{2a/\mathrm{e}}$. What happens to it when the gas gets four times as hot? Compare with @ex:vib-most-frequent-turn.
:::

::: exercise exr:vib-warm-iodine {level=2 kind=data}
The table has the shares of the levels of $\ce{I2}$, in percent, computed from its constants [@huberherzberg2026]. Each number is rounded, so a row can miss 100 by a tenth.

| $v$ | 0 | 1 | 2 | 3 | 4 | 5 | all above |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 25 °C | 64.2 | 22.9 | 8.2 | 3.0 | 1.1 | 0.4 | 0.2 |
| 727 °C | 26.0 | 19.2 | 14.1 | 10.4 | 7.7 | 5.7 | 16.9 |

- *(a)* The numbers of each row fall by nearly the same factor from place to place. Find the two factors, and explain the first one with the step of 213.3 cm⁻¹.
- *(b)* Two factors are given. Find the step from both of them together, as if you did not know it.
- *(c)* For one molecule on the lowest rung, how many $\ce{HCl}$ molecules are on the second rung at 727 °C?
- *(d)* The first step of $\ce{I2}$ is 213.3 cm⁻¹, and its correction $\tilde\omega_\mathrm{e}x_\mathrm{e}$ is 0.61. Molecules on the second rung can climb, too. By how much is their step smaller? (Two equal atoms do not take in light on these steps. They show them when light is scattered, and P5 tells how.)
:::

::: exercise exr:vib-glow-of-the-ground {level=2 kind=context views=true}
The ground is warm and glows, in infrared light that you cannot see. Air is mostly $\ce{N2}$ and $\ce{O2}$, with a little $\ce{CO2}$. Light can shake a molecule only if the shaking moves charge to and fro (@fig:vib-problem-greenhouse).

- *(a)* The step of $\ce{N2}$ is 2330 cm⁻¹ and that of $\ce{O2}$ is 1556. Neither gas takes in light there. Why not?
- *(b)* $\ce{CO2}$ is a straight molecule, $\ce{O=C=O}$. It can shake in three ways: both O atoms go out and in together (1333 cm⁻¹), the C atom goes to one O and then to the other one (2349), or the molecule bends (667) [@nistco2vib2026]. Draw them. Which ones can take in light?
- *(c)* Two of these lines are strong. Which one takes more of the glow of the ground? Read it from the figure.
- *(d)* A friend says: "$\ce{CO2}$ is 0.04 percent of the air, so it cannot matter." What is missing in this sentence?
- *(e)* Draw three things side by side: a warm field at night as a camera for infrared light sees it through a layer of $\ce{CO2}$, the molecule that bends, and its step on a ladder.
:::

::: figure fig:vib-problem-greenhouse {fig=q1-04-problem-greenhouse width=0.95}
For @exr:vib-glow-of-the-ground. The glow of a surface at 15 °C against the wavenumber, computed from Planck's formula, with the places of the three vibrations of $\ce{CO2}$ [@nistco2vib2026].
:::

## An evening with a problem

::: exercise exr:vib-end-of-the-ladder {level=3 kind=computation}
How strong is the bond of $\ce{I2}$? Take only the two constants from the bottom of its valley, 214.50 and 0.6147 cm⁻¹ [@huberherzberg2026].

- *(a)* At which number $v + 1$ would a step be zero?
- *(b)* How high is the end of this ladder above the bottom, in cm⁻¹ and in kJ/mol?
- *(c)* From heats of formation, an iodine atom in the gas has 106.76 kJ/mol and $\ce{I2}$ gas 62.42 [@cox1989]. What does it cost to break the bond?
- *(d)* For $\ce{H2}$ the same formula was 4 percent too high. How large is the error now? Give the reason, and say which measurement would help.
:::

::: exercise exr:vib-spring-with-a-pencil {level=3 kind=computation}
Find the lowest level of a spring as you did in Chapter 2, step by step with a pencil. Use @eq:vib-plain, $\psi'' = (q^2 - 2\epsilon)\psi$, and steps of 0.5 in $q$.

- *(a)* Write down the rule for one step. What is special about the first one?
- *(b)* Go from $q = 0$ to $q = 3$ with $\epsilon = 0.4$ and with $\epsilon = 0.6$. What do the two curves tell you?
- *(c)* Do it with $\epsilon = 0.5$, and compare your heights with $\mathrm{e}^{-q^2/2}$.
- *(d)* The curve of (c) goes a little below the axis in the end. Is the level 0.5 wrong?
:::

::: exercise exr:vib-heavy-stays-behind {level=3 kind=estimation}
A cold solid has small holes, and a molecule of hydrogen can sit in each of them. It is held there as if by three springs, one for each direction of space. The step of $\ce{H2}$ as a whole is 100 cm⁻¹ in each direction. All these numbers are invented.

- *(a)* What is the step of a $\ce{D2}$ molecule in the same hole?
- *(b)* In the lowest state, how much more energy does it take to get $\ce{D2}$ out of the hole than $\ce{H2}$?
- *(c)* Add up $\mathrm{e}^{-E_v/(k_\mathrm{B}T)}$ over all rungs of one spring. Show that the sum is $Z = 1/(2\sinh\tfrac s2)$ with $s = \hbar\omega/(k_\mathrm{B}T)$.
- *(d)* A gas with as much $\ce{H2}$ as $\ce{D2}$ is over the solid, and few of the holes are full. Then there are $r = (Z_{\ce{D2}}/Z_{\ce{H2}})^3/2^{3/2}$ molecules of $\ce{D2}$ in the holes for each $\ce{H2}$. The last factor belongs to the gas: there, too, the heavy molecule has more states (P3). Compute $r$ at 25 °C, 77 K, 40 K and 20 K.
- *(e)* Why is $r$ so close to one in a warm room? And what would stop you at 5 K?
:::

::: exercise exr:vib-missing-lines {level=3 kind=data}
Somebody measured the lines of a turning gas through a window of moist air. The water in the air hid most of them. Four lines are left: 62.6, 124.8, 145.4 and 206.7 cm⁻¹.

- *(a)* Find the step. How many lines are missing between them?
- *(b)* Which $J$ does each line belong to?
- *(c)* The gas has H and $\ce{^{35}Cl}$ in it. How long is the bond?
- *(d)* Divide each line by its $J + 1$. Get a better value for the constant, and estimate $D$.
- *(e)* Where would you look for the next line?
:::

::: exercise exr:vib-spring-of-a-hydrogen-bond {level=3 kind=estimation}
A hydrogen bond between two water molecules is worth about 20 kJ/mol. When the two molecules are some 50 pm farther apart, the bond is nearly gone. Both numbers are rough.

- *(a)* Make a parabola from these two numbers and estimate the force constant. How does it compare with $\ce{HCl}$?
- *(b)* Take each water molecule as one ball of 18 u. Where is the first step, in cm⁻¹?
- *(c)* How large is the spread of this bond at 0 K?
- *(d)* What share of these bonds is on the second rung at 25 °C, counted for each one on the lowest?
- *(e)* Say in two sentences how the life of a hydrogen bond in warm water is different from that of the O−H bond beside it.
:::
