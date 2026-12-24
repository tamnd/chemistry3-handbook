---
title: Sums of states
---

Levels stand still. But things happen in the world: an electron jumps, a bond breaks, light is made. Where does the movement come from, if each level is at rest?

## Two hands, two speeds {#sec:ope-two-hands}

The law of time has a property that you know from strings. If two functions obey it, their sum obeys it, too (@def:wav-superposition in F1). So nothing forbids a state that is half level 1 and half level 2.

Take the box of 1 nm and add the two levels in equal parts:
$$ \Psi = \frac{1}{\sqrt2}\left(\psi_1\,\mathrm{e}^{-\mathrm{i}E_1t/\hbar} + \psi_2\,\mathrm{e}^{-\mathrm{i}E_2t/\hbar}\right). $$ {#eq:ope-sum-of-two}

The factor $1/\sqrt2$ keeps the area under the square at one. Each part brings its own hand along, and the second hand is four times as fast. At the start both hands point the same way. Then the fast one runs ahead. After some time it is half a turn ahead, and the hands point against each other. After the same time again it has gained a whole turn, and both agree (@fig:ope-hands-of-two-states).

::: figure fig:ope-hands-of-two-states {fig=q1-03-hands-of-two-states width=1}
The hands of levels 1 and 2 at five moments. What counts is the angle between them. It has come once round after 3.67 fs, although neither hand is back at its start.
:::

What does the cloud do meanwhile? At the start the two functions are added with equal signs. In the left half both are positive, and the sum is high. In the right half level 2 is negative, and they nearly cancel. So the electron is in the left half. When the hands point against each other, level 2 has changed its sign against level 1, and now the right half is high. The cloud has gone over.

::: derivation der:ope-swing (The cloud of two levels) {lean="none: the square of a sum of two hands"}
Multiply $\Psi$ by its star. The two squares are easy to see, and the mixed terms are two hands that turn against each other. Together they are twice a cosine:
$$ \lvert\Psi\rvert^2 = \tfrac12\psi_1^2 + \tfrac12\psi_2^2 + \psi_1\psi_2\cos\frac{(E_2 - E_1)t}{\hbar}. $$ {#eq:ope-swing}
Only the last term knows the time. It comes back to its start after
$$ t_\mathrm{s} = \frac{h}{E_2 - E_1}. $$ {#eq:ope-swing-time}
:::

Look at what stands in the last formula. A *difference* of energies. The zero of the energy has dropped out, as the remark in @sec:ope-stands-still promised.

::: example ex:ope-slosh (One swing in a box of 1 nm)
The two levels are $1.504 - 0.376 = 1.128$ eV apart. The swing takes
$$ t_\mathrm{s} = \frac{\const[6]{h}}{\qty{1.128}{eV}} = \qty{3.67}{fs}. $$
How far does the average place go? It swings about the middle by $16L/9\pi^2$, which is
$$ \frac{16 \times \qty{1}{nm}}{9\pi^2} = \qty{0.180}{nm}. $$
So it goes from 0.320 to 0.680 nm and back. At the start the electron is in the left half with a chance of 92 %.
:::

::: figure fig:ope-cloud-that-swings {fig=q1-03-cloud-that-swings width=0.95 interactive=cloud-that-swings}
The cloud of the sum at five moments of one swing. The mark is the average place. On the web page you let it run and change the shares.
:::

A swinging cloud of charge is a small antenna. Its frequency is one over 3.67 fs, 273 THz. And light that lifts an electron from level 1 to level 2 has $h\nu = E_2 - E_1$, the same 273 THz. The swing and the light keep step. This is the reason why light of the right colour can carry an electron from one level to another, and P5 lives on it.

## Did anybody see such a swing? {#sec:ope-seen-swing}

Yes, in krypton. When a strong and short flash of light tears an electron out of a krypton atom, the ion that stays behind can be in a sum of two states. Their energies differ by 0.666 eV [@kramida2024]. @eq:ope-swing-time gives for this
$$ t_\mathrm{s} = \frac{\const[6]{h}}{\qty{0.666}{eV}} = \qty{6.21}{fs}. $$

::: experiment xp:ope-krypton (Electrons on time)
In 2010 a group from Garching, Berkeley and other places followed such ions with a second flash, shorter than a femtosecond. From the light that the ions took out of this flash they read the state of the ions. By changing the time between the flashes they saw the electrons move, in steps below one femtosecond and over several of them [@goulielmakis2010].
:::

The clock of the electrons is real.

## What does one ask for an energy? {#sec:ope-one-energy}

Back to the sum in the box. What is its energy? You could say 0.940 eV, the mean of 0.376 and 1.504. Now measure it, for one electron.

You will find 0.376 eV or 1.504 eV. You will never find 0.940 (@fig:ope-one-energy-each-time). A measurement of the energy has no other answers than the levels. Which of the two comes, nobody can say before. If you measure many electrons in the same state, each answer comes in half of the cases, and the *mean* of the list is 0.940 eV.

::: figure fig:ope-one-energy-each-time {fig=q1-03-one-energy-each-time width=0.95}
One hundred energies, measured one after the other on boxes in the same sum of levels 1 and 2. Drawn by a program. The dashed line is the mean of the hundred, and no mark lies on it.
:::

This, too, has been done with single particles.

::: experiment xp:ope-one-ion (One ion of mercury)
In 1993 a group held one ion of mercury in a trap and brought it into a sum of two of its states, with shares that they could choose. For one ion the result of a measurement was uncertain, except when one of the two shares was zero. It was most uncertain when both were equal [@itano1993].
:::

## A share is an area {#sec:ope-share-area}

In our sum the shares were given. What if somebody hands you a function, and you want to know how much of each level is in it?

F1 did this with arrows. The part of an arrow along a direction is its shadow, and you get it from a product (@sec:eig-shadows). Here the directions are the levels of the box. They are at right angles, each has the length one, and the product is an area. So the share of level $j$ in $\psi$ is
$$ c_j = \int \psi_j\,\psi\,\mathrm{d}x. $$ {#eq:ope-share}

Why does it work? Write $\psi = c_1\psi_1 + c_2\psi_2 + c_3\psi_3 + \cdots$ and multiply by $\psi_2$. Take the area. All products of different levels give zero, by @eq:ope-orthogonal. Only $c_2$ stays.

::: figure fig:ope-share-as-an-area {fig=q1-03-share-as-an-area width=0.95}
The product of the parabola with levels 1, 2 and 3. The area under the first product is nearly one. The second one has as much area below as above. Of the third a little is left over.
:::

::: example ex:ope-parabola-in-parts (The parabola in parts)
The parabola of @ex:ope-parabola-energy, normalized, gives three areas:
$$ c_1 = \qty{0.99928}{}, \qquad c_2 = 0, \qquad c_3 = \qty{0.03701}{}. $$
All shares with an even number are zero, because the parabola is the same from the left and from the right. For an odd number the area is $c_j = 8\sqrt{15}/(j\pi)^3$. The squares are
$$ c_1^2 = \left(\frac{8\sqrt{15}}{\pi^3}\right)^2 = \qty{0.9986}{}, $$
and 0.0014 for level 3. Level 5 has 0.00006.
:::

So the parabola is level 1 to 99.86 %. The sum of all squares is one. This looks as if the squares were chances, and it invites a test. If $c_j^2$ is the chance of the energy $E_j$, then the average energy must be the sum of chance times energy. With $E_j = 0.376\,j^2$ eV for our box the terms are:

| Level | Chance | Energy, eV | Product, eV |
| ---: | ---: | ---: | ---: |
| 1 | 0.99856 | 0.376 | 0.37549 |
| 3 | 0.00137 | 3.384 | 0.00464 |
| 5 | 0.00006 | 9.401 | 0.00060 |
| 7 and more | 0.00001 | | 0.00027 |
| all | 1 | | 0.3810 |

The area with the operator gave 0.381 eV, in @ex:ope-parabola-energy. Two roads, one number. The rule for the average and the rule for the shares belong together.

::: law law:ope-shares (The chance of a result) {evidence=xp:ope-one-ion lean="none: a law of nature, checked by counting"}
Write a normalized state as a sum of the eigenfunctions of an operator, $\psi = \sum_j c_j\psi_j$. A measurement of the quantity gives one of the eigenvalues. The chance of the eigenvalue $a_j$ is
$$ P_j = \lvert c_j\rvert^2. $$ {#eq:ope-chance-of-result}
If several eigenfunctions have the same eigenvalue, their chances add.
:::

It is called *Born's rule*, after Max Born. The dots on the screen are a case of it, with the place as the quantity. There the results lie side by side without gaps, so the sum is an area.

::: figure fig:ope-parabola-in-parts {fig=q1-03-parabola-in-parts width=0.95}
Left: the parabola and level 1, which can hardly be told apart, and their difference, fifty times larger. Right: the chances of levels 1, 3 and 5, on a scale in powers of ten.
:::

Turn the idea round, and you can *build*. Any shape that is zero at the walls is a sum of levels, if you allow enough of them. A smooth hill needs two or three. A corner needs many (@fig:ope-sum-of-ten-functions). It is the way from which F1 made a square wave out of sines (@sec:wav-square).

::: figure fig:ope-sum-of-ten-functions {fig=q1-03-sum-of-ten-functions width=0.95 interactive=sum-of-ten-functions}
A tent, built from the levels of the box: with one, two and ten of them. On the web page you set each share yourself and see the average energy of your state.
:::

## After the measurement {#sec:ope-after}

You measured the energy of one electron and found 1.504 eV. Measure again, at once. You find 1.504 eV, and again, as often as you ask. The sum is gone. The electron is in level 2 now, and level 1 has left no trace (@fig:ope-measure-and-after).

::: figure fig:ope-measure-and-after {fig=q1-03-measure-and-after width=0.95}
Before: a sum of two levels, whose cloud swings. A measurement of the energy gives one of two results. After: the level that belongs to the result, and its cloud stands still.
:::

So a measurement is not only a look. It changes the state, as a rule. This is where the chances come in. Between two measurements @eq:ope-time leaves nothing to chance: from the state now it fixes the state in ten femtoseconds. How the smooth law and the sudden jump go together is an open question, and people have argued about it for a hundred years. The numbers do not depend on the answer.

## The angle counts {#sec:ope-angle-counts}

Take the sum with a minus: $\psi_1 - \psi_2$, divided by $\sqrt2$. The shares are $1/\sqrt2$ and $-1/\sqrt2$. Their squares are the same as before. A measurement of the energy cannot tell the two sums apart.

But the electron sits in the *right* half, with 92 %. The two states are as different as left and right. And with $\psi_1 + \mathrm{i}\psi_2$ both halves have the same chance. In that state the cloud is in the middle of its way from right to left. With $\psi_1 - \mathrm{i}\psi_2$ it goes from left to right.

So distinguish two things. Multiply the *whole* state by −1 or by any hand, and nothing changes that you can measure. Turn the hand of *one part* against the other, and you have another state. In a survey with more than 200 students only 29 % answered a question on this correctly [@zhu2012]. If it feels odd, you are not the only one.

::: check chk:ope-sums
1. @fig:ope-check-shares shows 200 measured energies of a box of 1 nm. Which levels are in the state, and how large are the $\lvert c_j\rvert$? What can the list not tell you?
2. A sum of levels 1 and 3 of a box of 1 nm: how long does its cloud need for one swing? Does the average place move? Think of left and right.
3. Two states are $0.6\,\psi_1 + 0.8\,\psi_2$ and $0.6\,\psi_1 - 0.8\,\psi_2$. In what do they agree, and in what do they differ?
4. You measured the energy and found $E_2$. What do you find a second later in the same box?
:::

::: figure fig:ope-check-shares {fig=q1-03-check-shares width=0.75}
For the first question. How often each energy was found, in 200 boxes that were prepared in the same way. The numbers are invented.
:::
