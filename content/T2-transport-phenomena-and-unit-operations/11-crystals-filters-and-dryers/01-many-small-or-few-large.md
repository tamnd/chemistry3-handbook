---
title: Many small or few large
---

A piece of rock candy and a spoon of icing sugar can have the same mass. One is a single crystal as large as a thumb. The other is some millions of them. A mill has to deliver what the customer ordered, and it has only one supply of sugar for all crystals. How does it order a size?

## Two ways to use one supply {#sec:scd-one-supply}

Take a clear solution that holds too much. Each molecule that leaves it has two ways to go. It can join a crystal that is there already. That is *growth*. Or it can help to begin a new one. That is *birth*, and A1 has told how hard it is (@sec:grv-seeds).

::: figure fig:scd-birth-and-growth {fig=t2-11-birth-and-growth width=1}
The same 60 particles of solid, twice. On the left three crystals began and shared the supply. On the right fifteen began. The numbers are chosen for the picture.
:::

Both ways eat from the same plate (@fig:scd-birth-and-growth). What goes into new crystals is lost for the old ones. So the size at the end depends on *how many began*.

And how many begin depends on how far the solution is over its limit. Growth answers gently. A solution that is twice as far over its limit lets a crystal grow about twice as fast. Birth answers with a jump: for a long time nothing happens, and then there is a crowd all at once.

::: figure fig:scd-growth-and-birth-curves {fig=t2-11-growth-and-birth-curves width=1}
A model of the two speeds. To the left of the dashed line the crystals that are there grow, and hardly any new one begins. To the right births win. Each curve has its own scale.
:::

Read @fig:scd-growth-and-birth-curves from left to right. Between zero and the dashed line lies a band in which old crystals grow and new ones do not come. Whoever wishes for large crystals stays in this band, all the time.

But in this band nothing begins by itself. So the first crystals have to come from outside. They are small crystals of the same solid, made before, and they are the *seeds*. A sugar mill puts them into the boiling pan at the moment when the syrup is a little over its limit [@epasugarcane1997].

## Count the seeds {#sec:scd-count-seeds}

Now comes the good news. If no crystal is born and none dies, the number stays. Then you can foretell the size with a school formula.

