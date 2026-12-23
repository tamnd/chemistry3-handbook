---
title: Nobody can tell them apart
---

Put two marbles into two bowls. How many ways are there? Four: both left, both right, and two ways with one in each bowl. The last two look alike, and yet they are two. You could have painted the marbles, or followed them with your eyes.

You cannot paint an electron. Every electron has the same mass, the same charge and the same spin of one half, as exactly as anyone has measured. And you cannot follow it with your eyes, because it has no path. Two clouds that overlap give you a click here and a click there, and no click has a name on it (@fig:spi-two-marbles-two-electrons).

::: figure fig:spi-two-marbles-two-electrons {fig=q1-06-two-marbles-two-electrons width=1}
Two marbles and two bowls make four ways. Two things without names make three, or, if they never share a bowl, only one.
:::

So the theory must not contain names that nature does not know. This sounds like a rule of good manners. It decides over the whole table of the elements.

## Two places are one point {#sec:spi-plane}

How do you write a function for two electrons at all? Leave out the spin for a while, and take the box of Chapter 2 with its length $L$. One electron has a function of one place, $\psi(x)$. Two electrons have a function of two places, $\Psi(x_1, x_2)$. Its square tells the chance to find electron 1 near $x_1$ *and* electron 2 near $x_2$.

This is not two waves in a box. It is one function on a square (@fig:spi-plane-of-two-electrons). A point of the square stands for *both* electrons together. Go to the right and electron 1 moves; go up and electron 2 moves. On the diagonal both are at the same place.

::: figure fig:spi-plane-of-two-electrons {fig=q1-06-plane-of-two-electrons width=0.95}
How to read the plane. The point P means that electron 1 is at $0.2L$ and electron 2 is at $0.7L$. The point Q has the two exchanged. The diagonal is their mirror, and there both electrons are at one place.
:::

