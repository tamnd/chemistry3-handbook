---
title: Liquid Before Its Time
---

At 77 K nitrogen turns into liquid when its pressure is that of the pond, $x = 1$. In the holes of MCM-41 it is liquid at $x = 0.4$. *What does the hole know that the pond does not?*

## A face that is hollow {#sec:por-hollow-face}

You have the answer already. It is in @sec:crv-other-sign. A liquid with a hollow face has a lower pressure inside. So its molecules leave it less gladly, and a thinner vapour is enough to keep it. Now put this into a hole.

::: figure fig:por-hollow-face {fig=p8-07-hollow-face width=1}
A hole that is half full. The wall wears a layer, as each wall does. The liquid ends in a hollow face like the inside of a ball. The ball just fits into the free room, so its radius $r$ is half of the width without the two layers.
:::

Three lengths belong to the hole. The width $d$ is that of the empty hole. The layer on its wall has the thickness $t$. What is left in the middle has the radius

$$ r = \frac{d}{2} - t. $$ {#eq:por-free-room}

If the liquid wets the wall, its face meets the layer without an edge, and it is half of a ball with this radius $r$.

::: theorem thm:por-condensation (Capillary condensation) {lean="none: a balance of energies, with the layer taken from measurements"}
A liquid that wets the wall is at rest in a round hole, with a hollow face at its open end, when the relative pressure of its vapour is
$$ \ln x = -\frac{l_\mathrm{K}}{r}, \qquad l_\mathrm{K} = \frac{2\gamma V_\mathrm{m}}{RT}. $$ {#eq:por-condensation}
At a higher $x$ the liquid grows and fills the hole. At a lower $x$ it dries out, down to the layer on the wall. That a vapour turns to liquid in a hole below its vapour pressure is called **capillary condensation**.
:::

::: proof
*First way.* This is @eq:crv-kelvin-hollow for a face with the radius $r$.

*Second way, without any face.* Look at a piece of the hole with the length $L$, and write a bill for filling it. *The cost.* The vapour has the relative pressure $x$, so each mole that turns to liquid costs $-RT\ln x$. The piece takes $\pi r^2L/V_\mathrm{m}$ moles. *The gain.* Before, the layer had a free face of the area $2\pi rL$. When the hole is full, this face is gone, and it gives back $2\pi rL\gamma$. Filling neither costs nor gains when the two are equal:
$$ -RT\ln x\;\frac{\pi r^2L}{V_\mathrm{m}} = 2\pi rL\gamma, \qquad\text{so}\qquad \ln x = -\frac{2\gamma V_\mathrm{m}}{rRT}. $$
The length $L$ drops out. It is the same line as before.
:::

The second way says in plain words why it happens. *Filling the hole wipes out a surface.* The liquid pays for the thin vapour with the skin that it saves. A narrow hole has much skin for little room, so it can pay more.

## From a pressure to a width {#sec:por-pressure-to-width}

For nitrogen at its boiling temperature $l_\mathrm{K} = \qty{0.953}{nm}$ [@klobes2006]. We also need the layer. On open walls it was measured many times, and people use a formula that goes through the points:

$$ t = \qty{0.354}{nm}\;\Big(\frac{5}{-\ln x}\Big)^{1/3}. $$ {#eq:por-layer}

The first number is the thickness of one layer of nitrogen [@pygaps2026]. The rest is a fit and no law. Other people use other fits, and with them the widths change by about a tenth of a nanometre.

::: example ex:por-nitrogen (Which holes are full at half of the vapour pressure?)
*Question.* Nitrogen at 77 K has $x = 0.50$. How wide is the hole that is just at rest?

*Plan.* First $r$ from @eq:por-condensation, then $t$ from @eq:por-layer, and then put the hole together.

*Work.* $-\ln 0.50 = 0.693$. So $r = 0.953/0.693 = \qty{1.37}{nm}$ and $t = 0.354\,(5/0.693)^{1/3} = \qty{0.68}{nm}$. The width is $d = 2(r+t) = \qty{4.1}{nm}$.

*Check.* With another fit for the layer [@pygaps2026] one gets $t = \qty{0.65}{nm}$ and $d = \qty{4.0}{nm}$.

*What it means.* All open holes narrower than 4.1 nm can be full now, and all wider ones wear only a coat.
:::

In the same way you get the whole scale.

| relative pressure $x$ | 0.30 | 0.42 | 0.50 | 0.70 | 0.90 | 0.95 |
| ---------------- | -------: | -------: | -------: | -------: | -------: | -------: |
| free radius $r$, nm | 0.79 | 1.10 | 1.37 | 2.67 | 9.05 | 18.6 |
| layer $t$, nm | 0.57 | 0.63 | 0.68 | 0.85 | 1.28 | 1.63 |
| width $d$, nm | 2.7 | 3.5 | 4.1 | 7.1 | 21 | 40 |

Table: The width of a round hole that is at rest with nitrogen at 77 K. Computed.

::: figure fig:por-pressure-to-width {fig=p8-07-pressure-to-width width=1}
From a pressure to a width, for nitrogen at 77 K. The scale of the widths has equal steps for equal factors. On the left the line is dashed, because there the hole holds only a few molecules side by side. On the right it gets so steep that a small error of $x$ becomes a large error of $d$.
:::

The scale has two ends. *Below about 3 nm* the liquid in the middle is two or three molecules thick. It has no inside, and a tension for it is a guess. The Kelvin equation should not be used below 2 nm [@klobes2006]. *Above about 50 nm* all pressures crowd together near $x = 1$. The step from 50 to 100 nm is the step from 0.96 to 0.98. This is where the classes of @def:por-classes come from.

::: figure fig:por-fills {fig=p8-07-fills-in-steps interactive=hole-fills width=1}
One round hole of 10 nm in nitrogen, with the vapour getting thicker from left to right. First the coat grows, and it stays a coat for a long time. Then the hole is full. Computed from the theorem and from @thm:por-loop, which comes in the next section.
:::

Look at the order of events, because the word "fill" leads to a wrong picture. No water level rises in the hole. At first there is a coat, and it gets a little thicker. Then the hole closes in one go.

## The step of MCM-41 {#sec:por-step-mcm}

Now read a real one. MCM-41 is made so that all its holes are round, straight and alike.

::: figure fig:por-mcm-step {fig=p8-07-mcm41-step width=1}
The step of MCM-41, up and down. The points of the way down are hollow. Above the step the solid holds 9.0 mmol/g. The scale above the curve is @fig:por-pressure-to-width put to use.
:::

::: example ex:por-mcm (How wide are the holes, and how much is in them?)
*Question.* The step runs from $x = 0.35$ to 0.45, with its middle near 0.39. How wide are the holes, and what volume do they have?

*Width.* At the middle $r = 0.953/0.942 = \qty{1.01}{nm}$ and $t = \qty{0.62}{nm}$, so $d = \qty{3.3}{nm}$. The two ends of the step give 3.0 and 3.7 nm.

*Volume.* Just above the step, at $x = 0.48$, there are 9.0 mmol in one gram, and now they are liquid. A millimole of liquid nitrogen has 0.0346 mL. So the holes with their layer have $9.0\times0.0346 = \qty{0.31}{mL/g}$.

*Second way.* Use the walls. The fit of @sec:bet-make-it-straight, done by us on the nine points from $x = 0.05$ to 0.25, gives a layer of 3.70 mmol/g. So the area is 361 m²/g. (The MCM-41 of @sec:bet-let-a-program is another batch, with about 994 m²/g.) With @eq:por-room-and-walls the width is $4\times0.31\times10^{-6}/361 = \qty{3.5e-9}{m}$, or 3.5 nm. This way used no Kelvin equation at all.

*What it means.* The holes are about 3.3 to 3.5 nm wide. Nobody should print more digits.
:::

A trap waits at the right end. At $x = 0.98$ the same solid holds 13.1 mmol/g, or 0.45 mL. Is that the volume of the holes? No. The curve is nearly flat from 0.45 to 0.9, and then it goes up again. The last 0.1 mL is liquid in the gaps *between* the grains. Take the volume where the curve is flat.

## The same with water {#sec:por-the-same-with-water}

Water at 25 °C has nearly the same length, $l_\mathrm{K} = \qty{1.05}{nm}$ (@eq:crv-kelvin-length). So the air of your room plays the same game with each hole that water wets.

::: example ex:por-damp (Which hole is wet?)
*Question.* The relative humidity is 60 percent. Which holes in clean glass are full of water? (This was the question at the start of the chapter.)

*Work.* $x = 0.60$ gives $r = 1.05/0.511 = \qty{2.06}{nm}$. Leave the layer out, for we have no formula for it. Then holes up to 4.1 nm are full. The hole of 4 nm is full, but only just. The hole of 40 nm has a thin coat and is empty.

*And on a wet day?* At 81 percent $r = \qty{5.0}{nm}$. The hole of 40 nm needs 95 percent.

*What it means.* If you said "the narrow ones", you were right. "The wide ones, because more fits in" is the answer of a bucket. The amount that fits in does not matter here. Skin for room is what matters.
:::

::: figure fig:por-check-bricks {fig=p8-07-check-damp-room width=0.95}
Three bricks in one damp room, for the check. The width of their holes stands below them.
:::

::: check chk:por-condensation
1. The air in a cellar has 85 percent humidity. Which of the bricks in @fig:por-check-bricks are wet inside?
2. A hole that water does *not* wet stands in the same air. Does water condense in it?
3. The step of a solid lies at $x = 0.70$. How wide are its holes? Use the table.
4. What does the layer change, if you forget it for the hole of question 3?
:::
