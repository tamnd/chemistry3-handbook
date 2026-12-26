---
title: What cannot be sharp together
---

A level of the box has a sharp energy and a wide cloud. A wave that travels has a sharp momentum and no place at all. Is there a state in which *both* are sharp, the place and the momentum? In P1 we said no (@sec:orb-cannot-lie-still), and we could not say why. Now we can.

## The order of two turns {#sec:ope-order}

Take a book and lay it in front of you. Turn it by a quarter about the axis that points at you. Then turn it by a quarter about the axis that goes up from the table. Remember how it lies. Start again, and do the same two turns in the other order. The book lies differently (@fig:ope-order-matters).

::: figure fig:ope-order-matters {fig=q1-03-order-matters width=0.95}
One book, two turns, two orders. The end is not the same.
:::

Shoes and socks are like this, too. Plus and times are not: $3\times5 = 5\times3$. How is it with operators? Try the two of this chapter, "multiply by $x$" and "take the derivative", on one function. We use $f = x^2$.

*First $x$, then the derivative.* The first step gives $x^3$, the second one $3x^2$.

*First the derivative, then $x$.* The first step gives $2x$, the second one $2x^2$.

The results differ by $x^2$. This is the function itself! Try $f = x^5$: here you get $6x^5$ and $5x^5$, and the difference is $x^5$. It is no accident. The rule for the derivative of a product says
$$ \frac{\mathrm{d}}{\mathrm{d}x}(xf) = f + x\frac{\mathrm{d}f}{\mathrm{d}x}. $$ {#eq:ope-product-rule}
The $f$ that stands apart is the difference, for each function (@fig:ope-order-of-x-and-p).

::: figure fig:ope-order-of-x-and-p {fig=q1-03-order-of-x-and-p width=0.95}
The two orders on the function $x^2$. The third curve is the difference of the two ends, and it is the function that went in.
:::

Now put in the factor $-\mathrm{i}\hbar$ that makes a momentum of the derivative. First $\hat p$ and then $\hat x$, minus the other order, leaves $\mathrm{i}\hbar$ times the function.

::: definition def:ope-commutator (Commutator) {lean="none: a name for a difference"}
For two operators the difference of the two orders is their **commutator**,
$$ [\hat A, \hat B] = \hat A\hat B - \hat B\hat A. $$ {#eq:ope-commutator}
The operator at the right acts first. For the place and the momentum along the same direction
$$ [\hat x, \hat p] = \mathrm{i}\hbar. $$ {#eq:ope-x-and-p}
:::

What does this do to our question? Suppose there were a state with a sharp place $a$ and a sharp momentum $b$. It would be an eigenfunction of both. Then $\hat x\hat p\psi = ab\,\psi$ and $\hat p\hat x\psi = ba\,\psi$, and the difference would be zero. But the difference is $\mathrm{i}\hbar\psi$, and this is not zero. So there is no such state. It is forbidden by the product rule for derivatives.

If a commutator *is* zero, two quantities can be sharp together. The momentum along $x$ and the place along $y$ are such a pair. So are the energy and the momentum of an electron on a flat floor.

## Narrow needs many {#sec:ope-narrow}

No state is sharp in both. How near can one come?

Try to make a narrow bump out of waves that travel. One wave is everywhere. Add a second one with another wavelength, and there are places where they help each other and places where they cancel. With many waves you can let them cancel nearly everywhere, except in one spot (@fig:ope-narrow-needs-many). The narrower the spot, the more different wavelengths you need. But each wavelength is a momentum. So a narrow cloud *is* a wide mixture of momenta.

::: figure fig:ope-narrow-needs-many {fig=q1-03-narrow-needs-many width=0.95}
A narrow bump and a wide one, and the chance of each momentum in them. Half the width in the upper row is twice the width in the lower row.
:::

It is the same with sound. A clap of the hands is short and has no pitch. It takes a long tone to hear a clean note.

::: figure fig:ope-squeeze-one-widen-other {fig=q1-03-squeeze-one-widen-other width=0.95 interactive=squeeze-one-widen-other}
A cloud and its momenta. On the web page you press the cloud together and watch the other curve.
:::

## The product of two spreads {#sec:ope-product}

We have the numbers for the box already. For the place there is @eq:ope-spread-of-box. The momentum has the average zero, so its spread is the root of $\langle p^2\rangle$. And $\langle p^2\rangle = 2m_\mathrm{e}E$, which is $(j\pi\hbar/L)^2$. So
$$ \Delta p = \frac{j\pi\hbar}{L}. $$ {#eq:ope-box-momentum-spread}

::: example ex:ope-product (Three products)
Multiply the two. The length of the box drops out. For levels 1, 2 and 3
$$ \pi \times \qty{0.18076}{} = \qty{0.568}{}, \qquad 2\pi \times \qty{0.26583}{} = \qty{1.670}{}, \qquad 3\pi \times \qty{0.27876}{} = \qty{2.627}{}, $$
each times $\hbar$. A long box and a short one have the same three numbers. If you press the box, one spread gets smaller and the other one larger.
:::

Level 1 has the smallest product, and higher levels have more (@fig:ope-products-of-the-box). Try the parabola: $\Delta x$ is $L/\sqrt{28}$, and $\Delta p = \sqrt{10}\,\hbar/L$. This makes 0.598. Whatever you try, you do not get below one half.

::: figure fig:ope-products-of-the-box {fig=q1-03-products-of-the-box width=0.9}
The product of the two spreads for the first ten levels of a box, in units of $\hbar$. The line at 0.5 is the limit.
:::

::: theorem thm:ope-uncertainty (The uncertainty relation) {lean="none: the proof is one square that is never negative, given here for real functions"}
For the place and the momentum of a particle along one direction, in each state,
$$ \Delta x\,\Delta p \ge \frac{\hbar}{2}. $$ {#eq:ope-uncertainty}
:::

This is the **uncertainty principle**, and it carries the name of Werner Heisenberg. He gave the idea in 1927. Earle Hesse Kennard gave the exact form with the two spreads and proved it in the same year [@hilgevoord2016]. For a real function you can prove it with one square.

::: proof
*Step 1.* Put the zero of $x$ at the average place. Then $\langle x\rangle = 0$, and $(\Delta x)^2$ is the area under $x^2\psi^2$. We call it $A$.

*Step 2.* The average momentum of a real function is zero. So $(\Delta p)^2 = \langle\hat p^2\rangle = -\hbar^2\int\psi\psi''\,\mathrm{d}x$. The product $\psi\psi'$ has the derivative $\psi'^2 + \psi\psi''$, and it is zero at both ends. So the area under $-\psi\psi''$ is the area under $\psi'^2$. We call it $B$, and $(\Delta p)^2 = \hbar^2B$.

*Step 3.* Take any number $s$. The square $(x\psi + s\psi')^2$ is never negative, so its area is not negative, either:
$$ A + 2s\int x\psi\psi'\,\mathrm{d}x + s^2B \ge 0. $$

*Step 4.* The derivative of $x\psi^2$ is $\psi^2 + 2x\psi\psi'$. The area under it is zero, because $x\psi^2$ is zero at both ends. The area under $\psi^2$ is 1. So the area under $x\psi\psi'$ is $-\tfrac12$. This is the product rule of @eq:ope-product-rule at work.

*Step 5.* We have $A - s + s^2B \ge 0$ for each $s$. Take $s = 1/(2B)$, where the left side is smallest. It gives $A - 1/(4B) \ge 0$, so $AB \ge \tfrac14$. Multiply by $\hbar^2$ and take the root.
:::

The proof took a real function. What about a function with $\mathrm{i}$ in it? Write it as a real hill $f(x)$ times a hand that turns with an angle $\theta(x)$. The hill gives $\Delta x$, and the proof holds for $f$. The turning hand can only add to the spread of the momentum:
$$ (\Delta p)^2 = \hbar^2\int f'^2\,\mathrm{d}x + \hbar^2\,(\Delta\theta')^2. $$
The last term is the square of the spread of $\theta'$, the turn per length. It is never negative, so the relation holds for each function.

When is it exactly one half? When the square is zero everywhere, $x\psi = -s\psi'$. The function that does this is the bell curve $\mathrm{e}^{-x^2/2s}$. You will meet it in Chapter 4, as the lowest state of a spring.

::: example ex:ope-locked-in (What it costs to hold an electron)
You hold an electron so that $\Delta x = 0.050$ nm, about the size of a hydrogen atom. Then
$$ \Delta p \ge \frac{\const[6]{hbar}}{2 \times \qty{0.050}{nm}} = \qty{1.05e-24}{kg.m/s}. $$
Divided by the mass this is a spread of the speed of $1.16\times10^6$ m/s. The energy of motion is at least $(\Delta p)^2/2m_\mathrm{e}$, or 3.8 eV, for this one direction. For three directions it is 11.4 eV.
:::

This is the first cost of Chapter 1, with an exact number under it. Small atoms are expensive because a narrow cloud is a sum of many waves, and some of them have large momenta.

## The electron of an atom that stands still {#sec:ope-hydrogen-momentum}

Take a hydrogen atom at rest. How fast is its electron? By now you know that this is a question about a list of chances. Chapter 5 will find the function of the atom, and from it one can compute the chance of each momentum. With $p$ in units of $\hbar/a_0$ it is
$$ w(p) = \frac{32\,p^2}{\pi\,(1 + p^2)^4}. $$ {#eq:ope-hydrogen-momentum}
The unit $\hbar/a_0$ is $1.99\times10^{-24}$ kg m/s, and an electron with this momentum has $2.19\times10^6$ m/s.

::: figure fig:ope-momentum-of-hydrogen {fig=q1-03-momentum-of-hydrogen width=0.9}
The chance of each momentum in a hydrogen atom, computed. The area up to $\hbar/a_0$ is 0.71.
:::

The curve starts at zero, has its top at 0.58 units and then a long tail. In 71 of 100 measurements you find a momentum below one unit, in 97 below two units. The mean of $p^2$ is exactly one unit squared, so the average energy of motion is $\hbar^2/2m_\mathrm{e}a_0^2 = 13.6$ eV. This is the energy of motion that Chapter 1 found with its one ruler.

Bohr's circle had one speed, $2.19\times10^6$ m/s, for ever. The true atom has a list, and Bohr's number is the root of the mean square of it. You work with this list in @lab:ope-the-speed-of-one-electron.

## Not the fault of the instrument {#sec:ope-not-the-instrument}

You often read this: to see an electron you must shine light on it, the light kicks it, and so you spoil its momentum. Heisenberg himself explained it with such a microscope. The kick is real. But the law that we proved does not speak of it. Look through the proof. There is no light in it, no lens and no hand. There is one function, its spread in $x$, and its spread in $p$.

You can test @eq:ope-uncertainty without ever measuring both on the same electron. Prepare 2000 boxes in the same way. In the first thousand measure the place, and in the others the momentum. No electron is touched twice, so no measurement can spoil another one. The two spreads that you find obey the law. It is a property of the state, as the length of a clap is a property of the clap.

What a measurement of one quantity must do to another one is a different question. Physicists still argue about the right way to put it in a formula [@hilgevoord2016]. Keep the two apart.

::: check chk:ope-limits
1. @fig:ope-check-not-the-instrument shows three sentences on the walls of a laboratory. Which of them follows from @eq:ope-uncertainty?
2. What does $[\hat x, \mathrm{d}/\mathrm{d}x]$ do with a function? Watch the order.
3. An electron is held to 0.1 nm in place of 0.05 nm. What happens to the smallest energy of motion?
4. A ball of 1 g has a place that is known to one micrometre. How small may the spread of its speed be? Why does nobody notice this law when playing ball?
:::

::: figure fig:ope-check-not-the-instrument {fig=q1-03-check-not-the-instrument width=0.95}
For the first question. Three people explain the limit.
:::
