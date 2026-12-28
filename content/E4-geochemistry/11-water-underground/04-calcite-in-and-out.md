---
title: Calcite In and Out
---

## Stone fell in a closed bottle {#sec:gwt-bottle}

Here is the bottle of Blackbird Creek spring, on the first day and after six months [@hem1985, Table 11].

| in mg/L | at the spring | six months later | gone |
|:--|--:|--:|--:|
| calcium | 93 | 22 | 71 |
| hydrogencarbonate | 556 | 297 | 259 |
| magnesium | 58 | 54 | 4 |
| sodium | 15 | 15 | 0 |
| chloride | 16 | 17 | −1 |
| pH | 7.54 | 8.40 | |

Table: One water, twice. The report says that calcium carbonate fell out in the bottle.

What happened? Many people would say: some water dried up, so there was no room for the stone. Look at the sodium and the chloride. If half of the water had gone, there would be 30 mg/L of sodium. There are 15. *No water left the bottle.* And still 71 of 93 mg of calcium became stone.

Something else must have left. Read the equation of Volume P2 to the left (@rxn:sto-cave):
$$ \ce{Ca^2+ + 2HCO3- -> CaCO3 + CO2 + H2O} . $$
The gas goes, and the stone has to follow. In a bottle it did so within six months. At the ledge of a brook the gas gets out much faster, because falling water has much surface.

::: figure fig:gwt-gas-leaves {fig=e4-11-the-gas-leaves-the-stone-stays width=1}
A drop in air so moist that nothing dries. Gas leaves it. The drop stays as large as it was, and calcite grows at its edge.
:::

::: figure fig:gwt-three-views {fig=e4-11-three-views-a-drop-builds width=1}
A drop at the tip of a hanging stone, three times: as you see it, as ions and a molecule that leaves, and as an equation.
:::

## Four pressures, four waters {#sec:gwt-third-root}

How much calcite can a water hold? It depends on the gas that is in balance with it. @der:sto-calcite-co2 has the computation. Here are its results for four places.

::: example ex:gwt-four-waters (Four waters full of calcite)
Pure water stands on calcite at 25 °C, under four pressures of carbon dioxide. What does it hold?

| where such air is found | pressure, bar | calcium, mg/L | calcite, mg/L | pH |
|:--|--:|--:|--:|--:|
| open air | $4.2 \times 10^{-4}$ | 19.6 | 49 | 8.18 |
| a soil | 0.010 | 56 | 139 | 7.26 |
| a richer soil | 0.030 | 80 | 201 | 6.95 |
| the richest that is common | 0.10 | 120 | 299 | 6.60 |

Table: Computed with concentrations in the place of activities. Real waters hold 10 to 20 percent more (@sec:sto-six).

*What it means.* All four waters have the index zero. They are full, each in its own air. The gas decides what "full" is.
:::

Now to your letter. A hundred times the pressure of the open air is 0.042 bar. There the water holds 224 mg of calcite in a litre, and in the open air 49. That is 4.6 times as much, so B was right.

