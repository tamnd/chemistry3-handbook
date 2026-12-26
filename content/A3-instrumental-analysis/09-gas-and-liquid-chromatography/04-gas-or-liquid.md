---
title: Gas or Liquid?
---

What shall carry the guests through the tube? There are two great families, and one question parts them: *can it fly?*

## Who can fly {#sec:clm-who-flies}

In **gas chromatography** a gas carries the sample. The substance itself must be a gas in the tube, at least for the moments between its stops. In **liquid chromatography** a liquid carries it, and for that it only has to dissolve.

::: figure fig:clm-who-can-fly {fig=a3-09-who-can-fly width=1}
Twelve everyday substances, sorted by the question whether they can fly.
:::

Look at the scents in @fig:clm-who-can-fly. Limonene from the peel of an orange boils at about 178 °C, the scent of bananas at 142 °C and citral, the scent of lemons, at 229 °C [@pubchem2026]. You can smell them in a kitchen, so some of their molecules fly already at room temperature. In a hot oven all of them do.

Sugar cannot fly. Heat it, and it breaks up into brown caramel before it boils. Table salt boils only at 1465 °C [@pubchem2026]. Both of them dissolve in water at once, so a liquid can carry them.

And caffeine? It stands on the border. It goes from the solid into the gas at about 178 °C without falling apart [@pubchem2026], so either way is open. Your nose does not get much from it, and the tea is a watery liquid already. That speaks for the liquid.

What does the filling do in a gas? It holds on to a guest as a liquid does to a dissolved gas. The guest sits in it for a while, and flies on when the heat shakes it loose. So the *temperature* decides who sits how long. That is why the column of a gas instrument lives in an oven.

## The instrument with an oven {#sec:clm-gas-instrument}

::: figure fig:clm-gas-instrument {fig=a3-09-gas-instrument width=1}
An instrument for gas chromatography in its five boxes. The thin tube is wound up in an oven.
:::

The tube in @fig:clm-gas-instrument has no powder in it. It is an open hair of glass, 0.1 to 0.32 millimetres wide inside and 5 to 60 metres long, with a thin film on its wall that does the holding [@wikipediagaschromatography2026]. The gas has the open road in the middle. So the pressure stays small, although the way is as long as a swimming pool.

The gas is helium, nitrogen or hydrogen. Hydrogen is an extremely flammable gas [@pubchem2026], and with air in a closed oven it can explode. So such an instrument stands in a laboratory where trained people work with it, and it watches its own leaks.

::: figure fig:clm-oven {fig=a3-09-warm-the-oven width=1}
The same mixture in an oven at one temperature, and in an oven that gets warmer during the run, a model.
:::

What if a mixture has both light and heavy guests? At one temperature the light ones rush through together, and the heavy ones take an hour and come out flat. The trick in @fig:clm-oven is to begin cool and get warmer. The light ones are parted while it is cool. Later the heat shakes the heavy ones loose, one after the other. All peaks become narrow, and the run is short.

There is a price. Between two runs the oven must cool down. And the plate number of @eq:clm-plates has no meaning for such a run, because the times are no longer made by one steady game of go and stop.

## The instrument with a pump {#sec:clm-liquid-instrument}

::: figure fig:clm-liquid-instrument {fig=a3-09-liquid-instrument width=1}
An instrument for liquid chromatography in its five boxes. The pump stands in front, because the powder is fine.
:::

Here the tube is short, 30 to 250 millimetres, and full of fine powder [@wikipediahplc2026]. In most of these columns the grains are silica that has been given a coat of long chains of carbon. So the wall of OH groups from Chapter 8 is hidden under something like a layer of oil. The game is turned round: what likes water runs ahead, and what likes oil sits. Sugar comes out near $t_0$. Caffeine, with its rings, stays for a while.

A mixture of water and methanol is a common eluent. Methanol is toxic when it is swallowed, breathed in or on the skin, and it burns [@pubchem2026]. The pump is no friend, either. A liquid under high pressure can go through the skin into the body [@wikipediainjectioninjury2026], so nobody feels for a leak with a finger. This is the second reason why such an instrument belongs to trained people in a laboratory.

::: figure fig:clm-gradient {fig=a3-09-change-the-mix width=1}
The same mixture with one eluent, and with an eluent that gets richer in methanol from minute to minute, a model.
:::

Can a pump do what the oven did? Yes, as @fig:clm-gradient shows. It begins with much water and adds more and more methanol. Each guest sits until the liquid becomes good company for it, and then it leaves. A changing mixture is for the liquid what a warmer oven is for the gas.

## Who sees them come? {#sec:clm-detectors}

At the end of the tube somebody has to notice that something has arrived. The detectors differ, and *each of them is blind to something*.

::: figure fig:clm-detectors {fig=a3-09-detectors-of-columns width=1}
Three detectors at the end of a column: what each of them sees, and what it does not see.
:::

*A flame.* A tiny flame of hydrogen burns at the end of the gas column. A compound of carbon that burns in it makes a few ions, and a ring above the flame collects their charge (@fig:clm-flame). The current is roughly proportional to the number of carbon atoms that are still able to burn. Water, carbon monoxide and carbon dioxide are not seen [@wikipediaflameionization2026].

::: figure fig:clm-flame {fig=a3-09-flame-counts-carbon width=1}
A flame as a counter of carbon. Six atoms of carbon in a second make about twice the current of three.
:::

*Light.* Behind a liquid column a lamp of ultraviolet light shines through the stream, and @law:bee-beer-lambert does the rest. Caffeine takes up light at 275 nm, and sugar does not take it up. So a cup of sweet tea shows no peak for its sugar, although there is far more of it. The answer to our first question, where all the others are, begins here: *many of them came by, and the lamp did not see them.*

*A mass spectrometer.* It breaks each guest into pieces and weighs them. It knows more than a time, and Chapter 10 is about it.

::: figure fig:clm-check-gas {fig=a3-09-check-gas-or-liquid width=1}
Four jobs for @chk:clm-gas.
:::

::: check chk:clm-gas
1. For each job in @fig:clm-check-gas choose gas or liquid, and give one reason.
2. Two substances of the same mass go into a flame detector. One is a compound of carbon and hydrogen, the other one has much oxygen in it. Which one gives the larger signal, and what does that mean for your numbers?
3. Why does a warmer oven bring a peak forward, although the gas does not run faster?
4. A sample shows no peak with ultraviolet light. Write one honest sentence.
:::
