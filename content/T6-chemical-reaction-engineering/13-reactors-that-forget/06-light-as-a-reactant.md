---
title: Light as a reactant
---

Some reactions need a packet of light for each molecule. Then light is a reactant like any other, and it stands in the balance. But it is an odd one. *You cannot pump it, you cannot store it, and you cannot stir it.* It comes from one side, and it gets used up on the way.

## How deep does it go? {#sec:fgt-how-deep}

A reaction in the flask on the bench works well with light. Somebody takes a pot with ten times the width, and the same lamp beside it. He waits ten times as long, and most of the liquid has not reacted. *What went wrong?*

::: example ex:fgt-how-deep (Nine tenths of the light)
*The question.* A substance has $\varepsilon = \qty{1000}{L/(mol cm)}$ at the colour of the lamp. After which depth has it absorbed nine tenths of the light, at 1 mmol/L and at 10 mmol/L?

*The condition.* Nine tenths are gone when $A = 1$, because $10^{-1}$ comes through.

*The depth.* $b = A/(\varepsilon c)$. At 0.001 mol/L this is $1/(1000\times0.001) = \qty{1}{cm}$. At 0.010 mol/L it is 1 mm.

*Look back.* A solution of 10 mmol/L is a thin one. A chemist who wants to make something would like more. And in this one all the light is used up in the first millimetre or two. *Behind it, it is night.* Half of the light is gone after 0.3 mm.
:::

These are not extreme numbers. A review of light reactions in flow gives the case of a substance with 200 L/(mol cm) at 0.05 mol/L, and that makes 1 mm, too. For strong absorbers it can be a hundredth of a millimetre [@knowles2012].

::: figure fig:fgt-light-in-a-layer {fig=t6-13-light-in-a-layer width=1}
Light that enters a liquid from the left, for three concentrations. The substance has $\varepsilon$ = 1,000 L/(mol cm). Each millimetre takes the same share of what reaches it. A model after @eq:bee-beer-lambert.
:::

Where have you seen this curve? In the pore of Chapter 9. A reactant enters from one side and is used up on the way in. There the depth was $\sqrt{D_\mathrm{eff}/k}$, and here it is $1/(\varepsilon c)$. There is one difference. In the pore the molecules wander in all directions. Light goes only forwards, so its curve is a plain exponential.

::: figure fig:fgt-depth-slide {fig=t6-13-depth-slide width=1 interactive=fgt-depth-slide}
A layer of 10 mm with a lamp on the left. On screen a slider changes the concentration, and you see where the reaction takes place. In print it is 3 mmol/L. A model with the substance of @ex:fgt-how-deep.
:::

## What the layer makes {#sec:fgt-layer}

A layer of thickness $b$ and with 1 m² of window gets $I_0$ mol of light packets in a second. How many of them are absorbed?

