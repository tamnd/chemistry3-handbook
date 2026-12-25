---
title: From a string to an equation
---

In P1 an electron in a box was a wave with a *length*. The length gave the speed, and the speed gave the energy. This works in a box with a flat floor. It does not work in an atom.

Go toward a nucleus. The pull gets stronger, so the electron has more energy of motion there, and its wave must be shorter. But a wave that gets shorter from place to place has no length that you could measure from hill to hill. So the length is the wrong question. We need something about a wave that you can read *at one place*.

## The bend at one place {#sec:box-bend}

Look at the string of a guitar in the middle of its swing (@fig:box-string-to-equation). One belly is a long and lazy curve. Three bellies in the same string turn much more sharply. The more half waves you press between the ends, the more the string must bend.

::: figure fig:box-string-to-equation {fig=q1-02-string-to-equation width=1}
The same two ends, one half wave and three. The circles show how sharply the string turns at a hill. Three times as many half waves give a circle with one ninth of the radius.
:::

The bend has a number. It is the second derivative, the change of the slope (@eq:slo-second in F1). At a hill it is negative, in a valley it is positive, and where the curve is straight it is zero (@fig:box-curvature-by-finger).

::: figure fig:box-curvature-by-finger {fig=q1-02-curvature-by-finger width=0.9}
A curve and the circles that fit it at three places. On a hill the bend is negative, in a valley it is positive. Between them the curve is straight for a moment, and the bend is zero.
:::

