---
title: Pure numbers
---

Six pipes, three fluids, seventy-four measurements. Each point is the friction that a stream makes at the wall of a pipe. Can you see a rule?

## A cloud and a line {#sec:cnv-cloud-and-line}

::: figure fig:cnv-six-pipes-many-curves {fig=t2-05-six-pipes-many-curves width=1}
The friction at the wall against the mean speed, measured in smooth pipes from 3.6 mm to 126 mm [@stantonpannell1914]. Both axes go in powers of ten. Each colour is a fluid and each shape is a pipe.
:::

The points were measured at the National Physical Laboratory in England before 1914. Water, air and a thick oil went through smooth pipes, the thinnest like a straw and the widest like a stove pipe. The friction goes from 0.04 Pa to 6200 Pa. In @fig:cnv-six-pipes-many-curves they are a cloud. For a new pipe you would have to measure again.

Now do two divisions for each point. Divide the friction $\tau_\mathrm s$ by $\tfrac18\rho\bar u^2$. This gives the *friction factor* $f$ of the pipe, a number with no unit. Then take the Reynolds number in place of the speed.

::: figure fig:cnv-six-pipes-one-curve {fig=t2-05-six-pipes-one-curve width=1}
The same 74 points, drawn with pure numbers. The line for smooth flow is computed with $f = 64/\mathrm{Re}$ (Chapter 2). The line for turbulent flow is a correlation, $f = 0.316\,\mathrm{Re}^{-1/4}$.
:::

The cloud is a line. Oil, air and water lie on it one behind the other (@fig:cnv-six-pipes-one-curve). Between 2000 and 4000 you see the jump from the smooth flow to the turbulent one, and that the thinnest pipe jumps late. To bring the points together nobody has fitted anything. We only divided.

What is behind this? Nature does not know metres and seconds. If a rule is true, it must be true for a being with another ruler and another clock. So it must be possible to write it with numbers that do not change when the units change. These are the **dimensionless numbers**, or pure numbers. And there are fewer of them than there are quantities.

## Count and divide {#sec:cnv-count}

The friction $\tau_\mathrm s$ depends on four things: $\rho$, $\bar u$, $d$ and $\eta$. With $\tau_\mathrm s$ itself these are five quantities. Their units are built from three: kg, m and s. Five minus three is two. So there are two pure numbers, and the rule is a curve and not a mountain in five dimensions.

::: theorem thm:cnv-counting (Quantities minus dimensions) {lean="none: a statement about units; its linear algebra stands in F1"}
A rule between $n$ quantities, whose units are built from $r$ independent basic units, can be written as a rule between $n - r$ pure numbers.
:::

*Why this is so.* Try a product of powers of the $n$ quantities. Its unit is a product of powers of the basic units, and each of these powers must be zero. That is one equation for each basic unit, so $r$ equations for $n$ unknown powers. Volume F1 has counted what is left when $r$ independent equations bind $n$ unknowns: $n - r$ free directions (@eq:bal-free). Each free direction is a pure number. That *every* true rule can be written with nothing else follows from the being with the other ruler: what changes with the ruler cannot be in the rule on its own.

A word of care. "Independent" is needed. If two basic units come only as a pair, they count as one.

Now the heat. The coefficient $h$ depends on six things: on $\bar u$, $\rho$, $\eta$ and $d$ as before, and on $c_p$ and $\lambda$ of the fluid. With $h$ these are seven quantities, and the basic units are kg, m, s and K. Seven minus four is three (@fig:cnv-count-and-divide).

::: figure fig:cnv-count-and-divide {fig=t2-05-count-and-divide width=1}
Seven quantities, four basic units, three pure numbers. Each row has the powers of the units, and the three products at the bottom have only zeros.
:::

Three pure numbers in place of seven quantities: this saves you a life of measuring. For ten values of each of six quantities you would need a million runs. For ten values of each of two numbers you need a hundred.

## Each number is a race {#sec:cnv-races}

You can choose the three numbers in many ways. Good ones have a meaning.

