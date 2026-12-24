---
title: The metal matters
---

Two wires hang in the same acid. Both have the same voltage against the same electrode. At one of them gas streams up. At the other you see nothing at all. The reaction is the same, the water is the same and so is the balance. What is different?

## One gas, many metals {#sec:btv-one-gas}

::: figure fig:btv-bubbles-on-two-metals {fig=p7-07-bubbles-on-two-metals width=1}
Platinum and lead at the same potential, 0.12 V below the balance of hydrogen, in the same acid. On platinum the current is about 8 mA for each square centimetre, on lead about a thousand million times less. Computed with the numbers of @sec:btv-ladder and 118 mV for a factor of ten.
:::

Let us first see what a difference in $j_0$ does to the voltage. Then we look at real metals.

::: example ex:btv-four-metals (The price of ten milliamperes)
How much overpotential do you need for 10 mA/cm² on four metals with the exchange currents 1, 0.1 and 0.001 mA/cm² and $10^{-9}$ mA/cm²? Take $\alpha = 0.5$ and 25 °C. The four are steps of a scale, not real metals.

*Count powers of ten.* From $j_0$ to 10 mA/cm² there are 1, 2, 4 and 10 of them. Each costs 118.3 mV.

*Result.* 0.118 V, 0.237 V, 0.473 V and 1.183 V.

*Second way.* The whole equation, with the way back, gives 118.8 mV for the first and the same numbers for the others. Only for the first does the way back count, and it changes less than 1 mV.
:::

::: figure fig:btv-same-gas-other-metal {fig=p7-07-same-gas-other-metal width=1}
Tafel lines with the same slope and three exchange currents. Read the figure along a horizontal line: for the same push the currents differ by powers of ten. Read it along a vertical line: for the same current the pushes differ by tenths of a volt. Computed.
:::

This is the sentence to take home from @fig:btv-same-gas-other-metal. *A power of ten in the exchange current costs only a tenth of a volt.* If you look at volts, the metals look alike. If you look at currents at one voltage, they differ by factors of thousands and millions.

## The ladder of exchange currents {#sec:btv-ladder}

::: figure fig:btv-ladder-of-exchange {fig=p7-07-ladder-of-exchange width=1}
Exchange current densities of hydrogen in sulfuric acid with 1 mol for each kilogram of water, on thirteen metals. The axis goes over ten powers of ten. Values of a public collection [@wikipediaexchange2026]. Measurements of other groups differ from these by up to a hundred times.
:::

| metal | $\lg j_0$, $j_0$ in A/cm² | metal | $\lg j_0$, $j_0$ in A/cm² |
| ------ | ------ | ------ | ------ |
| palladium | −3.0 | niobium | −6.8 |
| platinum | −3.1 | titanium | −8.2 |
| rhodium | −3.6 | cadmium | −10.8 |
| iridium | −3.7 | manganese | −10.9 |
| nickel | −5.2 | lead | −12.0 |
| gold | −5.4 | mercury | −12.3 |
| tungsten | −5.9 | | |

Table: The exchange current density of hydrogen in acid, from [@wikipediaexchange2026].

The table has one gas, one acid, and thirteen numbers. The top and the bottom are 9.3 powers of ten apart. In volts, with 118 mV for each power, this is 1.1 V.

How far can you trust it? We looked for a second source and found two warnings.

- *Different groups, different numbers.* A review of 2014 compares measurements on the same metals and finds that the rates can differ by two orders of magnitude [@quaino2014]. On the best metals, platinum, iridium and palladium, older values are too low, because the hydrogen could not get away or come up fast enough. These electrodes were faster than their experiment.
- *A long way back.* On metals such as lead, cadmium and mercury one can measure only at a large overpotential. The rest is a ruler over many powers of ten, and on lead and cadmium the slope even changes on the way [@quaino2014].

A test shows the size of the trouble. Another public table says that lead needs 0.88 V for 1 mA/cm² of hydrogen [@wikipediaoverpotential2026]. From $\lg j_0 = -12.0$ we compute $9.0\times0.1183 = 1.06$ V. The two do not agree. The 0.18 V between them are a factor of 37 in the current. Take the ladder for what it is: an order, and a rough height of each step.

## Why does the metal matter? {#sec:btv-why}

All three steps of hydrogen (@eq:btv-volmer to @eq:btv-recombination) have an H on the metal in the middle. So it matters how strongly the metal holds it.