Now take a sine with the wavelength $\lambda$ and compute its bend. Each derivative brings out a factor $2\pi/\lambda$, and two derivatives turn the sine into minus the sine:
$$ \psi = A\sin\frac{2\pi x}{\lambda}, \qquad \frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = -\left(\frac{2\pi}{\lambda}\right)^2 \psi . $$ {#eq:box-bend-of-sine}

Read this slowly, because it is the whole trick. The bend itself changes along the wave. It is large at the hills and zero at the nodes. But the bend *divided by the height* is the same at each place, and it is $-(2\pi/\lambda)^2$. So you do not have to walk from hill to hill. Stand anywhere on the wave, measure its height and its bend, and you know its length.

Try it with numbers. A wave of 2 nm has a hill of height 1. Its bend there is $-(2\pi/2)^2 = -9.87$ for each square nanometre. Halfway down, where the height is 0.5, the bend is $-4.93$. A wave of 1 nm bends four times as much.

## The bend is the energy of motion {#sec:box-bend-is-energy}

The rest is bookkeeping. By de Broglie, $m_\mathrm{e}v = h/\lambda$ (@eq:orb-de-broglie in P1). So the energy of motion is
$$ \tfrac12 m_\mathrm{e}v^2 = \frac{h^2}{2m_\mathrm{e}\lambda^2} = \frac{\hbar^2}{2m_\mathrm{e}}\left(\frac{2\pi}{\lambda}\right)^2, \qquad \hbar = \frac{h}{2\pi}. $$ {#eq:box-motion}

The letter $\hbar$ is read "h bar". It saves us from writing $2\pi$ all day. Put @eq:box-bend-of-sine into this, and the wavelength is gone:
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = (\text{energy of motion}) \times \psi . $$

*What bends more, for its height, has more energy of motion.* That is all. The factor in front only turns a bend into electronvolts.

::: example ex:box-bend-constant (The factor in front)
For an electron
$$ \frac{\hbar^2}{2m_\mathrm{e}} = \frac{\const[6]{h}^2}{8\pi^2 \times \const[6]{m_e}} = \qty{0.0381}{eV.nm^2}. $$
A wave of 2 nm has the bend $-9.87$ for each nm² and each unit of its height. So it has $0.0381 \times 9.87 = 0.376$ eV. This is the lowest level of a room of 1 nm, as in @ex:orb-one-nanometre of P1.
:::

Now comes the step that is more than bookkeeping. The electron has a fixed total energy $E$. At the place $x$ it has the potential energy $V(x)$. What is left for the motion is $E - V(x)$, and this changes from place to place. We *demand* that the wave has at each place the bend that belongs to this rest.

::: law law:box-wave-equation (The wave equation of an electron on a line) {evidence=lab:box-the-dyes-of-kuhn lean="none: a law of nature, tested by its results"}
An electron with the total energy $E$ and the potential energy $V(x)$ has a wave function $\psi(x)$ with
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} + V(x)\,\psi = E\,\psi . $$ {#eq:box-wave-equation}
The function has no jump. It has no kink where $V$ is finite.
:::

This is the **Schrödinger equation** for one electron and one direction, for states whose energy is fixed. Erwin Schrödinger published it in 1926 [@schrodinger1926]. We have not derived it. We built it from a string and from one formula of de Broglie, and then we stretched it to places where neither of the two had been. Nobody can prove such a step on paper. It earns its place by what comes out: the levels of hydrogen in Chapter 5, the bond in Chapter 10, and in this chapter four colours.

@fig:box-equation-as-a-sentence has the equation with its words. In Chapter 3 the three terms get names of their own, and time comes in.

::: figure fig:box-equation-as-a-sentence {fig=q1-02-equation-as-a-sentence width=1}
The equation, read from left to right. The bend pays for the motion, the potential energy is the place, and the sum is the same number everywhere.
:::

For a pencil another form is better. Solve for the bend, and put in the number of @ex:box-bend-constant. Its inverse is 26.25, so with energies in eV and lengths in nm
$$ \frac{\mathrm{d}^2\psi}{\mathrm{d}x^2} = -\qty{26.25}{}\,(E - V)\,\psi . $$ {#eq:box-pencil-form}

The equation tells the curve at each place how to turn, and nothing else. Give it a height, a slope and an energy, and it draws the rest.

## Fast here, slow there {#sec:box-step}

Let the potential energy have a step. Left of the step it is zero, and right of it 2 eV. An electron comes with 3 eV in all. On the left it has 3 eV for the motion, and on the right only 1 eV. Its energy $E$ did not change at the step. Its bend did.

With @eq:box-motion the wave has 0.708 nm on the left and 1.23 nm on the right (@fig:box-flat-high-low-potential). The two parts must fit together at the step without a jump and without a kink. So the longer wave is also the *higher* one. This makes sense. Where the electron is slow, it is found more often. You find a slow walker more often in the slow part of the way, too.

::: figure fig:box-flat-high-low-potential {fig=q1-02-flat-high-low-potential width=0.9}
One electron with 3 eV over a step of 2 eV. Where more energy is left for the motion, the wave is short and low. The line of $E$ is flat, because the total energy is the same on both sides. Computed.
:::

## Not enough energy {#sec:box-bend-away}

Now lower the total energy to 1 eV. On the right it is less than $V$. A ball would turn back at the step. The equation does not turn back. It only changes a sign.

When $E$ is larger than $V$, the bend has the opposite sign of $\psi$. Above the axis the curve turns down, below the axis it turns up. So it comes back to the axis each time, crosses it, and comes back again. That is a wave.

When $E$ is smaller than $V$, the bend has the *same* sign as $\psi$. Above the axis the curve turns up, below the axis it turns down. It turns away from the axis (@fig:box-bend-toward-the-axis). Such a curve never swings. It runs away, or, with exactly the right slope, it sinks to the axis and lies down on it. Remember this picture. It decides in @sec:soft-walls-and-a-pencil which energies are allowed.

::: figure fig:box-bend-toward-the-axis {fig=q1-02-bend-toward-the-axis width=1}
Left, $E$ above $V$: the curve always turns back to the axis. Right, $E$ below $V$: the curve always turns away from it. One curve on the right starts with the slope that lets it sink to zero.
:::

::: remark
**Is the energy of motion negative there?** You could read $E - V$ as the energy of motion at the place $x$. Then it would be negative in the step, and nobody has ever seen that. The way out is in P1: an electron does not have a place and a speed at the same time (@sec:orb-cannot-lie-still). The *average* energy of motion is a number that you can measure, and it is always positive. What the equation speaks of at one place is a bend.
:::

::: check chk:box-equation
1. The bend of a function is $-3$ at a place where its height is 2. What is its bend at a place where the height is $-1$, if $V$ is the same there?
2. Two electrons fly over a flat floor, and one wave is half as long as the other. How do their energies compare?
3. In @fig:box-check-bending three pieces of a curve were cut out. The energy $E$ is above $V$ on the left of the step and below it on the right. Which pieces can come from the left side?
4. A curve lies above the axis and is a straight line for a long way. What do you know about $E$ and $V$ there?
:::

::: figure fig:box-check-bending {fig=q1-02-check-bending width=1}
For the third question. Three pieces of wave functions, with the axis.
:::
