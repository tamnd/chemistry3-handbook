---
title: A bed of grains
---

Rain falls on a beach and is gone. Rain falls on clay and stands there for a day. Both are grains with holes between them. Why is one a sieve and the other a floor?

## Many small crooked pipes {#sec:pum-crooked-pipes}

::: figure fig:pum-grains-and-ways {fig=t2-06-grains-and-ways width=1}
A bed of grains, cut open. Between the grains lie narrow crooked ways, and each one opens and closes again and again. On the right is the model: a bundle of thin straight pipes with the same empty room and the same wall.
:::

::: definition def:pum-packed-bed (Packed bed) {lean="none: a definition"}
A **packed bed** is a vessel full of grains or other pieces that lie still, while a liquid or a gas flows through the room between them. The share of the empty room is $\varepsilon$.
:::

Sand, rice and small balls that were poured in and shaken have $\varepsilon$ near 0.4. So a litre of dry sand has room for 0.4 L of water. Packed beds are everywhere in chemistry: sand that makes water clear, beads of catalyst in a tall reactor, coffee in its paper.

In a bed we do not know the speed in each small way. We know the flow $\dot V$ and the area $A$ of the empty vessel. So we compute with the speed that the liquid *would have in the empty vessel*, $u_0 = \dot V/A$. Between the grains it is faster, $u_0/\varepsilon$ on average.

Now a guess, and it is a good one. Take the bed as a bundle of thin pipes that have together the same empty room and the same wall (@fig:pum-grains-and-ways).

