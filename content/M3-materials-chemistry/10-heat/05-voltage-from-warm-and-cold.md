---
title: A voltage from warm and cold
---

A space probe flies where the Sun is only a bright star. It has no fuel and no engine that turns, and it sends messages for decades. Its power comes from a warm lump, a cold side, and some solids between them. How can a solid without a moving part make a current from heat?

## The carriers go to the cold end {#sec:xpn-cold-end}

Take a rod in which some carriers can move, and warm one end. At the warm end the carriers are faster. More of them run from warm to cold than from cold to warm. So they gather at the cold end, and there the rod gets their charge. Soon the charge pushes back, and the flow stops. What stays is a voltage.

::: figure fig:xpn-cold-end {fig=m3-10-warm-end-cold-end width=1}
Two rods between warm and cold. Left the carriers are electrons, and the cold end gets negative. Right they are electron holes, and the cold end gets positive.
:::

::: definition def:xpn-thermoelectric (Thermoelectric effect) {concept=thermoelectric-effect lean="none: a definition of a measured number"}
The **thermoelectric effect** is the voltage between the ends of a rod with a warm and a cold end. For each kelvin of difference it is the *Seebeck coefficient* $\alpha_\mathrm{S}$, in µV/K. It is negative when electrons carry the current and positive when electron holes do (@def:mse-electron-hole).
:::

The effect carries the name of Thomas Johann Seebeck. In 1821 he saw a needle of a compass move beside a ring of two metals when one joint was warm. He thought of magnetism. Hans Christian Ørsted saw that a current was at work, and he gave the effect its name [@wikipediaseebeckperson2026].

In metals the voltage is small. Copper has 1.5 µV/K at room temperature [@wikipediaseebeck2026]. A wire of copper and a wire of constantan, an alloy of copper and nickel, together make about 41 µV/K. That is 4 mV for 100 K. It is little, but a meter reads it well, and so two thin wires make a thermometer for an oven.

In a semiconductor the number is a hundred times larger. A doped semiconductor (@sec:mse-one-more) has few carriers. Each one takes along more energy, and so the push is larger. Two samples of bismuth telluride, $\ce{Bi2Te3}$, have 160 and −170 µV/K, one with electron holes and one with electrons [@goldsmid2014].

## Is it a good leg? {#sec:xpn-zt}

A block of such a solid between warm and cold is called a *leg*. A high voltage is not enough for a good one. The leg should let the current through, so that no voltage is lost inside. And it should *not* let the heat through, because heat that runs down the leg is lost for the work.

One number says all three things.

