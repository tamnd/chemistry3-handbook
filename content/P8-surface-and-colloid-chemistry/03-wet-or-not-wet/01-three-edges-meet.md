---
title: Three edges meet
---

Put a drop of water on a plate and look at it from the side, with your eye at the height of the table. Do not look at its top. Look at the place where it ends. On one plate the water runs out flat like the tip of a knife. On another it bends back under itself. All the rest of the drop follows from what happens at this rim.

## Look inside the water {#sec:wtn-look-inside-the-water}

::: figure fig:wtn-look-here-first {fig=p8-03-look-here-first width=0.95}
The contact angle lies inside the liquid. Start at the rim, look along the floor into the water, and turn up until you look along the surface of the drop.
:::

You know this angle from the pans of E1. There it was called $\theta$ (@def:pan-contact-angle). In this volume $\theta$ will soon be needed for something else, so the angle gets a small letter c.

::: definition def:wtn-contact-angle (Contact angle and wetting) {lean="none: a definition of a measured quantity"}
The contact angle $\theta_\mathrm{c}$ is the angle at the rim of a drop between the solid and the surface of the liquid, measured through the liquid. The **wetting** of a solid by a liquid is named by this angle. At $\theta_\mathrm{c}=0$ the liquid spreads to a film and wets the solid completely. Below 90° it wets the solid in part. Above 90° we say that it does not wet the solid.
:::

The border at 90° is a habit of speech, but there is a reason behind it. You will see in @sec:wtn-water-climbs and in @sec:wtn-follow-the-ground that water does opposite things on the two sides of it.

::: figure fig:wtn-row-of-angles {fig=p8-03-row-of-angles width=1}
Water on five solids. Clean glass is wetted completely. The next three angles are means from photographs of a laboratory [@saini2026], and the last one is a leaf of cabbage [@ensikat2011]. The drops are drawn as pieces of a ball, all with the same volume.
:::

Look at the glass in @fig:wtn-row-of-angles. Thomas Young wrote in 1805 that water on glass has no angle at all, for it wets the glass completely [@young1805]. The laboratory found 44° on its glass. Both can be right. Glass that has stood in a room carries a thin layer of grease from the air and from fingers. One layer of molecules is enough. Keep this in mind for the whole chapter: *an angle tells you about the outermost molecules of a solid, and about nothing below them.*

## The balance of three arrows {#sec:wtn-the-balance}

Three edges meet at the rim: liquid with air, solid with air, and solid with liquid. Each has its price for a square metre, and each price is also a pull for a metre of rim. An edge pulls the rim to its own side, because it gets smaller when the rim follows.

::: figure fig:wtn-three-views-rim {fig=p8-03-three-views-rim width=1}
The rim of a drop in three views. You see a drop that ends. The molecules at the end have three kinds of neighbours. The symbols are three arrows that pull at one point.
:::

The dry solid pulls the rim outwards, over the floor, with $\gamma_\mathrm{sg}$. The letters s, l and g stand for solid, liquid and gas. The covered solid pulls it inwards with $\gamma_\mathrm{sl}$. The surface of the water pulls with $\gamma$ along its own direction, up and inwards at the angle $\theta_\mathrm{c}$. The rim can only move along the floor. So only the parts along the floor count, and for the third arrow this part is $\gamma\cos\theta_\mathrm{c}$. When the rim is at rest, the pull to the left is as large as the pull to the right.