::: proposition prop:fgt-light-in-a-layer (A layer in the light) {lean="none: a balance of light over a layer with the law of Beer and Lambert"}
A layer with the absorbance $A$ absorbs the share $1 - 10^{-A}$ of the light that enters it. If each absorbed packet changes $\varPhi$ molecules, the layer makes, per second and square metre of window,
$$ I_0\,\varPhi\,\left(1 - 10^{-A}\right) . $$ {#eq:fgt-layer}
For a thin layer this is $2.3\,I_0\,\varPhi\,A$, in step with the concentration. For a thick one it is $I_0\,\varPhi$, whatever the concentration is.
:::

*Why.* The share $10^{-A}$ comes out at the back, so the rest stayed inside. For small $A$ the power is $10^{-A} = e^{-2.3A} \approx 1 - 2.3A$. For large $A$ it is zero. $\square$

$\varPhi$ is the *quantum yield* (@def:glw-quantum-yield). There it counted packets that come out again, and here it counts molecules that react.

The two ends of this law are two worlds.

- *The thin layer.* Twice the concentration gives twice the rate. It looks like a first order, and more substance helps.
- *The thick layer.* Each packet is caught, and there are no more. Twice the concentration gives nothing. It looks like an order of zero. *Only more light helps, or more window.*

So with $A = 1$ the layer catches 90 percent, with $A = 2$ 99 percent. A layer that is thicker than that is a waste of vessel. You pay for liquid that stands in the dark.

Here is the same thing seen from the other side. Divide the rate by the volume. A thin layer has a certain rate in each litre. At $A = 1$ the mean over the depth is still 39 percent of it, at $A = 3$ 14 percent, and at $A = 10$ it is 4 percent. *The pot is large, and it works in a skin.*

## How much can a lamp make? {#sec:fgt-lamp}

::: example ex:fgt-lamp (A hundred watts of light)
*The question.* A lamp gives 100 W of light of 365 nm into a vessel in which all of it is absorbed. The quantum yield is 0.60, and the product has 200 g/mol. How much of it can come out in an hour?

*A mole of packets.* One mole of this light has $N_\mathrm{A}hc/\lambda = \qty{328}{kJ}$ (@sec:lin-a-mole-of-packets).

*Packets in an hour.* 100 W are 360 kJ in an hour, so $360/328 = \qty{1.10}{mol}$.

*The product.* $1.10\times0.60 = \qty{0.66}{mol}$, and this is 132 g.

*Look back.* No volume was needed, no concentration and no temperature. *The lamp is the limit.* If the plant wants ten times as much, it needs ten times as much light, and not ten times as much vessel. Also, 100 W of light are not 100 W from the plug. A lamp turns only a part of its electricity into the right colour.
:::

Compare this with heat. A burner brings 100 W for next to nothing, and the heat finds its own way through the liquid. Light is the most expensive reactant in most plants that use it. It is worth its price when it does what heat cannot do: put a great deal of energy into *one* molecule and leave its neighbours cold.

One kind of reaction escapes from the sum. If one packet starts a chain, then thousands of molecules follow, and $\varPhi$ is far above one.

## Vessels for light {#sec:fgt-vessels-for-light}

So a vessel for light is built around one wish: much window, little depth.

::: figure fig:fgt-lamp-in-the-middle {fig=t6-13-lamp-in-the-middle width=1}
The same lamp in two vessels, seen from above. On the left it stands in the middle of a wide pot, and only a thin ring around it is lit. On the right the liquid runs through a narrow gap. Model drawings, not to scale.
:::

Look at the pot in @fig:fgt-lamp-in-the-middle. The lamp stands in a glass tube of 2 cm radius, and the pot has a radius of 10 cm. If the light goes 1 mm deep, then the lit ring is 0.4 percent of the liquid. (Invented sizes.) All the other liquid waits for the stirrer.

*Does stirring help?* It does not bring one packet more. But it sees to it that every molecule gets its turn. Without a stirrer the ring at the lamp would be finished soon. Then the light falls on product. The product may take up light too, and it reacts on to something that nobody wanted. In the review this is called the "curse" of making things with light: too much light for a few molecules [@knowles2012].

The way out is the narrow gap. The liquid runs through a thin tube that is wound around the lamp, or it falls as a film down a wall. Then each molecule gets the same light for the same time, and the time is set by the flow. *For a larger plant you do not make the gap wider. You take more of it.* The review calls such a vessel independent of scale.

And with this the chapter comes back to its beginning. Where the liquid is richest in light, at the window, a brown skin can grow from side products. It takes light away, a little more each week. *The window has a half-life.* Whoever runs such a plant writes down the light behind the vessel each day, and cleans the glass in time.

::: figure fig:fgt-check-larger-pot-of-light {fig=t6-13-check-larger-pot-of-light width=1}
Two pots with the same lamp, the same solution and a good stirrer. The right one has ten times the liquid. Both have $A$ far above 2.
:::

::: check chk:light-as-a-reactant
1. Both pots of @fig:fgt-check-larger-pot-of-light run for an hour. How much product does each of them have? In which of them is the conversion higher?
2. A layer has $A = 0.10$. Somebody doubles the concentration. By what factor does the rate grow? What would happen at $A = 3$?
3. A solution is black for the lamp after 0.5 mm. The chemist wants ten times the output. Name two changes that help and two that do not.
:::
