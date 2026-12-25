---
title: Two hosts, one guest
---

In a lead battery both sides turn into something new. In a lithium-ion cell nothing turns into anything. A lithium leaves one solid and moves into another, and the electron goes round outside. Volume E1 follows the two travellers with a slider (@fig:led-commuting-ions). Here we ask a new question: what decides the *voltage* of such a cell, and why do some cells hold it while others let it fall?

## The voltage of a full house {#sec:pwr-host-voltage}

The solid that takes the guests in is a [host]{.idx}. Graphite is one: between two sheets of carbon there is room for lithium (@fig:pwr-lithium-between-sheets).

::: figure fig:pwr-lithium-between-sheets {fig=p7-13-lithium-between-sheets width=1 interactive=lithium-between-sheets}
Lithium between two sheets of graphite, full: one lithium for each six carbon atoms. Left: from the side. Right: from above. The lithium lies over the middles of the rings, and each one keeps away from its neighbours.
:::

Let a piece of lithium metal be the other electrode. Then the cell compares two homes for the same atom, metal and host. Say that a share $x$ of the rooms in the host is taken.

::: derivation der:pwr-host-voltage (The voltage of a host) {lean="none: equal potentials at rest with the regular-solution model of Volume P3"}
*One lithium moves* from the metal into the host, and one electron goes round. At rest the price of the atom in the two homes is balanced by the volts:
$$ FE = \mu_\mathrm{metal} - \mu_\mathrm{host}(x). $$ {#eq:pwr-host-price}

*A room is taken or free.* So we have a mixture of guests and empty rooms, and we can use the model of @sec:mix-regular. The slope of its $G$ is the price of one more guest (@eq:mix-first-slope):
$$ \mu_\mathrm{host} = \mu^* + RT\ln\frac{x}{1-x} + \Omega\,(1 - 2x). $$

*Put it in,* and call the constant part $E^*$:
$$ E = E^* - \frac{RT}{F}\ln\frac{x}{1-x} - \frac{\Omega}{F}\,(1 - 2x). $$ {#eq:pwr-host-voltage}
:::

You know the first part of @eq:pwr-host-voltage. It is a Nernst equation for rooms, and a fuller house has a lower voltage. The second part has the taste of the guests in it, and its sign decides everything (@fig:pwr-guests-that-meet):

- $\Omega = 0$: guests do not care about each other. From 20 to 80 percent full the voltage falls by 71 mV.
- $\Omega < 0$: guests keep apart. Each new one is less welcome, and the voltage falls faster.
- $\Omega > 2RT$, that is 5.0 kJ/mol at 25 °C: guests like to sit together. Then the curve has a hump, and the house parts into full rooms and empty rooms (@der:mix-parting).

::: figure fig:pwr-guests-that-meet {fig=p7-13-guests-that-meet width=1}
The same host with three kinds of guests. Above: how they sit when the house is half full. Below: the voltage from @eq:pwr-host-voltage. In the third picture the dashed hump is not seen: the house parts into two regions, and the line is flat. Computed.
:::

## Flat or sloping {#sec:pwr-flat-or-sloping}

Think about the third case. Part of each grain is full, and part is empty. When more lithium comes, the full part grows. But neither part *changes*, so the price of a guest does not change either. It is ice in water again: as long as both are there, the temperature stands still (@der:ice-equal-potential). Two solids side by side give a flat voltage.

A laboratory in Norway measured three hosts against lithium metal, so slowly that one filling took about two days [@flores2026]. @fig:pwr-flat-or-sloping has the three curves.

::: figure fig:pwr-flat-or-sloping {fig=p7-13-flat-or-sloping width=1}
Three hosts, filled slowly at room temperature. Above: iron phosphate, $\ce{LiFePO4}$, flat. An oxide of nickel, manganese and cobalt (NMC), sloping. Below: graphite, with small steps, close to lithium metal. The share is counted from the charge of the run, not from all rooms. Data: Flores and others, 2026, CC BY 4.0 [@flores2026]; the third cycle, thinned out by us.
:::

*Iron phosphate* moves by 14 mV between 5 and 90 percent. Two solids stand side by side in it, one with lithium and one without.

*The oxide* falls by 0.33 V between 20 and 80 percent. That is nearly five times the fall for guests that do not care. In our model $\Omega$ would be about −21 kJ/mol. Take the number as a picture only. The oxide also changes its own electrons while it fills, and the model knows nothing of that.

*Graphite* does both. It has flat parts with small steps between them. At each step it changes from one order of full and empty sheets to the next.

Is flat better? A lamp or a motor likes a flat voltage. But try to find out how full the cell is. A voltmeter sees nothing between 20 and 80 percent, and the electronics must count the charge [@wikipedialfp2026]. The sloping cell tells you its state by itself.

## One cell, two curves {#sec:pwr-two-curves}

No cell in a telephone has lithium metal in it. It has two hosts, and its voltage is the difference between the two curves. When one host fills, the other one empties.

::: example ex:pwr-two-hosts (The voltage of a cell from two half cells)
What voltage do the oxide and the graphite of @fig:pwr-flat-or-sloping give together?

*Half full.* The oxide has 3.805 V against lithium, and the graphite 0.100 V. The lithium of the ruler cancels: $3.805 - 0.100 = \qty{3.70}{V}$.

*Nearly charged.* The graphite is 90 percent full with 0.061 V, and the oxide is only 10 percent full with 4.149 V: together 4.09 V.

*Nearly empty.* Now the graphite has 0.190 V and the oxide 3.649 V: together 3.46 V.

*With iron phosphate* at half: $3.40 - 0.10 = \qty{3.3}{V}$, almost everywhere.
:::

These are the numbers that you find on batteries: 3.7 V on the one kind and 3.2 or 3.3 V on the other.

::: figure fig:pwr-one-cell-two-curves {fig=p7-13-one-cell-two-curves width=1}
The voltage of a cell is the distance between two curves. Above: the oxide, read from right to left, because it empties while the graphite fills. Below: graphite. The arrows are the voltages of @ex:pwr-two-hosts. Data as in @fig:pwr-flat-or-sloping.
:::

A maker must also decide how much of each host goes in. @fig:pwr-one-cell-two-curves assumes that both are full at the same time. If the graphite has too few rooms, the last lithium finds none. If it has too many, you carry carbon for nothing.

## Why no metal? {#sec:pwr-no-metal}

Now to the hotel question. Lithium metal holds ten times the charge of graphite for each gram. It would even add 0.1 V. Why carry carbon?

A host has fixed rooms. A metal has none, so each new atom lands where the current brings it. A small tip is nearer to the other side, and it gets more than its neighbours (@fig:pwr-why-no-lithium-metal). So it grows, and then it gets even more. After many charges there are needles, and a needle can pass the wall. Then the two sides touch, and all the energy becomes heat in one place. This is a short circuit inside the cell, and the carbon host was the way out [@nobelchemistry2019background].

::: figure fig:pwr-why-no-lithium-metal {fig=p7-13-why-no-lithium-metal width=1}
Left: lithium that lands as a metal. A tip gets more than the flat part, and it grows toward the wall. Right: a host. Each guest gets a room, and the outside stays as it was. A sketch.
:::

So graphite buys safety with weight. But look how thin the cushion is. Full graphite lies only about 0.1 V above lithium metal. Charge the cell quickly, and the losses of @law:pwr-three-losses come in: the step into the graphite can eat 0.1 V by itself. Then the metal is the easier home, and it forms on top of the carbon. In the cold each step is slower, and the cushion is gone at a smaller current. This is why a telephone in the frost must not be charged [@usfabattery2026], and why a car slows its charging when the battery is nearly full.

The electronics of a pack know these numbers. This is one more reason to leave cells to them: nobody charges a bare lithium cell at home, and nobody opens one (@pit:led-never-open).

::: check chk:two-hosts-one-guest
1. A host has guests that like to sit together. Is its voltage flat or sloping? Give the reason in one sentence.
2. An iron phosphate cell shows 3.3 V. How full is it?
3. Use the numbers of @ex:pwr-two-hosts. What voltage does a cell of NMC and iron phosphate have, both half full? Would you buy it?
4. Why does the voltage of the oxide fall when lithium goes *in*, and the voltage of the cell fall when lithium goes *out* of the graphite?
:::
