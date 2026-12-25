---
title: Balls give the old answer
---

P4 had another picture of a rate. Two hard balls fly about, and they react when they touch (@law:hit-line-of-centres). There was no top, no state and no $h$ in it. Our count is full of $h$. Can both be right?

## The top of two balls {#sec:top-of-two-balls}

Let the balls A and B have the masses $m_\mathrm{A}$ and $m_\mathrm{B}$, and let their centres be the distance $d$ apart when they touch. The line on the map is this: *the distance of the centres is $d$*. Who comes nearer has reacted. For now there is no hill.

What motions has a pair on this line? It flies as one body with the mass $m_\mathrm{A} + m_\mathrm{B}$. It turns, as a pair of the fixed length $d$ (@fig:top-two-balls). And the two may come nearer, but this is the motion over the line, so it does not count. The balls by themselves can only fly.

::: figure fig:top-two-balls {fig=p6-14-two-balls-touch width=1}
Left, before: two balls that fly, six motions. Right, on the line: one pair that flies and turns, five motions. The sixth is the way over the line.
:::

::: law law:top-hard-balls (Hard balls, by counting) {lean="none: the derivation below cancels h by hand; a program compared both formulas at 191 temperatures"}
For two hard balls that react at each touch, the count of @eq:top-rate gives

