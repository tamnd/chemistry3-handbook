---
title: Why a lodestone pulls
---

Some lumps of a black iron ore lift nails without being touched by a magnet first. They are called lodestones, and the first compasses were made of them [@wikipedialodestone2026]. The ore is magnetite, $\ce{Fe3O4}$, an inverse spinel. More than two thousand years after the first reports, one question was still open. Why does it pull *less* than its iron allows?

## Count the single electrons {#sec:pvk-count-spins}

One formula has three iron ions. Two are Fe³⁺ with five single electrons each, one is Fe²⁺ with four (@def:spn-high-low). Each single electron is a small magnet with the moment of one Bohr magneton, $\mu_\mathrm{B} = \qty{9.274e-24}{A.m^2}$.

If all of them pointed the same way, a formula would have $5+5+4 = 14$ magnetons. The measured pull of a large piece belongs to about 4. Ten are missing!

Where could they go? They could point in all directions, by chance. But then nothing would be left, or nearly nothing. The number 4 is too neat for chance.

Look at the places again. In magnetite 8 small and 16 large places of the cell are filled, and the small ones hold only Fe³⁺. Now make one assumption: *all moments on small places point one way, and all on large places point the other way* (@fig:pvk-arrows-of-magnetite).

::: figure fig:pvk-arrows-of-magnetite {fig=m2-13-arrows-of-magnetite width=1}
The moments of one formula unit of magnetite. The two Fe³⁺ sit on different kinds of places, and their moments cancel. What is left is the moment of Fe²⁺.
:::

::: example ex:pvk-moment (The moment of magnetite)
*The question.* Which moment does the assumption give, for a formula, for a cubic metre and for a kilogram?

*For a formula.* On the large places $5+4 = 9$, on the small one 5. So $9-5 = 4$ magnetons.

*For a cubic metre.* The cell has 8 formula units and the edge 839.58 pm [@cod9000926]:
$$ M = \frac{8\cdot4\cdot\qty{9.274e-24}{A.m^2}}{(\qty{8.3958e-10}{m})^3} = \qty{5.0e5}{A/m} . $$

*For a kilogram.* Divide by the density, 5197 kg/m³: 96.5 A m²/kg.

*Compare.* A paper on magnetite gives 92 A m²/kg for a large piece [@kerroum2020]. This is 3.8 magnetons for a formula. We computed 4 from a drawing of arrows.

*What it says.* The two Fe³⁺ have done nothing for the magnet. All that is left comes from Fe²⁺, one iron ion of three.
:::

If you know I2, you may wonder about the number 4. There a complex with four single electrons had 4.9 magnetons (@law:spn-spin-only). Both are right. The 4.9 is the length of a moment that turns freely. The 4 is the part of it along the common direction, and in a magnet only this part counts (@sec:spn-not-like-a-nail).

## A magnet with two sides {#sec:pvk-two-sides}

Louis Néel explained this in 1948, and he gave the thing a name [@wikipediaferrimagnetism2026].

::: definition def:pvk-ferrimagnet (Ferrimagnet) {lean="none: a definition, with nothing to prove"}
A solid shows **ferrimagnetism** if its moments form two groups that point against each other and are not equally strong. The difference is what one sees from outside.
:::

Compare the four kinds in @fig:pvk-magnets-of-four-kinds. In a piece of iron all moments point the same way. In manganese oxide, $\ce{MnO}$, two equal groups cancel at low temperature, and no nail is lifted, though each ion is a strong magnet. Magnetite stands between them. And above a certain temperature there is no order at all in any of them.

::: figure fig:pvk-magnets-of-four-kinds {fig=m2-13-magnets-of-four-kinds width=1}
Four rows of moments with their names. Only the first and the third row pull at a nail.
:::

Why do the two groups turn against each other? Two iron ions in an oxide do not touch. There is an oxide ion between them, and its electrons carry the message. Take an electron pair in a p orbital of oxygen. If the iron on the left takes a small share of the electron with spin up, the electron with spin down is left for the iron on the right. This works best if the link is straight, because then both reach for the same p orbital.

In magnetite the link from a small place over oxygen to a large place has 124°, and the link between two large places has 92°, close to a right angle. So the first message is the stronger one. Each large place has small places as its neighbours and turns against them. What the large places say to each other is weaker, and it does not count. You computed such angles in @sec:pvk-measured. Here one decides over a magnet.

## Heat, regions and lightning {#sec:pvk-heat-regions}

::: figure fig:pvk-cold-against-hot {fig=m2-13-cold-against-hot width=1}
A sketch of the magnetization of a ferrimagnet against the temperature. The two groups lose their order together, and at the Curie temperature the difference is zero.
:::

Heat shakes the moments. At the Curie temperature the order is gone, and the crystal no longer pulls. For magnetite this is 858 K or 585 °C [@wikipediacurietemperature2026]. You know such an end already: barium titanate loses its voltage at 120 °C (@sec:pvk-four-forms). The two stories have the same shape.

| Spinel | Ions | Curie temperature, K [@wikipediacurietemperature2026] |
| ----------- | ---------------- | -----: |
| $\ce{Fe3O4}$ | Fe²⁺, Fe³⁺ | 858 |
| $\ce{NiFe2O4}$ | Ni²⁺, Fe³⁺ | 858 |
| $\ce{CuFe2O4}$ | Cu²⁺, Fe³⁺ | 728 |
| $\ce{MgFe2O4}$ | Mg²⁺, Fe³⁺ | 713 |
| $\ce{MnFe2O4}$ | Mn²⁺, Fe³⁺ | 573 |

Then why does not every lump of magnetite lift a nail? A crystal is divided into regions, and in each one the moments point in another direction. From outside they cancel. A strong field makes the regions with the right direction grow. In magnetite the change can stay when the field is gone. What gave the lodestones their field? Probably lightning that hit the ground beside them [@wikipedialodestone2026].

And now one of the oldest questions has an answer with a place in it. The pull of a lodestone comes from this: spinel has *two kinds* of holes. If all iron sat in one kind, the two groups could be equal, and nobody would have made a compass from it.

::: check chk:why-a-lodestone-pulls
1. Zinc has no single electrons. In $\ce{ZnFe2O4}$ zinc sits on the small places. Which places hold moments, and why can this crystal not be a ferrimagnet like magnetite?
2. Nickel ferrite is inverse, and Ni²⁺ has two single electrons. How many magnetons are left for a formula?
3. Somebody draws all three arrows of magnetite in the same direction. Which number does he get, and which measurement says no?
:::