$$ zT = \frac{\alpha_\mathrm{S}^2\,\kappa\,T}{\lambda_\mathrm{th}} $$ {#eq:xpn-zt}

It has no unit. The letters $z$ and $T$ stay together, and people say "zed tee".

::: derivation der:xpn-zt (Why the voltage counts twice) {lean="none: algebra with two known laws"}
*We need:* a leg of the length $L$ and the cross-section $A$ with the difference $\Delta T$ between its ends. A source gives most power when the resistance outside is as large as the one inside.

1. The voltage is $\alpha_\mathrm{S}\Delta T$, and the resistance inside is $L/(\kappa A)$.
2. So the most power is $P = (\alpha_\mathrm{S}\Delta T)^2\,\kappa A/(4L)$.
3. The heat that runs through is $\Phi = \lambda_\mathrm{th}A\,\Delta T/L$ (@law:cdc-fourier).
4. Divide. Length and cross-section go away:
$$ \frac{P}{\Phi} = \frac{\alpha_\mathrm{S}^2\kappa}{4\lambda_\mathrm{th}}\,\Delta T = \frac{zT}{4}\cdot\frac{\Delta T}{T} . $$ {#eq:xpn-share}

*What it says.* The second factor is the share that nature allows at most, for any engine between the two temperatures. A leg gets about $zT/4$ of it, as long as $zT$ is small.
:::

::: example ex:xpn-leg (A leg between 100 and 20 °C)
*Given.* A leg with $\alpha_\mathrm{S} = \qty{200}{µV/K}$, $\kappa = \qty{1.0e5}{S/m}$ and $\lambda_\mathrm{th} = \qty{1.5}{W/(m.K)}$. The numbers are chosen, and they lie near those of a good bismuth telluride.

*The number.* At 300 K it is $zT = (200 \times 10^{-6})^2 \times 10^5 \times 300/1.5 = 0.80$.

*Its power.* Let the leg be a cube of 2 mm. The voltage is $200 \times 10^{-6} \times 80 = \qty{16}{mV}$. The resistance is 5.0 mΩ. So it gives at most $0.016^2/(4 \times 0.0050) = \qty{0.013}{W}$, and 0.24 W of heat run through it.

*The share.* That is 5.3 percent by this count. The exact formula also counts the heat that the current takes along, and it gives 3.4 percent. Nature allows 21 percent.

*Look back.* A leg gives millivolts. So a real module has many legs in one row, with the two signs in turn.
:::

::: figure fig:xpn-little {fig=m3-10-little-from-warm width=1}
The best share of the heat that becomes work between 100 and 20 °C, against $zT$. The exact formula is a model of a perfect module, and the line on top is the limit of nature.
:::

Look how slowly the curve climbs. With $zT = 1$ it is 4.0 percent, with 3 it is 7.7. The best bulk solids near room temperature have about 1 [@goldsmid2014]. So a leg is a poor engine. It wins where nobody can come for a repair and where the heat costs nothing. The space probe is such a place: its warm lump holds a radioactive element, and it stays warm for decades [@wikipediateg2026].

## Three numbers that hang together {#sec:xpn-hang}

Then take a solid with a high voltage, a high conductivity for the current and a low one for heat. The trouble is that all three depend on *one* thing, the number of carriers.

::: figure fig:xpn-three-numbers {fig=m3-10-three-numbers-that-hang-together width=1}
A simple model at 300 K. More carriers mean more current and less voltage. In addition the carriers take heat along, so the conductivity for heat goes up too. The best place lies between.
:::

*More carriers, more current.* This is @eq:mse-carriers.

*More carriers, less voltage.* When there are many, each one adds less.

*More carriers, more heat.* The carriers take heat along, by the law of Wiedemann and Franz (@law:xpn-wiedemann-franz). In the leg of the example they bring 0.73 of the 1.5 W/(m K). Only the other half belongs to the vibrations, and only this half can be lowered with no loss of current.

What does this mean for a metal? There all heat goes with the electrons. Put @eq:xpn-wiedemann-franz into @eq:xpn-zt, and the conductivity goes away:
$$ zT = \frac{\alpha_\mathrm{S}^2}{L_0} . $$ {#eq:xpn-metal-zt}
Copper has 1.5 µV/K, so its $zT$ is 0.0001. To reach 1 a metal would need 156 µV/K, a hundred times more.

So one looks for a solid that is good for electrons and bad for vibrations. Heavy atoms help, and so do foreign atoms and small grains. All of these are the obstacles of @fig:xpn-what-stops, now used on purpose. Bismuth telluride has heavy atoms, and it is mixed with a related solid.

One warning about letters. Three numbers of this section have different names in different books.

| Meaning | in this volume | in many papers | danger |
| --- | --- | --- | --- |
| conducts a current | $\kappa$ | $\sigma$ | here $\sigma$ is a stress |
| conducts heat | $\lambda_\mathrm{th}$ | $\kappa$ or $k$ | there $\kappa$ is not the current |
| voltage for a kelvin | $\alpha_\mathrm{S}$ | $S$ or $\alpha$ | here $S$ is the stiffness of a part |

The unit always tells you which one is meant. S/m belongs to the current, W/(m K) to the heat, and µV/K to the voltage.

The effect also runs backwards. Send a current through the leg, and one end gets cold. Small cool boxes use this. They are quiet and have no pump, and they need more current than a pump would.

::: figure fig:xpn-check-wrist {fig=m3-10-check-watch-on-a-wrist width=1}
A watch on a wrist. The sizes and temperatures are chosen, and the skin is taken as a face that gives heat to still air.
:::

::: check chk:xpn-wrist
Use @fig:xpn-check-wrist.

1. How much heat goes through the plate of the watch in one second?
2. A leg with $zT = 1$ turns about 0.6 percent of it into a current. How much power is that?
3. A phone in use needs about 1 W, a number that we choose. How large would the plate have to be?
4. Somebody makes the leg of copper, because copper conducts the current so well. What do you answer?
:::
