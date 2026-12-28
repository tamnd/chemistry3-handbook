---
title: When the law comes late
---

Cottrell's law has a power in it: the current goes with $t^{-1/2}$. A power is easy to test, and a careful person tests it before she believes any number from it. Here is a real current. Does it have a root in it?

## A foil that drinks hydrogen {#sec:way-foil}

Palladium is a silvery metal with a strange habit. Hydrogen goes into it. The molecules part at the surface, and single H atoms walk through the metal from gap to gap. A voltage controls this. If the foil is negative in a strong base, water gives H atoms to it. If the foil is made more positive, the atoms come out again and leave their electrons behind.

::: figure fig:way-foil-that-fills {fig=p7-09-foil-that-fills width=1}
A foil of palladium that loses hydrogen, in three views. You see a sheet behind a round window. The particles: H atoms sit in the gaps between the palladium atoms, and they are rare near the face that touches the liquid. The symbols: the amount of H rises from zero at this face to its value inside. Not to scale.
:::

Nothing flows inside a metal, so nobody can stir. And H atoms are screened by the electrons of the metal, so no field pulls them. Only the walk is left. This looks like the cleanest test of the law that one can wish for.

A group in Karlsruhe has done it and published the readings [@guardi2025]. A foil of 55 µm was filled for 500 s, and then the voltage jumped so far that the hydrogen came out. The liquid was potassium hydroxide solution with 6 mol/L. It attacks skin and eyes at once, so this is a measurement to read about and not one to repeat.

::: figure fig:way-palladium-two-logs {fig=p7-09-palladium-two-logs width=1}
The current of a palladium foil after a step, on two axes with powers of ten. Filled dots: hydrogen goes out. Filled squares: hydrogen goes in. The dashed lines have the slope −0.5 of Cottrell's law. Data: Guardi and others, 2025, CC BY 4.0 [@guardi2025]; we thinned the rows.
:::

## The power between two points {#sec:way-power}

