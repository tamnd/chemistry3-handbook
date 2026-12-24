---
title: Places that are taken
---

Switch off the pull. What is left is a gas of hard balls, and for this gas you only have to count.

## Two rods on ten places {#sec:vir-rods}

Begin with a line. It has ten places side by side. A rod covers two of them, so it can lie in nine ways: its left end is on place 1, 2, and so on up to 9. You have two rods, a blue one and a red one. How many ways are there for both?

If the rods did not mind each other, it would be $9\times9 = 81$. But they cannot overlap. @fig:vir-rods has all 81 pairs as fields. In the shaded band the two rods would lie on each other.

::: figure fig:vir-rods {fig=p6-10-balls-in-one-dimension width=1}
Two rods on a line of ten places. Left: one of the ways. Right: each field is a pair of positions. In the 25 crossed fields the rods would overlap, and 56 fields are left.
:::

Count the band. Nine fields have the red rod just where the blue one is. Eight fields have it one place to the right, and eight have it one place to the left. So 25 fields are lost, and $81 - 25 = 56$ are left.

Look at the band once more. For a blue rod somewhere in the middle there are *three* places where the red one cannot begin, though the blue rod covers only two. The band is wider than the rod. Why? The left end of the red rod must keep away from the blue rod on both sides. This little fact will soon give a factor of four.

For a line of $n$ places the count is $(n-2)(n-3)$. At $n = 10$ this is $8\times7 = 56$, as it must be. Two points without a length would have $n^2$ ways.

::: example ex:vir-rods-push (Two rods push harder)
The pressure is $kT$ times the slope of the logarithm of the number of ways (@der:mon-gas-law). On a line it is the slope with $n$. Two points have $\ln n^2 = 2\ln n$, and the slope is
$$ \frac{2}{10} = \qty{0.200}{}. $$
Two rods have $\ln(n-2) + \ln(n-3)$, and the slope is
$$ \frac{1}{10-2} + \frac{1}{10-3} = \qty{0.268}{}. $$
So the rods push 34 % harder on the end of the line. No rod is faster than a point. *They have fewer ways, and each new place gives them a larger share of new ones.*
:::

## A ball that keeps out {#sec:vir-keep-out}

Now go into space. An atom is a hard ball with the diameter $d$. Two of them touch when their centres are $d$ apart. So the centre of a second ball cannot come into a ball with the *radius* $d$ around the first centre. @fig:vir-keep-out shows this ball. Turn it, and see that the forbidden room is much larger than the atom.

::: figure fig:vir-keep-out {fig=p6-10-ball-that-keeps-out width=1 interactive=ball-that-keeps-out}
The small ball is an atom. The large one is the room that is closed to the *centre* of any other atom. In the moving figure you turn it, and you move the second atom around the first.
:::

How much larger? The atom has the radius $\tfrac12d$, and the forbidden ball has the radius $d$. A ball with twice the radius has eight times the volume. So one atom closes eight times its own volume to the next one.

But that is for *two* atoms. The room is closed because both of them are there, and each of them may say "you are in my way". If you give each atom its share, it is half of eight: four times its own volume. @fig:vir-four-times shows how the eight is shared.

::: figure fig:vir-four-times {fig=p6-10-four-times-the-ball width=1}
Why it is four and not eight. The forbidden ball has the volume of eight atoms. It belongs to a pair, so each atom of the pair answers for half of it.
:::

## Count the places of a gas {#sec:vir-count-places}

::: derivation der:vir-hard-balls (The gas of hard balls) {lean="none: a product of many factors near one, in the limit of a thin gas; the model is a gas of hard balls"}
Take $N$ balls in the volume $V$, one after the other. Each one closes the room $v = \tfrac43\pi d^3$ to the centres of those that come later.

