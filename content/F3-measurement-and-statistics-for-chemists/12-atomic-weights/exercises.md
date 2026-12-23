---
title: Problems
---

One star asks for one idea of the chapter, two stars for a pair of them, and three stars can take an evening. The solutions of the last kind begin with a hint. Before you compute, ask who is speaking: one sample, or the table.

## First steps

::: exercise exr:awt-hundred-borons {level=1 kind=computation}
@fig:awt-problem-hundred-borons shows 100 atoms from a bottle of boron. Count the light ones and compute the atomic weight of this boron. Is it a normal boron, if the table gives [10.806, 10.821]?
:::

::: figure fig:awt-problem-hundred-borons {fig=f3-12-problem-hundred-borons width=1}
For @exr:awt-hundred-borons. A hundred atoms of boron. Masses: [@nistisotopes2015].
:::

::: exercise exr:awt-read-the-box {level=1 kind=context}
The table gives [10.806, 10.821] for boron. Which of these sentences follow from it? (a) "The best value is 10.8135." (b) "A borax with 10.809 is a normal material." (c) "With a better instrument this interval will become narrower." (d) "In any normal boron, between 18 and 21 of 100 atoms are light." (e) "A substance with the atomic weight 10.05 is not boron."
:::

::: exercise exr:awt-five-elements {level=1 kind=context views=true}
@fig:awt-problem-five-elements shows five elements, and each of them in another view: as a crowd of atoms, as a mass spectrum, or as an entry of the table. Which of the five have one single stable isotope? Name them with a periodic table. Then choose one that has more than one, and draw its two missing views.
:::

::: figure fig:awt-problem-five-elements {fig=f3-12-problem-five-elements width=1}
For @exr:awt-five-elements. Five elements without names. The height of a line in a spectrum shows how common the isotope is.
:::

::: exercise exr:awt-lithium-share {level=1 kind=computation}
The two isotopes of lithium have the masses 6.0151 and 7.0160 u, and the table gives [6.938, 6.997]. What is the share of the heavy isotope at each end? Say the answer once with the *light* atoms: how many of 1000 are light at one end, and how many at the other?
:::

::: exercise exr:awt-last-digit {level=1 kind=computation}
A laboratory reports a water whose hydrogen has the atomic weight 1.007970. Find the number of heavy atoms in a million and the delta. What does half a unit of the last printed digit mean in per mill? Would you ask this laboratory for one more digit?
:::

## Two ideas at once

::: exercise exr:awt-molar-mass-of-water {level=2 kind=computation}
Compute the molar mass of water and its uncertainty for a water that you know nothing about. Take [1.00784, 1.00811] for hydrogen and [15.99903, 15.99977] for oxygen. What would you get if you added the two hydrogens as strangers? In a real water hydrogen and oxygen are not strangers either. Which figure of this chapter says so, and in which direction does it change the uncertainty?
:::

::: exercise exr:awt-kitchen-scale {level=2 kind=estimation}
A kitchen scale rounds to 1 g. From which mass of table salt on would the molar mass be a weaker part than the scale, and from which mass of lead oxide? The table gives [35.446, 35.457] for chlorine, and the doubt of sodium does not count here. Could you weigh so much salt on this scale? What do you learn about the digits that a cook needs?
:::

::: exercise exr:awt-old-table {level=2 kind=data}
In 1999 the table had 1.00794(7) for hydrogen, 12.0107(8) for carbon and 15.9994(3) for oxygen [@usgsranges2002]. Do the titration of @ex:awt-titration once more with these values, and with 39.0983 for potassium. By how much does the concentration change? Compare this with its uncertainty. Must a laboratory compute its old results again when a new table comes out?
:::

::: exercise exr:awt-bottle-without-label {level=2 kind=data}
A bottle of river water has lost its label. Its hydrogen has $\delta = -125$ ‰, with a standard uncertainty of 1 ‰. @fig:awt-problem-place-of-a-bottle has the mean delta of 83 places in eight states. Which states can you cross out, and which not? The samples of one place scatter around their mean, with a standard deviation of about 6 ‰. Which answer does this change?
:::

::: figure fig:awt-problem-place-of-a-bottle {fig=f3-12-problem-place-of-a-bottle width=0.85}
For @exr:awt-bottle-without-label. Each dot is the mean of one place on a river. Data: [@usgsrivers2000].
:::

