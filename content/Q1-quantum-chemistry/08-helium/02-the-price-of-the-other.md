---
title: The price of the other
---

Let us be modest. Keep the two clouds as they are without the push, and ask only what the push costs *on average*. This is one number. To find it we need no new law, but we have to add up the push between two clouds, piece by piece. A picture from electricity makes this short.

## A charge inside a shell {#sec:hli-shell}

Take a hollow ball with charge spread evenly over its skin. What does an electron feel near it?

*Outside* it feels a push as if all the charge sat in the middle. From far away this is no surprise. That it holds up to the skin is a gift of the law that a push falls with the square of the distance.

*Inside* it feels nothing, at any place and not only in the middle. Stand at a place that is not the middle, and look through a narrow cone to the near skin and through the same cone backward to the far skin (@fig:hli-charge-inside-a-shell). The far side is, say, three times as far away. So its push is nine times weaker for each bit of charge. But the cone cuts out a piece of skin that is nine times as large. The two pushes are equal, and they cancel. This works for each cone.

::: figure fig:hli-charge-inside-a-shell {fig=q1-08-charge-inside-a-shell width=0.95}
Left, an electron inside a charged shell. The far piece of skin is three times as far away and has nine times the area, so the two pushes cancel. Right, an electron outside: the shell pushes as if its charge sat in the middle.
:::

No push inside does not mean no energy. To bring an electron to a shell with the radius $s$ and one unit of charge costs $1/s$. From the skin inward it costs nothing more. So the energy is $1/r$ outside and the flat value $1/s$ inside. In one sentence: *the farther one of the two counts*.

A cloud of the form $\mathrm{e}^{-2\zeta r}$ is a set of such shells, one inside the other, as an onion. That is all we need.

## The push of a cloud {#sec:hli-cloud}

The cloud of one electron with the function $\mathrm{e}^{-\zeta r}$ has a charge of one unit in all. A shell between $r$ and $r + \mathrm{d}r$ holds the share $4\zeta^3r^2\mathrm{e}^{-2\zeta r}\,\mathrm{d}r$ of it (Chapter 5). The Greek letter $\zeta$, "zeta", tells how tightly the cloud is drawn. Without the push it is the charge $Z$ of the nucleus. We keep it open, because we will turn it soon.

::: derivation der:hli-cloud (What a cloud does to a second electron) {lean="none: two integrals over an exponential function"}
Put the second electron at the distance $r$, and measure in units of the cloud, $x = \zeta r$.

