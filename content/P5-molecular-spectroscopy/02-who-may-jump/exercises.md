---
title: Problems
---

One star is one idea in a new case. Two stars need two ideas, or an idea and data. For three stars you find the way yourself, and there is a hint in the solutions. Write down a guess before you compute. A number without a source is invented. You may use @eq:jmp-handy, @eq:jmp-area and @eq:jmp-box-area all the time. The gases in these problems are numbers and drawings.

## First steps

::: exercise exr:jmp-six-gases {level=1 kind=context}
A radio receiver listens to microwaves that go through a gas. The gas is one of six: $\ce{CO}$, $\ce{N2}$, $\ce{CO2}$, $\ce{HCl}$, $\ce{CH4}$ or $\ce{H2O}$.

- *(a)* Which of them take microwaves by turning?
- *(b)* Two of the others take infrared light, although they have no dipole at rest. Which ones, and how can this be?
- *(c)* One gas takes neither. What does it do when a neighbour hits it?
- *(d)* A reader says: "The receiver is silent, so the molecules do not turn." What do you answer?
:::

::: exercise exr:jmp-four-products {level=1 kind=computation}
Count the place from the middle. The four pairs are: *A* from $\mathrm{e}^{-x^2}$ to $x\,\mathrm{e}^{-x^2}$; *B* from $\mathrm{e}^{-x^2}$ to $x^2\,\mathrm{e}^{-x^2}$; *C* from $x\,\mathrm{e}^{-x^2}$ to $x^3\,\mathrm{e}^{-x^2}$; *D* from $x\,\mathrm{e}^{-x^2}$ to $(1 - x^2)\,\mathrm{e}^{-x^2}$.

- *(a)* Say for each of the eight functions whether it is even or odd.
- *(b)* For which pairs does symmetry say that the transition dipole is zero?
- *(c)* What does symmetry say about the two other pairs, and what does it not say?
:::

::: exercise exr:jmp-life-from-a-rate {level=1 kind=computation}
The upper level of one of the yellow lines of sodium falls with the rate $6.16 \times 10^7$ s⁻¹, at 16,973 cm⁻¹ [@kramida2024].

- *(a)* How long is its mean life?
- *(b)* How large is the transition dipole?
- *(c)* How many swings of its light fit into the life?
- *(d)* A second way down, with a tenth of the rate, is opened. What is the life now?
:::

::: exercise exr:jmp-direction-of-a-moment {level=1 kind=computation}
The arrow of a flat dye has the size 8 D and lies along the $x$ axis. Light comes along the $z$ axis.

- *(a)* The field of the light points along $x$. Then it points along $y$. Then it stands at 45° between them. What share of the full strength does the dye have in each case?
- *(b)* At which angle is the share one quarter?
- *(c)* The dye is dissolved in water. What share do you get now, and why does it not depend on the direction of the field?
:::

::: exercise exr:jmp-line-of-two-steps {level=1 kind=data}
**What does this line say?** Behind a tube with one gas a detector finds a strong band at 2143 cm⁻¹, and a weak one at 4260 cm⁻¹. The areas are 1.03 × 10⁻¹⁷ and 7.66 × 10⁻²⁰ cm for one molecule [@exomolco].

- *(a)* Where does the second band stand, compared with twice the first? What does the difference say about the ladder?
- *(b)* How strong is it, compared with the first?
- *(c)* Which rule does it break, and for which model was the rule made?
- *(d)* What is missing? Name a band that the same gas must have far below, if its dipole at rest is not zero.
:::

## Two ideas

::: exercise exr:jmp-two-to-three {level=2 kind=computation}
An electron in a box goes from state 2 to state 3.

- *(a)* Say without a formula whether the door is open.
- *(b)* Compute the transition dipole in units of the length of the box, and in debye for 1 nm.
- *(c)* The energy of the jump is $5h^2/8mL^2$, and from 1 to 2 it is $3h^2/8mL^2$. By which factor do the rates of the two ways down differ?
:::

::: exercise exr:jmp-why-weak {level=2 kind=derivation views=true}
From 1 to 4 in the box the door is open, and still the line is weak.

- *(a)* Draw state 1 and state 4 and the product with the place, counted from the middle. Shade the areas with plus and with minus.
- *(b)* Say from your drawing why the result is small and not zero.
- *(c)* How would you expect 1 to 6 to be? Check with @eq:jmp-box-area.
- *(d)* Complete the sentence: "The more often the upper function changes its sign, the ..."
:::

::: exercise exr:jmp-sum-of-strengths {level=2 kind=computation}
From state 1 of the box light can lead to states 2, 4, 6 and so on.

- *(a)* Compute the squares of the transition dipoles for the first three, in units of $L^2$, and add them.
- *(b)* Compute $\tfrac1{12} - \tfrac1{2\pi^2}$. This is the square of the spread of the electron in state 1 (@eq:ope-spread-of-box). Compare.
- *(c)* Which share of the sum has the jump from 1 to 2?
- *(d)* Say in one sentence what the sum over all doors has to do with the size of the cloud.
:::

::: exercise exr:jmp-mean-of-a-direction {level=2 kind=derivation}
In a gas the arrows of the transition dipoles point in all directions.

