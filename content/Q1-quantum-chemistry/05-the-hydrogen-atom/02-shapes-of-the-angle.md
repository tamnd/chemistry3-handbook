---
title: The shapes of the angle
---

Balloons with two ears, clover leaves, a doughnut on a stick: you have seen the pictures of the orbitals many times. Where do these shapes come from? Nobody chose them. They are the waves that fit on a ball.

::: definition def:hat-spherical-harmonic (Spherical harmonic) {lean="none: a name for solutions of an equation"}
A **spherical harmonic** is a function $Y(\theta, \varphi)$ of the direction that closes on the ball and whose bend on a ball of radius $r$ is $-\ell(\ell+1)/r^2$ times itself. The number $\ell$ is 0, 1, 2 and so on. For each $\ell$ there are $2\ell + 1$ of them that are independent of each other.
:::

Chapter 4 found them by writing $\ell$ letters $x$, $y$ and $z$ in each term. For $\ell = 0$ there are no letters, so $Y$ is a constant. For $\ell = 1$ there are three functions, $x$, $y$ and $z$. For $\ell = 2$ there are five. Each one is divided by a power of $r$, so that only the direction is left. A state with $\ell = 0$, 1, 2 or 3 is called s, p, d or f.

| Name | With $x$, $y$, $z$ | With angles | Factor in front |
| --- | --- | --- | --- |
| s | 1 | 1 | $\sqrt{1/4\pi} = 0.282$ |
| $\mathrm{p}_z$ | $z/r$ | $\cos\theta$ | $\sqrt{3/4\pi} = 0.489$ |
| $\mathrm{p}_x$ | $x/r$ | $\sin\theta\cos\varphi$ | $\sqrt{3/4\pi} = 0.489$ |
| $\mathrm{p}_y$ | $y/r$ | $\sin\theta\sin\varphi$ | $\sqrt{3/4\pi} = 0.489$ |
| $\mathrm{d}_{z^2}$ | $(3z^2 - r^2)/r^2$ | $3\cos^2\theta - 1$ | $\sqrt{5/16\pi} = 0.315$ |
| $\mathrm{d}_{xz}$ | $xz/r^2$ | $\sin\theta\cos\theta\cos\varphi$ | $\sqrt{15/4\pi} = 1.093$ |
| $\mathrm{d}_{yz}$ | $yz/r^2$ | $\sin\theta\cos\theta\sin\varphi$ | $\sqrt{15/4\pi} = 1.093$ |
| $\mathrm{d}_{xy}$ | $xy/r^2$ | $\sin^2\theta\sin\varphi\cos\varphi$ | $\sqrt{15/4\pi} = 1.093$ |
| $\mathrm{d}_{x^2-y^2}$ | $(x^2 - y^2)/r^2$ | $\sin^2\theta\cos 2\varphi$ | $\sqrt{15/16\pi} = 0.546$ |

The middle columns are the shapes. The last column is only the price of a good habit: with it, the chance of finding *some* direction is one. We come to it at the end of this section.

::: figure fig:hat-shapes-s-p-d {fig=q1-05-shapes-s-p-d width=1}
The nine functions of the table. Blue with a plus is where the function is positive, orange with a minus where it is negative. The colours are not charges.
:::

## From a table to a drawing {#sec:hat-from-table-to-drawing}

Take the function of $\mathrm{p}_z$, which is $\cos\theta$. How does a list of numbers become a dumbbell? Do it once with a pencil, and the drawing will never mislead you again.

::: example ex:hat-draw-p (Draw p from eight numbers)
Compute $\cos\theta$ for some directions:

| $\theta$ | 0° | 30° | 45° | 60° | 90° | 120° | 150° | 180° |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $\cos\theta$ | 1.00 | 0.87 | 0.71 | 0.50 | 0.00 | −0.50 | −0.87 | −1.00 |

Now go from the centre in each direction by a length that is the *size* of the number, and make a dot. Take blue for plus and orange for minus. Join the dots (@fig:hat-from-a-cone-to-a-drawing). Two circles come out that touch in the centre.

