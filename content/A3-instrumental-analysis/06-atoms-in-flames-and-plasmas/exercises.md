---
title: Exercises
---

If nothing else is said, take $k = \qty{8.617e-5}{eV/K}$ and a ratio of states of 3. The packet of light with the wavelength $\lambda$ has the energy $\qty{1239.8}{eV.nm}/\lambda$.

## First steps

::: exercise exr:flm-calcium-share {level=1 kind=computation}
The line of calcium atoms lies at 422.673 nm.

(a) How high is the step in eV?

(b) Compute the share of excited atoms at 2,250 K and at 2,500 K.

(c) How many times larger is the share of sodium at 2,500 K? Use the table of @sec:flm-zinc.
:::

::: exercise exr:flm-x-ray-line {level=1 kind=computation}
A coin contains zinc, with $Z = 30$. A steel screw is mostly iron, with $Z = 26$.

(a) Compute the energy of the first X-ray line of each.

(b) The measured line of zinc has 8.639 keV. By how many percent is your number off?

(c) A detector can part two lines if they are at least 0.2 keV apart. Which two neighbours in the row iron, cobalt, nickel, copper, zinc ($Z$ = 26 to 30) have the smallest distance, and can the detector part them?
:::

::: exercise exr:flm-long-burner {level=1 kind=context views=true}
The burner of an absorption instrument is not round. It is a long, narrow slot, and the flame stands on it like a thin wall. The light of the lamp runs along the slot.

(a) Draw the flame and the beam of light from the side and from above.

(b) Now turn the burner by 90° in your drawing from above. What happens to the way of the light through the flame, and what happens to the absorbance?

(c) A sample is so strong that hardly any light comes through. What could the laboratory do without thinning the water?
:::

::: exercise exr:flm-five-steps {level=1 kind=context views=true}
Take the salt $\ce{CaCl2}$ on its way through the five steps of @fig:flm-life.

(a) For each step draw what is there as particles, with not more than five of them.

(b) Write beside each step the formulas of these particles.

(c) At which step does an instrument for calcium atoms look, and at which one could an instrument for calcium ions look?

(d) What would you see with your eyes at each step? For which steps is the honest answer "nothing"?
:::

## With more thought

::: exercise exr:flm-calcium-too-low {level=2 kind=data}
A laboratory measures calcium in a flame. The figure has the standards, made of pure water with a calcium salt, and one reading of a water with 5.0 mg/L of calcium and with phosphate [@harveyac21atoms].

::: figure fig:flm-problem-calcium {fig=a3-06-problem-calcium-too-low width=0.9}
A line of standards through zero and 0.50 at 5 mg/L, and the reading of a water with 5 mg/L of calcium and much phosphate. The line between the two points is assumed.
:::

(a) The water contains phosphate and reads 0.38. Which amount of calcium does the laboratory report?

(b) With strontium in all solutions the water reads 0.48. Which amount now? By how many percent is it off?

(c) Which of the five boxes is the place of this fault? Say it with one sentence about particles.

(d) A colleague says: "Use a better lamp." Does it help?
:::

::: exercise exr:flm-two-lines-of-zinc {level=2 kind=data}
Two waters P and Q were read at two lines of zinc and at one line of copper. The numbers are invented and in mg/L. They are the two waters of @fig:flm-second.

| Water | zinc, 213.856 nm | zinc, 206.200 nm | copper, 324.754 nm |
| --- | --- | --- | --- |
| P | 0.52 | 0.50 | 0.4 |
| Q | 0.19 | 0.11 | 13 |

Each reading trembles by 4 percent. A solution with 10 mg/L of copper and no zinc reads 0.060 at 213.856 nm.

(a) For which water do the two lines agree within the tremble?

(b) Correct the readings at 213.856 nm for copper.

(c) Which zinc would you report for each water?

(d) After the correction the two lines of a third water do *not* agree. Name two reasons that are still possible.
:::

::: exercise exr:flm-roof-of-sodium {level=2 kind=data}
The staff of @lab:flm-sodium-in-water add two strong standards. The invented readings are now:

| Sodium, mg/L | 0 | 20 | 40 | 80 | 160 | 320 |
| --- | --- | --- | --- | --- | --- | --- |
| Reading | 3 | 183 | 291 | 414 | 527 | 609 |

::: figure fig:flm-problem-roof {fig=a3-06-problem-roof-of-sodium width=0.9}
The readings and a smooth curve through them. A model.
:::

(a) A soup reads 600. Read its sodium from the curve.

(b) The reading trembles by 1 percent, which is 6 units. Which range of sodium does this give? Give the half width in percent.

(c) The soup is thinned to a tenth. Which reading do you expect? The curve rises there by about 5.4 units for each mg/L. How large is the half width now, in percent?

(d) Why is it better to thin the soup than to draw a finer curve?
:::

::: exercise exr:flm-blank-with-sodium {level=2 kind=context}
A laboratory looks for traces of sodium in water of great purity. The instrument reads 0.110 mg/L for the sample. Clean water straight from the tap of the purifier reads 0.030. The same clean water, filled into a sample bottle, carried through the building and poured into the cup, reads 0.075.

(a) What would the instrument show if there were no sodium in the sample at all?