- *(a)* The squares of the shadows of an arrow of length 1 on the axes $x$, $y$ and $z$ add up to 1. Why? What is then the mean of each of them?
- *(b)* Get the same from an integral. The share of directions between $\theta$ and $\theta + \mathrm{d}\theta$ is $\tfrac12\sin\theta\,\mathrm{d}\theta$.
- *(c)* All arrows lie flat on a table, in all directions of its plane. The light comes from above. Which share do you get?
:::

::: exercise exr:jmp-one-unit {level=2 kind=context}
In a jump by the dipole, a photon brings one unit of angular momentum.

- *(a)* A molecule with $J = 0$ swallows a photon and does nothing but turn. Which $J$ does it have now? Can it have $J = 2$?
- *(b)* How can $J$ go from 3 to 2 when a unit is *added*?
- *(c)* A molecule goes from $J = 0$ to $J = 2$ in another experiment, in which one photon goes in and another one comes out. Why does this not break the rule?
- *(d)* A single atom that shines goes from $J = 1$ to $J = 0$. Where does its angular momentum go?
:::

::: exercise exr:jmp-line-with-a-long-way {level=2 kind=estimation}
In a tube of 1 cm, the first band of carbon monoxide takes a tenth of the light in the middle of its strongest line.

- *(a)* Estimate the length of a tube with the same gas in which the band of two steps takes the same share. Say what you assume about the widths of the lines.
- *(b)* Do the same for the quadrupole band, with the factor $1.3 \times 10^{-9}$. Compare the length with the size of a country or of the Earth.
- *(c)* Is a tube with a mirror at each end a help? How often would the light have to go to and fro in 1 m for *(a)*?
:::

::: exercise exr:jmp-the-odd-twin {level=2 kind=context}
In the molecule $\ce{HD}$ one of the two hydrogen atoms has a neutron more. It takes turning light, but weakly. $\ce{H2}$ and $\ce{D2}$ do not do this at all.

- *(a)* The two nuclei of HD have the same charge. Why would you expect no dipole at first?
- *(b)* Which atom moves farther when the bond shakes? What does this do to left and right?
- *(c)* Which condition of the rule of parity is hurt?
- *(d)* Guess: is the dipole of HD nearer to 1 D or to a thousandth of a debye? Give your reason.
:::

::: exercise exr:jmp-from-drawing-to-integral {level=2 kind=derivation views=true}
A cloud sloshes in a box. It is an equal mixture of two states. At the start most of it is on the left, and after 1.10 fs most of it is on the right.

- *(a)* Draw what an electric field from the left to the right would do with it at the two moments.
- *(b)* What is the frequency of the light that this cloud takes or gives? What is its energy in eV?
- *(c)* Write the integral that says how far it sloshes. Which of its three factors comes from the light?
- *(d)* The box is 1 nm long. Which two states with neighbouring numbers can they be? Use $E_1$ = 0.376 eV.
:::

## An evening with a problem

::: exercise exr:jmp-rule-of-the-spring {level=3 kind=derivation}
Find the rule of the spring with nothing but the bell. The lowest states are, without the factors in front, $\psi_0 = \mathrm{e}^{-q^2/2}$, $\psi_1 = q\,\mathrm{e}^{-q^2/2}$ and $\psi_2 = (2q^2 - 1)\,\mathrm{e}^{-q^2/2}$.

- *(a)* Write $q\psi_0$ and $q\psi_1$ as sums of these functions.
- *(b)* Which transition dipoles from states 0 and 1 follow, when the dipole is $\mu_0 + \mu'q$?
- *(c)* Now let the dipole be $\mu_0 + \mu'q + \mu''q^2$, a bent line. Which new door opens from state 0?
- *(d)* A second bond has a straight dipole but a crooked spring. Can you see from the area of the band of two steps which of the two you have?
:::

::: exercise exr:jmp-box-in-a-field {level=3 kind=estimation}
An electric field $\mathcal E$ along the box makes one wall higher than the other. The energy gets the part $e\mathcal E x$.

- *(a)* Why is parity no help any more?
- *(b)* A small part of each neighbour comes into each state. The part of state $k$ in state $j$ is roughly $e\mathcal E x_{kj}/(E_j - E_k)$. Which states come into state 1, and which into state 3? Take only the largest part for each.
- *(c)* Estimate the transition dipole from 1 to 3 for $e\mathcal EL = 0.1\,E_1$. Look at the signs with care.
- *(d)* The field is twice as strong. What does the line do?
:::

::: exercise exr:jmp-allowed-and-absent {level=3 kind=data}
A line is allowed by all rules, and nobody sees it. Find as many reasons as you can, and give for each a number or an example from this volume. Use at least these hints.

- *(a)* The transition dipole can be small without being zero. How weak is 1 to 4 in the box?
- *(b)* The state from which the line starts must have molecules in it. How many molecules of carbon monoxide are in $v = 1$ at 298 K? The step is 2143 cm⁻¹, and $kT$ is 207 cm⁻¹.
- *(c)* The way up and the light that is called down can cancel. When?
- *(d)* What does the instrument have to do with it?
:::
