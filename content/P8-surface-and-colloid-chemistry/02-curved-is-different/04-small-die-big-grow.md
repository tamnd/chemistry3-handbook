---
title: The small die, the big grow
---

In the box with the pond the drop had no chance. Now take the pond away. The box holds only drops, some smaller and some larger. The air is full of vapour from all of them. Who gives, and who takes?

## A market without a pond {#sec:crv-without-a-pond}

Each drop asks for its own relative pressure, $e^{l_\mathrm{K}/r}$. The air has only one, and it lies somewhere between what the smallest drops need and what the largest ones need. So there is one radius that is just at home in this air. Drops below it find the air too dry, and they lose water. Drops above it find the air too wet, and they gain water. The water goes through the air from the small ones to the large ones.

::: figure fig:crv-ripening-in-steps {fig=p8-02-ripening-in-steps width=1}
Forty drops at the start and at three later times. The total amount of water is the same in all four pictures. Simulated with the law of this section, with the drops far apart and with chance places. The time has no unit here.
:::

When a small drop has gone, the air gets a little drier, because there is one less that pushes water into it. The radius that is just at home moves up. A drop that was winning yesterday can be on the losing side today. In @fig:crv-ripening-in-steps forty drops become twenty, then eleven, then five. The mean radius grows, although no water has come in.

::: definition def:crv-ripening (Ostwald ripening) {lean="none: a name for a process"}
**Ostwald ripening** is the growth of large drops, bubbles or grains at the cost of small ones. The substance goes through the space between them, molecule by molecule. No two drops have to touch.
:::

Wilhelm Ostwald described it in 1896 [@wikipediaostwaldripening2026]. The words "no two drops have to touch" are important. Two drops that meet and join also make a larger one. That is another process, and Chapters 11 and 12 keep the two apart.

Why does nature prefer few large drops? Take @eq:crv-extra-g, or simply count the edge. The same water has less surface when it is in fewer drops. Ripening is a way downhill that needs no push from outside.

## How fast? {#sec:crv-how-fast}

::: derivation
We want the growth of the mean radius $r$, and we ask only how it goes with $r$, not for the exact factor.

*What drives it.* The vapour near a drop is more than the mean by about $l_\mathrm{K}/r$, because $e^{l_\mathrm{K}/r}-1\approx l_\mathrm{K}/r$ for drops that are not tiny. So the difference goes with $1/r$.

*What slows it.* The molecules have to wander through the space between the drops. The way that counts is about as long as the drop is wide, so the slope of the concentration goes with $1/r$ once more.

*Together.* The flow onto each square metre goes with $1/r^2$, and this is the speed with which the radius grows:
$$ \frac{\mathrm{d}r}{\mathrm{d}t} = \frac{\text{constant}}{r^2} \qquad\text{so}\qquad r^3 = r_0^3 + k_3 t. $$ {#eq:crv-third-root}

*Another road.* In a dry foam the bubbles touch, and only a thin wall of liquid stands between them. The gas goes straight through the wall, and the wall does not get thicker when the bubbles grow. So the second factor $1/r$ is missing:
$$ \frac{\mathrm{d}r}{\mathrm{d}t} = \frac{\text{constant}}{r} \qquad\text{so}\qquad r^2 = r_0^2 + k_2 t. $$ {#eq:crv-square-root}
:::

On the Earth it is hard to test this with a foam, because the liquid runs out at the bottom within minutes. So a group sent foams to the International Space Station, where nothing runs down. They watched foams with 15 to 50 percent of liquid. Dry foams followed the square root, and wet ones the third root. The change came near 38 percent, where the bubbles no longer press on each other [@pasquet2023].

::: figure fig:crv-mean-size-with-time {fig=p8-02-mean-size-with-time width=1}
Growth of the mean radius of the bubbles in two foams without weight, from the time when it is 60 µm. The lines are computed with the rates that were measured in space: 55 µm²/s for 15 percent of liquid and 219 µm³/s for 50 percent. The lines go further than the pictures from space, so their far ends are a guess.
:::

::: example ex:crv-foam-in-space (Dry foam and wet foam)
Both foams of @fig:crv-mean-size-with-time begin with a mean radius of 60 µm. How large are the bubbles after one hour? How long would it take until the mean is 1.0 mm?

*Dry, one hour.* $r^2 = 60^2 + 55\times3600 = \qty{2.02e5}{µm^2}$, so $r = \qty{450}{µm}$.

*Wet, one hour.* $r^3 = 60^3 + 219\times3600 = \qty{1.00e6}{µm^3}$, so $r = \qty{100}{µm}$.

*Up to 1.0 mm.* Dry: $t = (1000^2 - 60^2)/55 = \qty{1.8e4}{s}$, five hours. Wet: $t = (1000^3-60^3)/219 = \qty{4.6e6}{s}$, about 53 days, if the law holds for so long.

*Test with the starting speed.* The slope of $r^2 = r_0^2+k_2t$ is $\mathrm{d}r/\mathrm{d}t = k_2/(2r)$. For the dry foam at 60 µm it is $55/120 = \qty{0.46}{µm/s}$. For the wet foam it is $k_3/(3r^2) = 219/10{,}800 = \qty{0.020}{µm/s}$. The dry foam starts 23 times faster. More liquid between the bubbles means a longer way for the gas.
:::

Look at the shape of the lines. Ripening is quick at the start and then slower and slower. The larger the bubbles, the smaller the difference that drives them. A foam does not reach an end like water that has run down a hill. It gets lazy.

## Slow it down {#sec:crv-slow-it-down}

::: figure fig:crv-slow-it-down {fig=p8-02-slow-it-down width=1}
Three ways to slow the ripening. A coat that lets little through. Something inside that cannot leave. And drops that all begin with one size.
:::

Whoever makes a cream, an ice cream or a paint works against this. @fig:crv-slow-it-down has three ways.

*A coat.* Molecules at the edge can make a layer that is hard to pass. They also lower $\gamma$, and with it the difference that drives everything.

*A prisoner inside.* Let each drop hold a little of a substance that cannot go through the space between them. When a drop shrinks, the prisoner gets more concentrated. It holds the rest of the liquid back, and at some size the shrinking stops. In a foam a gas that dissolves badly can do this job. In a drop in the air it is salt.

*One size.* If all drops have the same radius, all need the same vapour, and there is no difference. But this balance stands on a needle. The first drop that is a little smaller falls behind and never comes back. So one size gives time and no more.

A fourth way is the cold. In ice cream the grains are crystals of ice with means of 35 to 67 µm [@wu2025icecream], and between them is a liquid with much sugar. At this size the curve matters little: $l_\mathrm{K}/r$ is only some hundred thousandths. What makes ice cream rough is mostly another thing. Each time the freezer gets warmer for an hour, some ice melts, and the smallest crystals are gone. When it gets cold again, the water does not make new crystals. It freezes onto those that are left. So the way goes in the same direction as ripening, and each warm hour pushes it on. Keep the ice cream at the back of the freezer, where the temperature changes least.

::: check chk:crv-ripening
1. Two drops of the same size are in a box. Is this a balance? Would it last?
2. The mean radius of the drops in an emulsion grows from 1 to 2 µm in one day, and the third-root law holds. How long does it take from 2 to 4 µm?
3. A foam is made with a gas that dissolves well in water, and a second one with a gas that dissolves badly. Which foam gets coarse first?
4. In which way is ripening different from two drops that meet and become one?
:::