(b) Which of the two blanks would you take away, and what is the result?

(c) Blanks of this second kind scatter by 0.015 mg/L from bottle to bottle. Is there sodium in the sample? Use three times the scatter.

(d) What would you change first in this laboratory?
:::

::: exercise exr:flm-ten-degrees-rule {level=2 kind=derivation}
The temperature goes from $T$ to $T + \Delta T$, and $\Delta T$ is small.

(a) Start from @eq:flm-excited-share and show that the share grows by the factor
$$ \mathrm e^{\frac{\Delta E}{kT}\cdot\frac{\Delta T}{T + \Delta T}} \approx 1 + \frac{\Delta E}{kT}\cdot\frac{\Delta T}{T} . $$

(b) Use the rule for zinc in a flame of 2,500 K and 10 K more.

(c) Use it for sodium in a plasma of 7,000 K and 10 K more. Compare with the flame.

(d) A steady reading needs a steady temperature. For which of the three cases must the hot place be controlled best?
:::

::: exercise exr:flm-two-hundred-waters {level=2 kind=context}
A town wants iron, copper, zinc and manganese in 200 waters, once. A flame instrument makes 300 readings in an hour, a furnace makes 25, and a plasma with many detectors makes 3,000 [@harveyac21atoms; @harveyac21emission]. One reading is one metal in one water.

(a) How long does each instrument need for the readings?

(b) Which work is *not* in these hours? Name three things.

(c) All that is asked is if the water leaves stains: 300 µg/L of iron, 50 of manganese, 1,000 of copper, 5,000 of zinc. Do you need the furnace?

(d) The same town sends one water in a week and asks for copper only. Which instrument would you *pay* for, and why?
:::

::: exercise exr:flm-fingertip {level=2 kind=estimation}
You dip a clean-looking fingertip into a cup with 10 mL of pure water. How much sodium comes with it?

(a) Guess how much dried sweat sits on a fingertip. A start: a film of one thousandth of a millimetre on one square centimetre, and sweat with about 1 g of sodium in a litre before it dries.

(b) Which concentration does this give in the cup?

(c) Compare with the limit of 29 µg/L in @sec:flm-lines.

(d) Your guess can be wrong by a factor of ten. Does this change your advice for the laboratory?
:::

::: exercise exr:flm-free-of-nickel {level=2 kind=context}
A shop sells a necklace as "free of nickel". As a proof it shows an X-ray spectrum of the outside with no peak at 7.5 keV.

(a) What did the instrument look at, and what did it not see?

(b) Which words would you put in place of "free of nickel", with a number that the shop must ask for?

(c) The metal of the clasp is another alloy. What must the report say so that you can judge it?

(d) A friend gets a rash from cheap jewellery and asks if this one is safe for her. What do you say?
:::

## Hard ones

::: exercise exr:flm-atoms-in-the-tube {level=3 kind=estimation}
A furnace gets 20 µL of a water with 0.006 mg/L of iron. This gives an absorbance near 0.2 (@sec:flm-hot-places). In a flame the same absorbance needs 2.5 mg/L.

(a) How many iron atoms are in the drop? The molar mass is 55.85 g/mol.

(b) The beam has a cross-section of about 0.2 cm². Suppose that all atoms are in it at the same moment. How many atoms stand in front of each square centimetre?

(c) Now the flame. Its gas holds $2.5 \times 10^{-6}$ times the concentration of the water, and the beam runs through 10 cm of it. How many atoms stand in front of each square centimetre there?

(d) The same absorbance should need the same number. Compare, and find reasons for the difference.
:::

::: exercise exr:flm-curve-of-a-wide-lamp {level=3 kind=derivation}
In @law:flm-line-in-a-band the atoms took all the light in the piece $w$. Now let them take a part of it. In this piece the true absorbance is $A$, the same everywhere, and beside it there is no absorption.

(a) Show that the instrument reads
$$ A_\mathrm{seen} = -\log_{10}\left[1 - \frac{w}{\Delta\lambda}\left(1 - 10^{-A}\right)\right] . $$

(b) Check two limits: $\Delta\lambda = w$, and $A$ much larger than 1.

(c) For little metal, show that $A_\mathrm{seen} \approx \dfrac{w}{\Delta\lambda}\,A$. How much sensitivity is lost for $w = \qty{4.4}{pm}$ and a band of 1 nm?

(d) Somebody doubles the metal from $A = 1$ to $A = 2$, with a band of 10 pm. What does the instrument say? What does its curve of standards look like?
:::

::: exercise exr:flm-layers-of-a-coin {level=3 kind=context views=true}
The middle of a one-euro coin has a skin of copper with 25 percent of nickel and a core of nickel. A five-cent coin of the United States has the alloy of the skin all through.

(a) Draw both coins from above and as if they were cut through the middle. Which drawing shows a difference?

(b) Three questions can be asked without hurting a coin: its colour, its X-ray lines, and its mass with its size. For each one say how deep it looks.

(c) Nickel has 8.9 g in a cubic centimetre and copper has 9.0 g. Can mass and size tell you that there is a core of nickel? Nickel is one of the few metals that a magnet pulls. What could a magnet from the door of a fridge add?

(d) Write a rule in two sentences for somebody who wants to say what a coin is made of.
:::
