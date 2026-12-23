---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up. You may use $\hbar^2/2m_\mathrm{e} = 0.0381$ eV nm², 0.376 eV for level 1 of a box of 1 nm, and $h = 4.136$ eV fs all the time.

## First steps

::: exercise exr:ope-tent {level=1 kind=computation}
A box of 1 nm holds an electron with the function of a tent: $\psi = Bx$ up to the middle, and the mirror image after it.

- *(a)* What is the average place? No calculation is allowed.
- *(b)* Find $B$, so that the function is normalized. How high is $\psi^2$ in the middle?
- *(c)* What is the chance to find the electron between 0.45 and 0.55 nm? Compare it with level 1 in @ex:ope-average-of-two.
:::

::: exercise exr:ope-own-or-not {level=1 kind=computation}
Send each function through the operator $\mathrm{d}^2/\mathrm{d}x^2$: $\sin 3x$, $\mathrm{e}^{2x}$, $x^3$, and $\cos x + \sin x$.

- *(a)* Which are eigenfunctions, and with which eigenvalues?
- *(b)* Which of them are eigenfunctions of $\mathrm{d}/\mathrm{d}x$, too?
- *(c)* Is $\sin 3x + \sin x$ an eigenfunction of the first operator? Both parts are.
:::

::: exercise exr:ope-read-the-list {level=1 kind=computation}
In 500 boxes of 1 nm, all prepared in the same way, the energy was measured. The list has 0.376 eV 45 times, 1.504 eV 180 times and 3.384 eV 275 times. The numbers are invented.

- *(a)* Find $\lvert c_1\rvert$, $\lvert c_2\rvert$ and $\lvert c_3\rvert$.
- *(b)* What is the mean of the list? How many of the electrons had this energy?
- *(c)* A friend repeats it with 500 new boxes and finds level 2 only 171 times. Is one of you wrong?
:::

::: exercise exr:ope-which-cloud-moves {level=1 kind=context}
In which of these states does the cloud move? Decide without a calculation.

- *(a)* Level 3 of a box.
- *(b)* Level 3 of a box, multiplied by i.
- *(c)* Levels 2 and 3 of a box, added.
- *(d)* On a ring, the states $j = 1$ and $j = -1$, added.
- *(e)* On a ring, the states $j = 0$ and $j = 1$, added.
:::

## Two ideas at once

::: exercise exr:ope-bell {level=2 kind=derivation}
The bell curve $\psi = C\,\mathrm{e}^{-x^2/4s^2}$ has the square $C^2\,\mathrm{e}^{-x^2/2s^2}$. The area under $\mathrm{e}^{-x^2/2s^2}$ is $s\sqrt{2\pi}$.

- *(a)* Find $C^2$.
- *(b)* Show that $\Delta x = s$. Use the derivative of $x\,\mathrm{e}^{-x^2/2s^2}$.
- *(c)* Find $\Delta p$ from the area under $\psi'^2$, and the product of the two.
- *(d)* An electron is in a bell with $s = 0.1$ nm. How large is its average energy of motion?
:::

::: exercise exr:ope-real-momentum-zero {level=2 kind=derivation}
Let $\psi$ be a real function that is zero at both walls of a box.

- *(a)* Show that $\langle p\rangle = 0$. Which function has the derivative $2\psi\psi'$?
- *(b)* Now let $\psi = f(x)\,\mathrm{e}^{\mathrm{i}kx}$ with a real function $f$. What is $\langle p\rangle$?
- *(c)* A friend concludes from (a): "So the electron in a box is at rest." Give two numbers of level 1 that say no.
:::

::: exercise exr:ope-swing-of-other-boxes {level=2 kind=computation}
*Before you compute.* A box gets twice as long. Does the swing of levels 1 and 2 take twice as long, four times as long, or a half? Write it down first.

- *(a)* Compute the time of the swing for a box of 2 nm.
- *(b)* Which length has a box whose swing takes 100 fs?
- *(c)* In hydrogen the first step is 10.2 eV. How long is the swing of the two states? How many of them fit into one swing of your box from (a)?
:::

::: exercise exr:ope-slope-squared {level=2 kind=computation views=true}
There is a second way to the energy of motion. For functions that are zero at the walls
$$ \langle T\rangle = \frac{\hbar^2}{2m_\mathrm{e}}\int \psi'^2\,\mathrm{d}x. $$

- *(a)* Derive it from @eq:ope-average. Step 2 in the proof of @thm:ope-uncertainty helps.
- *(b)* Draw three things one under the other for the tent of @exr:ope-tent: the function, its slope, and the square of its slope. Mark the area that is the energy.
- *(c)* Compute $\langle T\rangle$ for the tent and compare it with level 1 and with the parabola.
- *(d)* The tent has no bend, except at one point. What goes wrong with the first way?
:::

::: exercise exr:ope-three-slits {level=2 kind=data}
@fig:ope-problem-screens shows two screens, each with 2000 dots. One had two open slits and the other one three. The distance between neighbouring slits is the same. A program drew the dots.