::: theorem thm:scd-seed-size (Size from seeds) {lean="none: two lines of algebra with a fixed number and a fixed shape"}
Seeds with the total mass $m_\mathrm{seed}$ and the width $L_\mathrm{seed}$ grow in a solution. No crystal is born, none is lost, and each keeps its shape. When all crystals together have the mass $m$, their width is
$$ L = L_\mathrm{seed}\left(\frac{m}{m_\mathrm{seed}}\right)^{1/3} . $$ {#eq:scd-seed-size}
:::

::: proof
Take a crystal of the width $L$. Its volume is $fL^3$, where $f$ belongs to the shape: 1 for a cube, $\pi/6$ for a ball. With $n$ crystals of the density $\rho$ the mass is
$$ m = n\rho f L^3 . $$
At the start it is $m_\mathrm{seed} = n\rho f L_\mathrm{seed}^3$. Divide the first line by the second. The number, the density and the shape drop out:
$$ \frac{m}{m_\mathrm{seed}} = \left(\frac{L}{L_\mathrm{seed}}\right)^3 . $$
Take the cube root.
:::

This is a model, and its three conditions stand in its first two sentences. The formula says something about the *ratio* of two masses. It asks neither for the time nor for the temperature nor for the solid.

::: example ex:scd-seeds (How much seed for a sack?)
*The question.* A pan shall give sugar with crystals of 0.5 mm. The seeds are 0.05 mm wide. How much seed goes in for each kilogram of sugar?

*Clock or count?* Nobody asks for a time. So count.

The width has to grow by a factor of 10. Then the mass grows by a factor of $10^3 = 1000$. One gram of seeds is enough for one kilogram.

*Turn it round.* Seeds that make up 1 percent of the final mass grow to $100^{1/3} = 4.6$ times their width. With 5 percent it is $20^{1/3} = 2.7$ times, and with 0.1 percent it is 10 times.

*How many are that?* Take crystals like balls, 0.1 mm wide, with 1.59 g for each cubic centimetre [@pubchemsucrose2026]. One of them has the mass
$$ \qty{1590}{kg/m^3}\times\frac{\pi}{6}\times(\qty{1.0e-4}{m})^3 = \qty{8.3e-10}{kg} . $$
So one gram holds 1.2 million of them.

*Look back.* A small amount of seed goes a long way, because the mass goes with the cube. For the same reason you need not weigh the seed to the last grain: twice as much seed makes the crystals only a fifth narrower.
:::

::: figure fig:scd-seeds-and-size {fig=t2-11-seeds-and-size width=1 interactive=scd-seeds-and-size}
The width at the end for each share of seed. On axes with powers of ten it is a straight line: a thousand times less seed gives ten times the width. On screen you choose the share and the width of the seeds.
:::

## Slow at first {#sec:scd-slow-at-first}

The formula holds only if no crystal is born on the way. So the solution must stay inside the band until the last minute. How does one do that?

Many solids dissolve better in hot water than in cold water. Such a solution is cooled, and the solid comes out. If you put a hot pot into a cold room, it cools fast at first and slowly later. That is exactly the wrong way round.

Think of the seeds. At the start they are tiny, and all together they have a tiny surface. They can take up only a little. If the temperature falls fast now, the solution runs out of the band, and a crowd is born. Later the crystals are large. Then they have a large surface, and they can swallow what a fast cooling gives them.

::: figure fig:scd-inside-the-band {fig=t2-11-inside-the-band width=1}
Two ways from hot to cold in a model. The solid line is the limit of solubility. Above the dashed line births begin. The slow start stays in the band, and the fast start jumps out of it.
:::

::: example ex:scd-cooling (The cooling that keeps a promise)
*The question.* The seeds shall grow with one constant speed, so that the solution always stays at the same place in the band. How has the temperature to fall?

Let $\theta$ be the share of the time that has passed, from 0 to 1. Seeds that start tiny and grow at one speed have the width $\theta L$ after the share $\theta$, where $L$ is the width at the end. Their mass goes with the cube of the width. So the solid that has come out is the share $\theta^3$ of the whole.

For a solubility that falls evenly with the temperature, the temperature has to fall by the same share:
$$ \frac{T_0 - T}{T_0 - T_\mathrm{end}} = \theta^3 . $$

After a quarter of the time the temperature has fallen by 1.6 percent of its whole way. After a half it is 12.5 percent, and after three quarters 42 percent.

*Look back.* More than half of the cooling belongs into the last quarter. In the first half hardly anything seems to happen, and that is how it should be.
:::

::: figure fig:scd-three-ways-to-cool {fig=t2-11-three-ways-to-cool width=1}
Three ways to cool from hot to cold in the same time. A pot in a cold room follows the lowest line. The upper line is the one of @ex:scd-cooling.
:::

In a real pan small births happen all the same. Crystals knock against each other and against the stirrer, and splinters come off. Seeds, too, are never all of one width. So what comes out has a spread of sizes, narrow with good seeds and broad without any (@fig:scd-size-spread).

::: figure fig:scd-size-spread {fig=t2-11-size-spread width=1}
The spread of the sizes with seeds and without them. The curves are invented, but they have the same mass under them.
:::

You can test this idea with a pencil: @lab:scd-size-of-seeds has a table of a hundred seeds that grow.

## A pan that boils cool {#sec:scd-vacuum-pan}

There is a second way to get over the limit: take the *water* away. For sugar this is the usual one, and the machine is a pan without air.

::: figure fig:scd-vacuum-pan {fig=t2-11-vacuum-pan width=1}
A boiling pan for sugar as a model, cut open, with a person beside it. Steam heats from below. A pump and a condenser keep the pressure low, and so the syrup boils at a lower temperature.
:::

Why without air? Water boils when its vapour pressure reaches the pressure above it (@sec:vap-boiling). With a fifth of the pressure of the air, water boils at 60 °C. Syrup needs a few degrees more. Hot sugar turns brown, and cooler sugar stays white.

::: figure fig:scd-history-vacuum-pan {fig=t2-11-history-vacuum-pan width=1}
Two hundred years of white sugar in four pictures: an open kettle over the fire, the closed pan, many pans in a row, and the drum that spins.
:::

The idea came from Edward Charles Howard in England. He saw that a syrup loses its colour and its crystals when it boils long and hot. His patent of 1813 has a closed pan with an air pump and a condenser. A table in it gives the boiling points from 46 to 79 °C for the readings of a vacuum gauge [@britannicasugar1911]. Pans of this kind are still in use [@wikipediahoward2026]. After him Norbert Rillieux let the steam of one pan boil the next one (@sec:enf-evaporator).

In the same encyclopedia stands what the last machine of the line was worth. Before the spinning drum the syrup had to drip out of cones for at least forty days. With the drum, sugar that was "cooked to-day can go to market to-morrow" [@britannicasugar1911]. The next section says what such a drum does.

::: figure fig:scd-check-more-seeds {fig=t2-11-check-more-seeds width=0.8}
For question 2: four answers for the width.
:::

::: check chk:many-small-or-few-large
1. Seeds of 0.2 mm go in, and at the end the crystals have 27 times the mass of the seeds. How wide are they?
2. A pan gives crystals of 1 mm. Next time somebody puts in ten times as much of the same seed, and the final mass is the same. Which crystal of @fig:scd-check-more-seeds is right?
3. Why does a fast cooling *at the start* do more harm than at the end?
:::
