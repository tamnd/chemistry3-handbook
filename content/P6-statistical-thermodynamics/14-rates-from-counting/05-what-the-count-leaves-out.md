---
title: What the count leaves out
---

Go back to your seat at the pass. You count each person who steps over the line to the right, and you write "arrived". When is this wrong? P4 told three stories about it (@sec:where-it-breaks). Here we ask of each one: does the count come out too large or too small?

## Over the line and back {#sec:top-over-and-back}

A walker steps over the line, forgets his hat, goes back, and crosses again (@fig:top-back-over). You have written down two crossings to the right. One person has arrived.

::: figure fig:top-back-over {fig=p6-14-back-over-the-line width=1}
Three ways from left to right, seen on the map. The first crosses once. The second crosses to the right twice and to the left once. The third crosses and goes back for good.
:::

Take any path at all. Each time it goes over to the right, it can come back only by a crossing to the left. So a path that starts on the left and ends on the right has one crossing to the right *more* than to the left. It has at least one. A path that returns has as many of one kind as of the other, and it may have some.

::: law law:top-upper-bound (The count is never too small) {lean="none: a count of crossings for each path, in the model of moving balls with a balance at the line"}
Molecules move by the laws of Newton, and those who come from the left are in balance with the valley. Then the number of crossings to the right is at least the number of those who arrive. So the rate constant of @eq:top-rate is an *upper bound* for the true one, wherever the line is.
:::

This turns a weakness into a tool. If each line counts too much, the line with the *smallest* count is the best one. You may move the line and look for the least traffic.

::: example ex:top-line-beside (A line in the wrong place)
A path goes over a smooth top. Somebody puts the line a little beside it, where the energy is $1\,kT$ lower. By which factor is his count too large?

The states at his line are fuller by the factor $\mathrm{e}^1 = 2.7$, and the turnstile is the same. So he counts 2.7 times too many. Where do the others go? They have the energy to reach his line, but not the top. They climb a bit more, turn round, and come back over his line.

*Look back.* At $2\,kT$ below the top the count is 7.4 times too large. The place of the line matters most when the top is sharp.
:::

::: figure fig:top-where-line {fig=p6-14-where-to-put-the-line width=1}
Above, an invented hill, with its height in $kT$. Below, the number of crossings to the right that you count when the line stands at this place, divided by the number that arrive. The least count is at the top of the hill.
:::

In a liquid each molecule is pushed about, and it may cross the best line many times. Then even the least count is too large. P4 had the letter $\kappa$ for this (@sec:pas-come-back).

## Through the hill {#sec:top-through-the-hill}

The bound has a condition: "by the laws of Newton". A hydrogen atom does not keep to them strictly. It is so light that some atoms arrive on the other side without the energy of the top. This is the *tunnel* of P4 (@sec:pas-tunnel). They never pass over the line as a ball would, so the count misses them. Here it is too *small*.

How much is it? Take a smooth hill of the height 36.8 kJ/mol, with a top that is as sharp as the one of three hydrogen atoms in P4. For one direction there is an exact solution of the wave equation. @fig:top-through-hill has the share that gets through, at each energy. For a ball it is 0 below the top and 1 above it. For a hydrogen atom it is 0.09 at 30 kJ/mol. An atom with twice the mass has 0.03 there.

::: figure fig:top-through-hill {fig=p6-14-through-the-hill width=1}
Left, the share that gets through a smooth hill, against the energy, for a light atom and for one with twice the mass. Dashed: a ball. Right, by which factor the tunnel raises the rate of the light atom, from 300 to 1500 K. Computed for an invented hill in one direction.
:::

At 1000 K the tunnel makes the rate of this hill 1.26 times larger. At 300 K it is 12 times. In the cold nearly nobody has the energy of the top, and the few who sneak through make the whole traffic. For the real $\ce{H + H2}$ P4 found a factor of five at 300 K (@ex:pas-count-against-flask). So our simple hill has the right direction and the wrong size. A path for three atoms is no line on paper. Volume Q16 does it better.

## Nobody refills the top {#sec:top-too-few-collisions}

The other condition was the balance. The states at the top must be filled again as fast as they empty. In a thin gas a molecule waits long for the next touch, and only touches bring energy (@fig:top-too-few). Those with enough energy have left, and few new ones come. The top is emptier than Boltzmann says, so the count is again too large. P4, Chapter 9 has the whole story.

::: figure fig:top-too-few {fig=p6-14-too-few-collisions width=1}
A dense and a thin gas. Filled squares mark molecules with enough energy for the top. In the thin gas they leave, and nobody brings new energy in time. A drawing.
:::

## Light and heavy {#sec:top-light-and-heavy}

One more thing hides in $\Delta E_0^\ddagger$. It is counted from *lowest states*, and not from the floor of the valley. A bond shakes even in its lowest state. A light atom needs more energy for this than a heavy one.

::: example ex:top-lost-shake (Hydrogen and deuterium)
The lowest shake of $\ce{H2}$ costs 26.0 kJ/mol and that of $\ce{D2}$ 18.5 kJ/mol, from the lines of light [@huberherzberg2026]. How much faster may $\ce{H2}$ react because of this?

Suppose that at the top the bond is gone and nothing takes the place of its shake. Then $\ce{H2}$ has already climbed 7.5 kJ/mol more than $\ce{D2}$, before it starts. The hill is lower for it by this amount, and at 298 K

$$ \mathrm{e}^{\qty{7.51}{}/\qty{2.479}{}} = 21. $$

*Look back.* This is a limit. At a real top new shakes appear, and they also cost more for the light atom. If half of the difference survives, the factor is the root, 4.5. At 1000 K the full factor is only 2.5.
:::

::: figure fig:top-light-heavy {fig=p6-14-light-and-heavy width=1}
The lowest states of $\ce{H2}$ and $\ce{D2}$ in the same valley, and a top at which half of the difference is left. The light molecule starts higher, so its hill is lower.
:::

So one looks at the rates of light and heavy hydrogen to find out whether a bond to hydrogen is broken at the top. Volume O3 uses this as a detective does.

## Who repairs what {#sec:top-who-repairs}

::: figure fig:top-who-repairs {fig=p6-14-who-repairs-what width=1}
Four faults of the count: the direction of each one, when it is large, and which volume repairs it.
:::

Look at the column with the directions in @fig:top-who-repairs. Two faults make the count too large, and one makes it too small. The fourth may do either. So a computed constant that agrees with the measured one may be right twice, or wrong twice. To know which, you need a second temperature or a second mass.

::: check chk:top-too-large-or-small
Say for each case whether the count of @law:top-rate is too large or too small. *(a)* A large molecule turns over in a thick liquid. *(b)* A single hydrogen atom changes its place at −150 °C. *(c)* The line was put where the map has a small hollow on the way up. *(d)* Heavy atoms react in a dense hot gas.
:::