::: law law:wtn-young (Young) {lean="none: a balance of measured tensions, valid for a smooth and stiff solid"}
At the rim of a liquid at rest on a smooth, stiff and clean solid the **Young equation** holds:
$$ \gamma_\mathrm{sg} = \gamma_\mathrm{sl} + \gamma\cos\theta_\mathrm{c}. $$ {#eq:wtn-young}
:::

::: figure fig:wtn-three-arrows {fig=p8-03-three-arrows width=1 interactive=wtn-three-arrows}
The three pulls at the rim, drawn to scale for water on acrylic glass. Only the difference of the two arrows on the floor is known, so their lengths are an example. Move a slider, and the drop finds its new angle.
:::

Play with @fig:wtn-three-arrows for a minute, and three rules appear.

- *A solid with a high price for its dry surface gets wet.* The drop spreads, because it saves the solid an expensive edge. Clean glass, clean metals and salts are of this kind.
- *A solid with a low price stays dry.* Wax and Teflon have cheap surfaces. The water saves them little.
- *A liquid with a low tension wets more.* The same solid that holds water in a ball lets oil run out flat.

What happens if $\gamma_\mathrm{sg}$ is larger than $\gamma_\mathrm{sl}+\gamma$? Then the balance would need a cosine larger than one, and there is no such angle. The rim never comes to rest. The liquid runs out until it is a film. This is the spreading of Chapter 1, now on a solid.

::: example ex:wtn-difference (What an angle tells about a solid)
Water stands at 77.6° on acrylic glass and at 107.2° on Teflon [@saini2026]. The water has 72.5 mN/m at the 22 °C of that laboratory. What do you learn about the two solids?

*Rearrange.* $\gamma_\mathrm{sg}-\gamma_\mathrm{sl} = \gamma\cos\theta_\mathrm{c}$.

*Acrylic glass.* $72.5\times\cos 77.6° = \qty{+15.6}{mN/m}$. The covered solid is cheaper than the dry one. The solid gains by getting wet.

*Teflon.* $72.5\times\cos 107.2° = \qty{-21.4}{mN/m}$. The covered solid costs more than the dry one.

*Look back.* We have got two differences and no single value. And yet the water touches the Teflon. Why does it not jump off? Section 3.2 has the answer: it would have to pay for a new surface of its own.
:::

## The two that nobody can weigh {#sec:wtn-nobody-can-weigh}

You can pull on a film of water and read the force. Nobody can do this with the surface of a glass plate. Stretch the plate, and you stretch all of its bonds and not only its edge. There are ways around it. One can split a crystal and measure the work, or watch how a metal wire creeps near its melting point. For most solids at room temperature such numbers are rare, and they depend on dirt, water and time.

So the honest position is this. In @eq:wtn-young you can measure $\gamma$ and $\theta_\mathrm{c}$. Of the other two you get only the difference. Books print values for $\gamma_\mathrm{sg}$ of plastics. They come from the angles of several liquids and from a rule about which forces act across an interface. Such a value is only as good as its rule.

::: remark
**How do we know?** Is @eq:wtn-young a law, if two of its four numbers cannot be measured? It makes claims that can be tested. The difference $\gamma_\mathrm{sg}-\gamma_\mathrm{sl}$ belongs to a pair of solid and liquid. So the angle must not depend on the size of the drop, as long as the drop is not extremely small. It must be the same for a bubble under water as for a drop in air. And if a third fluid takes the place of the air, the three pairs must fit together. On smooth and clean solids these tests come out well. On real solids the angle has not one value but a range, and @sec:wtn-front-and-back says why.
:::

## The arrow that points up {#sec:wtn-the-arrow-that-points-up}

Something is missing in our balance. We have dropped the part $\gamma\sin\theta_\mathrm{c}$, because the rim cannot move up. Who holds it?

::: figure fig:wtn-up-arrow-too {fig=p8-03-up-arrow-too width=0.95}
The rim lifts the solid by a hair, and the weight and pressure of the drop push it down inside. On a soft jelly this ridge can be seen under a microscope. On glass it is smaller than an atom. The heights are not to scale.
:::

The solid holds it. It is pulled up at the rim into a small ridge, as the skin of your hand is pulled up by a sticky plaster. How high is the ridge? About as high as the tension divided by the stiffness of the solid. For glass, with a stiffness near $7\times10^{10}$ Pa, this is $0.072/(7\times10^{10}) = \qty{1e-12}{m}$. That is a hundredth of an atom, and we may forget it. For a soft jelly with $10^4$ Pa it is 7 µm. Then the floor is no longer flat, and @eq:wtn-young is no longer enough. The word "stiff" stands in the law for this reason.

::: remark
**A paper without a formula.** Thomas Young was a doctor in London, and he read his essay to the Royal Society in December 1804. He says that "for each combination of a solid and a fluid, there is an appropriate angle of contact". He speaks of the three forces at the rim, too. But he writes all of it in words, without one formula, and his readers complained. The equation with his name was written down by others [@young1805].
:::

::: figure fig:wtn-history-young {fig=p8-03-history-young width=0.9}
Three sentences of 1805 and what they became. Young gave mercury on glass an angle of about 140°, and this is still the number in our tables.
:::

::: figure fig:wtn-check-oil-under-water {fig=p8-03-check-oil-under-water width=0.8}
A drop of oil lies on a plate at the bottom of a dish of water.
:::

::: check chk:three-edges-meet
1. In @fig:wtn-check-oil-under-water, which of the two marked angles is the contact angle of the oil, and which is that of the water? What is their sum?
2. Water has 60° on a certain plate. How large is $\gamma_\mathrm{sg}-\gamma_\mathrm{sl}$? Take 72 mN/m for the water.
3. You breathe on a cold mirror, and it goes grey. On one spot, where a finger has been, the mirror stays clear, or it goes grey in another way. What has the finger changed?
4. A friend says: "The drop is held together by $\gamma$, so a liquid with a large $\gamma$ makes a large angle on everything." Give one solid on which this is wrong.
:::

The angle tells us which way the solid leans. It does not yet tell us how strongly the water holds on. Teflon does not get wet, and still a drop hangs on under a Teflon plate that you turn over. What does it cost to take it off?