- *(a)* Each slit sends one hand to each place of the screen, all equally long. In the middle all hands point the same way. How large is the chance there with one, two and three slits, in units of one slit?
- *(b)* With three slits, neighbouring hands differ by the angle $\delta$. At which angles do the three cancel? How large is the square at $\delta = 180°$?
- *(c)* Which screen is which?
- *(d)* The first ten dots of both screens are printed under them. Could you tell the screens apart with those?
:::

::: figure fig:ope-problem-screens {fig=q1-03-problem-screens width=0.95}
For @exr:ope-three-slits. Two screens with 2000 computed dots each, their histograms, and the first ten dots of each.
:::

::: exercise exr:ope-turn-and-mirror {level=2 kind=context}
Put a square of paper on the table and write the letter F on it. A quarter turn against the clock is $R$, and the mirror that exchanges up and down is $M$.

- *(a)* Draw the F after $R$ and then $M$. Draw it after $M$ and then $R$. Are they the same?
- *(b)* Write both as matrices, as in F1, and compute $RM - MR$.
- *(c)* Name two turns that you may exchange.
- *(d)* What does a commutator that is zero tell about two quantities? Give one pair from @sec:ope-order.
:::

## An evening with a problem

::: exercise exr:ope-lowest-of-a-spring {level=3 kind=derivation}
A particle with the mass $m$ hangs on a spring. Its potential energy is $\tfrac12k_\mathrm{f}x^2$. A ball at rest in the middle has the energy zero. An electron, or an atom, cannot have it.

- *(a)* Write the average energy with $\langle x^2\rangle$ and $\langle p^2\rangle$. Why is it at least $\frac{(\Delta p)^2}{2m} + \tfrac12k_\mathrm{f}(\Delta x)^2$?
- *(b)* Use @eq:ope-uncertainty to get rid of $\Delta p$. For which $\Delta x$ is the result smallest?
- *(c)* Show that no state has less energy than $\tfrac12\hbar\sqrt{k_\mathrm{f}/m}$.
- *(d)* Is there a state that reaches this number? Which one?
- *(e)* Do the same for the box, with $\Delta x$ at most $L/2$. How near does it come to 0.376 eV for 1 nm?
:::

::: exercise exr:ope-given-average {level=3 kind=computation}
You want a state in a box of 1 nm with the average energy 1.00 eV.

- *(a)* Build it from levels 1 and 2. Find both chances and both shares.
- *(b)* Build it from levels 1 and 3.
- *(c)* Find the spread of the energy in both states. Which one is nearer to a sharp energy?
- *(d)* Is there a stationary state with 1.00 eV?
- *(e)* Show that no state in this box has an average energy below 0.376 eV.
:::

::: exercise exr:ope-back-at-the-start {level=3 kind=derivation views=true}
Put any function into a flat box and let it go. Its cloud will do wild things. But all energies of the box are whole multiples of $E_1$.

- *(a)* Show that the state is back at its start after $t_1 = h/E_1$. How long is that for 1 nm?
- *(b)* Where is the cloud after half of this time? Look at what the hands of the even and of the odd levels do. Compare $\psi_j(L - x)$ with $\psi_j(x)$.
- *(c)* Draw three things for an electron that starts as a narrow hill at $x = L/4$: the cloud at the start, after $t_1/2$ and after $t_1$. Beside each cloud draw the hands of levels 1, 2 and 3.
- *(d)* In a well with soft walls the energies have no such rule. What changes?
:::

::: exercise exr:ope-light-that-beats {level=3 kind=estimation}
A short flash puts many equal molecules into a sum of two states. The light that they send out goes up and down, and it fades (@fig:ope-problem-quantum-beat). The numbers are invented.

- *(a)* Read the time of one swing. How far apart are the two energies?
- *(b)* Each molecule has slightly other neighbours, so the energy difference is not the same for all. Suppose it varies by 1 %. After about how many swings are the molecules out of step?
- *(c)* A dye has a jump of 2.2 eV, and its band is about 0.2 eV wide. Treat the width as the variation. How long does the cloud of many dye molecules swing in step, in femtoseconds and in swings?
- *(d)* Does the swing of *one* molecule have to stop when the light no longer beats?
:::

::: figure fig:ope-problem-quantum-beat {fig=q1-03-problem-quantum-beat width=0.9}
For @exr:ope-light-that-beats. The brightness of an invented light after a short flash.
:::

::: exercise exr:ope-two-theories {level=3 kind=context}
Two friends watch the same film of dots. Ana says: "Before its dot the electron had no place." Ben says: "It had one all the time, and a wave guided it." This problem has no answer that all physicists accept.

- *(a)* Write down two facts of the film that both can explain.
- *(b)* Write down one simple theory that the film *does* rule out, and say with which observation.
- *(c)* What would Ben have to show so that Ana changes her mind? What would Ana have to show?
- *(d)* Is it a fault of a theory when it says nothing about a question that no experiment can decide? Write five sentences for or against.
:::