They are true circles. In the direction $\theta$ the dot has the distance $\cos\theta$, and so it lies on the circle over the line from 0 to 1 on the axis (the angle in a half circle is a right angle).
:::

::: figure fig:hat-from-a-cone-to-a-drawing {fig=q1-05-from-a-cone-to-a-drawing width=1}
Left, the values of $\cos\theta$ against the angle. Right, the same values as lengths from the centre. One of the directions is marked in both.
:::

So the drawing is a *graph*. A long arm means that the function is large in this direction. It does not say how far the electron goes, because no distance is in it (@fig:hat-size-of-angle-is-no-place). The two balls are no border and no balloon. To get the cloud you have to multiply by $R(r)$, and there we have not been yet.

::: figure fig:hat-size-of-angle-is-no-place {fig=q1-05-size-of-angle-is-no-place width=1}
Left, the drawing of the angle for $\mathrm{p}_z$. In the middle, its square, which many books draw: slimmer, and with no sign. Right, a cut through the cloud of 2p, which has the distance in it. Three pictures with one name.
:::

In @fig:hat-turn-the-shape you can turn the nine shapes in space. Look for the surfaces where the sign changes. They tell more than the leaves do.

::: figure fig:hat-turn-the-shape {fig=q1-05-turn-the-shape width=0.9 interactive=turn-the-shape}
One of the shapes, seen from two sides. On the web page you choose a shape and turn it.
:::

## What the numbers count {#sec:hat-what-they-count}

Walk over the ball and note where a function changes its sign. For s this never happens. For $\mathrm{p}_z$ it happens at the equator, once from pole to pole. For $\mathrm{d}_{xz}$ there are two lines, the equator and a circle through the poles. For $\mathrm{d}_{z^2}$ there are two circles of latitude, one in the north and one in the south.

*The number $\ell$ counts these lines.* More lines mean more bend, and more bend means more energy of going around. This is why $\ell$ stands in $\hbar^2\ell(\ell+1)/2m_\mathrm{e}r^2$.

And $m_\ell$? It is the number of whole waves on a walk around the $z$ axis, as on the ring of Chapter 2. The factor $\cos\varphi$ is one wave, and $\cos 2\varphi$ is two. So $\mathrm{d}_{z^2}$ has $m_\ell = 0$, the pair $\mathrm{d}_{xz}$ and $\mathrm{d}_{yz}$ belongs to 1 and −1, and the pair $\mathrm{d}_{xy}$ and $\mathrm{d}_{x^2-y^2}$ to 2 and −2.

No more than $\ell$ waves fit around the axis, because with $\ell$ letters you cannot write more than $\ell$ factors with $\varphi$. So $m_\ell$ runs from $-\ell$ to $\ell$. This was a rule to be learned in P1 (@sec:orb-three-numbers). Now it is counting.

## One that stands and two that turn {#sec:hat-real-and-turning}