::: exercise exr:awt-is-it-straight {level=2 kind=derivation}
@fig:awt-delta-to-weight draws a straight line. But step 2 of @der:awt-from-delta divides by $1 + R$, so the line must be bent a little. Show that the atomic weight of hydrogen grows from the standard water to the delta $\delta$ by
$$ \qty{1.0062768}{}\times\frac{R_\mathrm{std}\,\delta}{(1 + R_\mathrm{std})(1 + R_\mathrm{std} + R_\mathrm{std}\,\delta)}. $$
How large is the bend at $\delta = +1000$ ‰, as a part of the whole step? Does anybody have to care?
:::

::: exercise exr:awt-thousand-molecules {level=2 kind=estimation views=true}
A drawing shows 1000 molecules of the standard water. In how many of them do you expect a heavy hydrogen? What is the chance that there is none? Then draw three views of a glass with 200 g of water: the glass, a piece of its crowd, and the symbols with numbers. How many molecules of the glass carry one heavy hydrogen, and how many carry two?
:::

## An evening's work

::: exercise exr:awt-heavy-water-in-a-litre {level=3 kind=computation}
All the heavy hydrogen in a kilogram of river water could, on paper, be collected in heavy water, ²H₂O. How many grams would that be for the Tanana in Alaska, with $-167.6$ ‰, and for Fisheating Creek in Florida, with $+0.6$ ‰? A plant that makes heavy water has to pump the water through. How much more water would it need in Alaska for the same yield?
:::

::: exercise exr:awt-close-masses {level=3 kind=derivation}
Before there were mass spectrometers, a chemist could weigh an atomic weight and compute the shares of two isotopes from it. Let his atomic weight have the relative uncertainty $r$. Derive the uncertainty of the share from @eq:awt-share-uncertainty, and compare lithium with thallium for $r = 0.001$ (@fig:awt-problem-close-masses). The isotopes of thallium have 202.972 and 204.974 u, and its atomic weight is 204.38. How small must $r$ be for thallium if the share shall be good to 0.01?
:::

::: figure fig:awt-problem-close-masses {fig=f3-12-problem-close-masses width=1}
For @exr:awt-close-masses. Both atomic weights are known to one part in a thousand to each side.
:::

::: exercise exr:awt-seller-of-lithium {level=3 kind=context}
A seller offers cheap lithium carbonate, Li₂CO₃, with a purity of 99.5 percent. You suspect that somebody has taken out the light isotope. A friend proposes this test: 2.000 g are dissolved in an acid of exactly 1.000 mol/L, and somebody finds out how much acid is used up. One unit of the carbonate takes two hydrogen ions. On paper, find the two volumes for the ends of [6.938, 6.997]. Can the test work with a burette that is good to 0.02 mL? What spoils it? Propose something better.
:::

::: exercise exr:awt-lead-and-thallium {level=3 kind=context}
Thallium stands beside lead in the periodic table. The interval of lead is [206.14, 207.94], and that of thallium is [204.382, 204.385]. The first is 600 times as wide. Both elements have more than one isotope, and both are carried by water from rock to rock. Explain the difference with @fig:awt-lead-has-parents. Then say what you would expect for bismuth, and what for strontium, if one isotope of strontium is made by the decay of rubidium. Check your answer for bismuth in the table.
:::

::: exercise exr:awt-two-waters {level=3 kind=derivation}
Two waters with the deltas $\delta_1$ and $\delta_2$ are mixed. Show that the mixture has
$$ \delta = \frac{n_1\delta_1 + n_2\delta_2}{n_1 + n_2}, $$
where $n_1$ and $n_2$ are the numbers of *light* hydrogen atoms, and that no approximation is needed. A bottle of orange juice from a shop has $+2.0$ ‰ (@fig:awt-problem-two-waters). If it was mixed from the fresh juice and the tap water of the opening, what part is tap water, and how sure is this part? Each delta has the uncertainty 1.7 ‰. Is the seller caught?
:::

::: figure fig:awt-problem-two-waters {fig=f3-12-problem-two-waters width=0.85}
For @exr:awt-two-waters. The value of the shop is made up, and the two others are those of [@possolo2015, example E33].
:::

::: exercise exr:awt-old-book {level=3 kind=context}
In an old book of chemistry you find a table of atomic weights with one number for each element, and with no uncertainty at any of them. Write down three things that its author could have believed about these numbers. For each belief name one element for which it is true, or nearly so, and one that speaks against it. Then write the note of two sentences that you would print under such a table today.
:::
