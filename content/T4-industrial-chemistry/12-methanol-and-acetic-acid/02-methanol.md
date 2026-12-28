---
title: Methanol
---

Two rungs down from carbon monoxide stands methanol. The equation is short:

$$ \ce{CO(g) + 2 H2(g) <=> CH3OH(g)}, \qquad \Delta H^\circ = -\qty{90.1}{}\ \text{kJ/mol}. $$ {#eq:mtl-from-monoxide}

It gives heat, and three molecules become one. You know this from ammonia. So you can already say what the plant would like, a low temperature and a high pressure. How low, and how high?

::: definition def:mtl-methanol-synthesis (Methanol synthesis) {lean="none: a definition"}
In the **methanol synthesis** carbon monoxide or carbon dioxide takes up hydrogen on a solid catalyst and becomes methanol.
:::

## How far does it go? {#sec:mtl-how-far}

With the entropy of the three gases the reaction turns at $T_1 = 411$ K, or 138 °C. That is no higher than a warm oven. Above it the way back is the stronger one, as long as all gases have a pressure of 1 bar. No catalyst for a plant works at 138 °C. So here, unlike in the acid plant, a plant cannot do without pressure.

::: figure fig:mtl-methanol-at-equilibrium {fig=t4-12-methanol-at-equilibrium width=1}
The share of the carbon that is methanol at equilibrium, from one part of carbon monoxide and two of hydrogen, for four pressures. Computed for ideal gases.
:::

To get the curves of @fig:mtl-methanol-at-equilibrium, start with 1 mole of carbon monoxide and 2 of hydrogen, and let the share $x$ of the carbon react. Then $1 - x$, $2 - 2x$ and $x$ moles are there, and $3 - 2x$ together. This gives

$$ K = \frac{x\,(3-2x)^2}{(1-x)(2-2x)^2}\left(\frac{p^\circ}{p}\right)^2 . $$ {#eq:mtl-share}

The pressure stands there with its square. Twice the pressure does as much for the right side as a $K$ that is four times larger.

::: example ex:mtl-window (Three temperatures and two pressures)
We solve @eq:mtl-share with a computer for $x$, the share of the carbon in methanol.

| | 200 °C | 250 °C | 300 °C |
| :-- | --: | --: | --: |
| 50 bar | 80 % | 52 % | 19 % |
| 100 bar | 88 % | 71 % | 41 % |

*Read along a row.* At 50 bar each 50 K cost about 30 percent. *Read down a column.* Doubling the pressure buys back a good part, but it cannot save 300 °C.

*Check one number.* For 250 °C and 50 bar take $x = 0.52$. Then $x(3-2x)^2/((1-x)(2-2x)^2) = 0.52\times3.84/(0.48\times0.92) = 4.5$. Divide by $50^2$, and you have $1.8\times10^{-3}$. The value of $K$ at 250 °C is $1.8\times10^{-3}$. It fits.
:::

::: figure fig:mtl-slide-the-methanol {fig=t4-12-slide-the-methanol width=1 interactive=mtl-slide-the-methanol}
The same share at 50 bar from the two carbon oxides. From the dioxide less is made, because a molecule of water comes along. On screen you choose the pressure, the temperature and the carbon oxide. This is a computed model.
:::

## Two windows {#sec:mtl-two-windows}

The first large plant started in 1923 at Leuna in Germany. Its catalyst was an oxide of zinc and chromium. It asked for more than 300 °C, and at this temperature the curve is low. So the builders needed 250 to 350 atm [@wikipediamethanol2026]. Ten years before, the same firm had learned with ammonia how to build steel for such a pressure.

::: figure fig:mtl-two-windows {fig=t4-12-two-windows width=1}
A map of temperature and pressure. On each line the equilibrium gives the same share of methanol from carbon monoxide. The two boxes are the windows of 1923 and of 1966. The boxes are taken from the source, the lines are computed.
:::

Now find the second box in @fig:mtl-two-windows. In 1966 the firm ICI ran a plant at 250 °C and 50 to 100 atm [@wikipediamethanol2026]. Both boxes lie near the same lines. *The new plant does not get further than the old one. It gets as far with a quarter of the pressure.*

What had changed? The catalyst was copper now, with zinc oxide. Copper makes methanol at a lower temperature. But this was no new discovery. The chemists of the 1920s knew already that copper is the better metal. It has one weakness, sulfur, which sticks to it and does not go away. The gas from coal was full of it. Only when plants had learned to clean the gas to less than one part of sulfur in ten million could copper live [@wikipediamethanolde2026].

::: figure fig:mtl-why-1966 {fig=t4-12-why-1966 width=1}
Three things that hang together. A clean gas lets copper live, copper works in the cold, and in the cold a smaller pressure is enough.
:::

So the step of 1966 began with cleaner gas and not with a better idea about methanol (@fig:mtl-why-1966). Less pressure means smaller compressors, thinner walls and less electricity. *Higher pressure is not better in itself. It is what you pay when your catalyst is slow.*

There is a second surprise. Methane would be far more stable here, $\ce{CO + 3 H2 -> CH4 + H2O}$ gives 206 kJ. Yet of the carbon that reacts on copper more than 99.8 percent becomes methanol [@wikipediamethanol2026]. The reaction stops on the way, like the cracking of ethane. Copper leaves the bond between carbon and oxygen in peace, and without cutting it there is no methane. On nickel it is cut, and methane is what you get.

## Heat out, methanol out {#sec:mtl-heat-out}

A tonne of methanol sets 2.8 GJ free. A plant for 3000 t a day has to take away nearly 100 MW, day and night. If the heat stayed in the gas, each percent of the carbon that reacts would make it about 10 K hotter. After 10 percent the gas would be 100 K hotter, and the curve would have fallen away under it.

::: figure fig:mtl-bed-with-cold-gas {fig=t4-12-bed-with-cold-gas width=1}
Two ways to keep a bed cool, drawn as an idea. Left: cold gas is let in between the layers of the bed. Right: the catalyst sits in tubes, and water boils around them. No sizes are given.
:::

You know the staircase of beds and coolers (@sec:cnt-beds-and-coolers). Methanol uses it, too, in the two forms of @fig:mtl-bed-with-cold-gas. In the first, cold fresh gas comes in between the layers. It cools and is feed at the same time. In the second the tubes stand in boiling water. Boiling water keeps its temperature, however much heat comes in. So the bed stays near 250 °C, and the steam drives the compressors.

Still only a part reacts in one pass. How does one take the product out of the gas? Here methanol is kinder than ammonia. Its molecules hold each other with hydrogen bonds, as in water (@fig:mtl-methanol-in-space). So at normal pressure it is a liquid below 65 °C, while hydrogen and carbon monoxide stay gases. The gas is cooled, methanol drops out as rain, and the rest goes round again.

::: figure fig:mtl-methanol-in-space {fig=t4-12-methanol-in-space width=1 interactive=mtl-methanol-in-space}
Two molecules of methanol. The hydrogen atom on the oxygen of one points to the oxygen of the other. Each has only one such hydrogen atom, and water has two. The shape of the molecule was measured. The place of the second one is a model.
:::

If a quarter of the carbon reacts in each pass, three quarters go back. For one part of fresh gas three parts go round. The loop is a wheel that turns much more gas than it makes product, and a compressor must keep it going. A wheel like this never gets rid of what cannot react, such as argon or methane from the feed. So a small stream is let out all the time, as in the loop of ammonia.

## With carbon dioxide {#sec:mtl-from-dioxide}

There is a second way in, one rung higher on the ladder:

$$ \ce{CO2(g) + 3 H2(g) <=> CH3OH(g) + H2O(g)}, \qquad \Delta H^\circ = -\qty{49.0}{}\ \text{kJ/mol}. $$ {#eq:mtl-from-dioxide}

It needs one more hydrogen molecule, and this one does not get into the methanol. It leaves as water. The equilibrium is also worse. At 250 °C and 50 bar it gives 21 percent and not 52. In fact it is even a little less, because some of the dioxide goes back to the monoxide at the same time. We leave this out here and take it up in the problems.

You might think that a plant avoids carbon dioxide. But a normal plant has some of it in its gas, and copper works well with it. Only when *all* the carbon is dioxide, the large amount of water makes the catalyst slower and older before its time [@schueth2026]. Such plants exist, and @sec:mtl-energy-in asks what they cost.

::: check chk:methanol
1. Why did the plant of 1923 need more pressure than the one of 1966? Say it without the word "better".
2. Somebody finds a catalyst that works at 150 °C. Which pressure is enough for a share of 78 percent? Look at @fig:mtl-methanol-at-equilibrium and think of the plant.
3. A tonne of methanol gives 2.8 GJ in the reactor, and a tonne of ammonia 2.7. Why is the first one easier to take out of the gas?
4. Of 100 molecules of hydrogen that go in with carbon dioxide, how many end in methanol and how many in water?
:::