Which $m_\ell$ has $\mathrm{p}_x$: 1 or −1? Neither. A wave that turns to the left is $\sin\theta\,\mathrm{e}^{\mathrm{i}\varphi}$, and one that turns to the right is $\sin\theta\,\mathrm{e}^{-\mathrm{i}\varphi}$. Their squares are the same for each $\varphi$. Each of them is a ring around the $z$ axis, with no beginning and no leaves. Add the two:
$$ \sin\theta\,\mathrm{e}^{\mathrm{i}\varphi} + \sin\theta\,\mathrm{e}^{-\mathrm{i}\varphi} = 2\sin\theta\cos\varphi. $$ {#eq:hat-two-turning}

That is $\mathrm{p}_x$, with a factor in front. Two rings that turn against each other give a dumbbell that stands (@fig:hat-real-and-turning-p). Subtract them, and you get $\mathrm{p}_y$. On the ring of Chapter 2 it was the same with $\mathrm{e}^{\mathrm{i}j\varphi}$ and the cosine.

::: figure fig:hat-real-and-turning-p {fig=q1-05-real-and-turning-p width=1}
Two functions that turn, and their sum. The arrows say in which direction the phase runs. A ring has the same square in all directions around the axis. The sum has leaves.
:::

So there are two sets of three functions for one level. Which one is true? Both are. They span the same states, as north and east span the same map as two other roads at right angles. The turning set has a sharp $L_z = m_\ell\hbar$. The standing set has fixed directions, and it needs no complex numbers. A magnet along $z$ picks the turning set. A neighbour atom along $x$ picks the standing one. Chemists have neighbours, so they draw the standing set.

For $\mathrm{p}_x$ a measurement of $L_z$ gives $+\hbar$ in half of the cases and $-\hbar$ in the other half. The average is zero, and no single result is.

## Why is one d different? {#sec:hat-five-d}

Four of the d functions look like clover leaves, and the fifth is a dumbbell with a ring. Is nature unfair to $z$? No. With two letters you can write *six* clover leaves: $xy$, $yz$, $zx$, $x^2 - y^2$, $y^2 - z^2$ and $z^2 - x^2$. But the last three add up to zero, so one of them is told by the other two. Only five are free (@fig:hat-five-d-functions).

::: figure fig:hat-five-d-functions {fig=q1-05-five-d-functions width=1}
Three clover leaves that lie on the axes. They add up to zero, so there is room for only two functions. The usual choice is the first one, and the difference of the other two.
:::

Which two? One takes $x^2 - y^2$. The other must have a zero overlap with it, or in the words of Chapter 3, it must be orthogonal. It is the difference of the other two leaves:
$$ (z^2 - x^2) - (y^2 - z^2) = 2z^2 - x^2 - y^2 = 3z^2 - r^2. $$ {#eq:hat-d-z2}
So the odd one is two clover leaves laid over each other. The form comes from our choice of an axis and not from the atom.

Here is a test of that. Add the squares of all three p functions: $x^2/r^2 + y^2/r^2 + z^2/r^2 = 1$. All directions are gone. The five squares of the d functions do the same, with their factors in front. A set that is filled evenly is a ball. The leaves belong to the way we sort, and an atom in empty space shows no leaf in any direction.

## The factor in front {#sec:hat-factor-in-front}

The chance of finding the electron in some direction is one. So the sum of $Y^2$ over the whole ball must be one. A small patch on a ball of radius 1 is $\mathrm{d}\theta$ long from north to south, and $\sin\theta\,\mathrm{d}\varphi$ wide, because the circles of latitude get small at the poles. For $\cos\theta$ this gives
$$ \int_0^{2\pi}\!\mathrm{d}\varphi\int_0^{\pi}\cos^2\theta\,\sin\theta\,\mathrm{d}\theta = 2\pi\int_{-1}^{1}c^2\,\mathrm{d}c = 2\pi \times \frac23 = \frac{4\pi}{3}, $$ {#eq:hat-ball-sum}
where we wrote $c$ for $\cos\theta$. So the factor is $\sqrt{3/4\pi}$, as in the table. There is a way with no integral at all. The mean of $x^2 + y^2 + z^2$ over the ball of radius 1 is 1, and by symmetry each of the three has the mean 1/3. The surface is $4\pi$, so the sum is $4\pi/3$.

::: check chk:hat-angles
1. In @fig:hat-check-shape there are four shapes. Give each one its $\ell$ and, where it has one, its $m_\ell$.
2. In which directions is $3\cos^2\theta - 1$ zero? What do these directions form in space?
3. Compute the value of the function of $\mathrm{d}_{z^2}$ along $+z$ and along $+x$, without the factor in front. Which leaf is longer, and by how much?
4. A friend says: "The electron of $\mathrm{p}_z$ goes from the upper ball to the lower one through the centre." Which two pictures has your friend mixed up?
:::

::: figure fig:hat-check-shape {fig=q1-05-check-shape width=1}
For the first question. Plus and minus are the signs of the function.
:::
