---
title: The third card
---

Syrup runs down a spoon, the handle of a spoon gets warm, and sugar climbs in a cup. Three things happen in one kitchen, and three people found the rules. Write the rules on three cards and lay them side by side.

## Three laws of one kind {#sec:mfx-three-cards}

Each card has four entries: *what* crosses the slice, *which slope* belongs to it, *which number* the material gives, and the rule (@fig:mfx-three-laws-side-by-side).

::: figure fig:mfx-three-laws-side-by-side {fig=t2-04-three-laws-side-by-side width=1}
Three cards of one size. Momentum, heat and molecules cross the same slice, each down its own slope. Only the names change.
:::

- *Newton's card.* A fast layer of a fluid pulls the slow layer beside it. What crosses is momentum, down the slope of the speed. The number is the viscosity (@law:vsc-newton).
- *Fourier's card.* What crosses is heat, down the slope of the temperature. The number is the thermal conductivity (@law:cdc-fourier).
- *Fick's card.* What crosses are molecules, down the slope of their concentration. The number is the diffusion coefficient $D$ (@law:stw-fick).

Is this only a nice picture, or is there more in it? Test it with numbers. Bring the three coefficients to one unit. The viscosity divided by the density, the thermal conductivity divided by the heat capacity of a cubic metre, and $D$ all have the unit m²/s. So each of them has a clock.

| Coefficient in 10⁻⁶ m²/s, at 20 °C | in air | in water |
| ----------------------------------- | ---: | ---: |
| momentum | 15 | 1.0 |
| heat | 21 | 0.14 |
| water vapour in air, oxygen in water | 24 | 0.002 |

In air the three numbers are close together. The reason is that one and the same traveller carries all three. A molecule of the gas flies a free path and brings its momentum, its energy and itself. In water the numbers are far apart. There momentum and heat go from neighbour to neighbour by a push, and nobody has to leave the place. A molecule has to get out of its cage.

So the cards have one form in every material. They have nearly the same *numbers* only in a gas.

## Where the analogy ends {#sec:mfx-analogy-ends}

::: figure fig:mfx-where-the-analogy-ends {fig=t2-04-where-the-analogy-ends width=1}
What the third card has and the other two do not have. The last two rows are the work of this chapter.
:::

Four things are different (@fig:mfx-where-the-analogy-ends).

1. *There is a card for each substance.* A room has one temperature at each place, but it has a concentration of water, one of oxygen and one of carbon dioxide. Each has its own slope and its own $D$.
2. *Molecules can react.* Then something is made or lost inside the slice. We leave this out here.
3. *What walks is the gas itself.* Heat goes through still air, and the air stays. But if molecules leave one side and arrive at the other, the gas has been moved.
4. *The concentration can jump.* Where two bodies touch, they have the same temperature. Where air touches water, both have carbon dioxide, and not in the same concentration.

## Carried and walking {#sec:mfx-carried-and-walking}

Point 3 needs a longer law. Molecules can cross a surface in two ways. Either the whole gas moves and takes them along, or they walk within the gas.

::: figure fig:mfx-moving-stair {fig=t2-04-moving-stair width=1}
People on a moving stair. The stair carries them all with the same speed, and each of them also walks a little, up or down. Whoever counts the people at the top counts both.
:::

Think of a moving stair (@fig:mfx-moving-stair). The stair goes up with the speed $u$. If $c$ people stand on each metre and nobody walks, then $cu$ people arrive at the top in each second. If they also walk about without an aim, a second part comes, and it is Fick's.

::: law law:mfx-fick-full (Fick's law with a flow) {lean="none: a law of nature with limits; the two parts are counted separately in the text"}
In a mixture that moves with the speed $u$, the flux of a substance through a surface at rest has two parts:
$$ J = c\,u \;-\; D\,\frac{\mathrm{d}c}{\mathrm{d}x} . $$ {#eq:mfx-fick-full}
The first is *carried* and the second *walks*. Here $c\,u$ belongs to the whole mixture, and $u$ is the mean speed of all its molecules. The law holds for a mixture of two substances at one temperature and one pressure.
:::

You know both parts already. The first is the transport by flow of @def:stw-advection, and the second is @eq:stw-fick. What is new is that the two stand in one line and share one $u$. If $u$ is zero, you get the short law back.

Which part is larger? For a layer of the thickness $L$ the walk brings about $Dc/L$, and the flow brings $cu$. Their ratio is $uL/D$, the Péclet number of @sec:stw-peclet.

::: example ex:mfx-draught (A draught that nobody feels)
Vapour climbs through 5 cm of air. How fast may the air rise, before the flow brings as much as the walk?

Set $uL/D = 1$ with $D = 2.4\times10^{-5}$ m²/s:
$$ u = \frac{D}{L} = \frac{\qty{2.4e-5}{m^2/s}}{\qty{0.05}{m}} = \qty{4.8e-4}{m/s} . $$
This is half a millimetre in a second, or 1.7 m in an hour.

*Look back.* You feel a draught from about 0.2 m/s on, four hundred times as much. So "the air stands still" is a strong claim. In a room it holds only where walls keep the air quiet, as in a narrow glass, or where the way is short. Keep this for the lab.
:::

Our 0.2 m/s is a round number for a hand in a room. The point does not hang on it.

::: check chk:the-third-card
1. Which card has the entry "one slope for each substance", and why do the other two not need it?
2. A pipe has water with 2 mol/m³ of a salt, the same everywhere. The water flows at 0.5 m/s. How large are the two parts of @eq:mfx-fick-full?
3. Vapour walks up through 1 mm of air. Which speed of the air would bring as much as the walk?
4. In air the three coefficients of the table are close together, and in water they are not. Give the reason in one sentence.
:::
