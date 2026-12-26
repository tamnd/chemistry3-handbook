---
title: Molecules that turn
---

A molecule in a gas does one more thing. It turns, like a stick that somebody has thrown. For the moment we forget the shaking and take the molecule as a stick with a fixed length $R$. This model is the **rigid rotor**.

Its two atoms turn around their common centre. As with the spring, this is the motion of one mass $m_\mathrm{r}$ on a circle or a ball with the radius $R$. What counts for a turning body is the *moment of inertia*
$$ I = m_\mathrm{r}R^2 . $$ {#eq:vib-inertia}
For turning it plays the part of the mass. A long molecule is hard to turn, and a heavy one too, but the length counts twice.

## First on a ring {#sec:vib-ring}

Let the molecule turn in one plane only. Then its direction is one angle, and the wave runs around a ring. Chapter 2 solved this. After one turn the wave must meet itself, so a whole number of waves fits on the ring, and the energies go with the square of this number.

Write it for turning. The ring has the length $2\pi R$, and with $M$ waves on it the momentum is $h/\lambda = M\hbar/R$. The momentum times the radius is the **angular momentum**:
$$ L_z = M\hbar, \qquad E = \frac{L_z^2}{2I} = \frac{M^2\hbar^2}{2I}, \qquad M = 0, \pm1, \pm2, \ldots $$ {#eq:vib-ring}
The sign of $M$ says in which direction the molecule turns. The index $z$ stands for the axis that sticks out of the ring.

So angular momentum comes in whole packets of $\hbar$. Notice what is missing. The lowest level, $M = 0$, has *no* energy. Does this break the rule that nothing can be at rest? No. In this state each direction is equally likely. The direction is not sharp at all, so nothing is owed for it. A bond in its valley is held near one place and must pay. A free molecule is not held, and it pays nothing.

## Then on a ball {#sec:vib-sphere}

A real molecule can turn in all directions of space. Its direction is a point on a ball, and the wave lies on the whole surface. It must meet itself on each way around (@fig:vib-ring-to-sphere).

::: figure fig:vib-ring-to-sphere {fig=q1-04-ring-to-sphere width=1}
On a ring the wave must close after one turn. On a ball it must close on each great circle. Blue is plus and orange is minus. The ring has two waves on it, and the ball shows one of the functions with $J = 2$.
:::

Which functions can do this? We could guess with angles. There is a neater way, and it needs only $x$, $y$ and $z$.

::: derivation der:vib-sphere (Which waves fit on a ball)
Take a function that is built from $x$, $y$ and $z$, with $J$ letters in each term, such as $z$ or $xy$ or $x^2 - y^2$. Go away from the centre in a fixed direction. Then the function grows as $r^J$. So it is $r^J$ times a function $Y$ of the direction only. This $Y$ lies on the ball, and it closes by itself.

The total bend in space, $\frac{\partial^2}{\partial x^2} + \frac{\partial^2}{\partial y^2} + \frac{\partial^2}{\partial z^2}$, has a part along $r$ and a part on the ball. Along $r$ it is $\frac{\partial^2}{\partial r^2} + \frac2r\frac{\partial}{\partial r}$, and it makes from $r^J$
$$ \bigl(J(J-1) + 2J\bigr)\,r^{J-2} = J(J+1)\,r^{J-2} . $$
Now choose the functions whose total bend is zero. Then the bend on a ball of radius $r$ must be the opposite, $-J(J+1)/r^2$ times the function. On the ball of radius $R$ the energy of motion is $-\hbar^2/(2m_\mathrm{r})$ times the bend:
$$ E_J = \frac{\hbar^2}{2m_\mathrm{r}R^2}\,J(J+1) = \frac{\hbar^2}{2I}\,J(J+1) . $$ {#eq:vib-rotor}

*How many are there?* With $J$ letters you can write $\tfrac12(J+1)(J+2)$ different terms. The total bend turns them into terms with $J - 2$ letters, and of these there are $\tfrac12(J-1)J$. Each one must be zero, so that many conditions fall away. What is left is
$$ \tfrac12(J+1)(J+2) - \tfrac12(J-1)J = 2J + 1 . $$
:::

Try it for small $J$. For $J = 0$ there is one function, a constant. For $J = 1$ there are three, $x$, $y$ and $z$. For $J = 2$ you can write six terms, $x^2$, $y^2$, $z^2$, $xy$, $yz$ and $zx$. The sum $x^2 + y^2 + z^2$ has the bend 6 and not zero, so five are left: $xy$, $yz$, $zx$, $x^2 - y^2$ and $3z^2 - r^2$. If these five remind you of the d orbitals of P1, you are right. They are the same functions, and Chapter 5 takes them up again.

::: law law:vib-rotor (The levels of a turning molecule) {evidence=lab:vib-co-and-its-lines lean="none: the derivation is in the text"}
A rigid molecule of two atoms with the moment of inertia $I$ has the levels
$$ E_J = \frac{\hbar^2}{2I}\,J(J+1), \qquad J = 0, 1, 2, \ldots $$ {#eq:vib-rotor-levels}
Each level has $2J + 1$ states, with $M = -J, \ldots, +J$.
:::

The levels are 0, 2, 6, 12, 20 and so on, times one constant (@fig:vib-levels-of-a-rotor). The steps between them are 2, 4, 6, 8. They grow by the same amount each time. Keep this in mind for the spectrum.

::: figure fig:vib-levels-of-a-rotor {fig=q1-04-levels-of-a-rotor width=0.95}
The levels of a turning molecule, in units of $\hbar^2/(2I)$. Each short line is one state. The steps grow, and so does the number of states.
:::

## An arrow that never points straight up {#sec:vib-arrow}

Compare the ball with the ring. On the ring the energy is $L_z^2/(2I)$. On the ball it must be $L^2/(2I)$, with the whole angular momentum. So the energies tell us its length.

::: law law:vib-angular-momentum (Length and part of the angular momentum) {evidence=lab:vib-co-and-its-lines lean="none: the derivation is in the text"}
In a state with the numbers $J$ and $M$ the angular momentum has the length
$$ L = \hbar\sqrt{J(J+1)}, $$ {#eq:vib-length-of-l}
and its part along one chosen axis is $M\hbar$, with $M$ from $-J$ to $J$.
:::

This is strange. The largest part along the axis is $J\hbar$, and the length is a little more than that. So the arrow can never lie on the axis (@fig:vib-arrow-on-a-cone). For $J = 1$ the length is $1.41\hbar$ and the best part is $1\hbar$. The arrow stands off by 45° at least.

::: figure fig:vib-arrow-on-a-cone {fig=q1-04-arrow-on-a-cone width=1}
The states with $J = 2$. The arrow has the length $2.45\hbar$, and its part along the axis is one of five numbers. The cone means: this part is fixed, and the other two parts are not sharp.
:::

Why not? If the arrow stood exactly on the axis, its two other parts would be zero, and sharp. The molecule would turn in one exact plane. Its atoms would have a sharp place, in the plane, and a sharp momentum out of the plane, zero. Chapter 3 forbids this pair.

A second way to the length shows that the odd number $J(J + 1)$ is no accident. No direction of space is better than another one. So the average of $L_z^2$ over the $2J + 1$ states of a level is one third of $L^2$. For $J = 1$ the numbers $M^2$ are 1, 0 and 1, with the average 2/3. Three times this is 2, and that is $1 \times 2$. For $J = 2$ the average of 4, 1, 0, 1, 4 is 2, and three times 2 is 6, or $2 \times 3$. It fits for each $J$.

In @fig:vib-turn-the-ball you can see the functions themselves for some $J$ and $M$. The number $J$ counts all the lines where the function is zero. Of these, $M$ lines run through the poles, and the others go around like circles of latitude.

::: figure fig:vib-turn-the-ball {fig=q1-04-turn-the-ball interactive=turn-the-ball width=1}
Functions on the ball for $J$ = 1, 2 and 3. Blue is plus, orange is minus, and the strength of the colour is the height of the function. For $M$ other than zero the real form with the cosine is drawn. In the web edition you can choose $J$ and $M$ and turn the ball.
:::

## How fast does carbon monoxide turn? {#sec:vib-co-turns}

::: example ex:vib-co-levels (The first levels of CO)
The bond of $\ce{CO}$ is 113 pm long, and $m_\mathrm{r}$ is 6.856 u, or $\qty{1.1385e-26}{kg}$. So
$$ I = \qty{1.1385e-26}{kg} \times (\qty{1.13e-10}{m})^2 = \qty{1.454e-46}{kg.m^2}. $$
The constant in front of the levels is
$$ \frac{\hbar^2}{2I} = \frac{(\qty{1.0546e-34}{J.s})^2}{2 \times \qty{1.454e-46}{kg.m^2}} = \qty{3.82e-23}{J}. $$
That is 1.92 cm⁻¹, or 0.023 kJ/mol. The first levels lie at 0, 3.8, 11.5 and 23.1 cm⁻¹. The first step of the shaking is 2,143 cm⁻¹, some 550 times the first step of the turning.
:::

A warm room has 207 cm⁻¹ to share. For the shaking of $\ce{CO}$ this is next to nothing, and for the turning it is plenty. So in warm air nearly each bond is in its lowest state, and the molecules turn in many different states at the same time.

## Why seven? {#sec:vib-why-seven}

How do the molecules share the levels? Two things pull in opposite directions. The chance of *one* state falls with its energy, as $\mathrm{e}^{-E/(k_\mathrm{B}T)}$. The number of states *grows* as $2J + 1$. The product has a hill (@fig:vib-why-j-of-seven).

::: figure fig:vib-why-j-of-seven {fig=q1-04-why-j-of-seven width=1}
Carbon monoxide at 25 °C. Left, the number of states of each level. Middle, the chance of one state. Right, the share of the molecules in each level, the product of the two. The hill is at $J = 7$.
:::

::: example ex:vib-most-frequent-turn (The most frequent turn of CO)
Treat $J$ as a number that can take any value and look for the top of the hill. In @exr:vib-hill you find that it lies at
$$ J_\mathrm{max} = \sqrt{\frac{k_\mathrm{B}T}{2\,\hbar^2/(2I)}} - \frac12 = \sqrt{\frac{\qty{207.2}{}}{2 \times \qty{1.9225}{}}} - \frac12 = \qty{6.84}{} . $$
So $J = 7$ is the most frequent level. It has 8.3 % of the molecules, a little more than $J = 6$ with 8.1 % and $J = 8$ with 8.1 %. It is the first among many and not a majority.
:::

A cold gas has its hill at a small $J$, and a hot gas has a wide hill far out (@fig:vib-warm-the-molecules). So the pattern of the lines is a thermometer. Astronomers use it to read the temperature of gas clouds that nobody will ever visit.

::: figure fig:vib-warm-the-molecules {fig=q1-04-warm-the-molecules interactive=warm-the-molecules width=1}
The shares of the levels of $\ce{CO}$ at 10, 100, 298 and 1,000 K. The hill moves out as the root of the temperature, and it gets lower, because more levels share the molecules. In the web edition you can choose the temperature.
:::

::: remark
*Two equal nuclei.* For $\ce{H2}$, $\ce{N2}$ and $\ce{O2}$ there is one more rule. The two nuclei are the same, and exchanging them must not make a new state. This takes out some combinations of turn and nuclear spin. The levels stay where they are, but the shares of even and odd $J$ change. We use $\ce{CO}$ here, where the two ends are different.
:::

::: check chk:vib-turn
1. How many states does the level $J = 4$ have? How far is it from the level $J = 3$, in units of $\hbar^2/(2I)$?
2. In @fig:vib-check-rotor two ladders belong to $\ce{HCl}$ and to $\ce{I2}$. Which is which?
3. A molecule is in the state $J = 3$, $M = 3$. What is the angle between the arrow and the axis, at least roughly?
4. Two molecules have the same mass, and one bond is twice as long. How do their first steps compare?
:::

::: figure fig:vib-check-rotor {fig=q1-04-check-rotor width=0.9}
For the second question. The levels of two molecules on the same scale of energy.
:::
