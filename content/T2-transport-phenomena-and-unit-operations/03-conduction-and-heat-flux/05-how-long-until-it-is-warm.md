---
title: How long until it is warm?
---

So far nothing changed with time. Now put a cold thing into a warm room. When does its middle notice?

## The same slice, with a store {#sec:cdc-store}

Take the thin slice again, with the thickness $\Delta x$. Per square metre and second the heat $J_\mathrm{in}$ comes in and $J_\mathrm{out}$ goes out. What stays makes the slice warmer. Its mass for each square metre is $\rho\Delta x$, and it takes $\rho c_p\Delta x$ for each kelvin (@def:enf-sensible-heat). So
$$ \rho c_p\,\frac{\Delta T}{\Delta t} = \frac{J_\mathrm{in} - J_\mathrm{out}}{\Delta x} . $$ {#eq:cdc-slice}

Compare this with the slice of sugar water in @eq:stw-slice. There the molecules that stay raise the concentration. Here the heat that stays raises the temperature, and $\rho c_p$ turns joules into kelvins. Put Fourier's law into it and divide by $\rho c_p$. Then only one number is left of the material.

::: definition def:cdc-thermal-diffusivity (Thermal diffusivity) {lean="none: a definition"}
The **thermal diffusivity** of a material is
$$ a = \frac{\lambda}{\rho c_p} . $$ {#eq:cdc-diffusivity}
Its unit is m²/s, the same as for a diffusion coefficient.
:::

Above the line stands how fast the heat is handed on. Below it stands how much heat each place keeps for itself. A material warms through quickly when it leads well and keeps little.

| Material | $a$ in m²/s |
| --- | ---: |
| aluminium | $9.7\times10^{-5}$ |
| still air | $1.9\times10^{-5}$ |
| stainless steel | $4\times10^{-6}$ |
| brick | $5\times10^{-7}$ |
| window glass | $3.4\times10^{-7}$ |
| still water | $1.4\times10^{-7}$ |
| wood | $0.8\times10^{-7}$ |

The numbers are rounded from one table [@wikipediathermaldiffusivity2026]. The order is new. Air leads heat worst of all, and still it stands near the top, because there is so little of it to warm.

## The clock of heat {#sec:cdc-clock}

The slice of heat and the slice of sugar obey the same rule, with $a$ in place of $D$. So everything in Chapter 1 that came from the slice holds here as well. A crowd of molecules spreads by $\sqrt{2Dt}$, and a crowd of joules spreads by $\sqrt{2at}$. The clock is
$$ t_L = \frac{L^2}{2a} . $$ {#eq:cdc-clock}

It is as good as the clock of Chapter 1, to a factor of two or three. Use it to say "seconds" or "hours", and use a thermometer to say more.

::: example ex:cdc-clock (Two centimetres of three things)
How long does heat need to get through 2 cm of still water, 2 cm of aluminium, and 25 cm of brick?
$$ \text{water: } \frac{(\qty{0.02}{m})^2}{2\times\qty{1.44e-7}{m^2/s}} = \qty{1400}{s} = \qty{23}{min} . $$
The aluminium needs 2 s in the same way. The brick wall needs 62,500 s, which is 17 h.

*Look back.* The pan is hot at once, and the soup in it would take half an hour if nobody stirred. The brick wall is slow enough to be out of step with the day. The heat of the afternoon comes in at night.
:::

::: figure fig:cdc-warm-front {fig=t2-03-warm-front width=1}
A thick wall gets a hot face at the time zero. The warm zone goes in, fast at first and then more and more slowly. After four times the time it is twice as deep. Computed.
:::

::: figure fig:cdc-same-clock-two-names {fig=t2-03-same-clock-two-names width=1}
Two clocks on the same paper. For the same way in water, heat needs 280 times less time than sugar. Both lines have the same slope, because both go with the square of the way.
:::

In water, heat runs away from sugar. The ratio $1.44\times10^{-7}/5.2\times10^{-10}$ is nearly 280 (@fig:cdc-same-clock-two-names). So a cup of tea is cold long before the sugar has climbed to the top. Molecules hand their shaking on much more easily than they change places.

## Day and year in the ground {#sec:cdc-ground-wave}

The sun warms the ground by day, and the sky cools it at night. How deep does this up and down go? The heat goes in for half a day, and then it turns back. So the depth must be about the way of the clock for a part of a day. The slice gives the exact form. In the depth
$$ \delta = \sqrt{\frac{aP}{\pi}} $$ {#eq:cdc-depth}
the swing with the period $P$ has fallen to $1/e = 37\,\%$ of the swing at the surface, and in $2\delta$ to 14 %. In $3\delta$ only 5 % of it is left.

For ground with $a = 5\times10^{-7}$ m²/s the day gives $\delta = 12$ cm and the year gives 2.2 m. The ratio is $\sqrt{365} = 19$. So the year goes 19 times deeper than the day, although both come from the same sun.

::: figure fig:cdc-day-and-year-in-the-ground {fig=t2-03-day-and-year-in-the-ground width=1 interactive=cdc-day-and-year}
The temperature against the depth, at four times of a day and at four times of a year. The two pictures have the same form, but look at the scale of the depth. On screen a slider moves the time. Computed for $a = 5\times10^{-7}$ m²/s.
:::

There is also a delay. The warm time comes later in the depth, by a radian for each $\delta$. That is 4 hours for the day and two months for the year. In the depth $\pi\delta$ everything is upside down. It is warmest there when it is coldest above. In @lab:cdc-ground you test all of this with a year of measured numbers.

## One temperature or many? {#sec:cdc-one-or-many}

A thick steak has a hot crust and a cold middle. A thin steel spoon in the same pan has one temperature all the way through. When may you act as if a thing had only one temperature?

::: figure fig:cdc-one-temperature-or-many {fig=t2-03-one-temperature-or-many width=1}
Two things cool in the same air. In the thin steel the heat gets to the surface easily, and the air is the narrow place. In the thick wood the inside itself is the narrow place, and the temperature differs from place to place. Computed.
:::

Again you ask which resistance is larger. The inside has about $L/\lambda$, with $L$ from the middle to the surface. The air outside has $1/h$. If the inside has less than a tenth of the outside, then the thing has nearly one temperature, and only the air decides. Then it cools like a clock with one hand:
$$ T - T_\mathrm{air} = (T_0 - T_\mathrm{air})\,\mathrm e^{-t/\tau} , \qquad \tau = \frac{mc_p}{hA} . $$ {#eq:cdc-one-hand}

If the inside has much more than the outside, then the clock $L^2/2a$ decides, and wind does not help. A pot roast does not get done faster on a larger flame. Books call the ratio of the two resistances $hL/\lambda$ the Biot number.

- A steel plate, 1 mm thick: $L/\lambda = 0.0005/16 = 3\times10^{-5}$ m² K/W against $1/h = 0.1$. It has one temperature.
- A wooden block, 10 cm thick: $0.05/0.15 = 0.33$ against 0.1. It has many temperatures.

## From a ring on a stove to every clock {#sec:cdc-history}

::: figure fig:cdc-history-fourier {fig=t2-03-history-fourier width=1}
Fourier's ring, drawn after the words of his book. A metal ring is heated at some places. Thermometers at equal distances tell how the heat goes round.
:::

In 1807 Joseph Fourier was the head of a French district, with roads and swamps to look after. In December of that year he read a paper on heat in Paris. He had written down a balance for a thin slice, and he solved it with sums of sine curves. The committee that had to judge it had doubts, and great mathematicians sat in it. The paper won the prize for the year 1811, and even then the doubts stayed. His book came out in 1822 [@mactutorfourier1997].

In the book there is not only paper and ink. Fourier heated a metal ring at some places and read thermometers that sat on it at equal distances [@fourier1878]. The theory said how the readings of neighbours must hang together, and he could test it without knowing $\lambda$. So the law came out of a slice, a ring and patience. Fick wrote in 1855 that salt in water follows the same law, and this is the story of Chapter 1.

::: check chk:how-long-until-it-is-warm
1. A slab of cheese is 2 cm thick, and another one is 6 cm thick. Both come out of the fridge. How many times longer does the middle of the thick one take?
2. Two materials have the same $\lambda$. One of them has twice the $\rho c_p$. Which one warms through faster, and by which factor?
3. In a village the frost of the winter goes 1 m deep. Somebody says: "Then the night frost goes $1/365$ of that." What is wrong, and what is right?
4. A copper ball of 2 cm and a ball of dough of 10 cm cool in air. For which one may you use @eq:cdc-one-hand?
:::
