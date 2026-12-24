---
title: Maps and Freedom
---

Three laboratories far apart cool a sealed glass vessel with pure water until ice, water and steam are in it together. None of them sets the temperature. All three find 273.16 K. They cannot find anything else. Why has the vessel no choice?

## The map of water {#sec:ice-map}

Put all the borders of water into one picture with $T$ and $p$ (@fig:ice-map). The pressure goes over many powers of ten, so its axis is logarithmic.

::: figure fig:ice-map {fig=p3-09-phase-map-freedom width=1 interactive=p3-phase-map}
The phase diagram of water. In a field one phase is lowest, on a line two are equal, and at the corner all three. In the moving figure you push the point and see how many of the two numbers are still yours. Data: [@nistvapour2026; @iapwsmelting2011].
:::

Read it in three steps.

- **A field** belongs to one phase. You may change $T$ and $p$ a little, both as you like, and the phase stays.
- **A line** belongs to two phases. If you change $T$ and want to keep both, $p$ has to follow.
- **A corner** belongs to three phases. You can change nothing.

::: definition def:ice-triple-point (Triple point)
The **triple point** of a pure substance is the one pair of temperature and pressure at which solid, liquid and vapour stay side by side in balance. The name is also used for the corner of any other three phases of one substance.
:::

For water it lies at 273.16 K and 611.657 Pa, or 0.0061 bar [@iapwsmelting2011]. @fig:ice-cell has a vessel for it. That is not the 0 °C of the ice in your kitchen, which is 273.15 K. There a full atmosphere presses on the ice, and the melting line leans to the left. The pressure moves the point by 0.0075 K. The rest of the 0.01 K comes from a little air in the water, and Chapter 11 has the reason.

::: figure fig:ice-cell {fig=p3-09-fixed-point width=0.85}
A triple point cell. Pure water, its vapour and a coat of ice stand together in a sealed glass. A thermometer goes into the tube in the middle. It stands at 273.16 K for as long as all three are there.
:::

This makes the corner a tool. A melting point needs a known pressure. The triple point needs nothing: it sets its pressure itself. So thermometers are tested in such a cell. Until 2019 the kelvin itself was defined by it [@sibrochure2019].

The line of vapour ends too, at the critical point, 647.10 K and 220.6 bar. The line between ice and water has no such end that anybody has found. A liquid can turn into a gas without a jump, for both have no order. A crystal has an order and a liquid has none, and there is nothing half way between the two.

## Three maps {#sec:ice-three-maps}

The same picture for carbon dioxide has one surprise, and it is a number. Its triple point lies at 216.58 K and 5.185 bar [@nistphase2026]. The air presses with only 1 bar. So at our pressure no temperature exists at which liquid carbon dioxide is the lowest phase. A block of dry ice goes from solid to gas, at −78.4 °C, and leaves no puddle (@fig:ice-dry-ice). That is called *sublimation*, and @eq:ice-clapeyron holds for its line too. Dry ice comes into some homes with parcels of frozen food. Its cold hurts the skin, and its gas takes the place of the air in a small room or a car. In a closed vessel that is not made for it, the pressure climbs until the vessel bursts. Section 6.4 of F2 has more on this.

Frost goes from solid to gas too, on a cold and dry winter day. The vapour of water in that air has less than 0.0061 bar, so the frost cannot turn into a liquid first.

::: figure fig:ice-dry-ice {fig=p3-09-dry-ice width=1}
The corner of carbon dioxide lies above the pressure of the air. At 1 bar you go from solid to gas. In a closed steel bottle the pressure is higher, and there the carbon dioxide is liquid. Data: [@nistvapour2026; @nistphase2026].
:::

@fig:ice-three-maps puts water, carbon dioxide and sulfur on one scale. Look at the lines of melting. All of them are nearly upright, since the volumes change little. Only that of water leans to the left. The vapour lines of water and of carbon dioxide bend in the same way, for @eq:ice-cc draws both. Sulfur has such a line too, but its vapour is so thin that the line lies far under the lower edge of the picture.

::: figure fig:ice-three-maps {fig=p3-09-three-maps-one-scale width=1}
Three substances on one scale. Solid lines are measured, and thin ones are computed from a slope. The pressure of 1 bar is dashed. It meets a liquid for water and for sulfur, and none for carbon dioxide. Data: [@nistvapour2026; @nistphase2026; @findlay1904].
:::