The first is $\mathrm{Re}$. The second belongs to the fluid. It compares how fast the push spreads with how fast heat spreads, $\eta/\rho$ with $a = \lambda/(\rho c_p)$. For molecules $D$ stands in the place of $a$:
$$ \mathrm{Pr} = \frac{\eta/\rho}{a} = \frac{\eta c_p}{\lambda} , \qquad \mathrm{Sc} = \frac{\eta/\rho}{D} . $$ {#eq:cnv-prandtl}
They are the *Prandtl number* and the *Schmidt number*. The third has the answer in it.

::: definition def:cnv-nusselt-sherwood (Nusselt number and Sherwood number) {lean="none: a definition"}
The *Nusselt number* of a wall with the length $L$ and its brother for molecules, the *Sherwood number*, are
$$ \mathrm{Nu} = \frac{hL}{\lambda} = \frac{L}{\delta} , \qquad \mathrm{Sh} = \frac{kL}{D} = \frac{L}{\delta} , $$ {#eq:cnv-nusselt}
each with its own film $\delta$ and with the conductivity or the diffusion coefficient *of the fluid*. For a pipe $L$ is $d$.
:::

In one sentence: $\mathrm{Nu}$ says how many times thinner the film is than the pipe is wide. You can also say how many times faster the heat goes than through still fluid of the thickness $d$. A value of 1 means "as if nothing moved".

::: figure fig:cnv-ratios-as-races {fig=t2-05-ratios-as-races width=1}
Each number is a race of two. The bars show who is slower. The values are for water at 0.8 m/s in a pipe of 25 mm, and for sugar in this water.
:::

$\mathrm{Pr}$ is 7.0 for water of 20 °C and 0.71 for air. In air heat is a little faster than push, in water it is seven times slower. So at a warm wall in water the temperature changes in a layer that is thinner than the layer in which the speed changes. In a thick oil it is much thinner still (@fig:cnv-pr-and-sc). For sugar in water $\mathrm{Sc}$ is 1900. Sugar has to cross the last few hundredths of a millimetre on its own, by the coin of Chapter 1.

::: figure fig:cnv-pr-and-sc {fig=t2-05-pr-and-sc width=1}
The layer in which the speed changes, and the layer in which the temperature changes, on a flat wall in smooth flow. The second one is thinner by about the third root of the Prandtl number. The value 1000 for oil is our round number.
:::

## The curve for heat {#sec:cnv-correlation}

People have measured $h$ in many pipes and with many fluids. For turbulent flow in a smooth pipe the points lie near this line:

$$ \mathrm{Nu} = \qty{0.023}{}\,\mathrm{Re}^{\qty{0.8}{}}\,\mathrm{Pr}^{1/3} \qquad \text{for } \mathrm{Re} > 10^4 . $$ {#eq:cnv-pipe}

This is a *correlation*. It is a line through measured points, with a range and a spread. No theory gives 0.023. The textbook that we use says that formulas of this old kind can miss a measured value by 25 percent on one side and 40 percent on the other, and that they are most often much better than this [@lienhard2024]. So print $h$ with two good digits and believe the first one.

::: figure fig:cnv-cloud-around-the-line {fig=t2-05-cloud-around-the-line width=1}
The correlation of this section for water, with a band of a quarter up and down. The dashed line is a newer formula from the same textbook, with an error of about 10 percent. At high Reynolds numbers it leaves the band.
:::

::: example ex:cnv-one-pipe (One pipe, from the speed to the film)
Water of 20 °C runs with 0.80 m/s through a smooth pipe of 25 mm. How well does the wall give off heat?

First the kind of flow: $\mathrm{Re} = 998\times0.80\times0.025/0.00100$ = 20,000. It is turbulent. Then the curve:
$$ \mathrm{Nu} = \qty{0.023}{}\times20000^{\qty{0.8}{}}\times\qty{7.0}{}^{1/3} = 121 , $$
$$ h = \frac{\mathrm{Nu}\,\lambda}{d} = \frac{121\times\qty{0.60}{W/(m.K)}}{\qty{0.025}{m}} = \qty{2900}{W/(m^2 K)} . $$
The film is 25 mm divided by 121, or 0.21 mm.

*Look back.* The newer formula gives 3500. That is 21 percent more. Both are right within their spread. If a machine works only with 2900 and not with 2300, it is not safe to build it.
:::

::: example ex:cnv-water-and-air (The same number, another fluid)
Now blow air through the same pipe with the same $\mathrm{Re}$ = 20,000. For this the air needs 12 m/s. The flow has the same eddies in the same places. Only $\mathrm{Pr}$ is another, 0.71:
$$ \mathrm{Nu} = \qty{0.023}{}\times20000^{\qty{0.8}{}}\times\qty{0.71}{}^{1/3} = 57 , \qquad h = \frac{57\times\qty{0.0257}{}}{\qty{0.025}{}} = \qty{58}{W/(m^2 K)} . $$

*Look back.* The film in air is 0.44 mm, only twice as thick as in water. But $h$ is 50 times smaller. Most of this comes from the conductivity, which is 23 times smaller in air. This is why a car radiator has thin fins on the side of the air and none on the side of the water.
:::

::: figure fig:cnv-card-of-numbers {fig=t2-05-card-of-numbers width=1}
Six numbers and six sentences. The values are for the pipe of the example.
:::

::: figure fig:cnv-check-same-number {fig=t2-05-check-same-number width=1}
Two pipes and one curve. Pipe P has water and pipe Q has air.
:::

::: check chk:pure-numbers
1. The two pipes in @fig:cnv-check-same-number lie on the same point of the curve for $f$. Do they have the same friction in Pa? Do they have the same $h$?
2. Somebody writes $\mathrm{Nu} = 121$ W. What is wrong?
3. A drop falls through a liquid. The time it needs and the things on which the time depends are five quantities in all, with the basic units kg, m and s. With how many pure numbers can you write the rule?
4. In still water around a warm ball $\mathrm{Nu}$ is 2, with the diameter as length. How thick is the film, compared with the ball?
:::
