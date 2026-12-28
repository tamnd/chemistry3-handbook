---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Take $\mu_0 = \qty{1.2566e-6}{T.m/A}$. All numbers without a source are invented. No problem needs a real magnet.

## First steps

::: exercise exr:dom-two-grams {level=1 kind=computation}
All the magnets of a phone together weigh 2.0 g. Take them as pure Nd₂Fe₁₄B.

- *(a)* How many grams of neodymium and how many of iron are in them?
- *(b)* How many atoms of neodymium are that? One mole weighs 144.24 g.
- *(c)* A thousand million phones are thrown away. How many tonnes of neodymium go with them?
:::

::: exercise exr:dom-five-jobs {level=1 kind=context}
Five parts have a job: (1) the needle of a compass, (2) the core of a magnet on a crane that lets its load fall, (3) the lock of a cupboard door, (4) the dark strip on a bank card, (5) the core in a charger.

- *(a)* Which part must remember and which must forget?
- *(b)* One of the five must remember, but not too well. Which one, and why?
- *(c)* For part 5 a hard magnet would give the right voltage for a short moment. What goes wrong then?
:::

::: exercise exr:dom-one-point-two-tesla {level=1 kind=computation}
A maker has a new alloy with a remanence of 1.2 T.

- *(a)* What is the largest energy product that @eq:dom-limit allows, and which coercivity does it need?
- *(b)* The alloy has a coercivity of 400 kA/m. At this field its magnetization breaks down at once. What is its largest box?
- *(c)* The next piece has only 100 kA/m. What is its largest box?
- *(d)* How much of the limit is lost in (b) and in (c)? What do you conclude?
:::

::: exercise exr:dom-magnets-at-home {level=1 kind=estimation}
How many permanent magnets are in your home?

- *(a)* Guess first. Then go from room to room with your eyes and make a list. *Nothing is opened for this.* A device that makes a sound has a speaker, and most things that turn have a motor.
- *(b)* Which of them are likely to be ferrites, and which may have a rare earth? Give a reason for three of them.
- *(c)* How sure is your number: to ten percent, or to a factor of two?
:::

## A little further

::: exercise exr:dom-door-of-a-fridge {level=2 kind=context views=true}
@fig:dom-problem-door-of-a-fridge shows the seal of a fridge. In a hose of soft plastic lies a strip of rubber with fine grains of ferrite. The strip is 4.2 m long, 10 mm wide and 2.0 mm thick.

- *What you see:* the door closes softly in the last few millimetres. What does the strip do there, and what is the job of the soft hose?
- *Particles:* the rubber is filled with ferrite powder with grains of about a micrometre. Why does the ferrite stay a magnet as a powder? What would become of iron powder in its place?
- *Numbers:* where a magnet touches iron with the flux density $B$, it pulls with $B^2/2\mu_0$ for each square metre. Take 0.050 T over the whole strip. With what force does it hold the door? Compare with the weight of 1 kg, which is 10 N.
- *The job:* list four things that this part must do. Which of them would Nd₂Fe₁₄B do better, and which worse?
:::

::: figure fig:dom-problem-door-of-a-fridge {fig=m3-08-problem-door-of-a-fridge width=1}
The seal of a fridge door, cut across. The dark strip is rubber with grains of ferrite.
:::

::: exercise exr:dom-moment-of-nickel {level=2 kind=data}
Near absolute zero one kilogram of nickel has a moment of 58.57 A m² at saturation, and near room temperature 55.2 A m² [@danan1968; @jones2022]. One mole of nickel weighs 58.693 g.

- *(a)* How many Bohr magnetons belong to one atom near absolute zero? Compare with @fig:dom-moment-of-an-atom.
- *(b)* Which share of the order is left at room temperature? What does the model of @fig:dom-heat-against-order say?
- *(c)* An atom of nickel in a gas has two single electrons. Why is your number in (a) smaller, and why is it no whole number?
- *(d)* Nickel is mixed with copper, which has one electron more for each atom. Suppose that each copper atom takes 0.6 magnetons away from the whole. At which share of copper is the alloy no ferromagnet any more?
:::