Now put one electron into state 1 of the box and the other into state 2. The first idea is a product:
$$ \Psi = \psi_1(x_1)\,\psi_2(x_2) . $$ {#eq:spi-named}
The two electrons know nothing of each other, and the chances multiply, as for two dice. But read what it says: electron *number 1* is in state 1, and *number 2* is in state 2. The formula has painted the marbles. Exchange the two, and you get $\psi_2(x_1)\,\psi_1(x_2)$, a different function with a different square. In principle you could then find out which electron is which.

## What an exchange may do {#sec:spi-exchange}

We demand less, and this will be enough. *Exchange the two electrons, and nothing that you can measure may change.* What you can measure is the square. So
$$ \Psi(x_2, x_1)^2 = \Psi(x_1, x_2)^2, \qquad\text{and therefore}\qquad \Psi(x_2, x_1) = \pm\,\Psi(x_1, x_2) . $$ {#eq:spi-plus-minus}

There are only these two signs. You can see it in another way, too. Whatever factor an exchange brings, if you exchange twice, each electron is back where it was. So the factor times itself is 1. It can be $+1$ or $-1$.

It is easy to build functions of both kinds from the product. Add the exchanged product, or subtract it:
$$ \Psi_\pm = \frac{1}{\sqrt2}\bigl[\psi_1(x_1)\,\psi_2(x_2) \pm \psi_2(x_1)\,\psi_1(x_2)\bigr] . $$ {#eq:spi-two-kinds}
The factor $1/\sqrt2$ keeps the whole chance at one, because the two products are at right angles to each other. Try the exchange on paper: write $x_2$ for $x_1$ and $x_1$ for $x_2$. The two products change places. With the plus sign nothing happens, and with the minus sign the whole function changes its sign.

@fig:spi-plus-and-minus-on-the-plane shows both. Look at the diagonal first.

::: figure fig:spi-plus-and-minus-on-the-plane {fig=q1-06-plus-and-minus-on-the-plane width=1}
The product with names, the plus kind and the minus kind, on the plane of two electrons. Blue with full lines is one sign of the function, orange with broken lines is the other. It is the sign of the function, not a charge. Computed for the states 1 and 2 of a flat box.
:::

The plus function is large on the diagonal, about three tenths of the box from each end. The minus function is zero on the whole diagonal. It has to be. On the diagonal $x_1 = x_2$, so an exchange changes nothing, and yet the function must change its sign. The only number that is its own opposite is zero.

In @fig:spi-exchange-is-a-mirror you can do the exchange step by step.

::: figure fig:spi-exchange-is-a-mirror {fig=q1-06-exchange-is-a-mirror width=1 interactive=exchange-is-a-mirror}
An exchange is a mirror at the diagonal. First the function, then its mirror image, then the two compared. The plus kind lies on itself. The minus kind comes back with its colours exchanged. The printed page shows all steps.
:::

## Nature takes both {#sec:spi-which-sign}

Which sign do electrons have? The argument so far allows both. You have to ask an experiment, and lithium has already answered. Let both electrons be in the *same* state, $\psi_1$. The plus kind has no difficulty with that. The minus kind gives
$$ \psi_1(x_1)\,\psi_1(x_2) - \psi_1(x_1)\,\psi_1(x_2) = 0 . $$
Nothing is left (@fig:spi-equal-states-give-zero). A function that is zero everywhere has no chance anywhere, so there is no such state. With the plus sign lithium could put all its electrons into 1s. With the minus sign it cannot.

::: figure fig:spi-equal-states-give-zero {fig=q1-06-equal-states-give-zero width=1}
Two electrons in the same state of the box. The product minus its mirror image is zero at each point. The products are drawn, and the difference is an empty square.
:::

But helium does have two electrons in 1s, and so does lithium. Here the spin comes back. The state of an electron is its orbital *and* its spin. Exchange two electrons, and you must exchange both. We write 1 for "the place and the spin of electron 1".

::: law law:spi-antisymmetry (The sign of electrons) {evidence=lab:spi-who-is-inside lean="none: a law of nature, tested by what follows from it"}
Exchange the places and the spins of any two electrons. The function of all electrons changes its sign:
$$ \Psi(\ldots 2 \ldots 1 \ldots) = -\,\Psi(\ldots 1 \ldots 2 \ldots) . $$ {#eq:spi-antisymmetry}
:::

This property of the function is called **antisymmetry**. From it the old rule follows in one line.

::: theorem thm:spi-pauli (No two in one state) {lean="none: one line from the law before it"}
Two electrons are never in the same state, spin included. In an atom they never share all four numbers $n$, $\ell$, $m_\ell$, $m_s$. For if they did, an exchange would change nothing and would also have to change the sign.
:::

In chemistry both of them go under one name, the **Pauli principle**. In P1 it was a law for boxes with arrows. Now you can say more. Two electrons of opposite spin may share an orbital, because their states differ in the arrow. Two of equal spin may not. And the sign does not work only when two electrons want the same orbital. It is there for any two electrons at any time, and the next section shows what it does to them.

Protons and neutrons have a spin of one half and the minus sign, like electrons. Particles of light have the plus sign, and as many as you like can be in one state; a laser lives on that. Every kind of particle that has been tested has one sign or the other for ever. Why the spin of one half and the minus sign always go together is a deep question. The proof needs the theory of relativity, and we do not know a short one.

::: remark
**All electrons of the world?** If the sign holds for any two electrons, does the one in your finger care about one on the Moon? In the formula, yes. In a measurement, no. The two terms of @eq:spi-two-kinds are then never large at the same point of the plane, because the two orbitals do not overlap. Then the square of the sum is the sum of the squares, and the sign falls out of every chance. Names do no harm to electrons that never meet.
:::

::: check chk:spi-exchange
1. Is $\Psi = x_1 - x_2$ of the plus kind or of the minus kind? And $\Psi = x_1x_2$? And $\Psi = x_1$?
2. @fig:spi-check-plane shows four planes. Which ones can belong to two electrons of equal spin?
3. Four electrons are in the lowest levels of a flat box. Which levels do they fill, and why not all level 1?
4. "Two electrons in one orbital must have opposite spins, because small magnets like to lie head to tail." What is wrong with the reason?
:::

::: figure fig:spi-check-plane {fig=q1-06-check-plane width=1}
For question 2. Four functions on the plane of two electrons. Blue with full lines and orange with broken lines are the two signs of the function.
:::
