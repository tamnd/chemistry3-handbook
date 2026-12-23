---
title: One problem becomes two
---

The box of Chapter 2 had one direction. An atom has three. The electron can go to the left, up and away from you, and its wave bends in each of these directions. So the wave equation gets three bends in place of one:
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\left(\frac{\partial^2\psi}{\partial x^2} + \frac{\partial^2\psi}{\partial y^2} + \frac{\partial^2\psi}{\partial z^2}\right) + V\psi = E\psi, \qquad V = -\frac{Z e^2}{4\pi\varepsilon_0\,r}. $$ {#eq:hat-wave-equation}

The first part is the energy of motion. The second is the pull of a nucleus with $Z$ protons. For one electron and one proton it is easy to compute: $e^2/4\pi\varepsilon_0 = 1.440$ eV nm, so at the distance 0.1 nm the potential energy is −14.40 eV.

For now the nucleus stands still. It is 1836 times as heavy as the electron, so this is nearly true. In @sec:the-test-with-light we repair it, and the repair will turn out to be a discovery.

## A direction and a distance {#sec:hat-direction-and-distance}

The letters $x$, $y$ and $z$ do not fit this problem. The pull knows only one thing about a place: how far it is from the nucleus. So let us describe a place in the way of a person who points at a bird. The arm gives a direction, and then we say how far (@fig:hat-direction-and-distance).

::: figure fig:hat-direction-and-distance {fig=q1-05-direction-and-distance width=0.8}
One place, given by two angles and a distance. The angle $\theta$ is counted from the $z$ axis and goes from 0 to 180°. The angle $\varphi$ goes around the axis, once, from 0 to 360°.
:::

Two angles are enough for a direction. A globe does the same with latitude and longitude, only that it counts the first angle from the equator. The old letters are
$$ x = r\sin\theta\cos\varphi, \qquad y = r\sin\theta\sin\varphi, \qquad z = r\cos\theta. $$ {#eq:hat-angles}

What do we gain? Take the atom in your hand and turn it. Nothing changes: each direction looks like each other one (@fig:hat-pull-to-one-point). A pull of this kind has a consequence that is older than any quantum theory. It points always to the same centre, so it can make an electron faster or slower, but it cannot give it a twist. Whatever *turning* the electron has, it keeps. The Earth keeps its turning around the Sun for the same reason.

::: figure fig:hat-pull-to-one-point {fig=q1-05-pull-to-one-point width=0.8}
The pull of one nucleus. It has the same strength at all places of a circle, and it points to the centre. Turn the picture, and you see no difference.
:::

## The energy of motion has two parts {#sec:hat-two-parts}

Think of a ball on a long rubber band that somebody swings around in a circle, and not a perfect one. At each moment the velocity of the ball has a part along the band and a part across it. The energy of motion is the sum of the two parts. For the part across the band, the angular momentum $L$ is a better word than the speed, because $L$ is what stays:
$$ E_\mathrm{k} = \tfrac12 m_\mathrm{e}v_r^2 + \frac{L^2}{2m_\mathrm{e}r^2}. $$ {#eq:hat-classical}

Now the wave. Its bend splits in the same way. There is a bend along $r$ and a bend on the ball with the radius $r$. The second one you know already. In Chapter 4 a molecule turned, and its wave lay on a ball. The waves that close on a ball have a bend of $-\ell(\ell+1)/r^2$ times their own height, where $\ell$ is 0, 1, 2 and so on. There the number was called $J$. In an atom it has the name $\ell$, and nothing else changes. The angular momentum has the length $\hbar\sqrt{\ell(\ell+1)}$.

Now guess that the wave of the electron is a product:
$$ \psi(r, \theta, \varphi) = R(r)\;Y(\theta, \varphi). $$ {#eq:hat-product}
The first factor knows only the distance, and the second only the direction.

::: derivation der:hat-two-problems (Distance and direction part) {lean="none: a product put into a differential equation"}
On a ball the function $Y$ has the bend $-\ell(\ell+1)/r^2$ times itself, and $R$ is the same everywhere on the ball. Along a fixed direction $Y$ stays the same, and the bend of $R$ is $R'' + \frac2rR'$, as Chapter 4 shows for a power of $r$. (A dash means the slope with $r$.) So @eq:hat-wave-equation becomes
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\left(R'' + \frac2r R' - \frac{\ell(\ell+1)}{r^2}R\right)Y + V(r)\,R\,Y = E\,R\,Y. $$
Each term has the same factor $Y$. Divide by it:
$$ -\frac{\hbar^2}{2m_\mathrm{e}}\left(R'' + \frac2r R'\right) + \left[V(r) + \frac{\hbar^2\,\ell(\ell+1)}{2m_\mathrm{e}r^2}\right]R = E\,R. $$ {#eq:hat-radial}
No angle is left. The guess was good, because the direction is gone from the equation.
:::

Compare the bracket with @eq:hat-classical. The new term is $L^2/(2m_\mathrm{e}r^2)$ with $L^2 = \hbar^2\ell(\ell+1)$. It is the energy of going around, and it is the only thing that the distance hears of the direction.

One problem with three letters has become two problems, and neither of them is new. The direction is the turning molecule of Chapter 4. The distance is a problem on a line, as in Chapter 2, with a strange floor. The next two sections take them one after the other.

Are there solutions that are *not* a product? Yes. You can add products that have the same energy, and the sum is a solution, too. But that is all. Each solution is a sum of such products. We tell this and do not prove it.

## Where the trick ends {#sec:hat-trick-ends}

Put a second nucleus beside the first one (@fig:hat-two-nuclei-break-it). Now the directions are not alike. To the right the pull stays strong for a long way, and to the left it gets weak soon. The potential energy depends on the distance *and* on the angle, tied together. You cannot divide by $Y$, because $V$ keeps the angle in it.

::: figure fig:hat-two-nuclei-break-it {fig=q1-05-two-nuclei-break-it width=0.85}
Lines of equal potential energy, around one proton and around two. On the right a walk on a circle around the left proton goes up and down, so the distance does not tell the energy.
:::

A second electron does the same harm. Its push depends on where it is, and it is never in the middle. So the trick works for one electron and one nucleus: for $\ce{H}$, $\ce{He+}$, $\ce{Li^{2+}}$ and so on. Everything else in chemistry needs another idea, and most of this book is about these ideas. All of them lean on the atom that can be solved.

::: check chk:hat-one-problem
1. A place has $\theta = 90°$ and $\varphi = 90°$ and the distance 100 pm. What are its $x$, $y$ and $z$?
2. Name the three terms in @eq:hat-radial that multiply $R$ or its slopes, in words: which energy is each one?
3. Which of these can be split into distance and direction: an electron in a hollow ball with hard walls; an electron between two protons; an electron around a uranium nucleus that has lost all its other electrons?
4. An electron has $\ell = 2$. How long is its angular momentum? At which distance is its energy of going around 1 eV? Use $\hbar^2/2m_\mathrm{e} = 0.0381$ eV nm².
:::