$$ k_\mathrm{r} = 4\pi d^2\,\sqrt{\frac{kT}{2\pi\mu}} = \pi d^2\,\sqrt{\frac{8kT}{\pi\mu}}, \qquad \mu = \frac{m_\mathrm{A}m_\mathrm{B}}{m_\mathrm{A} + m_\mathrm{B}}. $$ {#eq:top-hard-balls}

This is the cross section times the mean relative speed, as in the picture of collisions.
:::

::: derivation der:top-hard-balls (The states of a pair that touches) {lean="none: algebra with the sums of Chapters 4 and 5"}
1. *Flying.* The sums for one unit of volume are $1/\Lambda^3$, each with its own mass. In the ratio $q^\ddagger/(q_\mathrm{A}q_\mathrm{B})$ the masses combine to
$$ \left(\frac{h^2}{2\pi kT}\right)^{3/2}\left(\frac{m_\mathrm{A} + m_\mathrm{B}}{m_\mathrm{A}m_\mathrm{B}}\right)^{3/2} = \Lambda_\mu^3, $$
the cube of the thermal wavelength for the mass $\mu$.
2. *Turning.* The pair has the moment $I = \mu d^2$, and @law:stp-rotation gives $8\pi^2\mu d^2kT/h^2$ states. Compare this with $\Lambda_\mu^2 = h^2/(2\pi\mu kT)$. The number of states is
$$ \frac{4\pi d^2}{\Lambda_\mu^2}. $$ {#eq:top-ball-tiles}
3. *The share.* The two together are $\Lambda_\mu^3\times4\pi d^2/\Lambda_\mu^2 = 4\pi d^2\,\Lambda_\mu$.
4. *The traffic.* Now $\frac{kT}{h}\,\Lambda_\mu = \sqrt{\frac{kT}{2\pi\mu}}$, and $h$ is gone.
5. *The second form.* $\sqrt{\frac{8}{\pi}} = 4\,\sqrt{\frac{1}{2\pi}}$, so $4\pi d^2\sqrt{\frac{kT}{2\pi\mu}} = \pi d^2\sqrt{\frac{8kT}{\pi\mu}}$.
:::

Look at step 2. The number of ways to turn is the *surface of a ball* with the radius $d$, counted in small tiles with the side $\Lambda_\mu$ (@fig:top-pair-as-area). A pair that turns is one point that wanders over a ball. In Chapter 4 the free states were a volume, counted in cubes. Here it is a surface, counted in squares.

::: figure fig:top-pair-as-area {fig=p6-14-turning-pair-as-area width=1 interactive=turning-pair-as-area}
A hydrogen atom and a hydrogen molecule that touch at 0.2 nm, at 300 K. Each dot stands for one open state of turning, 33 on the whole ball. In the moving figure you turn the ball and change the distance and the temperature.
:::

And step 3 is a picture as well. The share is a thin shell around the ball: the surface $4\pi d^2$ and the thickness $\Lambda_\mu$. "At the top" means in this shell.

::: example ex:top-hard-balls (Both roads, with numbers)
Take the masses of $\ce{H}$ and $\ce{H2}$, 1.008 and 2.016 u, and $d = 0.20$ nm, at 300 K. This $d$ is a round number, chosen for the example.

*By collisions.* The reduced mass is $\mu = 0.672$ u, and the mean relative speed is 3074 m/s. The disc has the area $\pi d^2 = 0.1257$ nm². The product is $3.86\times10^{-10}$ cm³/s.

*By counting.* The wavelength is $\Lambda_\mu = 0.1230$ nm. The surface is $4\pi d^2 = 0.5027$ nm², so there are $0.5027/0.1230^2 = 33.2$ states of turning. The shell has the volume $0.5027\times0.1230 = 0.0618$ nm³, or $6.18\times10^{-23}$ cm³. Times $kT/h = 6.251\times10^{12}$ 1/s this is $3.86\times10^{-10}$ cm³/s.

*Look back.* The two numbers agree in all digits that a computer prints. They are one formula in two dresses.
:::

::: figure fig:top-both-roads {fig=p6-14-collisions-or-count width=1}
Both roads side by side. On the left the speeds are added first. On the right the states are counted first. The last line is the same.
:::

## Why it is no accident {#sec:top-no-accident}

Forget $h$ for a moment. Sit on ball A and watch the balls B fly past. A touch is a crossing of the surface with the radius $d$, from outside to inside. So the number of touches is the *traffic through a surface*. The area is $4\pi d^2$ and the traffic for one unit of area is $\rho\sqrt{kT/(2\pi\mu)}$ (@eq:top-flux). This is @eq:top-hard-balls.

The old picture sweeps a disc through the gas. The disc has the area $\pi d^2$, one quarter of the ball. It moves with the full mean speed, and that is four times $\sqrt{kT/(2\pi\mu)}$. The four goes from one factor to the other. Both picture the same touches.

So for balls the count is only a longer way. Its gain is that it does not stop at balls. @fig:top-last-digit shows the two roads from 100 to 2000 K.

::: figure fig:top-last-digit {fig=p6-14-same-to-the-last-digit width=1}
The rate constant of the two balls of @ex:top-hard-balls. Line: by collisions. Rings: by counting states, at eight temperatures. Both are computed.
:::

## A hill on top of the ball {#sec:top-hill-on-the-ball}

Now give the balls a hill: the energy at the distance $d$ is $E_0$. In the count this is one more factor, the price:

$$ k_\mathrm{r} = \pi d^2\,\sqrt{\frac{8kT}{\pi\mu}}\;\mathrm{e}^{-E_0/(RT)}. $$ {#eq:top-balls-with-hill}

This is the *line of centres* of P4. There it took an integral over all meetings, because only the energy along the line of the centres helps. Where did that condition go? It is still here. A meeting at a slant is a pair that turns while it touches. The energy of the slant is energy of turning at the top. It is counted there, in the $4\pi d^2/\Lambda_\mu^2$ states, and it does not help over the line.

::: check chk:top-larger-ball
@fig:top-larger-ball shows two pairs with the same masses. In the right pair $d$ is twice as large. *(a)* By which factor do the states of turning grow? *(b)* By which factor does $k_\mathrm{r}$ grow? *(c)* Both $d$ and the temperature are doubled. What do (a) and (b) give now?
:::

::: figure fig:top-larger-ball {fig=p6-14-check-larger-ball width=1}
For the check question. The masses are the same, and only the distance at the touch differs.
:::

Balls are the case in which nothing can go wrong at the touch: each side is as good as each other. Real molecules have sides. How much does this cost? Let a measured number answer.