::: exercise exr:dom-box-by-hand {level=2 kind=derivation}
Derive the largest box of @fig:dom-best-box-under-a-line without help.

- *(a)* Write the product $BH$ with @eq:dom-line, so that only $H$ is left.
- *(b)* Find the largest value. You can do it without calculus: write $H = \dfrac{B_\mathrm{r}}{2\mu_0} + x$ and look what $x$ does.
- *(c)* A magnet works at a point where $B$ is 0.8 of $B_\mathrm{r}$. Which share of the largest box does it give?
- *(d)* Show that a magnet with $H_\mathrm{c} < B_\mathrm{r}/2\mu_0$ has at most the box $(B_\mathrm{r}-\mu_0H_\mathrm{c})H_\mathrm{c}$, when its magnetization holds until $H_\mathrm{c}$ and then breaks down.
:::

::: exercise exr:dom-motor-in-the-heat {level=2 kind=data}
A motor for a lift has magnets of Nd₂Fe₁₄B. When it starts with a full load, its coils press on the magnets with a field of 450 kA/m. The maker of the magnets gives this table. The numbers are invented and of a usual size.

| Temperature in °C | 20 | 60 | 100 | 140 | 180 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Coercivity in kA/m | 1000 | 760 | 560 | 390 | 260 |

- *(a)* Draw the values. Up to which temperature does the magnet stand the start?
- *(b)* The Curie temperature is 312 °C. A colleague says: "So we may go up to 300." What is wrong?
- *(c)* The model of @fig:dom-heat-against-order gives 0.96 of the order at 20 °C and 0.82 at 140 °C. By what factor does the order fall between them, and by what factor the coercivity? What does this tell about the two?
- *(d)* The motor got too hot once and has been weak since then. It is cold again. Why does its strength not come back by itself?
:::

::: exercise exr:dom-sixty-hertz {level=2 kind=computation}
The core of @ex:dom-loss gives 6.5 W of heat from its loop at 50 Hz. A second heat of 3.0 W comes from currents in its sheets, which are 0.35 mm thick. A factory builds the same core for 60 Hz. The sheets are 0.27 mm thick, and their steel has a loop with 80 J/m³ in place of 100. The largest flux density is the same.

- *(a)* How large is the heat of the loop now?
- *(b)* The heat of the currents goes with the square of the frequency and with the square of the thickness. How large is it now?
- *(c)* Is the new core warmer or colder than the old one? What would it be without the new steel?
- *(d)* Thinner sheets need more coats. What does this cost the core?
:::

::: exercise exr:dom-power-for-ten-years {level=2 kind=context}
*Check a sentence.* A shop sells magnets for the wall of a kitchen: "This magnet has power for ten years. Then its energy is used up."

- *(a)* The magnet has a volume of 1.0 cm³ and an energy product of 320 kJ/m³. How many joules is the product of the two? How high does this energy lift 100 g?
- *(b)* A small battery holds about 10 kJ. Compare.
- *(c)* The magnet holds a picture on the wall. How much work does it do in a year?
- *(d)* Name three things that do weaken a magnet. Write the sentence again, so that it is true.
:::

## A long evening

::: exercise exr:dom-blocks-in-a-grain {level=3 kind=derivation}
Take @ex:dom-how-many-blocks again, now for a cube with any edge $L$. Let $K = \mu_0M_\mathrm{s}^2/6$ be the energy of the field for each cubic metre, and $\gamma$ the energy of a wall for each square metre.

- *(a)* Show that the best number of slabs is $n = \sqrt{KL/\gamma}$, and that one slab has the width $\sqrt{\gamma L/K}$.
- *(b)* A cube gets a hundred times smaller. What happens to the number of the slabs, and what to their width?
- *(c)* Compute $n$ for iron with an edge of 1 µm. Use 2.15 T and 2.6 mJ/m².
- *(d)* For small cubes, count walls and not slabs. One wall cuts the cube into two halves and saves half of the field's energy. Below which edge does this wall not pay any more? Compute it for iron, and for Nd₂Fe₁₄B with 1.61 T and 25 mJ/m².
:::

