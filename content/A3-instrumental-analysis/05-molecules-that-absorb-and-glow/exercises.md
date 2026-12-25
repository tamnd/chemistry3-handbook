---
title: Problems
---

If a problem does not say it, quinine has 324.4 g/mol and a molar absorbance of 5,400 L/(mol cm) at 347.5 nm, and the cell is 1 cm wide. The energy of a mole of photons is 119,627 kJ/mol, divided by the wavelength in nm.

::: exercise exr:glw-two-photons {level=1 kind=computation}
**Two photons.** A dye takes light of 365 nm and gives light of 470 nm.

*(a)* How much energy has a mole of the photons that go in, and of those that come out?

*(b)* Which part of the energy of one photon stays in the liquid?

*(c)* The quantum yield is 0.8. Which part of all the energy comes back as light?
:::

::: exercise exr:glw-half-percent {level=1 kind=computation}
**A small gap.** A solution has an absorbance of 0.005.

*(a)* Which share of the light is missing behind it?

*(b)* A detector counts 10,000 photons behind the blank. How many are missing behind the sample? By how much does the count scatter?

*(c)* How many photons must it count, so that the gap is three times the scatter?
:::

::: exercise exr:glw-longer-arrow {level=1 kind=context views=true}
**Which arrow is longer?** The brightener in a washing powder takes light from 340 to 380 nm and gives light from 425 to 450 nm (@sec:lau-brightener).

*(a)* What do you *see* on a white shirt in daylight?

*(b)* Draw *a molecule* of the brightener with two levels and their rungs, and put in both arrows. Which arrow is longer?

*(c)* Write the *numbers*: the energies of a photon of 360 nm and of one of 440 nm, for a mole.
:::

::: exercise exr:glw-colour-or-glow {level=1 kind=context views=true}
**Colour or glow?** Look at the four pictures of @fig:glw-wrong-bottles once more. A third liquid is yellow when you look through it. From the side, in daylight and against something dark, it is green.

*(a)* What does it do with the light? Say it for the yellow and for the green.

*(b)* Draw its molecules in the light, with an arrow for each photon that goes in or out.

*(c)* Sketch two bands on an axis from 350 to 600 nm: what it takes in and what it gives out.
:::

::: exercise exr:glw-two-dilutions {level=2 kind=data}
**One drink, two answers.** Somebody dilutes a drink by 5 and by 25, measures the glow of both, and computes the quinine in the drink with a straight line that was made with small standards. @fig:glw-problem-dilutions has the two results.

*(a)* Which one do you believe more, and why?

*(b)* Is the truth above both, between them, or under both?

*(c)* What is missing is nearly proportional to the concentration in the cell. Use this to compute a better value from the two.

*(d)* In which of the five boxes was the fault: source, sample, selector, detector or number?
:::

::: figure fig:glw-problem-dilutions {fig=a3-05-problem-two-dilutions width=0.9}
For @exr:glw-two-dilutions. The quinine in one drink, computed from two dilutions with the same straight line. A model.
:::

::: exercise exr:glw-three-spots {level=2 kind=data}
**A map with three spots.** @fig:glw-problem-map has the map of a mixture.

*(a)* Which pair of wavelengths sees only X? Which one sees only Z?

*(b)* You set the selectors to 280 and 450 nm. What do you see?

*(c)* Somebody says that there are two substances in the cup, and not three. How can this be?

*(d)* How would you find out who is right?
:::

::: figure fig:glw-problem-map {fig=a3-05-problem-map width=0.9}
For @exr:glw-three-spots. The glow of a mixture for each pair of wavelengths, a model.
:::

::: exercise exr:glw-salt {level=2 kind=context}
**The wrong water.** A laboratory makes its standards of quinine with pure water and acid. One day somebody dilutes the sample with tap water and acid. The tap water has 60 mg of chloride in a litre. Use $K = 100$ L/mol.

*(a)* Which part of the glow is left? By how much is the result wrong, and in which direction?

*(b)* Would a dilution of the sample by two more, with the same tap water, show it?

*(c)* Would known additions put it right?

*(d)* What is the simplest cure?
:::

::: exercise exr:glw-blue-from-nothing {level=2 kind=data}
**Blue light from nothing.** A cell with clean water stands in the instrument. The light that goes in has 387 nm. At the side there is a line at 445 nm.

