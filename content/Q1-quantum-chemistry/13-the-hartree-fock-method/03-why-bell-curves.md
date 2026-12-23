---
title: Why bell curves
---

The formulas have letters for areas: an overlap, a cost of motion, a pull, a push. For a molecule with two nuclei these are integrals over all of space, and the push goes over the places of *two* electrons at once, six coordinates together. With the function $\mathrm{e}^{-\zeta r}$ such integrals are hard work. A trick of 1950 makes them short. After this section you can compute one of each kind with a pocket calculator.

## Two bells make one {#sec:scf-two-bells}

A bell curve is $\mathrm{e}^{-gr^2}$. You met it as the peak of a chromatogram (@eq:are-gauss) and in Chapter 7 as a guess for the hydrogen atom. As a function of an atom it is not good. It has one property that makes up for it.

::: figure fig:scf-two-bells-make-one {fig=q1-13-two-bells-make-one width=1}
Two bells with different centres and widths, and their product. The product is again a bell. It is narrower than both, it stands between them, and it is lower.
:::

::: derivation der:scf-product-of-bells (The product of two bells) {lean="none: completing a square; a statement for the Lean phase of the volume"}
Take one bell at the place $A$ with the exponent $g$ and one at $B$ with $g'$, on a line. The product has the exponent $-g(x-A)^2 - g'(x-B)^2$. This is a square function of $x$ with $-(g + g')$ before $x^2$. So write it as one square and a rest. With
$$ p = g + g', \qquad P = \frac{gA + g'B}{p}, \qquad \mu = \frac{gg'}{p} $$ {#eq:scf-product-letters}
you can check, by multiplying out, that
$$ g(x-A)^2 + g'(x-B)^2 = p(x-P)^2 + \mu(A-B)^2. $$ {#eq:scf-one-square}
The last term has no $x$. In space the same holds for $y$ and $z$, and the squares add up to squares of distances. So
$$ \mathrm{e}^{-gr_A^2}\,\mathrm{e}^{-g'r_B^2} = \mathrm{e}^{-\mu R^2}\,\mathrm{e}^{-pr_P^2}, $$ {#eq:scf-product}
where $R$ is the distance of the two centres and $r_P$ the distance from the new centre.
:::

In words: the new exponent is the *sum*, the new centre is the *mean* with the exponents as weights, and the fixed number before it falls with the distance of the two centres. The centre lies nearer to the narrow bell. You know this mean from the centre of mass of two bodies.

Why does this help so much? An integral with functions at two atoms becomes an integral with *one* function at one place. A push between two products, with functions at up to four atoms, becomes a push between two round bells. And two round bells know only one distance. Move them in @fig:scf-move-the-bells and watch.

::: figure fig:scf-move-the-bells {fig=q1-13-move-the-bells width=1 interactive=move-the-bells}
Two bells and their product at three distances. The product keeps its width and loses its height. On a screen you move the bells and change their exponents, and you read the overlap.
:::

## Four kinds of integrals {#sec:scf-four-kinds}

There are four kinds, and each asks something else of the same two bells (@fig:scf-four-kinds-of-integrals).

::: figure fig:scf-four-kinds-of-integrals {fig=q1-13-four-kinds-of-integrals width=1}
The four kinds. Overlap: how much do two functions share? Motion: how strongly are they bent? Pull: how near is their product to a nucleus? Push: how near are two products to each other?
:::

First make the bell normalized. The area under $\mathrm{e}^{-pr^2}$ in space is three times the same line integral multiplied, $(\pi/p)^{3/2}$. The square of a bell has $p = 2g$. So the factor $(2g/\pi)^{3/4}$ makes its area 1. From now on both bells have this factor, and to keep the formulas short, both have the *same* exponent $g$, so $p = 2g$ and $\mu = g/2$.

**Overlap.** The product is a bell with the fixed factor $\mathrm{e}^{-\mu R^2}$, and the rest gives 1:
$$ S = \mathrm{e}^{-\mu R^2}. $$ {#eq:scf-overlap}

**Motion.** In Chapter 7 the kinetic energy came from how much a function is bent. For a bell, two derivatives give back the bell with a square before it, and the integral is
$$ T = \mu\left(3 - 2\mu R^2\right)S. $$ {#eq:scf-kinetic}
On one atom $R = 0$, and $T = 3\mu = \tfrac32 g$: a narrow bell costs more.

**Pull.** Now a new difficulty: the distance to the nucleus stands below a line, as $1/r$. The trick is to write $1/r$ as a sum of bells, too.

::: derivation der:scf-pull (The pull on a bell) {lean="none: an integral over a product of bells; planned for the Lean phase"}
The area under $\mathrm{e}^{-r^2u^2}$ from $u = 0$ to infinity is $\sqrt\pi/(2r)$, by @eq:are-gauss. So
$$ \frac1r = \frac{2}{\sqrt\pi}\int_0^\infty\mathrm{e}^{-r^2u^2}\,\mathrm{d}u. $$ {#eq:scf-one-over-r}
Read $u^2$ as an exponent. This is a bell at the nucleus, for each $u$. Let $d$ be the distance from the nucleus to the centre of our bell $\mathrm{e}^{-pr_P^2}$. The product of the two has, by @eq:scf-product, the factor $\mathrm{e}^{-pu^2d^2/(p+u^2)}$ and the integral $(\pi/(p + u^2))^{3/2}$. Now put $t = u/\sqrt{p + u^2}$. Then $t$ goes from 0 to 1, $\mathrm{d}t = p\,\mathrm{d}u/(p + u^2)^{3/2}$, and
$$ \int\frac{\mathrm{e}^{-pr_P^2}}{r}\,\mathrm{d}\tau = \frac{2\pi}{p}\int_0^1\mathrm{e}^{-pd^2t^2}\,\mathrm{d}t. $$
:::

An integral over all of space has become an area over a line from 0 to 1. It has a name of its own, because all pulls and all pushes need it:
$$ F_0(t) = \int_0^1\mathrm{e}^{-tu^2}\,\mathrm{d}u. $$ {#eq:scf-f0}
There is no shorter formula for it. But it is a smooth function of one number, and one table serves for all molecules (@fig:scf-function-of-the-error). At $t = 0$ it is 1. For large $t$ it is $\tfrac12\sqrt{\pi/t}$, and then the formula says that a cloud far away pulls as a point does.

::: figure fig:scf-function-of-the-error {fig=q1-13-function-of-the-error width=1}
The one function that needs a table. Full line: $F_0(t)$. Dashed: the law for large $t$. The dots are the values that this chapter uses. It is a relative of the error function of statistics.
:::

| $t$ | 0 | 0.25 | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $F_0(t)$ | 1 | 0.9226 | 0.8556 | 0.7468 | 0.6634 | 0.5981 | 0.5043 | 0.4410 | 0.3616 | 0.3133 |

With the factors of the bells, the pull of a nucleus with the charge number $Z$ is
$$ V = -2Z\sqrt{\frac p\pi}\;S\;F_0(pd^2). $$ {#eq:scf-pull}

**Push.** The same trick a second time, for the distance between two electrons, gives the push between a product with $p$ and a product with $p'$, whose centres are $d$ apart:
$$ (ab|cd) = 2\sqrt{\frac q\pi}\;S_{ab}S_{cd}\;F_0(qd^2), \qquad q = \frac{pp'}{p + p'}. $$ {#eq:scf-push}

Francis Boys proposed these functions in 1950, in the first paper of a series on calculations for molecules [@boys1950]. Most programs for molecules use them today.

::: example ex:scf-one-of-each (One of each kind)
*Two bells with $g$ = 0.5 stand 2 bohr apart, each on a proton. What are the four integrals between them?*

*The letters.* $p = 1$ and $\mu = 0.25$. The product has its centre in the middle, 1 bohr from each proton. For the push, $q = \tfrac12$.

*Overlap.* $\mu R^2 = 0.25 \cdot 4 = 1$, and $S = \mathrm{e}^{-1} = 0.3679$.

*Motion.* $T = 0.25 \cdot (3 - 2) \cdot 0.3679 = 0.0920$ $E_\mathrm{h}$. On one atom it is 0.7500.

*Pull.* To one of the protons, $pd^2 = 1$. So $V = -2 \cdot 0.5642 \cdot 0.3679 \cdot 0.7468 = -0.3100$. The other proton is as far away and gives the same. The bell on atom 1 gets −1.1284 from its own proton, where $F_0(0) = 1$, and $-1.1284 \cdot F_0(4) = -0.4977$ from the other one.

*Push.* The factor $2\sqrt{q/\pi}$ is 0.7979, and this is the push of two electrons in the same bell. With one electron at each atom, $qd^2 = 2$ and $(11|22) = 0.7979 \cdot 0.5981 = 0.4772$. For the product with itself, $(12|12) = 0.7979 \cdot 0.3679^2 = 0.1080$. And for the product with one of the bells, $d$ = 1, so $(11|12) = 0.7979 \cdot 0.3679 \cdot 0.8556 = 0.2511$.

*Check.* We added up the same integrals on a grid of points, and they agree to 0.0002 $E_\mathrm{h}$.
:::

These are *all* the integrals that hydrogen with two bells needs. You can finish the molecule on the spot. Between the bells, $H_{11} = 0.7500 - 1.1284 - 0.4977 = -0.8761$ and $H_{12} = 0.0920 - 2 \cdot 0.3100 = -0.5280$. As in Chapter 11, the orbital is the sum of both, and the energy is −0.89 $E_\mathrm{h}$ with the push of the protons. This lies *above* two separate atoms, at −1. The arithmetic is right. The functions are too poor, and you can do something about it.

## Not the right function {#sec:scf-not-the-right-function}

What is wrong with a bell? Look at the two ends (@fig:scf-why-not-the-right-function). At the nucleus the true function of hydrogen has a sharp tip, and the bell is flat there. Far away the true function falls like $\mathrm{e}^{-r}$, and the bell falls much faster. One bell gives the hydrogen atom −0.424 $E_\mathrm{h}$ in place of −0.500, as you saw in Chapter 7.

::: figure fig:scf-why-not-the-right-function {fig=q1-13-why-not-the-right-function width=1}
The function of the hydrogen atom, the best single bell, and a fixed mixture of three bells. The mixture follows the true function from 0.3 bohr on. The tip at the nucleus stays round.
:::

The answer is a mixture. Take a narrow bell for the inside, a middle one, and a wide one for the outside, add them with *fixed* weights, and call the sum one function. Three bells already give the hydrogen atom −0.495. The product of two such sums is a sum of nine products, and each of them is one bell. So a mixture of bells costs more arithmetic and no new idea. It is work for a machine, and this is why you will get a printed card.

::: check chk:scf-bells
1. A bell with $g$ = 1.5 stands at 0 and one with $g$ = 0.5 at 2 bohr (@fig:scf-check-product). Where is the centre of the product, and what is its exponent?
2. Two bells move from 2 bohr to 4 bohr. By which factor does the overlap of @ex:scf-one-of-each fall?
3. Which of the four kinds of integrals can be negative?
4. Compute the push of two electrons in the same bell with $g$ = 2. Compare with $g$ = 0.5. What does the factor tell you about narrow clouds?
:::

::: figure fig:scf-check-product {fig=q1-13-check-product width=0.95}
For question 1 of @chk:scf-bells. A narrow bell at 0 and a wide one at 2 bohr. Three places are marked. Which one is the centre of the product?
:::
