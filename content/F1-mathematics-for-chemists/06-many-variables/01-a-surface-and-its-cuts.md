---
title: A surface and its cuts
---

Leave the water for a while and take a gas. For a gas there is a formula, and we can test each step with it.

One mole of an ideal gas is shut into a cylinder. The cylinder has a heater below and a piston above, so you have two handles. With the heater you set the temperature $T$. With the piston you set the volume $V$. The pressure follows from both:

$$ p = \frac{nRT}{V}. $$ {#eq:var-gas}

Here $n$ is one mole and stays one mole, because nothing gets in or out. The other two are free. This is the pressure in bar for nine settings of the two handles:

| Volume | 290 K | 300 K | 310 K |
| --- | --- | --- | --- |
| 18 L | 1.340 | 1.386 | 1.432 |
| 20 L | 1.206 | 1.247 | 1.289 |
| 22 L | 1.096 | 1.134 | 1.172 |

How fast does the pressure change? You cannot say it for the whole table. But go along a *row*. In the middle row the volume is 20 L in each column. The pressure rises from 1.206 to 1.289 bar while the temperature rises by 20 K, and this makes 4.15 mbar/K. Now go down a *column*. In the middle one the temperature is 300 K in each row. The pressure falls from 1.386 to 1.134 bar while the volume grows by 4 L, and this makes −63 mbar/L.

In a row, and in a column, the table is an ordinary table of Chapter 4. You have found two slopes for the same gas in the same state. They do not contradict each other. They do not even have the same unit.

## A height over a map {#sec:var-surface}

A quantity with one input is a curve over a line. A quantity with two inputs needs more room. Lay a map on the table, with the temperature along one edge and the volume along the other. Each point of the map is a state of the gas. Over each point put a pin that is as long as the pressure is high. The heads of all the pins together make a [surface]{.idx}, as in @fig:var-surface.

::: figure fig:var-surface {fig=f1-06-surface width=0.85}
The pressure of one mole of an ideal gas over the map of temperature and volume. The dashed pin stands at 300 K and 20 L. Look along the edges: at which corner does the gas push hardest?
:::

The land climbs to one corner, where the gas is hot and has little room. It is low where the gas is cold and has much room. Everything that @eq:var-gas says is in this one picture. But try to read the pressure at 350 K and 15 L from it. It is hard, because paper is flat. So we do with the surface what a geologist does with a hill. We cut it open and look at the cut.

## Hold one, move one {#sec:var-hold-one}

Imagine a knife that goes straight down through the surface, along the line on which the volume is 20 L. The upper edge of the cut is a curve, and only the temperature changes along it. A second cut runs along the line of 300 K. On its edge only the volume changes. @fig:var-two-cuts has both, and @fig:var-cuts-flat lays them flat on the page.

::: figure fig:var-two-cuts {fig=f1-06-two-cuts width=0.85 interactive=gas-surface}
The surface with two cuts. Along the red-brown edge the volume is held at 20 L. Along the green edge the temperature is held at 300 K. The edges cross in the state from which we started.
:::

::: figure fig:var-cuts-flat {fig=f1-06-cuts-flat width=1}
The two edges, drawn as curves with one input. Left: the pressure against the temperature at 20 L is a straight line. Right: the pressure against the volume at 300 K is bent, and the dashed line is its tangent at 20 L.
:::

The slope of such an edge gets a name and a sign of its own.

::: definition def:var-partial (Partial derivative) {lean="none: a definition, with nothing to prove"}
Let a quantity $f$ depend on two inputs $x$ and $y$. Hold $y$ at one value. Then $f$ depends on $x$ in the way of Chapter 4, and the slope of this curve is the **partial derivative** of $f$ with respect to $x$ at constant $y$. It is written
$$ \left(\frac{\partial f}{\partial x}\right)_y. $$ {#eq:var-partial}
:::

The round $\partial$ is a d that warns you: there is another input, and somebody holds it. @fig:var-how-to-read names the four parts. The bracket and the small letter are not decoration. Without them nobody knows whether you mean the bottle or the glass.

::: figure fig:var-how-to-read {fig=f1-06-how-to-read width=0.8}
How to read the sign. Say it as "partial p by partial T at constant V".
:::

You need no new rules to work out such a slope. The held letter is a number like any other for as long as you hold it, so treat it as you would treat the 5 in $5x$ or in $5/x$.

::: example ex:var-gas (Two slopes of one gas)
One mole of ideal gas has 300 K and 20.0 L. Find its two partial derivatives of the pressure.

*V held.* In $p = nRT/V$ the factor $nR/V$ does not change. So $p$ is a number times $T$, and the slope is this number:
<!-- chb:allow U008 the constant in litre and bar, for a sum by hand -->
$$ \left(\frac{\partial p}{\partial T}\right)_V = \frac{nR}{V} = \frac{\qty{1}{mol} \times \qty{0.08314}{L.bar/(K.mol)}}{\qty{20.0}{L}} = \qty{0.00416}{bar/K}. $$
*T held.* Now $nRT$ is the number, and $1/V$ has the slope $-1/V^2$:
$$ \left(\frac{\partial p}{\partial V}\right)_T = -\frac{nRT}{V^2} = -\frac{p}{V} = -\frac{\qty{1.247}{bar}}{\qty{20.0}{L}} = \qty{-0.0624}{bar/L}. $$
A kelvin more adds 4.16 mbar. A litre more takes 62.4 mbar away.
:::

Compare this with the table. The edge of the first cut is a straight line, so the row should give the same slope, and it does. It gave 4.15 mbar/K only because the pressures in the table are rounded to 1 mbar. The column gave −63 mbar/L and not −62.4. The step of 4 L is a chord, and the curve bends. You know this error from @sec:the-slope-at-a-point, and it gets smaller with a smaller step.

## What the gas does {#sec:var-gas-does}

Behind the two slopes there are two experiments. @fig:var-gas-three-views shows them, with steps that are large enough to see.

::: figure fig:var-gas-three-views {fig=f1-06-gas-three-views width=1}
The same gas, changed in two ways from the state in the middle. (b) An arrow shows how far a particle gets in the same short time. Four particles stand for all of them, and they are drawn much too large. (c) The two slopes at the state in the middle.
:::

In the first one the piston is locked and the gas is heated. The particles have the same room as before, but they are faster. They hit the walls more often, and each hit is harder. So the pressure rises. In the second one the temperature is kept, and the piston goes up. The particles are as fast as before, and each hit is as hard. But they have a longer way from wall to wall, so the hits come more seldom, and the pressure falls.

If you did both at once, you would see some change of the pressure, and you could not tell how much of it came from the speed and how much from the room. This is why chemists hold something. It is the same care that you take in a fair experiment: change one thing, and keep the rest.

## A map of equal pressure {#sec:var-contour}

There is another way to bring a surface down to paper. A hiking map does not show the mountain from the side. It has lines, and along each line the height is the same. Do this with the pressure. Set $p$ in @eq:var-gas to 1.25 bar and ask for all pairs of $T$ and $V$ that belong to it:
$$ V = \frac{nR}{p}\,T. $$
This is a straight line on the map. Each pressure has its own line, as in @fig:var-contour-map.

::: figure fig:var-contour-map {fig=f1-06-contour-map width=0.85}
The surface from above. Along each line the pressure is the same, and from one line to the next it changes by 0.25 bar. Three arrows leave the state of 300 K and 20 L, and on each of them something else is held.
:::

Where the lines stand close together, the land is steep: a short step takes you to the next line. That is at the bottom, where the gas has little room. And you see a third way to go. If you walk *along* a line, neither the temperature nor the volume is held. The pressure is. This happens in a cylinder with a loose piston under the open sky, when the sun warms it. The slope on this way has its own sign,
$$ \left(\frac{\partial V}{\partial T}\right)_p = \frac{nR}{p} = \frac{V}{T} = \frac{\qty{20.0}{L}}{\qty{300}{K}} = \qty{0.0667}{L/K}, $$
and it says that the gas grows by 67 mL with each kelvin.

::: remark rem:var-not-written (What is held and not written)
In all of this the amount $n$ was held as well. Many books do not write it, because the cylinder is closed. When matter goes in or out, it has to be written: $\left(\frac{\partial p}{\partial T}\right)_{V,n}$. In doubt, write all the letters that you hold.
:::

For water in a steel bottle there is no short formula like @eq:var-gas. It does not matter. There are tables, and a table can be read along a row and along a column. That is all that a partial derivative needs.

::: check chk:a-surface-and-its-cuts
1. Take the table of the nine pressures. What is the mean slope along the lowest row, and what is held on it?
2. And down the last column? Why is it larger in size than in the middle column?
3. Find $\left(\frac{\partial V}{\partial p}\right)_T$ for an ideal gas from $V = nRT/p$. Which sign has it, and what does the sign say about the gas?
4. A gas is warmed in a steel flask, and another one in a soft balloon. Which slope do you see in each case?
5. A report says: "The slope of the pressure with the temperature is 7 bar per kelvin for water." What is missing?
:::

Each of the slopes moves one handle and holds the other. Real changes seldom do us this favour. The sun warms the gas, and at the same time the piston gives way. What does the pressure do then?
