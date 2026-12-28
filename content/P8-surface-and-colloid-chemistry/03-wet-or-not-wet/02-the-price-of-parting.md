---
title: The price of parting
---

Two wet glass plates that lie on each other can hardly be pulled apart. Two dry ones fall apart by themselves. The water between them is no glue. It becomes no solid, and it has no long molecules. How can a liquid hold two plates together?

## One edge becomes two {#sec:wtn-one-edge-becomes-two}

Take one square metre on which water touches a solid. Now lift the water off, straight up, as you would lift a lid. Before, there was one interface. After, there are two surfaces: dry solid and bare water.

::: figure fig:wtn-parting-makes-two {fig=p8-03-parting-makes-two width=1}
Before and after. On the left water lies on a solid and shares one edge with it. On the right each of them has its own surface. Below, the same is done inside the water.
:::

Count the prices, and you have the work.

::: definition def:wtn-work-of-adhesion (Work of adhesion) {lean="none: a definition of a measured quantity"}
The **work of adhesion** $W_\mathrm{a}$ is the least work for each square metre that parts a liquid from a solid, so that one interface becomes two surfaces:
$$ W_\mathrm{a} = \gamma_\mathrm{sg} + \gamma - \gamma_\mathrm{sl}. $$ {#eq:wtn-dupre}
:::

It looks as if we had won nothing. The two tensions that nobody can weigh are in it again. But they come as the same difference as before, and an angle gives us this difference. Put @eq:wtn-young into @eq:wtn-dupre, and both unknown numbers go away.

::: theorem thm:wtn-adhesion (Adhesion from an angle) {lean="none: it rests on the balance at the rim, which is a law of measured tensions"}
A liquid with the tension $\gamma$ and the contact angle $\theta_\mathrm{c}$ on a solid has the work of adhesion
$$ W_\mathrm{a} = \gamma\,(1+\cos\theta_\mathrm{c}). $$ {#eq:wtn-adhesion}
:::

::: proof
From @eq:wtn-young, $\gamma_\mathrm{sg}-\gamma_\mathrm{sl}=\gamma\cos\theta_\mathrm{c}$. In @eq:wtn-dupre this gives $W_\mathrm{a}=\gamma\cos\theta_\mathrm{c}+\gamma$.
:::

Now you see what an angle is. It is a comparison. Parting water from water makes two new surfaces of water, so it costs $2\gamma$. This is the *work of cohesion*. The angle says how large the hold of the solid is, measured by the hold of the water on itself:

$$ \frac{W_\mathrm{a}}{2\gamma} = \frac{1+\cos\theta_\mathrm{c}}{2}. $$ {#eq:wtn-share}

At 0° the share is one. The solid holds the water as strongly as the water holds itself, or more strongly. At 90° it is a half. At 180° it would be zero.

::: example ex:wtn-adhesion (Four angles and four works)
How large is the work of adhesion of water, 72 mN/m, at 0°, 60°, 110° and 150°?

*Compute.* $72\times(1+1) = 144$, $72\times(1+0.5) = 108$, $72\times(1-0.342) = 47$ and $72\times(1-0.866) = \qty{9.6}{mJ/m^2}$.

*Look back.* At 110° the water "does not wet" the solid. Still a third of the full hold is there. No measured angle on a smooth solid is 180°, and so no smooth solid has no hold on water.
:::

::: figure fig:wtn-adhesion-curve {fig=p8-03-adhesion-curve width=0.95}
The work of adhesion of water against its contact angle. The points are glass, acrylic glass, nylon and Teflon, computed from angles in [@saini2026].
:::

In @fig:wtn-adhesion-curve the Teflon stands at 51 mJ/m². Few smooth solids are cheaper than Teflon, and this is still a third of the full hold. To get much lower, a solid must do something that has nothing to do with its molecules. Hold on to this thought until @sec:wtn-on-the-tops.

## Why the wet glass sticks {#sec:wtn-why-the-wet-glass-sticks}

::: figure fig:wtn-wet-sticks-dry-does-not {fig=p8-03-wet-sticks-dry-does-not width=1}
A dry glass on a table, a wet one, and what the ring of water between them looks like from near. Drawn by hand.
:::

Lift a wet glass from a smooth table, and the table holds it for a moment. It would be wrong to say that you pay $W_\mathrm{a}$ for the whole bottom of the glass. You do not lift the water off. It stays on both sides and is torn in the middle. So the price is that of the water itself, $2\gamma$ at most.

And even this is not the force that you feel. A few square centimetres times 0.144 J/m² are about a ten thousandth of a joule. That is little work. But it is spread over a short way. *A small work on a short way is a large force.* The way is the thickness of the film of water.

Look at the edge of the film in @fig:wtn-wet-sticks-dry-does-not. Between two plates that are wetted, the surface of the water is hollow. It is a half tunnel with the width $d$ of the gap. Behind a hollow surface the pressure is lower, and here it is lower by $2\gamma/d$ (@eq:crv-young-laplace, with $d/2$ as the one radius that counts). So the air outside presses the plates together.

::: example ex:wtn-two-plates (Two plates and a thin film)
Two glass plates of 5 cm by 5 cm have a film of water between them that is 10 µm thick. The water wets the glass completely. How strongly does the air press them together?

*Pressure.* The pressure in the water is lower than outside by $2\gamma/d = 2\times0.072/(1.0\times10^{-5}) = \qty{1.4e4}{Pa}$, a seventh of the pressure of the air.

*Force.* $1.44\times10^{4}\times 2.5\times10^{-3} = \qty{36}{N}$. That is the weight of 3.7 kg.

*Work.* Pull them apart by another 10 µm. The force falls on the way, so the work is less than $36\times10^{-5}$ J. That is less than a thousandth of a joule.

*Look back.* You cannot pull them apart straight, but you can slide one off the other. This pressure does not hold against sliding. Put both plates under water, and the hollow surface is gone, and with it the force.
:::

So water holds two plates in two steps. The solid must hold the water, and this is the adhesion. And the film must be thin with a hollow edge. If the plates are greasy, so that the angle is above 90°, the edge bulges out instead. Then the pressure in the film is higher than outside, and the plates are pushed apart.

::: pitfall pit:wtn-adhesion-is-not-friction (Adhesion is no measure for holding on sideways)
$W_\mathrm{a}$ says what it costs to lift a liquid straight off. It does not say how hard it is to push a drop *along* the floor. A drop that glides uncovers as much at the back as it covers in front. On a perfect floor this costs nothing, however large $W_\mathrm{a}$ is. Why a drop on a window holds on at all is the question of @sec:wtn-what-holds-the-rim.
:::

::: check chk:the-price-of-parting
1. An oil with 32 mN/m has a contact angle of 60° on a plastic. Compute the work of adhesion and the work of cohesion.
2. You lift a drop from a plate, and a film of the liquid stays on the plate. Which of the two works was smaller?
3. For which angle is the work of adhesion exactly half of the work of cohesion?
4. Two plates hold together with a film of 10 µm. How does the pressure change when you press the film to 5 µm?
:::
