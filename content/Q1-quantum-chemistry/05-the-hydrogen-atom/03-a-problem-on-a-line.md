---
title: A problem on a line
---

The direction is done. Now for the distance. We have an equation for $R(r)$, and it has an ugly term $\frac2rR'$ in it. One change of letters takes it away.

## The nucleus as a wall {#sec:hat-nucleus-as-a-wall}

Write $u(r) = r\,R(r)$. The slope of $u$ is $R + rR'$, and its bend is $2R' + rR''$. That is $r$ times $R'' + \frac2rR'$. So multiply @eq:hat-radial by $r$, and it becomes
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\,u'' + \left[-\frac{Ze^2}{4\pi\varepsilon_0\,r} + \frac{\hbar^2\,\ell(\ell+1)}{2m_\mathrm{e}r^2}\right]u = E\,u. $$ {#eq:hat-line}

Look at it. It is the wave equation of Chapter 2, one bend and one potential energy, on a line that starts at $r = 0$. There $u$ must be zero, because $u$ is $r$ times $R$, and $R$ has a finite height. So the nucleus acts as a hard wall for $u$. On the other side there is no wall at all. The potential energy comes up to zero slowly and never gets there.

In numbers, with eV and nm, the equation is
$$ \text{bend of } u = \qty{26.25}{}\,\bigl(V_\ell(r) - E\bigr)\,u, \qquad V_\ell(r) = -\frac{\qty{1.440}{}\,Z}{r} + \frac{\qty{0.0381}{}\,\ell(\ell+1)}{r^2}. $$ {#eq:hat-line-numbers}

The square of $u$ has a meaning, too. The chance of finding the electron between the distances $r$ and $r + \mathrm{d}r$ is $u^2\,\mathrm{d}r$. The factor $r^2$ in it is the room of the shell. So the area under $u^2$ must be one, as in the box.

## A wall that turning builds {#sec:hat-extra-wall}

For $\ell = 0$ there is only the pull. For $\ell = 1$ a second term comes in, and it goes *up* toward the nucleus. Near the centre $1/r^2$ beats $1/r$, however strong the pull is (@fig:hat-wall-from-turning).

::: figure fig:hat-wall-from-turning {fig=q1-05-wall-from-turning width=1}
The potential energy on the line, $V_\ell(r)$, for one proton. The pull is dashed, the energy of going around is dotted, and the full line is their sum. For $\ell = 1$ the bottom lies at 106 pm, for $\ell = 2$ at 318 pm.
:::

Compute one place. At 0.05 nm the pull is $-1.440/0.05 = -28.8$ eV. For $\ell = 1$ the second term is $0.0381 \times 2/0.0025 = 30.5$ eV. The sum is +1.7 eV, and an electron with a negative energy cannot be there as a ball. At 0.106 nm the sum is at its lowest, −6.8 eV.

What pushes the electron out? Nothing does. A skater who pulls in the arms turns faster and pays for it with energy, because the angular momentum stays. An electron with angular momentum would have to go around faster and faster on its way to the nucleus. This costs more than the pull gives back. That is the whole wall. And it is the reason why p and d electrons are hardly ever found near the nucleus, which decides much of the periodic table.

## Test the function of 1s {#sec:hat-test-one-s}

P1 told you that the lowest function of hydrogen is $\mathrm{e}^{-r/a_0}$ (@eq:orb-one-s). You had to believe it. Now you can check, and you can find $a_0$ at the same time.

::: derivation der:hat-one-s (The function of 1s and its energy) {lean="none: a function put into a differential equation"}
Take $\ell = 0$ and try $u = r\,\mathrm{e}^{-r/a}$ with a length $a$ that we do not know. Its slope is $\left(1 - \frac ra\right)\mathrm{e}^{-r/a}$, and its bend is
$$ u'' = \left(-\frac2a + \frac{r}{a^2}\right)\mathrm{e}^{-r/a} = \left(-\frac{2}{ar} + \frac{1}{a^2}\right)u. $$
Put this into @eq:hat-line and divide by $u$:
$$ \frac{\hbar^2}{m_\mathrm{e}a}\cdot\frac1r - \frac{\hbar^2}{2m_\mathrm{e}a^2} - \frac{Ze^2}{4\pi\varepsilon_0}\cdot\frac1r = E. $$ {#eq:hat-three-terms}
The right side is one number. So the left side must be the same at each distance. That can only be when the two terms with $1/r$ cancel:
$$ a = \frac{4\pi\varepsilon_0\hbar^2}{Z\,m_\mathrm{e}e^2} = \frac{a_0}{Z}. $$ {#eq:hat-bohr-radius}
What is left is the energy, $E = -\hbar^2/2m_\mathrm{e}a^2$.
:::

The length $a_0 = 4\pi\varepsilon_0\hbar^2/m_\mathrm{e}e^2$ is the **Bohr radius**. It is the only length that you can build from the pull of a proton, the mass of the electron and $\hbar$. So it had to come out.

::: example ex:hat-test-one-s (The three terms in numbers)
Take $Z = 1$. In eV and nm we have $\hbar^2/m_\mathrm{e} = 0.076200$ eV nm² and $e^2/4\pi\varepsilon_0 = 1.439964$ eV nm. So
$$ a_0 = \frac{\qty{0.076200}{}}{\qty{1.439964}{}} = \qty{0.052918}{nm}, \qquad E = -\frac{\qty{0.076200}{}}{2 \times \qty{0.052918}{}^2} = -\qty{13.606}{eV}. $$
Now check the sum of the three terms of @eq:hat-three-terms at some distances, in eV:

| $r$, pm | From the bend, $+1/r$ | From the bend, constant | Pull | Sum |
| ---: | ---: | ---: | ---: | ---: |
| 20 | 72.00 | −13.61 | −72.00 | −13.61 |
| 53 | 27.17 | −13.61 | −27.17 | −13.61 |
| 100 | 14.40 | −13.61 | −14.40 | −13.61 |
| 300 | 4.80 | −13.61 | −4.80 | −13.61 |

The first two columns together are the energy of motion at this place. Close to the nucleus the electron has plenty of it, and it pays for the depth of the pull, to the last digit, at each distance.
:::

::: figure fig:hat-fit-one-s {fig=q1-05-fit-one-s width=0.9}
The energy of motion and the pull for $\mathrm{e}^{-r/a_0}$, at each distance. Both run away toward the nucleus, and their sum is a flat line. For a wrong length $a$ the sum is not flat, and the function is no state.
:::

The number −13.606 eV is the price for taking the electron off, with the other sign. The measured price is 13.598 eV [@kramida2024]. We are 7 thousandths of an eV too high, and @sec:the-test-with-light finds out why.

## The pencil finds it, too {#sec:hat-pencil}

Did we have to know the function $\mathrm{e}^{-r/a_0}$ in advance? No. The rule of the pencil from Chapter 2 works on this line, too, and it needs no idea at all. Begin at the nucleus with the height zero. Take steps of 10 pm and a trial energy. The bend at each step is given by @eq:hat-line-numbers.

::: figure fig:hat-pencil-for-hydrogen {fig=q1-05-pencil-for-hydrogen width=0.95 interactive=pencil-for-hydrogen}
Curves of $u$ for three trial energies, drawn with steps of 10 pm. Too low, and the curve runs away upward. Too high, and it runs away downward. On the web page you choose the energy yourself.
:::

With −14.0 eV the curve climbs to a hill near 55 pm, comes down, and turns up again before it reaches the axis. With −13.0 eV it goes through the axis at 210 pm and is lost below. Between them, at −13.49 eV, it lies down. The exact value is −13.61 eV, so the pencil is 1 % off, and with half the step it is 0.2 % off. A second energy with one node waits near −3.4 eV. And so on.

## All levels from two demands {#sec:hat-all-levels}

The pencil finds the levels one by one. There is a way to get all of them in half a page. It asks only two things: what does $u$ do close to the nucleus, and what does it do far away?

::: derivation der:hat-levels (All levels of one electron) {lean="none: powers compared in a differential equation"}
*Close to the nucleus* the term with $1/r^2$ is larger than the others. So $u'' = \ell(\ell+1)\,u/r^2$. A power $r^p$ does this when $p(p-1) = \ell(\ell+1)$, and so $p = \ell + 1$. The function begins as $r^{\ell+1}$.

*Far away* only $u'' = -\frac{2m_\mathrm{e}E}{\hbar^2}u$ is left. This is the tail in a wall, $\mathrm{e}^{-\kappa r}$ with $E = -\hbar^2\kappa^2/2m_\mathrm{e}$.

*In between* let $u$ be a sum of powers times this tail. The lowest power is $\ell + 1$. Call the highest one $n$, so that $u = (\ldots + c\,r^n)\,\mathrm{e}^{-\kappa r}$. Now look only at the two highest powers in the equation. The bend of $r^n\mathrm{e}^{-\kappa r}$ begins with $\kappa^2r^n - 2n\kappa\,r^{n-1}$. The terms with $r^n$ cancel, because of the choice of $\kappa$. The terms with $r^{n-1}$ must cancel, too:
$$ \frac{\hbar^2}{2m_\mathrm{e}}\cdot2n\kappa = \frac{Ze^2}{4\pi\varepsilon_0}, \qquad\text{so}\qquad \kappa = \frac{Z}{n\,a_0}. $$ {#eq:hat-kappa}
Lower powers of $u$ give nothing for $r^{n-1}$ that is not cancelled already. So the highest power by itself fixes the energy.
:::

Is a sum that never ends allowed? The equation has such solutions, one for each other energy. They grow at the end like $\mathrm{e}^{+\kappa r}$. These are the curves that run away.

::: law law:hat-levels (The levels of one electron and one nucleus) {evidence=lab:hat-the-heavy-line lean="none: the derivation is in the text"}
An electron around a nucleus with the charge number $Z$ that stands still has the energies
$$ E_n = -\frac{m_\mathrm{e}e^4}{2(4\pi\varepsilon_0)^2\hbar^2}\cdot\frac{Z^2}{n^2} = -\qty{13.606}{eV}\times\frac{Z^2}{n^2}, \qquad n = 1, 2, 3, \ldots $$ {#eq:hat-levels}
For each $n$ the number $\ell$ goes from 0 to $n - 1$. The energy does not depend on $\ell$ and not on $m_\ell$.
:::

Here are the three rules that P1 asked you to learn. The number $n$ is the highest power. The lowest power is $\ell + 1$, and it cannot be higher than the highest. So $\ell$ stops at $n - 1$, and there is no 1p and no 2d.

::: example ex:hat-two-s (The function of 2s from one more line)
For 2s the powers are 1 and 2, so $u = (r + c\,r^2)\,\mathrm{e}^{-r/2a_0}$, and only $c$ is open. Look at the equation close to the nucleus, where $r$ is nearly zero. The bend of $u$ there is $2c - \frac{1}{a_0}$. The equation asks for $-\frac{2}{a_0}$, from the pull. So $2c = -1/a_0$, and
$$ R_{2\mathrm{s}} \sim \left(1 - \frac{r}{2a_0}\right)\mathrm{e}^{-r/2a_0}. $$
The bracket is zero at $2a_0$, which is 106 pm. That is the empty ring of 2s in P1, and now we know where it comes from. The energy is $-13.606/4 = -3.40$ eV.
:::

In the same way you can find each function of hydrogen with a pencil. Here are the first six, with the factor that makes the area under $u^2$ one. The letter $x$ stands for $Zr/a_0$, and each function has to be multiplied by $(Z/a_0)^{3/2}$.

| State | $R(r)$ |
| --- | --- |
| 1s | $2\,\mathrm{e}^{-x}$ |
| 2s | $(1/\sqrt2)\,(1 - x/2)\,\mathrm{e}^{-x/2}$ |
| 2p | $(1/2\sqrt6)\,x\,\mathrm{e}^{-x/2}$ |
| 3s | $(2/3\sqrt3)\,(1 - 2x/3 + 2x^2/27)\,\mathrm{e}^{-x/3}$ |
| 3p | $(8/27\sqrt6)\,(x - x^2/6)\,\mathrm{e}^{-x/3}$ |
| 3d | $(4/81\sqrt{30})\,x^2\,\mathrm{e}^{-x/3}$ |

::: figure fig:hat-radial-functions {fig=q1-05-radial-functions width=1}
The six functions $R(r)$ of the table for one proton, each with its own scale. An s function starts at the nucleus with a point, and its slope is not zero there. A p function starts at zero, and a d function starts at zero and flat.
:::

## Three ladders {#sec:hat-three-ladders}

You know three ladders now, and each has its own steps (@fig:hat-box-against-coulomb). In a box the steps grow, because hard walls do not give way. On a spring they are equal. In an atom they shrink. A higher level goes farther out, where the pull is weak, and gets far more room than the level below. The levels crowd together under the energy zero, and there is no last one. Above zero each energy is allowed, and the electron is free.

::: figure fig:hat-box-against-coulomb {fig=q1-05-box-against-coulomb width=0.95}
The floor and the levels of a box, of a spring and of an atom. Each ladder has its own scale.
:::

In the atom all states with the same $n$ lie at one height (@fig:hat-levels-of-hydrogen). For $m_\ell$ this is no surprise, because the atom looks the same from all sides. For $\ell$ it *is* a surprise. The function of 2s has one round node and no turning, the one of 2p turns and has no round node, and the two energies agree to the last digit. The reason lies in the derivation: the energy asked only for the highest power, and each $\ell$ below $n$ can have the same highest power. Only a pull with exactly $1/r$ puts all of them at one height. In each atom with more electrons the inner ones spoil the $1/r$, and 2s goes below 2p. The periodic table is built on this difference.

::: figure fig:hat-levels-of-hydrogen {fig=q1-05-levels-of-hydrogen width=0.9}
The levels of hydrogen in columns for s, p and d. The number at each line is the number of states. States of one row have the same energy. The row $n = 4$ also has seven f states, which have no column here.
:::

::: check chk:hat-line
1. Which curve of @fig:hat-check-extra-wall belongs to an electron with $\ell = 1$? Which one has a stronger nucleus?
2. The function $u$ is zero at the nucleus for an s state. Is $\psi$ zero there, too?
3. A trial energy of −5 eV gives a curve $u$ for $\ell = 0$ with one node that runs away downward. Between which two levels is it?
4. How much energy does it take to pull the last electron off $\ce{He+}$? And the last one off $\ce{Li^{2+}}$?
:::

::: figure fig:hat-check-extra-wall {fig=q1-05-check-extra-wall width=0.85}
For the first question. Three curves of $V_\ell(r)$.
:::
