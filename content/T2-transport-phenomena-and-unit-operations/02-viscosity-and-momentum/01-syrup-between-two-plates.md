---
title: Syrup between two plates
---

How can you give a number to "thick"? A spoon is a bad place to measure. The syrup on it has no simple shape, and it changes all the time. So we take the simplest shape there is.

## A push for each area {#sec:vsc-two-plates}

Lay a flat plate on the table. Spread syrup on it, one millimetre thick, and lay a second plate on top. Now pull the upper plate sideways with a steady speed. You need a steady force. If you stop pulling, the plate stops nearly at once.

::: figure fig:vsc-two-plates {fig=t2-02-two-plates width=1}
The upper plate is pulled, the lower one stands. The syrup sticks to both, so its speed goes from zero at the bottom to the speed of the plate at the top.
:::

Four numbers can matter: the force $F$, the area $A$ of the plate, the gap $d$ and the speed $u$. Think before you compute.

- A plate with twice the area needs twice the force. So only $F/A$ counts.
- Twice the speed needs twice the force. This is an experience, and it holds for water, oil, syrup and air.
- With half the gap the same speed is squeezed into half the thickness. The force doubles, too.

So what counts is not the speed. It is the speed *for each millimetre of gap*. This is the slope of the curve of the speed. We call it the *shear rate*. Its unit is metres per second for each metre, and that is 1/s.

::: definition def:vsc-shear-stress (Shear stress) {lean="none: a definition"}
The **shear stress** $\tau_\mathrm{s}$ is the force along a surface, for each square metre of it. Its unit is the pascal. A pressure pushes at a right angle to a surface, and a shear stress pulls along it.
:::

Now the liquid itself comes in, with one number.

::: definition def:vsc-viscosity (Viscosity) {lean="none: a definition"}
The **viscosity** $\eta$ is the shear stress divided by the shear rate,
$$ \tau_\mathrm{s} = \eta\,\frac{u}{d} . $$ {#eq:vsc-plates}
Its unit is the pascal second, Pa s. For liquids the millipascal second is handy, because water has about 1 mPa s.
:::

::: example ex:vsc-two-plates (Pull a plate over syrup)
A plate of 10 cm by 10 cm lies on 1.0 mm of syrup with 58.5 mPa s. Which force moves it with 0.10 m/s? The shear rate is $0.10/0.0010 = 100$ in 1/s. Then
$$ \tau_\mathrm{s} = \qty{0.0585}{Pa s}\times\qty{100}{1/s} = \qty{5.9}{Pa},\qquad F = \qty{5.9}{Pa}\times\qty{0.010}{m^2} = \qty{0.059}{N} . $$
That is the weight of 6 g. With water in the gap it is 0.0010 N, the weight of a tenth of a gram.

*Look back.* A thin gap is what makes a thin liquid hold on. Two wet panes of glass with a hundredth of a millimetre of water between them need a hundred times the force of the water film above.
:::

Did you notice something in the picture? The syrup at the lower plate does not move at all, and the syrup at the upper plate moves as fast as the plate. *A liquid sticks to a wall.* It does not slide along it. This holds for water just as for syrup, and it holds in all of this chapter. You can see it in a kitchen: a fast stream of water does not take away the dust that lies directly on a plate. You need a cloth.

## From air to pitch {#sec:vsc-ladder}

::: figure fig:vsc-ladder-of-viscosity {fig=t2-02-ladder-of-viscosity width=1}
Fourteen powers of ten on one line. Air is at the left end. At the right end stands pitch, which looks solid and drips in years.
:::

@fig:vsc-ladder-of-viscosity has the viscosities of things that you know. Air has about 0.018 mPa s, and water has 1.0 at 20 °C [@iapws2011]. Olive oil has 56 at 29 °C, and honey has 2000 to 10,000 [@wikipediaviscosities2026]. The numbers for food are rough, because no two jars are the same.

At the far end is pitch, a black tar. At room temperature it looks and feels solid. In 1927 Thomas Parnell in Brisbane poured warm pitch into a funnel and let it settle for three years. Then he cut the neck of the funnel open. The eighth drop fell in the year 2000. From the drops one gets a viscosity of 230 billion times that of water [@wikipediapitchdrop2026]. So is pitch a liquid? It is one, if you have the time to watch.

::: figure fig:vsc-stress-against-rate {fig=t2-02-stress-against-rate width=1}
Stress against shear rate for water, for olive oil and for a syrup with half sugar. Each is a straight line through zero, and its slope is the viscosity. The line of water lies nearly on the axis.
:::

Draw the stress against the shear rate. For these liquids you get a straight line through zero (@fig:vsc-stress-against-rate). The slope of the line is the viscosity. A steep line is a viscous liquid. A liquid with such a line has *one* viscosity, whether you stir it slowly or fast. In @sec:vsc-four-curves you will meet liquids that have no straight line.

## Warm syrup runs {#sec:vsc-warm}

Everybody who bakes knows it: honey from a cold room will not leave the spoon, and warm honey runs. How much does the temperature do?

| $t$ in °C | 0 | 10 | 20 | 30 | 40 |
| --- | ---: | ---: | ---: | ---: | ---: |
| water, mPa s | 1.79 | 1.31 | 1.00 | 0.80 | 0.65 |
| syrup with 60 % sugar, mPa s | 237 | 112 | 58.9 | 34.1 | 21.2 |

The water is computed from an equation that was fitted to many measurements [@iapws2011]. The syrup was measured at the National Bureau of Standards in Washington [@nbs440]. From 0 to 40 °C the water gets 2.7 times thinner, and the syrup 11 times.

::: figure fig:vsc-cold-and-warm-syrup {fig=t2-02-cold-and-warm-syrup width=1}
Water and syrup between 0 and 40 °C. One step upwards is ten times as much. The dots of the syrup are measured, and the line of the water comes from the equation. The line of the syrup is much steeper.
:::

What do the molecules do? In a liquid each molecule sits in a cage of neighbours. To slide past, it must wait for a gap. Warm molecules shake harder, and gaps come more often. In syrup the sugar molecules are large and hold on to the water around them with many weak bonds. So a gap is rare there, and warmth helps more.

Two short rules follow for your own work. Write the temperature beside each viscosity, because the number is worth nothing without it. And do not guess the viscosity of a mixture as a mean. Water has 1.0 mPa s. With 20 % sugar it is 1.96, with 40 % it is 6.2, and with 60 % it is 59 [@nbs440]. The step from 40 to 60 % makes it nearly ten times as thick. All the sugar before it made it six times as thick.

> **Which number do we take?** In 1918 the same laboratory had found 56.5 mPa s for syrup with 60 % sugar at 20 °C [@binghamjackson1918]. Later it found 58.9 [@nbs440]. This volume computes with 58.5, a value between the two. A difference of one part in a hundred in the sugar makes 18 % in the viscosity, so no syrup from a kitchen will be better than that.

::: check chk:syrup-between-two-plates
1. Two plates have oil between them. You make the gap three times as wide and pull three times as fast. What happens to the force?
2. The shear stress is 2 Pa and the shear rate is 40 in 1/s. How large is the viscosity, and which liquid of @fig:vsc-ladder-of-viscosity could it be?
3. A friend says: "Water is not viscous, so it slides along the wall of a glass." What do you answer?
:::
