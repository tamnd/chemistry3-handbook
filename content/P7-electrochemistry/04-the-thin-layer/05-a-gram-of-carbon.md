---
title: A gram of carbon
---

A layer has 20 µF for each square centimetre. That is little. The disc in the opening has fifty thousand times as much. There is only one way to get there, and it is surface.

## Surface in a spoon {#sec:lay-surface}

Heat wood, coconut shells or coal without air, and let steam or a chemical eat into the carbon that is left. You get a black powder full of holes, active carbon. One gram of a good one has 1000 m² of surface and more [@wikipediaactivatedcarbon2026]. Most of it lies in pores that are only a few times as wide as an ion (@fig:lay-carbon-inside).

::: figure fig:lay-carbon-inside {fig=p7-04-carbon-inside width=1}
A grain of carbon, a piece of its pores, and one pore with a width of 2 nm. Ions with their water are drawn as discs of 0.8 nm, to scale with the last pore. The electrons sit in the carbon walls.
:::

::: example ex:lay-carbon (Farads in a gram)
One gram of carbon has 1000 m², and its border holds 10 µF/cm². How large is its capacitance?

*Solution.* 1000 m² are $10^7$ cm². So $10^7 \times 10\ \text{µF} = \qty{100}{F}$.

*Compare.* Capacitors that are sold have about 100 F/g with an organic liquid and up to 160 F/g with a water one [@wikipediasupercapacitor2026].
:::

Why 10 and not 20? In a pore of 2 nm, no haze has room. In a part of the pores not even an ion has room. The walls are so thin that the carbon itself has few electrons to give. The number is a mean over all of this, and nobody can say it without a measurement. For the same reason twice the surface does not give twice the farads (@fig:lay-surface-counter). A pore that no ion can enter counts as surface when you measure it with a gas, and it holds no charge.

::: figure fig:lay-surface-counter {fig=p7-04-surface-counter width=1}
Farads for each gram against the surface of a gram, for 5, 10 and 20 µF/cm². The dot is the example. For comparison, a smooth cube with an edge of 1 cm has 6 cm². Computed.
:::

## Two plates, four layers of thought {#sec:lay-two-plates}

A capacitor needs two electrodes. So there are two carbons in it, with a thin porous paper between them that keeps them from touching. The liquid fills everything. Charge it, and one carbon loses electrons while the other one gains them. In front of the first, minus ions gather, and in front of the second, plus ions.

So where are the plates and what is the gap? There are two capacitors, one at each carbon. In each, one plate is the carbon and the other plate is a sheet of ions. The gap is a molecule of water or of another liquid. The liquid in the middle is only the wire between the two.

They stand in a row, and that has a price. Take one gram of carbon in all, half a gram at each side. Each side has 50 F. Two times 50 F in a row are 25 F. *From 100 F/g for the carbon, 25 F/g are left for the device.*

| | film of plastic | layer at carbon |
| --- | --- | --- |
| gap | 700 nm | about 0.5 nm |
| permittivity of the gap | 3.3 | about 6 |
| surface for one farad | 24,000 m² | 10 m² for one electrode |
| volume of the gap for one farad | 17 litres | 5 cubic millimetres |
| voltage that it bears | up to hundreds of volts | 1 to 3 V |

The table answers the opening. The layer wins a factor of a thousand with its gap. It wins again because its surface is folded into a powder and need not be rolled up from a film. In the last row it loses.

## Why the voltage has a limit {#sec:lay-voltage-limit}

A film breaks when a spark goes through it. A layer does not break. It starts to leak, because the voltage becomes large enough for a reaction. In water that begins at 1.23 V between the two electrodes, when water could turn into hydrogen and oxygen [@wagman1968]. The reaction is slow on carbon, so makers dare to go a bit further. An organic liquid without water gives 2.5 to 2.7 V [@wikipediasupercapacitor2026].

::: figure fig:lay-why-not-ten-volts {fig=p7-04-why-not-ten-volts width=1}
How far one cell can be charged before its liquid reacts, and how many cells in a row stand behind the 5.5 V on the disc. The numbers for the organic liquid come from [@wikipediasupercapacitor2026].
:::

Now read the disc again. It says 5.5 V. No single layer bears that. So there must be several cells in a row inside, two of them with an organic liquid or five with water. (Two times 2.7 is 5.4. Newer cells bear a bit more, as the one with 2.85 V at the end of this section.) The photograph does not tell which. And if there are two, then each cell has 2 F and not 1, because two in a row give half.

Above its limit such a cell does not fail with a flash. It makes gas in a closed case, and it gets warm. This is why the number on the case is a limit and not advice.

## What it is good for {#sec:lay-good-for}

A capacitor gives back its energy in another way than a cell. A cell keeps its voltage nearly to the end. A capacitor begins at its full voltage and falls in a straight line to zero. So its energy is the area of a triangle, $\frac12CU^2$, where $U$ is the voltage at the start (@fig:lay-energy-of-both).

::: figure fig:lay-energy-of-both {fig=p7-04-energy-of-both width=1}
The voltage while the same charge of 100 C runs out, for an ideal cell of 1.5 V and for an ideal capacitor that starts at 1.5 V. The areas are the energies, 150 J and 75 J. Computed.
:::

For one gram of carbon in all, with 25 F and 2.7 V, that is 91 J. One gram of zinc in a cell with copper gives 3.2 kJ, more than thirty times as much. But the capacitor has no reaction, so nothing wears out, and nothing is slow. A bus can fill it at each stop and brake with it again and again. The cell carries the energy, and the capacitor carries the hurry.

The hurry is also its danger. A cell of 3400 F and 2.85 V was measured with a small alternating current, and its resistance was about 0.14 thousandths of an ohm [@danzer2024]. By the law of Ohm a piece of metal across its poles could draw more than ten thousand amperes. Far smaller currents make a thick wire glow. The device stores 14 kJ at its full voltage, and it gives no sign that it is charged. So never join the poles of such a device with metal, and never open one.

**No lab at home.** You cannot do this chapter in the kitchen. The layer at a kitchen strip cannot be told from the reaction beside it, and a large capacitor can drive a dangerous current. The next page works with open data.

::: check chk:a-gram-of-carbon
1. The gap of a layer is a thousand times thinner than a film. Why is the voltage limit not a thousand times lower but only about a hundred times?
2. One electrode has 3 g of carbon and the other 1 g. The device is charged to 2.0 V. Which side gets more volts, and how many?
3. You charge a cell with water to 1.0 V and another with an organic liquid to 2.7 V. Both have 25 F. By what factor do their energies differ?
4. Why does a capacitor of this kind not wear out like a cell?
:::