On two axes with powers of ten each power of the time is a straight line, and its slope is the power (@sec:way-tiny used the same paper). You do not need the paper. Two points are enough:
$$ m = \frac{\lg I_2 - \lg I_1}{\lg t_2 - \lg t_1}. $$ {#eq:way-power}

::: example ex:way-power-of-palladium (Between five and ten seconds)
On the way out the current is 3.54 mA after 4.99 s and 2.57 mA after 9.99 s. Which power of the time is this?

*Compute.* $\lg(2.57/3.54) = -0.139$ and $\lg(9.99/4.99) = 0.301$. So $m = -0.46$.

*Second way.* If the law holds, then $I\sqrt t$ is always the same. It is 7.9 mA s$^{1/2}$ at the first time and 8.1 at the second. The two differ by 3 percent.
:::

Do this for each pair of neighbours, and you get a new curve. It shows what a line drawn by eye would hide.

::: figure fig:way-slope-at-each-time {fig=p7-09-slope-at-each-time width=1}
The power of the time between neighbours in the table of @lab:way-when-the-law-comes-late. Filled dots: hydrogen goes out. Filled squares: hydrogen goes in. The line at −0.5 is Cottrell's law. The curve is the law for a foil with a closed back, computed with $D = \qty{2.2e-11}{m^2/s}$.
:::

On the way out the power is −0.34 at first. Between 2 and 20 s it is −0.46 to −0.48. After 50 s it falls to −1.4 and lower. So the law is there, but it comes late and it goes early. In this foil it lives for about twenty seconds.

## Too early {#sec:way-too-early}

At the time zero the law wants an endless current. No real electrode gives it, and there are several reasons for that.

- *The crossing.* In the first moment the way has no length, so the crossing is the slow part. For a while the partner at the metal is not yet used up. The current is then smaller than the law says. This is @eq:way-two-waits again, with a ceiling that falls while you look.
- *The liquid.* A large current needs volts in the liquid. They are missing at the border.
- *The cloud.* The border of a metal and a liquid stores charge, and a jump of the voltage has to fill this store first. This current is *added*, and it is over soon.
- *The meter.* A device that writes a row each 0.2 s cannot see what happens faster. We also do not know the time of the jump better than that.

The first two make the power smaller in size than 0.5, the third one makes it larger. In the foil the first readings lie *below* the root: at one second 7.4 mA where the later points promise 8.1. So the crossing or the liquid is a good suspect, and the cloud is not. These data cannot choose between the two.

## Too late {#sec:way-too-late}

The law was made for a liquid without an end. A foil has a back side. As long as the hollow has not reached it, the atoms near the open face know nothing of it. Then the store runs empty, and the current falls faster than the root.

When does this happen? In the time that a walk needs for the thickness $L$. The exact solution for a foil with a closed back says that the current is 1 percent below the root after
$$ t = \frac{L^2}{\qty{5.3}{}\,D}. $$ {#eq:way-back-side}
@exr:way-foil-with-two-sides derives it with a mirror.

::: example ex:way-foil-of-55 (The walk of hydrogen in palladium)
In the range of the root $I\sqrt t = 8.1$ mA s$^{1/2}$. In total 166 mC came out of the foil of 55 µm. How large is $D$? When does the back side make itself felt?

*No area needed.* The whole charge is $Q = zFc^*AL$. So @eq:way-cottrell becomes
$$ I\sqrt t = \frac{Q}{L}\sqrt{\frac{D}{\pi}}, \qquad D = \pi\Bigl(\frac{L\,I\sqrt t}{Q}\Bigr)^2. $$

*Numbers.* $\frac{55\times10^{-6}\times8.1\times10^{-3}}{0.166} = 2.7\times10^{-6}$, so $D = \qty{2.3e-11}{m^2/s}$.

*The back side.* $L^2/D = 132$ s, and one percent is missing after 25 s.

*Compare.* The authors found $2.1\times10^{-11}$ from the same run with another method, and they quote $3.3\times10^{-11}$ from the literature [@seiler2026].
:::

So one curve gives the power, the coefficient, and the time at which the power must fail. This last point is the strong one: we did not look at the late points to find $D$.

But the late points say more. The computed curve in @fig:way-slope-at-each-time falls after 25 s, as the dots do. At 100 s, however, the measured current is one eighth below the computed one, and at 200 s it is half as large again as the computed one. Another step has become slow. The authors come to the same result. They trust the walk for about the first 70 s, and they think of a step at the surface after that.

## The way in {#sec:way-the-way-in}

The squares are a warning. When hydrogen goes in, the power starts at −0.26, and after 200 s it is −0.47. One is tempted to say: the start is spoiled, and in the end Cottrell comes.

It cannot be so. After 200 s the foil has long been filled to its back. If only the walk counted, the power would be far below −1 by then. So −0.47 at this place is *not* the root of Cottrell. Something else goes on slowly. A part of the current may make hydrogen gas, and the metal may change its structure when much hydrogen is in it. The files do not tell. We only know what it is not.

::: remark rem:way-right-slope (The right slope at the wrong time) {lean="none: advice for reading data"}
A slope of −0.5 is consistent with a walk. It does not show that a walk is there. Ask two more questions: does the power hold over a factor of ten in time, and does it hold at a time at which the law may hold at all?
:::

::: figure fig:way-early-and-late {fig=p7-09-early-and-late width=1}
What hides a root of the time, at the start and at the end, and what each cause does to the current.
:::

::: check chk:when-the-law-comes-late
1. A current is 2.0 mA after 4 s and 0.80 mA after 25 s. Which power of the time is this?
2. A foil is half as thick. What happens to the time at which the back side is felt?
3. Somebody measures the first tenth of a second after a step and finds too much current for Cottrell's law. Name a cause. Which cause would give too little?
4. In a glass of still liquid no back side is near. Which of the entries in @fig:way-early-and-late ends the root there?
:::
