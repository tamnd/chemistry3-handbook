---
title: How Hot Is a Seat?
---

You breathe on a cold window, water sits down on it, and the glass gets a little warmer. A molecule that sits down on carbon does the same. *How much heat does one seat give, and can we find it without a thermometer in the carbon?*

## The same amount, three pressures {#sec:sts-same-amount}

At 298 K the carbon holds 4 mmol/g of butane when the pressure is 0.0505 bar. At 323 K it holds the same amount only at 0.119 bar, and at 348 K at 0.317 bar (@fig:sts-one-uptake). The carbon is equally full three times. The difference is the push that is needed.

::: figure fig:sts-one-uptake {fig=p8-05-one-uptake-three-pressures width=1}
A level line at 4 mmol/g through the three curves of butane. The three feet on the axis are the three pressures at which the carbon is equally full.
:::

This looks like something that you know. A liquid needs a higher pressure of its vapour when it gets warm, and from two such pressures one gets the heat of vaporization. Here the layer plays the part of the liquid.

::: derivation der:sts-isosteric (Heat from the shift of the pressure) {lean="none: the equation of Clausius and Clapeyron for a layer with a fixed amount"}
*The step.* One mole goes from the gas into the layer, and the amount $n$ on the solid is so large that it hardly changes. The layer sets the heat $q_\mathrm{st}$ free. Gas and layer are at rest with each other, so the equation of Clausius and Clapeyron holds along the line of constant $n$ (@der:ice-clausius-clapeyron):
$$ \left(\frac{\mathrm{d}p}{\mathrm{d}T}\right)_{n} = \frac{q_\mathrm{st}}{T\,\Delta V}. $$

*The volume.* The layer is thin, and the gas is wide. So $\Delta V$ is nearly the volume of the gas, $RT/p$. Then
$$ \left(\frac{\mathrm{d}\ln p}{\mathrm{d}(1/T)}\right)_{n} = -\frac{q_\mathrm{st}}{R}. $$ {#eq:sts-isosteric}

Draw $\ln p$ against $1/T$ for one fixed uptake. The slope of the line is $-q_\mathrm{st}/R$.
:::

The number $q_\mathrm{st}$ is the **isosteric heat of adsorption**, that is, the heat at "equal filling". We print it as a positive number, the heat that comes *out* when a mole sits down. No assumption about the seats is in it. They need not be alike, and Langmuir need not be right. It needs only that the layer is at rest and that the gas is nearly ideal.

::: example ex:sts-heat (The heat of butane on carbon)
*Question.* What is $q_\mathrm{st}$ at 4 mmol/g?

*Plan.* Two of the three points first, by hand. Then the line through all three.

*Work.* From 298 to 348 K:
$$ q_\mathrm{st} = R\,\frac{\ln(p_2/p_1)}{1/T_1 - 1/T_2} = \qty{8.314}{}\times\frac{\ln(\qty{0.317}{}/\qty{0.0505}{})}{1/298 - 1/348}\ \mathrm{J/mol} = \qty{31.7}{}\ \mathrm{kJ/mol}. $$
The line through all three points gives 31.6 kJ/mol. The same for other uptakes:

| Uptake, mmol/g | 3 | 4 | 5 | 6 | 7 | 8 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Heat, kJ/mol | 31.3 | 31.6 | 31.7 | 31.0 | 30.1 | 28.9 |

*Check.* The heat must be larger than the heat that butane gives when it becomes a liquid. That is 22.4 kJ/mol at its boiling point [@rossini1952]. It is.

*What it means.* A mole of butane likes the wall of the carbon more than it likes other butane, by about 9 kJ. This is the price that the edge pays back.
:::

::: figure fig:sts-slope {fig=p8-05-heat-from-a-slope width=1}
Five uptakes, five lines. The points of one line are the three temperatures. Nearly equal slopes mean nearly equal heats.
:::

At 2 mmol/g the same sum gives 25.6 kJ/mol, and we did not put it into the table. Why? It is lower than the others, and a story would be at hand. But the pressures for it are near 0.02 bar. There the makers of the open program speak of a measurement error [@pygaps2026]. An error of a few thousandths of a bar changes $\ln p$ a lot when $p$ itself is so small. *A point that we leave out must be named, together with the reason.* Here you have both.

## What the fall means {#sec:sts-fall}

From 5 mmol/g on the heat goes down, and at 8.5 mmol/g it is 27.9 kJ/mol (@fig:sts-heat-falls). What would the law of Langmuir say? All its seats are alike, so each guest brings the same heat. The curve would be level.

::: figure fig:sts-heat-falls {fig=p8-05-heat-falls-with-filling width=1}
The heat of butane on carbon against the uptake. Below it lies the line of plain condensing. The gap between the two is what the wall adds. The scale begins at 20.
:::

So here is a fourth witness against equal seats, and it did not use any fit. The best seats go first. The later guests find worse ones, and the gap to the liquid gets smaller. In the end, when the wall is far away, the heat should be that of the liquid. Then a molecule sits on its own kind. This is the first step to Chapter 6.

## Why is it always warm? {#sec:sts-always-warm}

The *sign* needs no measurement. A molecule in a gas has the whole space. On a seat it has one place. It has lost freedom, so the entropy of the gas goes down, $\Delta S < 0$. Yet it sits down by itself, so $\Delta G = \Delta H - T\,\Delta S$ is below zero. Then $\Delta H$ must be below zero too, and by more than $T\,\Delta S$ (@fig:sts-always-warm).

::: figure fig:sts-always-warm {fig=p8-05-why-always-warm width=1}
Order grows when a gas sits down. It still runs by itself, so heat must go out.
:::

This is why warm carbon holds less. Heat stands on the side of the products, and a system that is warmed goes the other way. It is also why a large bed of carbon can get hot when much gas comes in at once. People who run such beds watch the temperature for this reason (@exr:sts-canister).

The argument has a limit. It holds for a *gas* and a solid that stays as it is. From a *solution* a molecule can go to a surface and set water free there. Then the order may fall on the whole, and heat may even be taken up. For a solution you have to measure.

::: check chk:sts-heat
1. The pressures for one uptake are 0.10 bar at 300 K and 0.20 bar at 320 K. What is the heat?
2. For a second solid the pressure for one uptake grows by a factor of 10 over the same step. Is its heat larger or smaller?
3. The heat of a gas on a solid does not change from an empty to a full surface. Which assumption of Langmuir does this support? Does it prove the others?
:::
