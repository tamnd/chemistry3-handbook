---
title: The ladder of a spring
---

A small weight hangs on a rubber band. Somebody pulls it down a little and lets go. It swings up and down, a bit less each time, and after a minute it hangs still. Where did the motion go? Into the air and into the rubber, as heat. In the end nothing moves that you can see.

A bond swings too. Two atoms move away from each other and come back, some $10^{14}$ times in a second. But a bond in a cold molecule never comes to rest, and it does not take in energy in any amount that you like. Hydrogen chloride gas lets most infrared light through. One narrow part around 3.46 µm it takes in. @fig:vib-three-views-vibration has three views of this one fact.

::: figure fig:vib-three-views-vibration {fig=q1-04-three-views-vibration width=1}
Three views of one step. Left, light goes through a tube with hydrogen chloride, and one kind of infrared light is missing behind it. Middle, two atoms on a spring that swing wider than before. Right, one step up a ladder.
:::

## The bottom of each valley is a parabola {#sec:vib-parabola}

Two atoms that form a bond sit in a valley of energy (@sec:bon-two-numbers). The electrons make this valley. For the nuclei it is the ground that they move on.

Let $R$ be the distance of the two nuclei and $R_\mathrm{e}$ the distance at the lowest point. We need only how far they are away from it, so we write $x = R - R_\mathrm{e}$. Near its lowest point each smooth valley looks like a parabola (@fig:vib-spring-potential):
$$ V(x) = \tfrac12 k_\mathrm{f}\,x^2 . $$ {#eq:vib-spring}

The force is minus the slope of this curve, $-k_\mathrm{f}x$. It always points home, and twice as far out it is twice as strong. That is the law of a spring. The number $k_\mathrm{f}$ is the *force constant* of the bond, in newtons for each metre. A stiff bond has a narrow valley and a large $k_\mathrm{f}$.

::: figure fig:vib-spring-potential {fig=q1-04-spring-potential width=0.95}
The energy of a spring and its force. With a fixed energy a ball can go as far as the two turning points and no farther. There it has used up all its energy of motion.
:::

How stiff is a bond? For $\ce{HCl}$ you will find 516 N/m on the next pages. A steel spring with this number gets 1.9 cm longer when a bag of 1 kg hangs on it. So a bond is not stiff or soft in some strange atomic way. It is a spring such as you can buy in a shop. What is strange about it is the mass that hangs on it.

## Two atoms, one mass {#sec:vib-one-mass}

Both atoms move, and we have only one distance. Which mass belongs to it?

::: derivation der:vib-reduced-mass (Two atoms on a spring swing like one)
Atom 1 is at $x_1$ and atom 2 at $x_2$. The spring pulls them together with forces of the same size:
$$ m_1\frac{\mathrm{d}^2x_1}{\mathrm{d}t^2} = k_\mathrm{f}\,x, \qquad m_2\frac{\mathrm{d}^2x_2}{\mathrm{d}t^2} = -k_\mathrm{f}\,x, \qquad x = x_2 - x_1 - R_\mathrm{e}. $$
Divide each line by its mass and subtract the first from the second:
$$ \frac{\mathrm{d}^2x}{\mathrm{d}t^2} = -k_\mathrm{f}\left(\frac{1}{m_1} + \frac{1}{m_2}\right)x = -\frac{k_\mathrm{f}}{m_\mathrm{r}}\,x, \qquad m_\mathrm{r} = \frac{m_1m_2}{m_1 + m_2}. $$ {#eq:vib-reduced-mass}
This is the motion of one mass $m_\mathrm{r}$ on the same spring. It is a steady swing with
$$ \omega = \sqrt{\frac{k_\mathrm{f}}{m_\mathrm{r}}}. $$ {#eq:vib-omega}
:::

You met $m_\mathrm{r}$ in Chapter 1 for an electron and a nucleus. For two equal atoms it is half of one of them. For a light and a heavy atom it is close to the light one: in $\ce{HCl}$ it is 0.980 u, and the H atom has 1.008 u. The light atom does nearly all of the moving.

The number $\omega$ is the angular frequency, $2\pi$ times the number of swings in a second. In tables you find neither of them. There a vibration has a *wavenumber* $\tilde\nu$ in cm⁻¹, one over the wavelength of the light that swings as fast. You multiply it by $c$ to get the swings, and by $2\pi$ to get $\omega$. One mole of steps of 1 cm⁻¹ is worth 0.01196 kJ, and 8066 cm⁻¹ are 1 eV.

## A bell curve fits {#sec:vib-bell}

Now the wave equation of Chapter 2. We exchange the mass of the electron for $m_\mathrm{r}$, and we put in the parabola:
$$ -\frac{\hbar^2}{2m_\mathrm{r}}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + \tfrac12k_\mathrm{f}x^2\,\psi = E\,\psi . $$ {#eq:vib-equation}

The walls are soft and get higher and higher. In the middle $E$ is above $V$ and the function must bend toward the axis. Outside of the turning points it must bend away and sink to zero. The lowest function has no node. So we look for a single hill that runs out softly on both sides, and we know one from the errors of a measurement: the bell curve.

::: derivation der:vib-bell (The bell curve solves the equation)
Try $\psi_0 = \mathrm{e}^{-x^2/(2b^2)}$ with a length $b$ that we do not know yet. The first derivative brings out the factor $-x/b^2$. The second one gives
$$ \frac{\mathrm{d}^2\psi_0}{\mathrm{d}x^2} = \left(\frac{x^2}{b^4} - \frac{1}{b^2}\right)\psi_0 . $$ {#eq:vib-bend-of-bell}
Put this into @eq:vib-equation and divide by $\psi_0$:
$$ -\frac{\hbar^2}{2m_\mathrm{r}b^4}\,x^2 + \frac{\hbar^2}{2m_\mathrm{r}b^2} + \tfrac12k_\mathrm{f}x^2 = E . $$
The right side does not depend on $x$. So the two terms with $x^2$ must cancel, at each place. This fixes the length:
$$ b^4 = \frac{\hbar^2}{m_\mathrm{r}k_\mathrm{f}}, \qquad b = \sqrt{\frac{\hbar}{m_\mathrm{r}\omega}} . $$ {#eq:vib-length}
What is left is the energy:
$$ E_0 = \frac{\hbar^2}{2m_\mathrm{r}b^2} = \tfrac12\hbar\omega . $$ {#eq:vib-lowest}
:::

Look at what happened in the second line. The bend of a bell curve has a parabola in it, with the wrong sign, and the spring brings the same parabola with the right sign. The two are made for each other (@fig:vib-bell-fits-the-equation).

::: figure fig:vib-bell-fits-the-equation {fig=q1-04-bell-fits-the-equation width=1}
The energy of motion that the bend gives, for each height of the function, and the parabola of the spring. One falls as fast as the other one rises, so the sum is the same number everywhere. This number is the energy.
:::

The length $b$ has a meaning that you can see. A ball with the energy $\tfrac12\hbar\omega$ would turn back where $\tfrac12k_\mathrm{f}x^2 = \tfrac12\hbar\omega$, and that is at $x = b$. The wave does not stop there. In 16 of 100 measurements the bond is longer or shorter than the ball would allow.

## A machine that climbs {#sec:vib-climb}

One level is found. Must we guess again for each of the others? No. A short trick turns each solution into the next one.

Measure lengths in units of $b$, so $q = x/b$, and energies in units of $\hbar\omega$, so $\epsilon = E/(\hbar\omega)$. Then @eq:vib-equation gets rid of all its constants, and you can solve it for the bend:
$$ \frac{\mathrm{d}^2\psi}{\mathrm{d}q^2} = (q^2 - 2\epsilon)\,\psi . $$ {#eq:vib-plain}

::: derivation der:vib-ladder (From one level to the next)
Let $\psi$ solve @eq:vib-plain with the number $\epsilon$. Build a new function from it, $\phi = q\psi - \psi'$, where the dash is the slope. Its slope of the slope is
$$ \phi'' = 2\psi' + q\psi'' - \psi''' . $$
@eq:vib-plain gives $\psi''$, and its slope gives $\psi''' = 2q\psi + (q^2 - 2\epsilon)\psi'$. Put both in and sort:
$$ \phi'' = (q^2 - 2\epsilon)(q\psi - \psi') - 2(q\psi - \psi') = \bigl(q^2 - 2(\epsilon + 1)\bigr)\phi . $$
So $\phi$ solves the same equation with $\epsilon + 1$. It is the next level, one step of $\hbar\omega$ higher.

With the other sign, $\phi = q\psi + \psi'$, the same lines give $\epsilon - 1$. This machine climbs down. It cannot climb down for ever, because an energy below the bottom of the valley is not possible. So at some level it must give zero: $q\psi + \psi' = 0$. Only one function has this property, the bell curve, and it has $\epsilon = \tfrac12$. Each ladder ends on this rung, so there is one ladder and no level between its rungs.
:::

::: law law:vib-ladder (The levels of a spring) {evidence=lab:vib-co-and-its-lines lean="none: the derivation is in the text, with a trick that needs only derivatives"}
A particle of mass $m_\mathrm{r}$ on a spring with the force constant $k_\mathrm{f}$ has the levels
$$ E_v = \hbar\omega\left(v + \tfrac12\right), \qquad v = 0, 1, 2, \ldots, \qquad \omega = \sqrt{\frac{k_\mathrm{f}}{m_\mathrm{r}}} . $$ {#eq:vib-ladder}
All steps are equal, and the lowest level lies half a step above the bottom.
:::

This model is the **harmonic oscillator**. It is one of the few problems of this volume with an exact answer in one line. A flat box has steps that grow, and an atom has steps that shrink. The spring lies between the two, and its steps are all the same.

Start the machine with the bell and let it run. The first turn gives $2q\,\mathrm{e}^{-q^2/2}$, the second $(4q^2 - 2)\,\mathrm{e}^{-q^2/2}$. Each turn adds one node, as in the box (@fig:vib-functions-of-the-ladder).

::: figure fig:vib-functions-of-the-ladder {fig=q1-04-functions-of-the-ladder width=0.95}
The first four functions of a spring, each one drawn on the line of its energy. The number $v$ counts the nodes. Outside of the parabola each function sinks to zero.
:::

::: example ex:vib-spring-of-hcl (The spring in hydrogen chloride)
$\ce{HCl}$ with chlorine-35 takes in light at 2886 cm⁻¹ and goes from $v = 0$ to $v = 1$ [@huberherzberg2026]. The step of a spring is $\hbar\omega$, so
$$ \omega = 2\pi \times \const[5]{c} \times \qty{2.886e5}{1/m} = \qty{5.436e14}{1/s}. $$
The mass is $m_\mathrm{r} = 0.9796$ u, or $\qty{1.6267e-27}{kg}$. This gives
$$ k_\mathrm{f} = m_\mathrm{r}\,\omega^2 = \qty{1.6267e-27}{kg} \times (\qty{5.436e14}{1/s})^2 = \qty{481}{N/m}. $$
Hold on to this number for a while. In @sec:vib-second-line a second line of the same gas raises it to 516 N/m, because a bond is not a perfect spring.
:::

## Two rules for the size of a step {#sec:vib-stiff-and-heavy}

The step depends on two things only (@fig:vib-stiff-and-heavy). A stiffer spring makes it larger, and a heavier mass makes it smaller, both with a root. Four times as stiff gives twice the step. Four times as heavy gives half of it. That is why hydrogen has the highest lines of all: nothing is lighter. And it is why the three pairs of $\ce{N2}$ give a line near 2330 cm⁻¹, though N is fourteen times as heavy as H. Its spring is 2,295 N/m, the stiffest in our table.

::: figure fig:vib-stiff-and-heavy {fig=q1-04-stiff-and-heavy width=1}
One ladder and what becomes of it. A spring that is four times as stiff doubles each step, and a mass that is four times as large halves it.
:::

## Where is the ball? {#sec:vib-ball-and-cloud}

A ball on a spring is fast in the middle and slow at the ends. Take a photograph at a random moment, and you will most often find it near a turning point. The lowest cloud is the opposite. It is thickest in the *middle* (@fig:vib-ball-against-cloud).

::: figure fig:vib-ball-against-cloud {fig=q1-04-ball-against-cloud width=0.95}
Where a photograph finds the ball, and where the lowest state finds the bond. The ball stays longest at the turning points. The cloud is thickest where the ball is fastest.
:::

So is the picture of the ball wrong? It is, for the lowest level. Climb the ladder and it gets better. In @fig:vib-climb-the-ladder the cloud of level 12 has a row of hills, and the outer ones are the highest. Average over the small hills, and you have the curve of the ball. The classical spring that you know from the rubber band is the upper end of the same ladder. A weight of 100 g that swings by 2 cm sits near the rung number $10^{30}$ and does not notice the steps.

::: figure fig:vib-climb-the-ladder {fig=q1-04-climb-the-ladder interactive=climb-the-ladder width=1}
The cloud of four levels, and in grey the curve of a ball with the same energy. The higher the level, the more the cloud looks like the ball. In the web edition you can climb to level 30 and average over the small hills.
:::

::: check chk:vib-ladder
1. A bond has its first line at 1,600 cm⁻¹. Where is its lowest level above the bottom of the valley, in cm⁻¹, if the bond is a perfect spring?
2. Which of the three ladders in @fig:vib-check-ladder belongs to the stiffest spring, if all three have the same mass?
3. What does the machine $q\psi + \psi'$ make of the bell curve?
:::

::: figure fig:vib-check-ladder {fig=q1-04-check-ladder width=0.95}
For the second question. Three valleys and their ladders. The numbers are taken off.
:::