Why so little? Each step of the reaction makes one $\ce{Ca^2+}$ and two $\ce{HCO3-}$. When the water gets fuller, *both* get in the way of the next step. For the gas alone to balance that, it has to grow as the third power. Written out, with $P$ for the pressure of the gas,
$$ [\ce{Ca^2+}] = \sqrt[3]{\frac{K\,P}{4}} , \qquad \text{in mg/L about } 258\,\sqrt[3]{P/\qty{1}{bar}} . $$ {#eq:gwt-calcite-with-gas}
This is @eq:sto-cube again. It holds for water that has met calcite and the gas and nothing else.

::: figure fig:gwt-calcite-gas {fig=e4-11-calcite-against-gas width=1 interactive=calcite-against-gas}
Calcium in water that is full of calcite, against the pressure of carbon dioxide. The curve is steep at first and flat later. The dots are the four waters of @ex:gwt-four-waters.
:::

The curve gives the index a second meaning. Keep the gas fixed and look only at the calcium. The ion product goes with its third power too. So a water with twice the calcium that its gas allows has the index $3 \times \log 2 = 0.9$, and
$$ \mathrm{SI} = 3 \log \frac{[\ce{Ca^2+}]}{[\ce{Ca^2+}]_\text{full}} . $$ {#eq:gwt-si-cube}
An index of +1 sounds like ten times too much. In calcium it is 2.2 times too much.

## First the gas, then the stone {#sec:gwt-first-gas}

Follow the water of the third line, from 0.030 bar, out of the hill. It meets the open air. Two things have to happen, and one of them is quicker.

::: example ex:gwt-curtain (What a litre leaves at the ledge)
*The gas.* Suppose that no stone falls yet. Calcium and hydrogencarbonate stay as they are, and the gas goes from 0.030 bar down to $4.2 \times 10^{-4}$. Each time its pressure falls to a tenth, the pH climbs by nearly one unit, and by @eq:gwt-si-short so does the index. The pressure falls to 1/71, and the logarithm of 71 is 1.85. The full computation gives pH 8.78 and an index of +1.81.

*The stone.* Now calcite falls until the index is zero again. The water that left the hill with 80.3 mg/L of calcium ends with 19.6. The difference is 60.8 mg of calcium, or 152 mg of calcite from each litre.

*A curtain.* One square metre of curtain, 1 cm thick, is 27 kg of stone. That is all the calcite of 180,000 litres. A brook with one litre in each second brings so much in two days.

*Check.* Curtains do not grow by a centimetre in two days. Most of the stone does not fall at the ledge. It falls further down, or it does not fall at all before the brook meets a river.
:::

So between the door and the ledge the water is far too full, and clear. That is what the gas has done.

Can you see this in real springs? The sheets do not name the gas, but you can compute it from the hydrogencarbonate and the pH.

| spring | rock | gas in the water, bar | times the open air | index of calcite |
|:--|:--|--:|--:|--:|
| Big Spring, Alabama | limestone | 0.0042 | 10 | −0.18 |
| Blackbird Creek, California | not named | 0.012 | 28 | +0.42 |
| the same water after six months | a bottle | 0.0011 | 2.5 | +0.67 |
| Blue Springs, Arizona | limestone | 0.24 | 580 | +0.10 |

Table: Computed from the analyses in [@hem1985], with activities and pairs. The bottle is taken as 25 °C warm. The pH of Blue Springs was measured in a laboratory, so the spring itself may have had more gas and a lower index.

All of them hold more gas than the air, so all of them must lose it outside. Blue Springs drop so much stone that it covers the bed of the river below them [@hem1985]. The bottle still has +0.67 after half a year: even calcite takes its time.

Such stone is called *travertine*. It grows where water splashes, because there the gas gets out most easily [@wikipediatravertine2026]. Plants in the brook help, since they take carbon dioxide too.

## How a cave is made {#sec:gwt-cave}

::: figure fig:gwt-cave {fig=e4-11-a-cave-in-four-steps width=1}
Four steps. Rain takes up gas in the soil. The water widens a crack. The crack becomes a cave, and the water table sinks. Air comes in, and now the same kind of water builds.
:::

The same water digs and builds. What changes is the air. While the crack is full of water, the gas has no way out, and hungry water eats its walls. When the valley outside gets deeper, the water table sinks, and the cave falls dry. Air streams in with little carbon dioxide. From then on each drop that comes through the roof loses gas and leaves stone.

*Pictures are enough here.* In a hollow in the ground this gas can gather until the air there is a danger to life. Volume E5 explains it.

Yet something is odd. A crack is long and thin. Water that enters it hungry should be full after the first metres, and then it could do nothing more. How can a cave grow deep inside a mountain?

## Two full waters {#sec:gwt-mixing}

One answer is the bent curve (@sec:sto-mixing). Take two waters from two cracks, both full of calcite. Water A has been in balance with 0.0030 bar and holds 93 mg of calcite in a litre. Water B has been in balance with 0.10 bar and holds 299 mg. They meet, one litre of each.

::: figure fig:gwt-mix {fig=e4-11-two-full-waters-mix width=1 interactive=two-full-waters-mix}
Calcium against the free carbon dioxide in the water. Every full water lies on the curve. All mixtures of A and B lie on the straight line between them, under the curve. A mixture dissolves calcite and moves along the short arrow until it is on the curve again.
:::

The mixture has 196 mg/L, the mean. With the gas that it has, it could hold 240. So its index is $3 \log (196/240) = -0.26$: it is hungry. Each litre takes 29 mg more out of the wall. It does not reach 240, because the new stone uses up gas.

Two waters that have done their work start again where their cracks meet. There, deep in the rock, the hall can grow. Go through the shares step by step in @fig:gwt-mix. A small part of B wakes up a large part of A better than the other way round.

::: check chk:gwt-dissolve-or-build
@fig:gwt-check-dissolve names four places in a hill of limestone. For each one say whether calcite dissolves, builds up, or stays as it is, and what moves the index.
:::

::: figure fig:gwt-check-dissolve {fig=e4-11-check-dissolve-or-build width=1}
For the check above. Four places in one hill.
:::