Sulfur has *two* crystals. Up to 95.5 °C the rhombic one is lowest, above it the monoclinic one, and this melts at 120 °C (Findlay's values; newer tables differ a little). So sulfur has four phases and more than one triple point. @fig:ice-sulfur is its map near the corner.

::: figure fig:ice-sulfur {fig=p3-09-sulfur-four-corners width=1}
Sulfur between 80 and 180 °C. Monoclinic sulfur has a small country with three corners. The highest one, at 151 °C and 1288 atm, was foreseen before anybody had seen it. The open circle is a hidden corner: there rhombic sulfur melts, if it is heated so fast that it does not change before. Data: [@findlay1904, pages 34 to 40].
:::

## Count the freedoms {#sec:ice-freedom}

In Chapter 1 you needed two numbers to fix the state of a pure gas, and you were promised a count for everything else. Here it is. J. Willard Gibbs found it in the years 1875 to 1878 [@gibbs1906; @findlay1904].

A *component* is a substance whose amount you can choose for yourself. Water has one component, salt water has two. The number of components is $C$ and the number of phases is $P$. A *freedom* is a condition that you may change without losing a phase: the temperature, the pressure, or the composition of a phase. The number of freedoms is $\mathcal{F}$.

::: derivation der:ice-phase-rule (The phase rule)
*Step 1. Count what can change.* All phases have the same $T$ and the same $p$, for there is balance of heat and of push. These are 2 unknowns. In each phase the composition is given by mole fractions. There are $C$ of them, but they add up to 1, so $C - 1$ are free. For $P$ phases this gives
$$ \text{unknowns} = 2 + P(C - 1). $$

*Step 2. Count the conditions.* The potential of one component must be the same in all phases:
$$ \mu_1 = \mu_2 = \dots = \mu_P. $$
These are $P - 1$ signs of equality. There is such a chain for each component, so
$$ \text{conditions} = C(P - 1). $$

*Step 3. Take the second from the first.* Each condition uses up one unknown. What is left is free:
$$ \mathcal{F} = 2 + PC - P - CP + C, $$
$$ \boxed{\mathcal{F} = C - P + 2} $$ {#eq:ice-phase-rule}

*But wait.* Not each component is in each phase. There is no salt in steam. Then one mole fraction of the steam is missing in step 1, and one sign of equality is missing in step 2. Both counts go down by one, and the result stays.

*Two checks.* Pure water, one phase: $1 - 1 + 2 = 2$, and that is a field. Three phases: $1 - 3 + 2 = 0$, and that is a corner.
:::

::: lean der:ice-phase-rule
**A computer checked this.** Lean checked the count for any number of components and phases. It looked at small steps of all unknowns, and took each condition as a linear one, as it is for a small step. One assumption stands in the text in few words: each condition uses up one unknown, so no condition follows from the others. Without this assumption there can be more freedoms than @eq:ice-phase-rule says, and never fewer. With it there are never more than $C + 2$ phases. Lean took each component to be in each phase.
:::

This is the **phase rule**. It answers the question of the three laboratories. With one component and three phases there is nothing left to choose. It also forbids something. $\mathcal{F}$ cannot be negative, so *four* phases of a pure substance never stand side by side in balance. Sulfur has four phases, and no corner of its map has all of them.

@fig:ice-count makes the count for more than one component too. Salt water in an open cup has three freedoms: its temperature, its pressure and its strength. As soon as ice floats in it there are two. If you say the pressure and the strength, the temperature is no longer yours. This is the line that Chapter 11 follows on a winter road.

::: figure fig:ice-count {fig=p3-09-count-freedoms width=1}
The count for six kinds of systems. Each circle is one unknown. A crossed circle is used up by one condition, and the full ones are left. They are the freedoms.
:::

What is not a freedom? The *amounts*. Ten grams of ice in a litre of water and a kilogram of ice in a glass of water have the same temperature. The rule does not know how much there is. It counts only quantities of the kind that do not grow with the size.

Count the components with care when the substances react. In a lime kiln there are $\ce{CaCO3}$, $\ce{CaO}$ and $\ce{CO2}$, three substances. But one reaction ties them together, $\ce{CaCO3 <=> CaO + CO2}$, so that you can choose only two amounts. $C = 2$. The three phases are two solids and a gas, and $\mathcal{F} = 2 - 3 + 2 = 1$. For each temperature there is one pressure of $\ce{CO2}$, as for a boiling liquid.

## More ice than one {#sec:ice-high-ice}

What happens to ice if you go on pressing? The melting line leans to the left until 251.165 K and 208.6 MPa. There a second kind of ice begins, ice III, with a new corner. From there on the melting line leans to the *right*, since the new ices are denser than water. At 632 MPa it is back at 0 °C, and there ice VI begins. @fig:ice-high goes up to 1000 MPa, where this ice melts at 27 °C. At 2216 MPa it melts at 81.9 °C [@iapwsmelting2011]. This is ice that would burn your hand.

::: figure fig:ice-high {fig=p3-09-high-ice width=1}
The melting line of water up to 1 GPa, in the numbers of the international release. Each dot is a triple point with two kinds of ice and water. Each kind of ice has its own formula for its part of the line. Data: [@iapwsmelting2011].
:::

::: check chk:ice-freedom
@fig:ice-check-freedom has the map of an invented pure substance with four marked places, A, B, C and D.

1. Which phases are there at each place?
2. How many freedoms has each?
3. You stand at D and warm the substance at constant pressure. Which phases do you meet, in this order?
4. A student draws a map of a pure substance in which four lines meet in one point, and each field at this point is another phase. What is wrong with it?
:::

::: figure fig:ice-check-freedom {fig=p3-09-check-freedom width=0.85}
For @chk:ice-freedom. An invented substance.
:::

The map tells which phase is lowest at each place. Look round your room with the map in your mind. Is everything in its field?