- *Too weakly*, as on mercury or lead. Then H on the metal has a high energy. The first step has to go far uphill, and it is slow.
- *Too strongly*. Then the first step is easy, but the H atoms stay and take the places. The second step has to pull them off, and now that one is slow. For this side we have no metal to show. Slow metals such as tungsten were once the example, but they wear a skin of oxide during the measurement, and the skin by itself makes them slow [@quaino2014].
- *Between*. Neither step has far to climb. This is the region of platinum.

::: figure fig:btv-hydrogen-on-the-metal {fig=p7-07-hydrogen-on-the-metal width=1}
The energy on the way from H⁺ to H₂ at the balance of hydrogen, for three metals. The first and the last level are the same for all three. Only the level in the middle moves. A drawing with invented heights.
:::

This idea is old, and it has the name of Paul Sabatier: a good catalyst holds what it helps neither too weakly nor too strongly. Volume P13 uses it for whole families of catalysts. It is not the full story. The review that we use here warns that the energy of the H on the metal orders the metals only roughly, and that nickel, for example, should be better than it is if this energy were all [@quaino2014].

Note what the metal does *not* change. The first and the last level in @fig:btv-hydrogen-on-the-metal belong to H⁺ and H₂, and no metal can move them. So the balance is the same everywhere. That is why Volume P2 could print a table of potentials without asking for the speed.

## Why can a car battery wait? {#sec:btv-lead}

A slow electrode sounds like a bad thing. In the battery of a car, it is the reason that the thing exists.

The minus plate of a charged lead battery is lead, and it stands in sulfuric acid. In Volume P2 you worked out its potential: −0.36 V (@exr:ele-lead-battery). Hydrogen in acid has its balance at 0 V. So lead lies *below* hydrogen. The table of potentials says that the acid should attack the plate, that hydrogen should bubble up, and that the battery should use itself up.

It does, but so slowly that the car still starts after weeks.

::: figure fig:btv-why-lead-can-store {fig=p7-07-why-lead-can-store width=1}
Hydrogen at the potential of the lead plate, if the plate had the exchange current of lead, and if it had that of platinum. The vertical line is the potential of the plate. Computed with the table of @sec:btv-ladder and 118 mV for a factor of ten.
:::

::: example ex:btv-lead-waits (How fast does the plate lose its charge?)
The plate is at −0.356 V, so for hydrogen $\eta = \qty{-0.356}{V}$. How large is the current of the hydrogen?

*With the $j_0$ of lead.* $0.356/0.1183 = 3.0$ powers of ten above $10^{-12}$ A/cm², so $1.0\times10^{-9}$ A/cm².

*With the $j_0$ of platinum.* Three powers of ten above $10^{-3.1}$ A/cm²: 0.8 A/cm². Such a plate would dissolve itself in a short time, and the gas would leave through every gap.

*What does it mean for a year?* A year has $3.16\times10^7$ s. At $1.0\times10^{-9}$ A/cm² this is 0.03 C for each square centimetre of true surface. The plate of a battery is a sponge with a large true surface, so the real loss is much larger than this number suggests. We only learn from it that the two metals differ by almost a thousand million times.
:::

A review says it in one line: the lead battery only works because lead is such a bad catalyst for hydrogen [@quaino2014]. A lead battery still makes some hydrogen, most of all when it is charged too far. That is why the place where one is charged must have fresh air, and no flame. *This is something to know. It is not a thing to try.* We work with no lead battery in this volume.

## Two questions, two tables {#sec:btv-two-tables}

::: figure fig:btv-rate-or-ladder {fig=p7-07-rate-or-ladder width=1}
What the table of potentials says, and what the exchange current says. You need both to know what happens in a glass.
:::

The table of potentials says which way a reaction can go, and how much work you can get from it at best. It says nothing about the time. The exchange current says how quickly it goes, and nothing about the direction. Somebody who has only the first table expects gas on lead. Somebody who has only the second table does not know whether anything should happen.

::: check chk:the-metal-matters
1. Metal A needs 0.20 V for 1 mA/cm² and metal B needs 0.55 V. Both have a slope of 118 mV. By how many powers of ten do their exchange currents differ?
2. Use the levels in @fig:btv-hydrogen-on-the-metal. Why does a metal that holds H as strongly as possible make a bad electrode for hydrogen?
3. A table of standard potentials puts reaction X 0.5 V above reaction Y. Which one is faster?
4. A few grains of platinum fall on the lead plate of a battery. What happens, and why does so little platinum do it?
:::

We have used one equation for a car battery, a fuel cell and a bubble. It is time to measure something. For this you need two strips of metal, vinegar and five small resistors.
