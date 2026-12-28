---
title: When the film is the aim
---

Until now the film was an enemy. Can it be right to build a reactor in which the film is in charge?

## The channels under the car {#sec:coa-honeycomb}

In the exhaust of a car with a petrol engine sits a block of ceramic. Thousands of thin channels run through it, side by side, like the cells in a honeycomb (@fig:coa-honeycomb). The catalyst is a thin coat on their walls. When the block is hot, the coat uses up all that comes. The surface can do no more, and a better catalyst would not help. *What counts is how fast the molecules find the wall.*

::: figure fig:coa-honeycomb {fig=t6-10-honeycomb width=1}
A block with straight channels, and one channel cut open. In a common block about sixty channels run through each square centimetre [@ferrizz2004]. Not to scale.
:::

In a thin channel the stream is smooth. No eddy comes to help. Every molecule must find the wall by its own steps. For a smooth stream in a long square channel $\mathrm{Sh}$ is 2.98, whatever the speed is [@ferrizz2004]. It is the same story as the 3.66 of a round pipe (@sec:cnv-limits). So
$$ k_\mathrm{m} = \frac{2.98\,D}{w} , $$ {#eq:coa-channel}
where $w$ is the width. The film is about a third of the channel thick, and the driver cannot make it thinner by driving faster.

Here is the case that misleads the flow test. In such a channel the film has *all* of the resistance, and yet two blocks with the same space time give the same conversion at every speed. The test is silent, and it is the film all the same. Silence is no proof, where $k_\mathrm{m}$ does not depend on the speed.

What helps is width. A channel with half the width has twice the $k_\mathrm{m}$, and it has twice as much wall for each litre of gas. Both together make a factor of four.

::: example ex:coa-thin-channels (Half the width)
*The question.* Hot gas runs with 10 m/s through square channels. The wall uses up all that arrives. How long must the channel be, so that 95 percent of A is gone? Take $D = 1.0\times10^{-4}$ m²/s, and channels with a width of 1.2 mm and of 0.6 mm. This is a sum on paper.

*The balance.* A channel is a tube, and the film acts like a reaction of first order. The wall for each volume of gas is $4/w$, so
$$ \ln\frac1{1 - X} = \frac{4k_\mathrm{m}}{w}\,\tau = \frac{4\times2.98\,D}{w^2}\,\tau . $$ {#eq:coa-channel-length}

*The wide one.* For 95 percent the logarithm is 3.00. With $w$ = 0.0012 m the time is 0.0036 s, and at 10 m/s the length is 0.036 m.

*The thin one.* A quarter of the time and a quarter of the length: 0.0090 m.

*Look back.* A few thousandths of a second are enough. The time grows with the square of the width, as it does for every walk of molecules (@sec:stw-clock).
:::

::: figure fig:coa-channel-width {fig=t6-10-channel-width width=1 interactive=coa-channel-width}
How much is gone along the way, for three widths and one speed. On screen a slider changes the width.
:::

Then why not make the channels ten times thinner? We think at once of the push that the engine must give. In a smooth stream the push for each metre grows when the channel gets thinner, with $1/w^2$ (@eq:vsc-pipe-flow). But the block gets shorter with $w^2$. The two cancel, and the push for one block is the same. What sets the limit is the wall between the channels. It cannot be made as thin as you like. With walls of 0.15 mm, channels of 1.2 mm leave 79 percent of the front open, and channels of 0.6 mm only 64 percent.

Does the model hold? In a laboratory such a honeycomb burned one percent of carbon monoxide in air, over platinum. Above about 270 °C the conversion no longer grew with the temperature. It stayed at a level of 80 percent, and with a flow 1.3 times as large at about 70 percent [@ferrizz2004]. Our @eq:coa-channel-length predicts 71 percent for the second flow from the first one.

## Coal and sugar {#sec:coa-coal-and-sugar}

A piece of glowing charcoal is a grain that eats itself. Oxygen that reaches its hot surface is used up at once. So the film decides how long it lives. A bellows makes the film thin, and the coal glows brighter. The air has not changed the reaction. It has filled its table. How long does a piece live? @exr:coa-glowing-coal makes an estimate. (Glowing charcoal gives carbon monoxide. In a closed room this gas kills, and nobody can see or smell it [@nhscarbonmonoxide2025]. So charcoal never burns indoors.)

The simplest case of all is sugar in water. At the surface of the crystal nothing is slow. The water that touches it is full of sugar within an instant, and then everything waits for the film. Here is no reaction at all, only a way. That makes it a good model.

::: example ex:coa-lump-and-grains (One lump or twenty thousand grains)
*The question.* A lump of sugar has 4.0 g. How much surface does it have as one cube, and how much as grains of 0.50 mm? How long do the two live in stirred water? Sugar has 1.59 g/cm³ [@pubchemsucrose2026]. Take the grains as cubes, too. In stirred water a crystal loses about 18 g in each second for each square metre: that is $k_\mathrm{m} = 2.6\times10^{-5}$ m/s from Volume T2, and 2000 mol/m³ at the surface.

*The surface.* The volume is $4.0/1.59$ = 2.5 cm³. As one cube it has an edge of 1.36 cm and a surface of $6\times1.36^2$ = 11 cm². As grains it has
$$ \frac{6}{\qty{0.050}{cm}}\times\qty{2.52}{cm^3} = \qty{302}{cm^2} . $$
That is 27 times as much.

*The time.* A cube loses sugar on both ends of each edge. The edge shrinks with
$$ \frac{2\times\qty{18}{g/(m^2 s)}}{\qty{1.59e6}{g/m^3}} = \qty{2.3e-5}{m/s} . $$
So the grain of 0.50 mm lives for 22 s and the lump for 600 s, ten minutes.

*Look back.* The times differ by the same factor 27 as the edges. A real lump is not one crystal. It is pressed from grains, and in water it falls apart. So it will be faster than our cube, and your own cup can tell you how much. The amount that dissolves is the same in both cases.
:::

So film and size are one subject. Small things have thin films and much surface. Whoever wants a fast film makes many small grains or many thin channels. The price is the push that the stream needs, and this price is the subject of Chapter 11.

::: check chk:when-the-film-is-the-aim
1. The engine runs harder, and three times as much gas goes through the block. It is hot. What happens to $k_\mathrm{m}$ and what to the conversion?
2. In a cold block the first minute after the start is bad. Who is in charge then?
3. A lump is cut into eight equal cubes. How much larger is the surface?
:::
