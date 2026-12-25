---
title: The diffusion clock
---

Steps are for walkers. You have a watch and a ruler. So turn the number of steps into seconds.

## From steps to seconds {#sec:stw-from-steps}

Say one step of the length $\ell$ takes the time $t_1$. In the time $t$ there are $N = t/t_1$ steps. Put this into @eq:stw-mean-square:
$$ \langle x^2\rangle = N\ell^2 = \frac{\ell^2}{t_1}\,t . $$

The mean square grows evenly with the time. Everything about the walker sits in one number, $\ell^2/t_1$. Nobody has to know the step and its time apart from each other. By an old habit half of this number has a name.

::: definition def:stw-diffusion-coefficient (Diffusion coefficient) {lean="none: a definition"}
The **diffusion coefficient** $D$ of a crowd says how fast its mean square grows in one direction:
$$ \langle x^2\rangle = 2Dt , \qquad D = \frac{\ell^2}{2t_1} \text{ for a walk along a line}. $$ {#eq:stw-two-d-t}
Its unit is $\mathrm{m^2/s}$.
:::

The unit is square metres for each second. Do not read it as an area that grows somewhere. It says: the *square* of the distance is what grows in step with time. The word [[diffusion>|diffusion]] itself means that things spread by such walks, with no wind and no stream.

Here are the two numbers that we use in most of this chapter. For sugar in water at 25 °C, $D = 5.2\times10^{-10}$ m²/s [@bionumbers2026]. For water vapour in air at 25 °C, $D = 2.5\times10^{-5}$ m²/s [@marreromason1972]. The vapour is nearly 50,000 times faster. @sec:stw-gas and @sec:stw-liquid tell why.

## One formula for all ways {#sec:stw-clock}

Now turn the question round. After which time is the typical distance equal to a given length $L$? Set $2Dt = L^2$.

::: law law:stw-clock (The diffusion clock) {lean="none: the definition of D, solved for the time"}
In the time
$$ t_L = \frac{L^2}{2D} $$ {#eq:stw-clock}
a crowd spreads so far that the mean square of its way in one direction is $L^2$.
:::

This is a mean and not an arrival. At the time $t_L$ about a third of the crowd is farther away than $L$, on one side or the other. A few came there long before. So the clock is good to a factor of two or three, and that is what we use it for. It tells you whether you must wait for a second, a week or a century.

::: example ex:stw-table-of-ways (Sugar crosses a millimetre)
How long does sugar need for 1 mm of still water?
$$ t_L = \frac{(\qty{0.0010}{m})^2}{2\times\qty{5.2e-10}{m^2/s}} = \qty{960}{s} , $$
or 16 minutes. For 1 cm the way is ten times as long, so the time is a hundred times as long: 27 hours. For 10 cm it is 111 days.

*Look back.* The thickness of a coin is minutes. The width of a finger is a day. The width of a hand is a season. Learn these three by heart, and you can judge most liquids.
:::

::: figure fig:stw-clock-slider {fig=t2-01-clock-slider width=1 interactive=stw-clock}
The clock for sugar in water. The scale of distance goes from a micrometre to a metre, and the time goes from a millisecond to thirty years. On screen a slider moves the distance.
:::

The other direction is the more useful one in the kitchen: *how far does it get in a day?* Solve $x^2 = 2Dt$ for the way, with 86,400 seconds. For sugar that is
$$ \sqrt{2\times\qty{5.2e-10}{m^2/s}\times\qty{86400}{s}} = \qty{0.0095}{m} , $$
nearly 1 cm. For water vapour in still air it is 2.1 m.

| Way | Sugar in water | Water vapour in air |
| --- | ---: | ---: |
| 1 µm | 1 ms | 20 ns |
| 10 µm | 0.1 s | 2 µs |
| 0.1 mm | 10 s | 0.2 ms |
| 1 mm | 16 min | 0.02 s |
| 1 cm | 27 h | 2 s |
| 10 cm | 111 days | 200 s |
| 1 m | 30 years | 5.6 h |

Read the table line by line. Each line has a way that is ten times longer than the one above, and a time that is a hundred times longer. On paper with powers of ten on both axes this makes a straight line with the slope ½ (@fig:stw-distance-against-time).

::: figure fig:stw-distance-against-time {fig=t2-01-distance-against-time width=1}
The way against the time for sugar in water and for vapour in air. Each step to the right is a hundred times the time and only ten times the way.
:::

Two false readings of the table are common. One is to divide the way by the time and to call it the speed of diffusion. Sugar goes 1 mm in 16 minutes, or 0.001 mm in a second, and 1 cm in 27 hours, or 0.0001 mm in a second. So there is no such speed: the longer the way, the slower it looks. The other is to halve the time when the way is halved (@fig:stw-twice-the-way).

::: figure fig:stw-twice-the-way {fig=t2-01-twice-the-way width=1}
Twice the way needs four times the time. Three times the way needs nine times the time.
:::

## A ladder of ways {#sec:stw-ladder}

The clock sorts the living world. What is small needs no stream. What is large must have one.

::: example ex:stw-lung-and-room (A lung and a room)
The small bubbles at the end of your airways are about 0.2 mm to 0.5 mm wide [@wikipediaalveolus2026]. So a molecule of vapour in one of them has a way of about 0.1 mm to the wall:
$$ t_L = \frac{(\qty{1.0e-4}{m})^2}{2\times\qty{2.5e-5}{m^2/s}} = \qty{2.0e-4}{s} . $$
A room that is 5 m long needs, by the same formula,
$$ t_L = \frac{(\qty{5.0}{m})^2}{2\times\qty{2.5e-5}{m^2/s}} = \qty{5.0e5}{s} , $$
nearly six days.

*Look back.* In the bubble a fifth of a millisecond is no time at all, so nothing has to stir there. In a room you smell the coffee after a few seconds. Then it did not come by diffusion. The air of a room is never still, and the smell travels with it.
:::

::: figure fig:stw-ladder-of-ways {fig=t2-01-ladder-of-ways width=1}
Five ways and their times. On the left stands who has to go this way. Below the dashed line diffusion is enough for life. Above it something must stir, blow or pump.
:::

The ladder in @fig:stw-ladder-of-ways is a rule for bodies. A bacterium of 1 µm gets its food in a millisecond, and it needs no blood. The worm *C. elegans* is 1 mm long and has neither lungs nor blood vessels [@wikipediacelegans2026]. A mouse could not live like that. Neither can you: your toes are a metre and a half from your lungs, and your heart pumps because oxygen would need years for this way.

## What the clock says about the cup {#sec:stw-cup-first}

The tea is 8 cm deep. The clock says
$$ t_L = \frac{(\qty{0.080}{m})^2}{2\times\qty{5.2e-10}{m^2/s}} = \qty{6.2e6}{s} , $$
and this is 71 days. So the first two answers of the prediction are out. An hour is good for 2 mm, and a day for 1 cm.

But the question was sharper. It asked for the top to be *half* as sweet as at the end, in a cup with a bottom and a surface. Some sugar arrives early. For this we need more than a typical distance. We need the whole curve, and @sec:stw-closed-cup has it.

There is one more doubt, and it is a good one. Is a cup of tea ever still? A hot cup is not. Its surface cools, the cool tea sinks, and the cup stirs itself. For the number 71 days the cup must have one temperature everywhere. The sugar itself does not stir. Sweet water is heavier than clear water, and it lies at the bottom already.

::: check chk:the-diffusion-clock
1. A stain in a wet cloth has spread by 3 mm in an hour. When will it have spread by 6 mm?
2. How long does water vapour need for a still layer of air of 2 mm? Use the table and no calculator.
3. Somebody says: "Sugar diffuses with one centimetre in a day, so it needs eight days for the cup." What is wrong?
4. A dye spreads in still water by 0.5 mm in 100 s. What is its $D$?
:::
