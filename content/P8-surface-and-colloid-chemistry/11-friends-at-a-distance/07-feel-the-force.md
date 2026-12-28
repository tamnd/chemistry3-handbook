---
title: Feel the Force
---

A curve that is only computed is a story. Can one *feel* the hill? With a single ball and a very soft spring one can.

## A grain on a spring {#sec:dlv-grain-on-a-spring}

::: figure fig:dlv-spring {fig=p8-11-grain-on-a-spring width=1}
A ball on a thin beam comes near a second ball. The beam bends, and a ray of light shows by how much. Up means push, down means pull. Not to scale.
:::

One glues a ball of some micrometres to the end of a thin beam and brings it near a second ball. If the two push each other off, the beam bends up, and if they pull, it bends down. A ray of light on the back of the beam makes the small bend visible on a far screen. From the stiffness of the beam comes the force. This is the *atomic force microscope* with a ball in place of its tip. It feels a few tens of piconewtons [@trefalt2016review].

A second way needs no beam at all. A strong light, focused to a point, holds a ball as if it were in a soft hand. Two such hands bring two balls together. One looks how far the balls are pushed out of the light.

::: figure fig:dlv-force-curve {fig=p8-11-force-curve width=1}
The force between two balls of silica with a radius of 2.0 µm in table salt with 1 mmol/L. Computed with the constants that [@trefalt2016review] report for such balls. The grey band is what the instrument cannot tell from zero.
:::

The review gives the answer in one sentence: down to a gap of a few nanometres, the theory works well. The push falls off as the exponential says, and its reach follows the salt. That is strong support, since nobody fitted the reach. It comes from the concentration.

We looked for a force curve with open numbers for this chapter and did not find one. So the figure shows the theory and not a measurement.

## Where the theory ends {#sec:dlv-where-it-ends}

Now an uncomfortable remark. In @ex:dlv-hill the hill of the model grain stands at a gap of 0.6 to 1.6 nm. That is two to five molecules of water. Can a formula for smooth balls in an even liquid be right there?

::: figure fig:dlv-what-is-left-out {fig=p8-11-what-is-left-out width=1}
Four things that the sum of pull and push leaves out.
:::

*Rough skin.* A real ball has bumps. They keep most of the two surfaces apart, and the pull near the touch is much weaker than computed (@sec:dlv-water-weakens-it).

*Water at the wall.* Close to a surface like silica the experiments find an additional push with a reach of only 0.3 nm. The water that is bound there may be the reason, or short threads of silica that stand out of the surface. Between balls of latex one finds a short *pull* instead [@trefalt2016review].

*Ions that stick.* They change the charge itself (@sec:dlv-ions-that-stick).

*Coats.* Threads of large molecules on the skin keep grains apart by their mere thickness, or they tie them together. They do it even in strong salt. This is a whole new way to pay for an edge, and Chapter 12 begins with it.

So the *height* of the hill in our tables belongs to the model. What survives is its behaviour: it stands where push and pull cross, it sinks with salt, it sinks steeply with the charge of the ion, and it goes away at a corner that one can predict within a factor of two or so for many salts.

## Back to Faraday's bottle {#sec:dlv-faradays-bottle}

In the last chapter we left Michael Faraday's red gold with a riddle. The grains are so small that they do not fall. But why did they not clump in 170 years?

Faraday himself knew the enemy. He stirred brine into the lower half of his red liquid. That half turned blue, and the upper one stayed red. After some hours the blue was paler, and a dark deposit lay on the bottom [@faraday1857]. We would say: the salt took the hill away, the grains met, and the lumps are blue.

And without salt? Let us try. Say that the grains have a diameter of 10 nm, as we guessed in @sec:stl-back-to-the-bottle, that there are 0.05 g of gold in a litre, that $A_\mathrm{H} = 2.5\times10^{-19}$ J, and that the potential is high, 100 mV, in very clean water with 0.1 mmol/L of salt. Then the hill is $22\,k_\mathrm{B}T$ high. $W$ is $2\times10^9$. The half time is about two years.

Two years, and not 170! Did the theory fail? Take 20 nm in place of 10 nm. Now the hill has twice the height, and the half time is longer than the age of the Earth. Between "gone after two years" and "there for ever" lies a factor of two in a size that nobody has measured. And at 10 nm the gap at the hill is as large as the radius of the grain, so our formula for large balls is stretched too far.

An exponential is a poor friend for a prophet. The theory tells you *that* a charge and clean water can keep gold afloat for a long time. It does not tell you that it must be so in this bottle. The people who look after the bottles say the same in their own words: nobody knows why they lasted [@faradaycolloids2026].

::: check chk:dlv-force (Check yourself)
1. The beam bends up at 20 nm. The two balls then come nearer, and suddenly the beam snaps down. What happened?
2. Someone raises the salt to four times as much. What do you expect for the reach of the push in the force curve?
3. Name two cases in which the sum of pull and push fails.
4. Why is it easier to predict the salt of the corner than the time that a bottle lasts?
:::
