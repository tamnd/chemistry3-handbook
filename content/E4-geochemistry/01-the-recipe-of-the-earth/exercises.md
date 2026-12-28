---
title: Problems
---

One star is a first step. Two stars need two ideas. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute. All of this is work on paper, and no problem needs a stone.

## First steps

::: exercise exr:wtc-density-of-a-planet {level=1 kind=computation}
**A planet of another star.** Its mass is $3.2 \times 10^{24}$ kg and its radius is 5200 km. Both numbers are invented.

- *(a)* Find its mean density.
- *(b)* Compare it with the bars of @fig:wtc-densities. Can it be of basalt all through?
- *(c)* The radius was measured badly. It is 10 percent larger. What is the density now? By which factor did it change, and why is the factor not 1.1?
:::

::: exercise exr:wtc-percent-to-ppm {level=1 kind=computation}
**Percent and ppm.** Use the table in @sec:wtc-crust-and-chondrite.

- *(a)* Write the titanium of the crust in ppm and the manganese in percent.
- *(b)* How many grams of copper are in one tonne of crust?
- *(c)* How many milligrams of gold are in one tonne of crust? How many tonnes of rock hold one gram?
- *(d)* A newspaper writes: "The rock has 75 percent nickel." What did the writer probably read?
:::

::: exercise exr:wtc-once-melted {level=1 kind=data}
**Which stone was once melted?** Four invented meteorites lie in a museum. Take @fig:wtc-three-families as a help.

| | Iron | Nickel | Magnesium | What you see on the cut face |
| :--- | ---: | ---: | ---: | :--- |
| P | 27 % | 1.7 % | 14 % | round drops, bright grains of metal |
| Q | 91 % | 8 % | 0 % | metal with crossed bands |
| R | 14 % | 0.002 % | 4 % | dark, fine crystals, no drops, no metal |
| S | 18 % | 1.1 % | 9.6 % | dark and soft like clay, no drops |

- *(a)* Which ones come from a body that was melted? Give a reason for each.
- *(b)* Q and R could come from the same body. Which part of it was Q, and which part was R?
- *(c)* S has no drops. Is it from a melted body? Look at the table of the chondrite.
:::

::: exercise exr:wtc-oxygen-per-silicon {level=1 kind=computation}
**Atoms for each atom of silicon.** The molar masses are 16.00 for oxygen, 28.09 for silicon and 55.85 for iron, in g/mol.

- *(a)* How many iron atoms come on 100 silicon atoms in the crust? And in the CI chondrite?
- *(b)* How many oxygen atoms come on one silicon atom in the chondrite? Compare it with the 2.9 of the crust.
- *(c)* A CI stone has water in it, up to a fifth of its mass. Does this explain a part of the difference?
:::

## Two ideas together

::: exercise exr:wtc-core-of-mars {level=2 kind=computation}
**The iron of Mars.** One paper gives three numbers for Mars [@sossi2025]. The core has 0.204 of the mass, the whole planet has 29.8 percent iron, and its mantle has 13.8 percent FeO.

- *(a)* How much iron is in 13.8 percent FeO? Take 55.85 and 16.00 g/mol.
- *(b)* Compute the iron in the core with @eq:wtc-core.
- *(c)* Your result is more than 100 percent. What now? Is the equation wrong, or your sum, or something else?
- *(d)* The paper also gives the uncertainties: 0.204 ± 0.015 for the core and 29.8 ± 2.9 percent for the iron. Compute again with 26.9 percent iron. Then compute with 29.8 percent iron and a core of 0.219. What do you conclude?
:::

::: exercise exr:wtc-if-the-mantle-has-more {level=2 kind=derivation views=true}
**A small mistake, and where it goes.** @fig:wtc-core-from-the-rest shows the equation as a curve. Now look at the same equation in letters, and then as kilograms.

- *(a)* In @eq:wtc-core let $w_\mathrm{mantle}$ grow by a small $\Delta$. Show that $w_\mathrm{core}$ falls by $\Delta\,(1-x)/x$.
- *(b)* Let $w_\mathrm{Earth}$ grow by $\Delta$ and leave the mantle as it is. By how much does $w_\mathrm{core}$ change?
- *(c)* Put in $x = 0.325$. Which of the two mistakes hurts more?
- *(d)* Somebody finds 8.0 percent iron in the mantle, and not 6.3. What is the iron of the core now? Check it with 1000 kg of Earth, as in @ex:wtc-iron-in-the-core.
- *(e)* What would the curve in @fig:wtc-core-from-the-rest do? Say it in words: up or down, and where the most.
:::

::: exercise exr:wtc-tin-of-the-crust {level=2 kind=data}
**Which tin?** Five authors give the tin of the crust as 40, 40, 3, 2.5 and 2 ppm, in the years 1937, 1954, 1958, 1962 and 1964 [@parker1967]. The CI chondrite has 1.67 ppm [@lodders2025].

- *(a)* By which factor is tin enriched in the crust, with the first value and with the last one?
- *(b)* You are asked: "Does tin like the crust?" What would you have said in 1940, and what in 1964?
- *(c)* Is the mean of the five values, 17.5 ppm, a good answer? What would you take?
- *(d)* Two of the five have the same number, 40. Is this a proof that it was right? What else can have happened?
:::

::: exercise exr:wtc-gold-of-the-crust {level=2 kind=estimation}
**All the gold of the continents.** The crust has 0.004 ppm of gold. How much is that altogether?

- *(a)* Guess first: does it fit into a house, a stadium, a mountain?
- *(b)* Estimate the mass of the crust of the continents. Take 40 percent of the surface of the Earth for them. Choose a thickness, and say why. The density is about 2800 kg/m³.
- *(c)* How much gold is it? Which edge would a cube of it have? Gold has 19,300 kg/m³.
- *(d)* Why does nobody get rich from this number?
- *(e)* Which of your numbers is the weakest?
:::

