---
title: The lowest price
---

Pour salt into water and stir. It costs you nothing. Now get the salt out again. Somebody has to pay, and the bill does not depend on how clever the machine is.

## Unmixing is mixing backwards {#sec:mbr-unmixing}

::: figure fig:mbr-unmixing-backwards {fig=t2-12-unmixing-backwards width=1}
Two gases mix when the wall is taken away. To put each gas back into its own half, the same amount of work must be done from outside. The particles are drawn, not counted.
:::

When two gases mix, the Gibbs energy falls, by $RT\ln 2$ for one mole with equal parts. The fall is a gift. A clever machine could take it as work. Volume P3 did this with a U-tube and salt water.

Now run the film backwards (@fig:mbr-unmixing-backwards). The Gibbs energy must rise by the same amount, and at constant temperature and pressure something else has to do this work. If a machine could do it with less, you could couple it to the mixing. The two together would give work for ever from nothing. The second law says no.

::: theorem thm:mbr-minimum-work (The least work of a separation) {lean="none: it rests on the second law, which is no statement of mathematics"}
A mixture is split into parts at the constant temperature $T$ and the constant pressure $p$. The work that is needed is at least the rise of the Gibbs energy. For one mole of an ideal mixture that is split into its pure parts it is
$$ W_\mathrm{min} = RT\sum_i x_i\ln\frac{1}{x_i} . $$ {#eq:mbr-least-work}
:::

*Why this is so.* The Gibbs energy of the mixture is lower than the one of its pure parts by the amount of @sec:mix-g-of-mixing. The work at constant $T$ and $p$ is at least the change of $G$. It is equal only if nothing is lost on the way, and that takes for ever.

This is the **least work of a separation**. It asks only for the start and the end. It does not know the machine, and it does not know a price list.

::: figure fig:mbr-least-work-curve {fig=t2-12-least-work-curve width=1}
The least work for one mole of an ideal mixture of two substances at 25 °C, against the share of the first one. The upper curve is for pure products. The lower curve is for products with 95 percent.
:::

Look at the curve in @fig:mbr-least-work-curve. It is highest in the middle, where the mixture is most mixed. If the products may keep 5 percent of the other substance, the whole curve sinks by a good part. The last percent is dear.

::: example ex:mbr-least-work (What the column wastes)
The column of Chapter 8 has a feed with half benzene and half toluene, and its two products have 95 percent. It needs about 42 kJ of heat for one mole of feed. How far is this from the least?

*Pure products.* $RT\ln 2$ = 2.48 × 0.693 = 1.72 kJ.

*Products with 95 percent.* Each of them is still a mixture. What they would still cost is $2.48\times(0.95\ln\frac1{0.95} + 0.05\ln\frac1{0.05})$ = 0.49 kJ. So this separation costs at least $1.72 - 0.49$ = 1.23 kJ.

*The share.* $1.23/42$ = 0.029, or 2.9 percent.

*Is this fair?* Only in part. The 42 kJ are heat at about 110 °C, and most of them come out again as heat at 80 °C. Heat is worth less than work. Even so, the gap is large: the column takes 34 times the least.
:::

## The thinner, the dearer {#sec:mbr-thin-is-dear}

Often you want only one of the two substances, such as fresh water from the sea, or carbon dioxide from the gas of a chimney. Then ask for the price of one mole of *this* substance. Take the first drop from a store that is large, so that the store does not change. The chemical potential of an ideal substance in the mixture is lower than that of the pure one by $RT\ln(1/x)$. So the first mole costs
$$ W_\mathrm{min} = RT\ln\frac1x . $$ {#eq:mbr-first-drop}

::: figure fig:mbr-thin-things-cost-more {fig=t2-12-thin-things-cost-more width=1}
The least work for the first mole of a pure substance, against its share in the store, at 25 °C. The axis of the share goes in powers of ten, so the curve is a straight line.
:::

::: example ex:mbr-air (One gas from two stores)
Air had 425 parts of carbon dioxide in a million in 2025 [@noaaaggi2026]. The gas from a chimney of a coal power plant has about 12 percent [@lizhang2024]. What is the least work for a mole?

*From air.* $RT\ln(1/0.000425)$ = 2.48 × 7.76 = 19.2 kJ.

*From the chimney.* $RT\ln(1/0.12)$ = 2.48 × 2.12 = 5.3 kJ.

*And for a tonne?* A tonne has 22,700 mol. When half of the gas is taken out of the air, the store gets thinner, and the mean is 20.0 kJ for a mole. This is 126 kWh for a tonne.

*What does it say?* The air is 280 times thinner than the gas in the chimney. The least work is only 3.7 times as large. The logarithm is kind.
:::

But a machine does not only pay for the entropy. To get a mole of carbon dioxide from air, it must move 2350 mol of air. The fans have to work, and the walls have to be large. This cost does not go with a logarithm. It goes with $1/x$. So the least work is a floor, and it is no offer.

## The price of fresh water {#sec:mbr-sea-price}

For the sea the same formula has a more useful face. Press fresh water out of a large sea through a wall that only water can pass. You need the osmotic pressure $\Pi$ of the sea. To press the volume $V$ through takes the work $\Pi V$, and this is the least work, in other letters.

::: example ex:mbr-sea (A cubic metre from the sea)
The osmotic pressure of sea water is about 26 bar. Volume P3 found 25.6 bar from its freezing point (@ex:osm-sea). We use the round number.

*The first cubic metre.* $W_\mathrm{min} = \qty{2.6e6}{Pa}\times\qty{1}{m^3}$ = 2.6 MJ, or 0.72 kWh.

*When half of the water is taken.* The salt that stays behind makes the rest saltier. By @exr:osm-half-the-water the mean is $\ln 2/0.5$ = 1.39 times the first price: 1.00 kWh.

*Boiling.* A mole of water needs 40.65 kJ to boil away, so a cubic metre needs 627 kWh. That is 870 times the least work. A plant that boils water uses the heat of each steam again and again, and it still takes much more than a membrane.
:::

::: check chk:the-lowest-price
@fig:mbr-check-price shows four stores as dots on the line of the first drop.

1. Which store has the dearest mole, and which has the cheapest?
2. How much work does the first mole from store B take at least?
3. Store D has ten times the share of store C. How much cheaper is its mole, in kJ?
4. A seller has a new machine. It takes pure oxygen out of air, which has 21 percent, for 3 kJ of work for each mole. Can it be true?
:::

::: figure fig:mbr-check-price {fig=t2-12-check-price width=1}
For @chk:the-lowest-price. Four stores A to D with different shares, at 25 °C. The shares are invented.
:::