*(a)* Compute with @eq:glw-raman where the line of the water should be.

*(b)* You go to 350 nm. Where is the line now? What would a dirt that glows do?

*(c)* The blank reads 6, a sample reads 30, and the slope is 12 for one mg/L. What is the result with the blank, and what would it be if you forgot the blank?
:::

::: exercise exr:glw-half-path {level=2 kind=computation}
**What would you pay for?** Standards of 5 mg/L fall too far short of the line. Two cures are offered: a cell of 0.5 cm instead of 1 cm, or a dilution of all solutions by two.

*(a)* Compute the absorbance and the shortfall for 5 mg/L, before and after each cure.

*(b)* How much signal does each cure cost?

*(c)* A drink also has a partner that puts the glow out. Which cure helps against this too?

*(d)* Which one would you take?
:::

::: exercise exr:glw-whiter {level=2 kind=context views=true}
**Whiter than white.** A meter shines white light on a shirt and compares what comes back with a white plate. At 440 nm it says 85 % for the shirt before the wash and 104 % after it. The numbers are a model.

*(a)* What do you *see*, and how can 104 % be?

*(b)* What do *the molecules* on the cloth do?

*(c)* Now a filter takes the ultraviolet part out of the lamp. What does the *graph* of the percent against the wavelength look like at 440 nm, before and after?

*(d)* Does this show that the shirt is cleaner?
:::

::: exercise exr:glw-second-order {level=3 kind=derivation}
**One term more.** Use $\mathrm{e}^{-x} = 1 - x + x^2/2 - x^3/6 + \dots$ with $x = 2.303\,A$.

*(a)* Show that the glow falls short of the line by the share $x/2 - x^2/6$.

*(b)* Compute it for $A = 0.05$, 0.1 and 0.2, and compare with the exact value.

*(c)* Up to which absorbance is the first term, $1.15\,A$, right to a tenth of itself?
:::

::: exercise exr:glw-half-depth {level=3 kind=derivation}
**How deep is the shimmer?**

*(a)* Show that the light has fallen to the half after the way $x = 0.301/(\varepsilon c)$.

*(b)* Compute it for a tonic water with 65 mg/L at 347.5 nm, and for twice as much quinine.

*(c)* At 250 nm the molar absorbance is about 28,500 L/(mol cm). What is the depth there?

*(d)* Why does the shimmer of a bottle in daylight have no sharp end?
:::

::: exercise exr:glw-photons-from-a-microgram {level=3 kind=estimation}
**How many photons from a microgram?** A litre of water has 1 µg of quinine in it. A lamp sends $10^{13}$ photons of 347.5 nm into the cell in each second. The detector counts one of a hundred photons of the glow.

*(a)* Estimate how many photons it counts in a second.

*(b)* By how much does this count scatter?

*(c)* The light that water itself sends to this place is about as strong as that of 0.01 mg/L of quinine. What sets the limit now: the count, or something else?
:::

::: exercise exr:glw-outlier-rule {level=3 kind=data}
**May group 2 be left out?** In drink A, group 2 found 60.23 mg/L (@fig:glw-groups). Somebody wants to leave it out by this rule: a value goes if it lies more than two standard deviations from the mean.

*(a)* Does the rule allow it? The five values have the mean 64.60 and the standard deviation 3.66.

*(b)* Take four equal values and one that is far away, for example 0, 0, 0, 0 and 100. What does the rule say? Try 0, 0, 0, 0 and 1,000,000.

*(c)* Show that among five values none can be farther than $4/\sqrt 5 = 1.79$ standard deviations from the mean.

*(d)* What would be a good reason to leave a value out?
:::

::: exercise exr:glw-mirror {level=3 kind=context}
**The mirror.** For many stiff molecules the band of the glow looks like the band of the absorption in a mirror. The two meet at one wavelength.

*(a)* From which rung does each jump begin, going up and coming down?

*(b)* The rungs of the upper level have about the same distances as those of the ground level. Why does this make a mirror?

*(c)* What is special about the wavelength at which they meet?

*(d)* Quinine has two hills on one side and one on the other. Where has the second hill gone?
:::