::: exercise exr:wtc-which-ball-wins {level=2 kind=derivation}
**Two balls on a slope.** The balls of @fig:wtc-two-tops roll down a slope from rest, without sliding. A ball that rolls has the energy $\tfrac12 M v^2$ of its way and $\tfrac12 C v^2/R^2$ of its turning.

- *(a)* All the energy comes from the height $h$, as $Mgh$. Show that the speed at the bottom is $v = \sqrt{2gh/(1+k)}$.
- *(b)* What happened to the mass and to the radius?
- *(c)* Which ball wins, the even one with $k = 0.4$ or the one with $k = 0.33$?
- *(d)* By how many percent is it faster? Would you see it on a table?
- *(e)* A hollow ball has $k = \tfrac23$. Where does it come in?
:::

::: exercise exr:wtc-only-a-theory {level=2 kind=context}
**Check a sentence.** In a talk somebody says: "We have never been to the core. So the core is only a theory."

- *(a)* Which half of it is true?
- *(b)* Name three measurements that speak for a core. For each one say what it would look like if there were none.
- *(c)* Name one statement about the core that *is* open.
- *(d)* Write a friendly answer of three sentences.
:::

## Hard nuts

::: exercise exr:wtc-two-planets {level=3 kind=derivation views=true}
**Same number, other core.** @fig:wtc-problem-two-planets shows two invented planets. Both have a radius of 5000 km, a mass of $3.0 \times 10^{24}$ kg and the turning number 0.36. One has a core of 2000 km, the other one of 3000 km.

- *(a)* Let $u = k/0.4$, let $s$ be the density of the mantle and $c$ that of the core, both divided by the mean density. Solve @eq:wtc-two-shells for $s$ and $c$ in letters.
- *(b)* Compute both densities for each planet, and the share of the mass in the core.
- *(c)* An iron core at the surface of a planet would have 7870 kg/m³. Which of the two planets do you believe more? Why?
- *(d)* What is the smallest $k$ that a planet with a core of $q = a/R$ can have in this model? What would its mantle be?
- *(e)* So what does the turning number tell you when nobody has heard the border of the core?
:::

::: figure fig:wtc-problem-two-planets {fig=e4-01-problem-two-planets width=1}
Two planets of the same mass, the same size and the same turning number.
:::

::: exercise exr:wtc-light-element {level=3 kind=context}
**The guest in the iron.** The outer core is 5 to 10 percent less dense than iron [@wikipediaoutercore2026]. Three guests apply for the place: sulfur, silicon and oxygen.

- *(a)* The balance of the iron leaves 6.7 percent after iron and nickel. Why can it not decide between the three?
- *(b)* For each guest find one reason for it and one against it, from this chapter.
- *(c)* Which measurement in a laboratory would help? Say what must be equal to the core, and what one would compare with the waves.
- *(d)* Suppose that two different mixtures give the same density. Which second quantity could the waves offer?
- *(e)* Why is "nobody knows yet" a better answer here than a list of one element?
:::

::: exercise exr:wtc-largest-core {level=3 kind=estimation}
**The largest core of a chondritic Earth.** Build a planet of CI stone, but leave out water and gases. Take iron, nickel, sulfur, magnesium, silicon, aluminium and calcium from the table. Of the oxygen keep only what these need as MgO, SiO₂, Al₂O₃ and CaO.

- *(a)* Find the mass of the four oxides in 100 g of CI stone.
- *(b)* Put all iron and all nickel into the core. Which share of the planet is it?
- *(c)* Now put all sulfur into it, too. What is the share now?
- *(d)* Compare with the Earth, with 0.325. And with Mercury, with 0.67. What must be true of Mercury?
- *(e)* Why is the true core of a chondritic planet smaller than your result of *(b)*, if some iron stays in the stone?
:::

::: exercise exr:wtc-one-wrong-row {level=3 kind=data}
**One wrong row.** Somebody typed the analysis of a CI stone. One of the seven rows is wrong. The table is invented, and the mistake is on purpose.

| Element | Typed value |
| :--- | ---: |
| iron | 18.3 % |
| magnesium | 9.7 % |
| aluminium | 8.4 % |
| calcium | 0.93 % |
| nickel | 1.09 % |
| chromium | 2600 ppm |
| manganese | 1900 ppm |

- *(a)* Find the row. Use the table of this chapter.
- *(b)* Suppose that you have no table. In all groups of chondrites the ratio of two elements that hold on to their oxygen, such as calcium and aluminium, is the same within about ten percent [@sossi2025]. A second chondrite has 1.25 percent calcium and 1.16 percent aluminium. How does this show you the mistake?
- *(c)* What happened when the value was typed? Which value do you propose?
- *(d)* May you put the right number in? What do you write beside it?
:::

::: exercise exr:wtc-the-moon {level=3 kind=context}
**The Moon and its crumb of metal.** The core of the Moon has 1.2 percent of its mass, and the whole Moon has 9.5 percent iron. The Earth has 32.5 and 33.5 percent in the same table [@sossi2025].

- *(a)* Suppose that the Moon's core is pure iron. Which part of the Moon's iron is in it at most? Compare it with the Earth.
- *(b)* Here are three stories. *(i)* The Moon was made beside the Earth from the same material. *(ii)* It was made elsewhere and caught. *(iii)* A young planet hit the Earth, and the Moon was made of the stone that flew off. Which story explains the small core without a further assumption?
- *(c)* In story *(iii)* the Earth must already have had its core at the time of the impact. Why?
- *(d)* A story that explains one number is not proved. What else would you want to know about the rocks of the Moon?
:::