1. The first centre finds the whole volume $V$. The second finds $V - v$. The third finds $V - 2v$, and so on. This is right if the forbidden balls do not overlap each other, so the gas must be thin.
2. The number of ways to place all of them is smaller than for points by the factor
$$ \left(1 - \frac{v}{V}\right)\left(1 - \frac{2v}{V}\right)\cdots\left(1 - \frac{(N-1)v}{V}\right). $$
3. Take the logarithm. For a small $x$ the logarithm of $1-x$ is $-x$. So you add $v/V$ times $1 + 2 + \dots + (N-1)$, and this sum is $\tfrac12N^2$ for a large $N$. The logarithm of the factor is $-\tfrac12N^2v/V$.
4. The pressure is $kT$ times the slope of the logarithm with $V$. The points give $N/V$. The factor gives $+\tfrac12N^2v/V^2$:
$$ p = kT\left(\frac NV + \frac{N^2v}{2V^2}\right). $$ {#eq:vir-hard-pressure}
5. Take a mole, $N = N_\mathrm{A}$ and $V = V_\mathrm{m}$, and divide by $RT/V_\mathrm{m}$:
$$ \frac{pV_\mathrm{m}}{RT} = 1 + \frac{N_\mathrm{A}v}{2}\times\frac{1}{V_\mathrm{m}}. $$
Compare with @eq:fug-virial. The number in front of $1/V_\mathrm{m}$ is the second virial coefficient.
:::

::: law law:vir-hard-balls (Hard balls) {lean="none: the derivation before it"}
A gas of hard balls with the diameter $d$ has the second virial coefficient
$$ B = \tfrac23\pi N_\mathrm{A}d^3. $$ {#eq:vir-hard-balls}
This is four times the volume of the balls themselves. It does not depend on the temperature. We call this number $b$.
:::

::: example ex:vir-hard-balls (The size of an argon atom)
Take $d = \qty{0.307}{nm}$. Section 4 shows where this number comes from. Then
$$ b = \tfrac23\pi\times\const[6]{N_A}\times(\qty{3.07e-10}{m})^3 = \qty{3.65e-5}{m^3/mol}, $$
and this is 36.5 cm³/mol.

*Look back.* A mole of gas at 300 K and 1 bar takes 24,943 cm³. The size of the atoms adds 36 to that, and this is one part in seven hundred. It is much more than the balls themselves have, for these are 9.1 cm³.
:::

So here is the answer to the question before this section. *Hard balls are harder to press than an ideal gas, at every temperature.* No energy came into the count. Every way with an overlap is simply gone, whether it is cold or hot.

@fig:vir-throw shows the same count with chance. Balls are thrown at random places into a flat box. With 2 balls, 96 of 100 throws have no overlap. With 8 balls it is one throw in four. With 20 balls it is about three throws in a hundred thousand, from two million throws of a program. (The figure makes only 1000 throws for each number of balls. If you see a good one with 20 balls, it is luck.) Each new ball takes away a larger share of the ways than the one before it.

::: figure fig:vir-throw {fig=p6-10-throw-balls-into-a-box width=1 interactive=throw-balls-into-a-box}
Balls at random places, simulated. Two that overlap are marked, and such a throw does not count as a way. In the moving figure you choose the number of balls and throw again.
:::

How far does the count go? Step 1 said that the gas must be thin. In a dense gas we make two mistakes. Step 3 left out the squares, and they would raise the pressure. Step 1 took away some room twice, where two forbidden balls overlap, and this lowers it. The first mistake is the larger one. @fig:vir-hard-gas compares our one term with a program that moves 64 balls about. When the balls fill 5 % of the room, the two agree within about 3 %. At 30 % the pressure is nearly twice as high as our term says.

::: figure fig:vir-hard-gas {fig=p6-10-hard-ball-gas width=1}
The pressure of hard balls over that of an ideal gas, against the share of the room that the balls fill. The line is @eq:vir-hard-pressure. The points are simulated with 64 balls, and each is good to about 5 %.
:::

::: check chk:vir-taken
1. A ball has twice the diameter of another. By how much is the room larger that it closes to a ball of its own kind? @fig:vir-check-double has a drawing.
2. @fig:vir-check-sign has two real gases at one temperature, and an ideal one. Which of the two could be hard balls? How do you see it?
3. Two *points* fly in the same vessel as two hard balls, at the same temperature. Which of the pairs has more kinetic energy?
:::

::: figure fig:vir-check-double {fig=p6-10-check-double-diameter width=0.9}
For the first question. Two kinds of balls, with the room that each closes to the centre of its own kind.
:::

::: figure fig:vir-check-sign {fig=p6-10-check-sign width=0.9}
For the second question. The number $pV_\mathrm{m}/(RT)$ of three gases against the pressure.
:::

Hard balls explain the right end of @fig:vir-nine-numbers, where $B(T)$ is above zero and hardly moves. They cannot explain the left end. No count of lost places ever gives −183. For that a place must count *more* than one.