::: exercise exr:dom-one-block-only {level=3 kind=derivation views=true}
A small ball of a magnet has the radius $R$. With one direction the energy of its field is $\mu_0M_\mathrm{s}^2/6$ for each cubic metre. A wall through its middle costs $\gamma$ for each square metre and halves this energy.

- *Symbols:* show that the wall pays only when $R$ is larger than $9\gamma/(\mu_0M_\mathrm{s}^2)$.
- *Numbers:* compute this radius for Nd₂Fe₁₄B and for iron, with the values of the last problem.
- *Curve:* draw the two energies against $R$ for Nd₂Fe₁₄B from 0 to 200 nm. Which powers of $R$ are they, and where do they cross?
- *Particles:* a wall in iron is about 40 nm wide, and one in Nd₂Fe₁₄B about 4 nm. In which of the two balls does our picture with a thin wall make no sense?
- *What you see:* a magnet pressed from such small balls, with a border between them, is hard. Why?
- *Compare:* the grains of a real magnet are 3 to 5 µm wide. Is each of them one block, when it is new?
:::

::: exercise exr:dom-half-the-neodymium {level=3 kind=computation}
A maker of headphones wants to use half as much neodymium. Now there are 2.0 g of Nd₂Fe₁₄B with 320 kJ/m³ in them.

- *(a)* First plan: half of the neodymium atoms are replaced by cerium, which is cheap. The new solid is NdCeFe₁₄B. It has 200 kJ/m³ and the same density. The gap and its field stay as they are. How many grams of the new magnet are needed, and how much neodymium is in them? Cerium has 140.12 g/mol.
- *(b)* How good must the new solid be, so that the plan really halves the neodymium?
- *(c)* Second plan: the same magnet as now, half as large, for the same gap. By what factor does the field in the gap fall?
- *(d)* To get the old force with this field, the current must rise. By what factor does the heat in the coil grow? The heat goes with the square of the current.
- *(e)* Third plan: change the gap. What would you change, and what does it ask from the people who build the coil?
:::

::: exercise exr:dom-heat-of-an-hour {level=3 kind=data}
@fig:dom-problem-heat-of-an-hour shows the loop of the steel in a transformer that feeds one house, a model. The core weighs 4.0 kg, the steel has 7650 kg/m³, and the field goes round 50 times in a second.

- *(a)* What is one square worth in J/m³? Count the squares inside the loop.
- *(b)* How much heat does the loop give in one second, and how much in an hour?
- *(c)* By how many degrees would this hour warm one litre of water? One litre takes 4.19 kJ for each degree.
- *(d)* How many kilowatt-hours go into the loop in a year, also when nobody in the house uses anything?
- *(e)* How sure is your count? Which error is worse, one square too many, or a scale that was read wrongly?
:::

::: figure fig:dom-problem-heat-of-an-hour {fig=m3-08-problem-heat-of-an-hour width=1}
The loop of a core steel on a net of squares. A model with invented numbers.
:::

::: exercise exr:dom-other-distances {level=3 kind=estimation}
Exchange has a short arm and the magnetic pull a long one. Put numbers on the two arms. The energy of two small magnets, one behind the other, is $\mu_0m^2/2\pi r^3$.

- *(a)* Two atoms of iron at 248 pm have an energy of 0.38 K as magnets. What is it at twice this distance?
- *(b)* For exchange take 1043 K at 248 pm, and let it fall to a tenth with each 50 pm more. This rule is invented. At which distance are the two energies equal? Try 400, 450 and 500 pm.
- *(c)* Two molecules with one Bohr magneton each are 1.0 nm apart. At which temperature does warmth break the order that their magnetism could make?
- *(d)* Now take two balls of iron, each 10 nm wide with one direction. They touch, so $r = 10$ nm. How many magnetons has one ball? What is their energy as magnets, as a temperature?
- *(e)* So when is the idea "small magnets pull each other into line" wrong, and when is it right?
:::