::: derivation der:pum-bed (From a pipe to a bed) {lean="none: a model that takes a bed as a bundle of pipes"}
1. In one cubic metre of the bed there are grains with the volume $1 - \varepsilon$. A ball of the diameter $d_\mathrm{p}$ has $6/d_\mathrm{p}$ of surface for each unit of its volume. So the wall in one cubic metre is $6(1-\varepsilon)/d_\mathrm{p}$, and the empty room is $\varepsilon$.
2. A pipe of the width $d$ has the volume $\pi d^2/4$ and the wall $\pi d$ for each metre. So its width is four times its volume over its wall. Our thin pipes have the width
$$ d = \frac{4\,\varepsilon}{6(1-\varepsilon)/d_\mathrm{p}} = \frac{2}{3}\,\frac{\varepsilon}{1-\varepsilon}\,d_\mathrm{p} . $$ {#eq:pum-thin-pipe}
For $\varepsilon = 0.40$ this is $0.44\,d_\mathrm{p}$.
3. For a slow flow take $\Delta p = 32\,\eta L\bar u/d^2$ with $\bar u = u_0/\varepsilon$:
$$ \frac{\Delta p}{L} = 72\,\frac{(1-\varepsilon)^2}{\varepsilon^3}\,\frac{\eta\,u_0}{d_\mathrm{p}^2} . $$
4. For a fast flow take $\Delta p = f\,(L/d)\,\rho\bar u^2/2$ with a fixed $f$:
$$ \frac{\Delta p}{L} = \frac{3f}{4}\,\frac{1-\varepsilon}{\varepsilon^3}\,\frac{\rho\,u_0^2}{d_\mathrm{p}} . $$
:::

The model gives the *form* of the law. It cannot give the numbers in front, because real ways are longer than straight ones, and they open and close. These two numbers have to be measured. Sabri Ergun, a chemical engineer, put them together in 1952 [@wikipediaergun2026]:
$$ \frac{\Delta p}{L} = 150\,\frac{(1-\varepsilon)^2}{\varepsilon^3}\,\frac{\eta\,u_0}{d_\mathrm{p}^2} + \qty{1.75}{}\,\frac{1-\varepsilon}{\varepsilon^3}\,\frac{\rho\,u_0^2}{d_\mathrm{p}} . $$ {#eq:pum-ergun}

This is a *correlation*. It is for beds of grains that are all about the same and nearly round, in a vessel that is many grains wide. We did not read the paper of 1952, so we cannot tell you its spread. Trust it as you trust the chart of rough pipes, to one tenth or worse, and less if $\varepsilon$ was guessed.

Compare it with the model. In place of 72 there is 150, so the crooked ways cost twice as much as straight ones. And $3f/4 = 1.75$ means $f = 2.3$. That is a hundred times the friction factor of a good pipe. No wonder: in a bed the water hits a new grain after each few tenths of a millimetre.

## Two parts {#sec:pum-two-parts}

::: figure fig:pum-ergun-two-parts {fig=t2-06-ergun-two-parts width=1}
The two parts of @eq:pum-ergun for a bed of 1 mm grains and water. At small speeds the part with the viscosity is nearly all. The part with the density grows with the square and takes over at 5 cm/s. Both axes go in powers of ten.
:::

The first part has the viscosity in it and grows with the speed. It is the smooth flow of Chapter 2. The second part has the density in it and grows with the square of the speed. It is lumps of liquid that hit grains. In a pipe the change from one to the other comes with a jump. In a bed it is gentle, since not all ways change at the same time (@fig:pum-ergun-two-parts).

Which part counts? Divide the second by the first, and a Reynolds number of the grain is left:
$$ \frac{\text{second}}{\text{first}} = \frac{\qty{1.75}{}}{150}\times\frac{\rho\,u_0 d_\mathrm{p}}{\eta(1-\varepsilon)} . $$ {#eq:pum-ratio}
If $\rho u_0d_\mathrm{p}/\eta$ is less than about 1, only the first part counts. In the ground it is nearly always so. There the flow goes with the pressure, and this is why geologists have such a simple law for ground water.

::: example ex:pum-sand-filter (A filter of sand)
Clear water of 20 °C goes with $u_0 = 5$ mm/s down through 1 m of grains with $\varepsilon = 0.40$. How large is $\Delta p$ for grains of 1 mm?

*First part.* $150\times\dfrac{0.60^2}{0.40^3}\times\dfrac{0.0010\times0.005}{(0.001)^2} = 4200$ Pa. *Second part.* $1.75\times\dfrac{0.60}{0.40^3}\times\dfrac{998\times0.005^2}{0.001} = 410$ Pa.

| Grains of | first part | second part | sum |
| ---: | ---: | ---: | ---: |
| 0.5 mm | 16.9 kPa | 0.8 kPa | 17.7 kPa |
| 1 mm | 4.2 kPa | 0.4 kPa | 4.6 kPa |
| 5 mm | 0.17 kPa | 0.08 kPa | 0.25 kPa |

*Look back.* Water that stands 1 m above the bed gives 9.8 kPa. This pushes the water through grains of 1 mm twice over, and it is too little for 0.5 mm. The filters of water works that run fast have sand of 0.5 to 1.0 mm in beds of 0.6 to 1.2 m [@wikipediarapidfilter2026].
:::

::: figure fig:pum-small-grain-large-price {fig=t2-06-small-grain-large-price width=1}
Pressure for 1 m of bed against the size of the grain, for water at 5 mm/s. Half the grain costs four times the pressure as long as the first part counts. Both axes go in powers of ten.
:::

Half the grain, four times the pressure (@fig:pum-small-grain-large-price). This is the difference between the beach and the clay. A grain of clay is some hundred times smaller than a grain of sand, so the pressure for the same flow would be some ten thousand times larger. But small grains have more surface and catch more dirt. So a filter is always a bargain between clean water and pressure, and so is a reactor with grains of catalyst.

An old answer to this bargain is to be slow. A *slow* sand filter lets only 200 to 400 L through each square metre in an hour, which is 0.1 mm/s [@wikipediaslowfilter2026]. At this speed fine sand costs hardly any pressure.

## The empty room counts most {#sec:pum-void}

::: figure fig:pum-void-matters {fig=t2-06-void-matters width=1}
Pressure against the share of the empty room, compared with a bed with 0.40. From 0.40 to 0.35 the bed gets only 8 % shorter, and the pressure for each metre rises to 1.75 times.
:::

Look at $\varepsilon$ in the first part: $(1-\varepsilon)^2/\varepsilon^3$. If you shake a bed and $\varepsilon$ falls from 0.40 to 0.35, this factor rises from 5.6 to 9.9. The sum for the grains of 1 mm in the example rises by the factor 1.74. A bed of large and small grains together is worse still, because the small ones fill the holes between the large ones. So the size of the grain is often known well, the empty room is known badly, and the empty room is what counts. If you can, measure it: fill a bucket with the dry grains, pour in water until it stands at the top, and see how much went in.

::: check chk:a-bed-of-grains
1. The flow through a bed of fine sand is doubled. By how much does the pressure rise? And in a bed of large stones with a fast flow?
2. A bed has grains of 0.2 mm. Another one has grains of 0.6 mm and the same $\varepsilon$. A slow flow goes through both at the same pressure. How do the flows compare?
3. In a filter dirt settles between the grains. Which number in @eq:pum-ergun does this change most?
:::
