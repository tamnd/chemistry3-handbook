---
title: Choosing by Numbers
---

Two friends want to build a small tent, and it needs a pole. The pole will lie on two supports, 50 cm apart. In the middle it has to carry 100 N, about the weight of a bucket of water, and there it may bend by 10 mm and no more. They make a bet: *who finds the lighter pole?*

The first friend opens a table and looks for the stiffest metal in it. It is steel, with a modulus of 200 GPa. The second friend laughs, goes to the shed, and comes back with a stick of pine. Its modulus is 9.2 GPa. That is twenty-two times less (@fig:idx-opening).

::: figure fig:idx-opening {fig=m3-05-opening-a-bet width=1}
The bet. Both friends and their tent are invented. The two moduli are measured [@milhdbk1994a; @woodhandbook2021].
:::

Who wins? You could saw, plane, weigh and find out. But there are thousands of materials, and nobody saws them all. *Can a formula say it before anybody takes a saw?*

It can, and it is short. It has only two numbers of the material in it, the modulus and the density. The surprise is that they do not stand there as a plain quotient. A root comes in, and the root decides the bet.

::: figure fig:idx-three-views {fig=m3-05-three-views-a-pole width=1}
A bent pole in three views. The eye sees a curve. Inside, the rows of atoms on the upper side come closer together, and those on the lower side move apart. The equations tell how stiff and how heavy it is.
:::

Many people choose a material as the first friend did. They look for the largest number in a list. This chapter shows you why such a list has no answer in it, as long as nobody says what the part has to *do*. A part has a job, and the job decides.

## Goals

After this chapter you can:

- write the job of a part in four lines: function, limit, aim and free size;
- take the free size out of two equations and get one number that orders all materials;
- read a map of all solids, and lay a line over it that finds the best ones;
- check a stiff part for a second limit, its strength;
- compute what a tube, a fold or a foam saves;
- choose with two aims, mass and price, and write down the reason *and* the doubt.

## Are you ready?

1. A rod of steel and a rod of rubber have the same size. You pull both with the same force. Which one gets longer, and which number of the material says so?
2. What is the difference between *stiff* and *strong*?
3. Solve $S = c\,r^4$ for $r^2$.
4. On paper with powers of ten on both axes, a line goes up by two powers while it goes one power to the right. What is its slope, and what kind of equation does it show?

The answers are these. In question 1 it is the rubber, and the number is Young's modulus $E$. In question 2, *stiff* tells how little a thing gives way, and *strong* tells which stress it can bear at all. In question 3 it is $r^2 = (S/c)^{1/2}$. In question 4 the slope is 2, and $y = c\,x^2$ (@sec:plt-ticks-log).

::: informal (What you need about modulus and strength)
Pull a rod with the force $F$. The stress is the force divided by the section, $\sigma = F/A$. The strain is the stretch divided by the length. For a small pull the two are proportional, and the factor is Young's modulus: $\sigma = E\,\varepsilon$ (@def:tou-young-modulus). We give $E$ in GPa, a billion newtons on a square metre. The yield strength $\sigma_\mathrm{y}$ is the stress at which a metal stays bent (@def:tou-yield). We give it in MPa. A ceramic or a wood does not stay bent, it breaks, and then we take the stress at which it breaks. All three belong to the *material*, and not to the size of the piece.
:::

## Predict

Two poles do the job of the bet, and both bend by exactly 10 mm. One is made of steel, the other of pine. How heavy is the pole of pine?

- Three times as heavy as the one of steel. Pine gives way so easily that you need a thick stick.
- Just as heavy. What you win in density you lose in stiffness.
- About a quarter as heavy.

Write down your choice and one reason. The answer comes in @sec:idx-pole-bent.
