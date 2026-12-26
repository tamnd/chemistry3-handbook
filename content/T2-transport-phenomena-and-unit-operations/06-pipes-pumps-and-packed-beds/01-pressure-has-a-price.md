---
title: Pressure has a price
---

Let us begin with the closed taps, because still water is easier. Then somebody opens a tap.

## Height, in metres of water {#sec:pum-height}

A column of water presses on its floor. One metre of it gives $\rho g\times1\ \text{m} = 998\times9.81 = 9800$ Pa, or about a tenth of a bar. So a pressure can be told as a height. Ten metres of water are 0.98 bar, and one bar is 10.2 m of water. People who work with pumps do it all the time, and they call such a height a *head*.

In our house the pipe in the cellar has 5.0 bar more than the air outside. That is 51 m of water. The tenth floor lies 30 m higher, so 21 m are left there, or 2.1 bar. Each floor of 3 m takes 0.29 bar. Nothing has been lost. If you carried the gauge down again, the 0.29 bar would be back on each floor.

::: figure fig:pum-needles-along-a-pipe {fig=t2-06-needles-along-a-pipe width=1}
Five gauges on one level pipe, 100 m long. Above, the tap at the end is closed, and all needles stand at the same place. Below, the tap is open, and each needle stands lower than the one before. The numbers are our own round numbers.
:::

Now take a level pipe, so that height plays no part (@fig:pum-needles-along-a-pipe). With the tap closed all gauges show the same. With the tap open they go down along the way, by equal steps for equal lengths. This part does *not* come back when you turn round. It is the price of the motion.

## Three purses {#sec:pum-three-purses}

Follow one kilogram of water. Its pressure can push something, its height can fall, and its speed can hit something. These are three purses, and money can go from one to the other. There is one hole, and it is friction (@fig:pum-three-purses).

::: figure fig:pum-three-purses {fig=t2-06-three-purses width=1}
Three purses of one kilogram of water, all in metres of water: pressure, height and speed. A pump puts something in. Friction takes something out, and it does not come back.
:::

::: theorem thm:pum-mechanical-balance (The balance of a flow in metres) {lean="none: an energy account of a real flow; the derivation stands below"}
A liquid flows steadily from place 1 to place 2. A pump between them gives the head $H_\mathrm{p}$, and friction takes the head $H_\mathrm{f}$. Then
$$ \frac{p_1}{\rho g} + z_1 + \frac{\bar u_1^2}{2g} + H_\mathrm{p} = \frac{p_2}{\rho g} + z_2 + \frac{\bar u_2^2}{2g} + H_\mathrm{f} . $$ {#eq:pum-balance}
Here $z$ is the height of the place. Each term is a length.
:::

::: derivation der:pum-balance (Where the metres come from) {lean="none: an account of work for one kilogram"}
1. Take one kilogram of the liquid. Its volume is $1/\rho$, and this volume does not change.
2. At place 1 the liquid behind it pushes it in. This work is the pressure times the volume, $p_1/\rho$. At place 2 it pushes the liquid in front of it and gives the work $p_2/\rho$ away.
3. Between the two places it climbs by $z_2 - z_1$. This costs $g(z_2 - z_1)$.
4. Its energy of motion grows by $(\bar u_2^2 - \bar u_1^2)/2$. (In a rough flow all parts of the liquid have nearly the mean speed, so we may write the mean here.)
5. The pump gives the work $w_\mathrm{p}$. The rubbing of layers and eddies turns the work $w_\mathrm{f}$ into warmth.
6. What comes in is what goes out: $p_1/\rho + gz_1 + \bar u_1^2/2 + w_\mathrm{p} = p_2/\rho + gz_2 + \bar u_2^2/2 + w_\mathrm{f}$. Divide each term by $g$. A work for one kilogram, divided by $g$, is a height.
:::

This is a law, since it is the energy account of Volume T1 with the warmth put into one term. All that we do not know sits in $H_\mathrm{f}$. The rest of the chapter hunts for this one number.

How much warmth is it? A head of friction of 10 m is 98 J for each kilogram. This warms the water by 0.023 K. No hand can feel that. So the energy is not gone, but nobody can use it any more. For the pump it is lost.

::: figure fig:pum-line-of-pressure {fig=t2-06-line-of-pressure width=1}
Pressure along a level pipe with a narrow part in the middle, computed. Where the pipe gets narrow, the water gets faster, and the pressure falls at once. Where it gets wide again, a part comes back, and a part is lost in eddies. In the narrow part the line is much steeper.
:::

@fig:pum-line-of-pressure has both kinds of fall in one line. At the mouth of the narrow part pressure is *changed* into speed, and most of it comes back later. Along the pipe pressure is *spent*. If you see a low pressure at one place, ask which of the two it is.

::: example ex:pum-tenth-floor (Who pays for the way?)
The pipe in the house has 15 mm of inner width, and the shower takes 0.30 L/s. The gauge in the cellar stays at 5.0 bar, and the shower is 30 m higher. We borrow one number from the next section: along the 30 m of pipe the friction is 0.70 bar.

*Speed.* The area is 1.77 cm², so $\bar u = 1.7$ m/s, and $\bar u^2/2g = 0.15$ m. This is 0.014 bar.

*Balance in metres.* $51.1 - 30 - 7.2 - 0.15 = 13.7$ m are left in front of the tap. This is 1.35 bar.

| Purse | in m | in bar |
| --- | ---: | ---: |
| at the start | 51.1 | 5.00 |
| height | 30.0 | 2.94 |
| friction | 7.2 | 0.70 |
| speed | 0.15 | 0.014 |
| left in front of the tap | 13.7 | 1.35 |

*Look back.* The pump of the water works, far away, has paid for all of it. Height takes most, speed almost nothing. With the tap closed the friction is zero, and the top needle goes back to 2.06 bar.
:::

::: figure fig:pum-check-which-needle {fig=t2-06-check-which-needle width=1}
For the second question below. Water flows from left to right through a level pipe with a wide, a narrow and a middle part.
:::

::: check chk:pressure-has-a-price
1. All taps are closed. The gauge in the cellar shows 4.0 bar. What does a gauge show 12 m higher?
2. In @fig:pum-check-which-needle all three parts have the same length. Between which two neighbours is the difference greatest?
3. Water runs down inside an upright pipe, with the same speed everywhere. Two gauges, one above the other, show the same pressure. How large is the friction for each metre?
:::