*Shells inside.* They act from the middle. Their share of the charge is
$$ q(x) = 1 - (1 + 2x + 2x^2)\,\mathrm{e}^{-2x}, $$ {#eq:hli-cloud-charge}
and they give the energy $q/r = \zeta q/x$.

*Shells outside.* Each one gives its flat value, its charge divided by its radius. Together this is
$$ \zeta\int_x^\infty \frac{4u^2\mathrm{e}^{-2u}}{u}\,\mathrm{d}u = \zeta\,(1 + 2x)\,\mathrm{e}^{-2x}. $$

Add the two parts, and most terms cancel:
$$ V(r) = \zeta\left[\frac1x - \left(1 + \frac1x\right)\mathrm{e}^{-2x}\right], \qquad x = \zeta r . $$ {#eq:hli-cloud-potential}

*Test it.* Far outside the exponential is gone, and $V = \zeta/x = 1/r$: a point charge. In the middle put $\mathrm{e}^{-2x} \approx 1 - 2x$, and $V = \zeta$: a finite number.
:::

A point charge would push harder and harder as you come nearer. A cloud does not. In @fig:hli-potential-of-a-cloud the two curves agree far outside, and near the nucleus the one of the cloud bends over and ends flat.

::: figure fig:hli-potential-of-a-cloud {fig=q1-08-potential-of-a-cloud width=0.9}
The energy of a second electron in the cloud of the first one, for a cloud with $\zeta = 2$. Dashed: a point charge in the middle. The cloud is soft, because near the middle most of it lies farther out. Computed.
:::

Walk through the cloud with @fig:hli-push-from-a-cloud. At $x = 1$, where the cloud is densest as a shell, only 32 % of its charge is inside. At $x = 2$ it is 76 %.

::: figure fig:hli-push-from-a-cloud {fig=q1-08-push-from-a-cloud width=0.95 interactive=push-from-a-cloud}
A second electron on its way through the cloud of the first one. The darker part of the cloud is the charge nearer to the nucleus than the electron, and only this part pushes it outward. On the web page you move the electron.
:::

## Five eighths {#sec:hli-five-eighths}

The second electron is not at one distance. It is a cloud, too, with the same form. So take $V$ at each distance, weigh it with the chance of finding the second electron there, and add up.

::: derivation der:hli-repulsion (The average push between two equal clouds) {lean="none: three integrals over an exponential function"}
The chance of the second electron between $x$ and $x + \mathrm{d}x$ is $4x^2\mathrm{e}^{-2x}\,\mathrm{d}x$. With @eq:hli-cloud-potential the average is
$$ J = \zeta\int_0^\infty 4x^2\mathrm{e}^{-2x}\left[\frac1x - \left(1 + \frac1x\right)\mathrm{e}^{-2x}\right]\mathrm{d}x . $$
Multiply out. There are three areas, and for each one you need only $\int_0^\infty x^n\mathrm{e}^{-ax}\,\mathrm{d}x = n!/a^{n+1}$:
$$ \frac J\zeta = \underbrace{\int_0^\infty 4x\,\mathrm{e}^{-2x}\,\mathrm{d}x}_{1} - \underbrace{\int_0^\infty 4x^2\,\mathrm{e}^{-4x}\,\mathrm{d}x}_{1/8} - \underbrace{\int_0^\infty 4x\,\mathrm{e}^{-4x}\,\mathrm{d}x}_{1/4} = \frac58 . $$
So
$$ J = \tfrac58\,\zeta \quad\text{in hartree.} $$ {#eq:hli-five-eighths}
The first area is what a point charge in the middle would cost. The other two are the discount, because the first electron is a cloud (@fig:hli-area-of-the-repulsion).
:::

::: figure fig:hli-area-of-the-repulsion {fig=q1-08-area-of-the-repulsion width=0.9}
The area that gives five eighths. The upper curve would be a point charge in the middle, with the area 1. The lower one is the cloud, with the area $\tfrac58$. Computed.
:::

For helium with $\zeta = 2$ the push costs 1.25 hartree, and that is 34.0 eV. What does this number stand for? Two point charges have this energy when they are 0.8 bohr or 42 pm apart. The densest shell of the cloud is at 26.5 pm. So the two electrons cost as much as if they stayed on nearly opposite sides of the atom. But do not take this as a picture of where they are. In this function each electron is anywhere, and it does not care where the other one is.

::: example ex:hli-first-order (The first step)
*Helium without the push has $-4$ hartree. Add the average push.*
$$ E = -4 + \qty{1.25}{} = -\qty{2.75}{}\ E_\mathrm{h} = -\qty{74.83}{eV}. $$
The atom has 79.005 eV, so 4.17 eV are missing. The error went from 38 % to 5 %.

*What does the first electron cost?* The ion that is left has $-54.42$ eV. So this step says $74.83 - 54.42 = 20.41$ eV, and the table says 24.59 eV. The error of 4.17 eV looks small beside 79 and large beside 24.6. It is the same error.

*On which side are we?* Now the energy is too *high*. It has to be. We took a guess for $\Psi$, the product without the push, and we averaged the whole operator with it. This is the case of Chapter 7.

This way of working has a name and a chapter of its own. Take a problem that you can solve, add a small term, and average the term with the old function: Chapter 9 makes a method of it.
:::

::: remark
**The push between unequal clouds.** The same road leads to the numbers that Chapter 6 used for helium with one electron in 1s and one in 2s. Take $V$ of the 1s cloud and weigh it with the chance of the 2s electron, $\tfrac18x^2(2 - x)^2\mathrm{e}^{-x}\,\mathrm{d}x$. The first term of $V$ gives $\tfrac14$, the second one gives $\tfrac{13}{324}$, and the difference is $\tfrac{17}{81}$. So $J = \tfrac{17}{81}Z$, and for helium it is $\tfrac{34}{81}$ of a hartree, or 11.42 eV. For $K$ the charge of the cloud is the product 1s·2s instead of a square. The same two steps give $\tfrac{16}{729}Z$, for helium 1.19 eV.
:::

::: check chk:hli-shell
1. In @fig:hli-check-shell an electron can stand at three places in the cloud of another one. Where is the *push* on it greatest, and where is the *energy* greatest?
2. An electron is inside a charged shell, close to the skin. Which way is it pushed?
3. How much is the average push in Li⁺ with $\zeta = 3$, in hartree and in eV?
4. Two clouds are both made twice as wide. What happens to the average push between them?
:::

::: figure fig:hli-check-shell {fig=q1-08-check-shell width=0.9}
For the first question. The curve is the energy of the second electron in the cloud of the first one, and A, B and C are three places.
:::
