---
title: Too much gas
---

Everything so far spoke of the height. What sets the *width*? You could blow the gas through a narrow tower, quickly, and save steel. Try it in your mind, and turn up the gas.

## The water that cannot come down {#sec:abx-flooding}

Water comes down because it is heavy. Gas goes up because a fan pushes it, and it rubs along every wet ring. At a low speed the water hardly feels it. At a higher speed the gas holds the water back, and the skin of water gets thicker. Now the gas has less room, so it goes faster still and holds the water back even more. You see where this leads (@fig:abx-flooding-four-steps).

::: figure fig:abx-flooding-four-steps {fig=t2-10-flooding-four-steps width=1}
Four towers with the same water and more and more gas. In the first the water runs. In the second its skin grows. In the third it stands between the rings. In the fourth it climbs, and the gas bubbles through a full tower. A drawing, not computed.
:::

::: definition def:abx-flooding (Flooding) {lean="none: a definition"}
A tower with gas and liquid in counter-flow is at its limit of **flooding** when the gas holds back so much liquid that it cannot run down any more as fast as it comes in. Liquid fills the space between the packing, and the pressure loss jumps up.
:::

For the pressure loss, take the *model* of a bed from Chapter 6 and let a skin of water run down on the packing. The gas rubs on the skin, and the skin takes room from the gas. @fig:abx-pressure-before-flooding shows what comes out. In the dry tower the loss grows with the square of the speed, about. In the wet tower it runs along a little above the dry one. Then it bends upward, and at 3.0 m/s our model has no steady answer any more. That is the flood.

::: figure fig:abx-pressure-before-flooding {fig=t2-10-pressure-before-flooding width=1}
The pressure loss for each metre of tower against the speed of the gas, dry and with water. Our own model for a packing with 200 m² in each cubic metre. Both scales go in steps of ten. Real packings are measured, and their curves have the same form. Computed.
:::

Take the form from this model and not the numbers. For real packings people measure the limit, and a paper on the speeds of flooding stood in a journal in 1938 [@sherwood1938].

## The width of a tower {#sec:abx-width}

Now the width is easy. A plant stays away from the flood, for example at 70 percent of the limit. This is our round number. In the model it is 2.1 m/s. The gas flow $\dot V$ is given, and the area of the tower is $\dot V/u$.

::: example ex:abx-width (Twice the gas)
A gas flow of 1 m³/s goes through a tower at 2.1 m/s. How wide is the tower, and how wide is it for 2 and for 4 m³/s?

*The area* is $1/2.1 = 0.48$ m². A circle with this area has the diameter $\sqrt{4\times0.48/\pi} = 0.78$ m.

*Twice the gas* needs twice the area, so the diameter grows by $\sqrt2$, to 1.10 m. *Four times the gas* gives 1.56 m.

*Look back.* The height does not change, as long as speed, packing and purity stay the same. So *the amount of gas sets the width, and the purity sets the height.*
:::

What does the speed do to the height? By @eq:abx-unit-height a unit is $u/(k_\mathrm{o}a_\mathrm{p})$. At half the speed the tower has half the height and twice the area, so its volume stays the same, if $k_\mathrm{o}$ stays. A wide low tower needs less push from the fan. A narrow high tower needs less ground and a smaller roof. Near the flood the fan has to work hardest.

And why no sand? A finer packing has more surface, so its unit is lower. But its channels are narrow, and the water closes them sooner. In our model 100 m²/m³ flood at 4.3 m/s, 200 at 3.0 and 400 at 2.1. Four times the surface costs half the speed. Sand would flood at once.

So a tower has two dials that pull in opposite directions, once more. You have seen it with the reflux, with the least water and with the drops of a mixer. *A machine that is as small as possible works close to its own limit.*

::: check chk:too-much-gas
1. A tower floods. Name two things that the person at the fan and at the tap can do at once.
2. The gas flow of a plant grows by 44 percent. A second tower is built for all of it, with the same speed. How much wider is it, and how much higher?
3. The pressure loss of a wet tower doubles, while the gas flow has grown by only five percent. What does this tell you?
:::
