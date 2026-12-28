---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. The heats and entropies are in the table of @lab:rfm-reading-k. If nothing else is said, gases are ideal, all heats hold for 25 °C, and "bar" is the whole pressure. A number without a source is our own round number. All plants here are on paper.

## First steps

::: exercise exr:rfm-two-numbers {level=1 kind=computation}
Graphite has $\Delta_\mathrm{f}H^\circ = 0$ and $S^\circ = 5.74$ J/(K mol). Methanol as a gas has $-200.66$ kJ/mol and 239.81 J/(K mol) [@wagman1968]. Find the turning temperature of each reaction, and say whether the products win above it or below it.

- *(a)* $\ce{C + H2O -> CO + H2}$, coal with steam.
- *(b)* $\ce{CH4 -> C + 2 H2}$, methane that falls apart.
- *(c)* $\ce{CO + 2 H2 -> CH3OH}$, methanol from synthesis gas.
- *(d)* Reaction *(b)* makes the black coat of @fig:rfm-carbon-on-ring. Is a furnace of 850 °C a safe place from it, by this number?
:::

::: exercise exr:rfm-read-k {level=1 kind=data}
Read the constant of the shift from @fig:rfm-shift-equilibrium.

- *(a)* What is $K$ at 200, 400 and 850 °C?
- *(b)* You begin with one mole of carbon monoxide and one mole of steam. The share $y$ reacts. Show that $K = y^2/(1-y)^2$.
- *(c)* Find $y$ for the three temperatures.
- *(d)* At which temperature does exactly half react? Read it from the graph, and compare it with the 705 °C of the simple rule.
:::

::: exercise exr:rfm-coal-tonne {level=1 kind=computation}
One tonne of hydrogen is made from coal. Count coal as pure carbon and use @eq:rfm-coal.

- *(a)* How many tonnes of carbon does the equation take?
- *(b)* How many tonnes of carbon dioxide does it give?
- *(c)* The reaction takes 90.1 kJ for each mole of carbon, and a mole of carbon that burns gives 393.5 kJ. How much more carbon has to burn, and how much carbon dioxide is it then in all?
- *(d)* By which factor is this more than the 6.58 t from methane?
:::

::: exercise exr:rfm-mixed-feed {level=1 kind=context}
Methane can also react with carbon dioxide: $\ce{CH4 + CO2 -> 2 CO + 2 H2}$. In @fig:rfm-problem-mixed-feed the partner of the methane is steam on the left end and carbon dioxide on the right end.

::: figure fig:rfm-problem-mixed-feed {fig=t4-03-problem-mixed-feed width=1}
For @exr:rfm-mixed-feed. The ratio of hydrogen to carbon monoxide, when all of the methane has reacted. The shift is left out.
:::

- *(a)* Read the ratio at both ends, and check each of them with its equation.
- *(b)* Methanol needs a ratio of 2. Which share of the partners must be carbon dioxide?
- *(c)* For iron from iron ore somebody wants a gas with a ratio of 1.5. Read the share.
- *(d)* A friend says: "So this plant eats carbon dioxide, and it is good for the air." What do you want to know before you agree?
:::

## Two ideas at once

::: exercise exr:rfm-ten-bar {level=2 kind=computation}
Use @fig:rfm-methane-left, with three moles of steam for one mole of methane.

- *(a)* How much of the methane reacts at 750 °C, at 1, 10 and 25 bar?
- *(b)* To which temperature must a tube at 25 bar go to reach what a tube at 10 bar reaches at 750 °C?
- *(c)* At 800 °C and 10 bar a program finds 0.866 mol of methane that has reacted, and 0.343 mol of carbon dioxide. List the moles of all five gases.
- *(d)* Compute the pressures of the five gases and test @eq:rfm-law. The constant is 169.
- *(e)* Test the shift in the same way. Its constant there is 1.08.
:::

::: exercise exr:rfm-why-two-beds {level=2 kind=context views=true}
Look at @fig:rfm-two-beds. A visitor asks: "Why is there a cooler in the middle? You throw heat away." Answer three times, each time in two or three sentences.

- *(a)* With what a thermometer shows along the way.
- *(b)* With what the molecules of carbon monoxide and water do in the hot bed and in the cool bed.
- *(c)* With @eq:rfm-shift-law and two values of $K$.
- *(d)* Is the heat of the cooler thrown away? Say what a plant could do with it.
:::

::: exercise exr:rfm-share-that-burns {level=2 kind=derivation}
In a plant with tubes the share $f$ of all the methane burns in the furnace, and $1 - f$ becomes hydrogen by @eq:rfm-sum-of-both. Only the share $q$ of the heat of burning reaches the reaction. The rest leaves through the chimney and the walls.

- *(a)* Show that $f = \dfrac{164.9}{802.3\,q + 164.9}$.
- *(b)* Show that one tonne of hydrogen then has $5.46/(1-f)$ tonnes of carbon dioxide.
- *(c)* Compute both for $q$ = 1, 0.6 and 0.3.
- *(d)* The real plants of the encyclopedia have 6.6 to 9.3 t. Which $q$ belongs to the upper end?
- *(e)* What happens to the number when $q$ gets small? Which end does the formula have for $q = 1$, and why can nobody go below it with this machine?
:::

::: exercise exr:rfm-oxygen-feed {level=2 kind=computation}
A plant makes one tonne of ammonia, $\ce{N2 + 3 H2 -> 2 NH3}$, from the gas of @fig:rfm-air-brings-nitrogen. For each mole of methane 0.30 mol of oxygen and 1.13 mol of nitrogen come in with the air, and 3.40 mol of hydrogen come out.

- *(a)* How many moles of nitrogen and of hydrogen does one tonne of ammonia need?
- *(b)* How many moles of methane is that, and how many tonnes? The furnace is not counted.
- *(c)* How many moles of oxygen are needed? How many cubic metres of air at 25 °C and 1 bar bring them? Air has 20.9 percent of oxygen.
- *(d)* For one mole of methane, how much heat does the burning give, and how much does the reforming take? What is missing?
- *(e)* Where does the missing heat come from?
:::

::: exercise exr:rfm-world-ammonia {level=2 kind=estimation}
The world makes about 185 million tonnes of ammonia in a year [@schueth2026].

- *(a)* Guess first: is the hydrogen in it a third, a sixth or a tenth of this mass?
- *(b)* Compute the hydrogen.
- *(c)* If all of it came from methane and nothing were lost, how much carbon dioxide would it be, first from the equation and then with the fire?
- *(d)* Another source gives 240 million tonnes of ammonia for 2023. How much hydrogen is that? Name two reasons why two honest sources can differ so much.
:::

::: exercise exr:rfm-check-a-sentence {level=2 kind=context}
*Check a sentence.* This one is invented, but you can find its like: "With hydrogen from natural gas the car has no exhaust."

- *(a)* What is right in it?
- *(b)* A car uses 1 kg of hydrogen for 100 km. How much carbon dioxide belongs to it if the hydrogen has 9.3 t for each tonne?
- *(c)* A car with petrol gives off about 2.3 kg of carbon dioxide for each litre and uses 6 L for 100 km. Compare. Take these as our round numbers.
- *(d)* What was left out in *(b)* and in *(c)*? Name one thing for each.
- *(e)* Write the sentence so that it is right and still short.
:::

## A long evening

::: exercise exr:rfm-pressure-and-share {level=3 kind=derivation views=true}
How does the pressure act on the share of methane that reacts? Leave the shift out, and begin with one mole of methane and *one* mole of steam. The share that has reacted at rest is $x$, and the whole pressure is $p$ in bar.

- *(a)* Draw the molecules in a small box: four of methane and four of water, and then the same box when half has reacted. Count the molecules in both.
- *(b)* Write the moles of the four gases with $x$, and then their pressures.
- *(c)* Show that $K = \dfrac{27\,x^4 p^2}{4\,(1-x^2)^2}$.
- *(d)* Solve it for $x$. (There is no need for a quadratic equation.)
- *(e)* Compute $x$ at 850 °C, where $K = 524$, for 1, 10 and 25 bar.
- *(f)* With the shift counted, the program gives 0.941, 0.664 and 0.494. Why is it always a little *less*? Look at what the shift does to the steam and to the hydrogen.
:::

::: exercise exr:rfm-best-steam {level=3 kind=computation}
At 850 °C and 25 bar the share of methane that reacts is 0.494, 0.686, 0.802, 0.874 and 0.919 for S/C = 1, 2, 3, 4 and 5 (@fig:rfm-steam-helps). Each mole of steam costs $a$ kJ of heat, and this is what cannot be got back. Each mole of methane that does *not* react costs 400 kJ, because it is worth less as a fuel than as a raw material. Both numbers are invented.

- *(a)* Write the cost for one mole of methane that has reacted, as a formula with S, $x$ and $a$.
- *(b)* Compute it for the five ratios with $a = 60$.
- *(c)* Do it again with $a = 30$, for a plant that uses its warm gas better.
- *(d)* Draw both rows. Where is the best ratio, and how sharp is it?
- *(e)* Plants go down to 2.5, but not to 1.5. Which thing from @sec:rfm-tubes is missing in this sum?
:::

::: exercise exr:rfm-wrong-row {level=3 kind=data}
A table of $\ln K$, made with heat capacities that follow the temperature, has been typed from a computer, and one number in it is wrong. We have put the fault in ourselves.

| °C | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 1000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $1000/T$ | 1.7447 | 1.4856 | 1.2934 | 1.1453 | 1.0276 | 0.9318 | 0.8524 | 0.7855 |
| reforming | −16.54 | −9.73 | −4.62 | −0.65 | 2.53 | 5.13 | 7.30 | 9.13 |
| shift | 3.71 | 2.50 | 1.63 | 0.98 | 0.67 | 0.08 | −0.24 | −0.51 |

- *(a)* Compute for both rows the slope between each pair of neighbours, and make a heat of reaction of it. That gives twice seven heats.
- *(b)* In which row does a heat jump, and at which temperature? Why do *two* heats go wrong and not one?
- *(c)* What should the number be? Find it from its two neighbours only.
- *(d)* What kind of typing fault may it have been?
- *(e)* The heats of reforming grow from left to right. Is that a fault too?
- *(f)* Would you have seen the fault in a graph of $K$ against the temperature with an ordinary axis?
:::

::: exercise exr:rfm-drinks {level=3 kind=context}
Suppose a plant makes 100 t of hydrogen a day from methane, and next to it a firm takes some of the pure carbon dioxide for drinks. One litre of a drink holds 7 g. All of this is invented.

- *(a)* How much pure carbon dioxide comes out of the washing in one day?
- *(b)* For how many bottles of 1.5 L is that enough? Suppose a town drinks 200,000 bottles a day. Which share of the gas does it take?
- *(c)* Natural gas becomes dear, and the plant stops for three months. Who notices it first, and who is surprised?
- *(d)* The owner of the plant says: "We sell our carbon dioxide, so it does not go into the air." Follow the carbon of one bottle for a week and answer him.
- *(e)* Name two ways in which the town can prepare, and one that costs nothing.
:::

::: exercise exr:rfm-pipe {level=3 kind=estimation}
How wide is the pipe that carries the gas to a plant for 2000 t of ammonia a day? Guess first: as wide as a finger, a dinner plate or a door?

- *(a)* How many moles of ammonia are made in one second? How many moles of hydrogen and nitrogen go into them?
- *(b)* The gas has 25 bar and 40 °C. How many cubic metres is it in one second?
- *(c)* Gases go through pipes with some 10 to 20 m/s. How wide is the pipe?
- *(d)* How wide would it be at 1 bar? What does this say about @sec:rfm-press?
- *(e)* How many tonnes of hydrogen go through this pipe in one day?
:::

::: exercise exr:rfm-last-bed {level=3 kind=derivation}
A plant puts three, four or five shift beds in a row, and the gas comes to rest in each of them. Does the last bed remember the beds before it?

- *(a)* In the shift three sums do not change, whatever it does: $A = n_\mathrm{CO} + n_\mathrm{CO_2}$, $C = n_\mathrm{CO} + n_\mathrm{H_2}$ and $D = n_\mathrm{H_2O} - n_\mathrm{CO}$. Give the reason for each.
- *(b)* Write $K$ with $A$, $C$, $D$ and $c = n_\mathrm{CO}$.
- *(c)* Show that for each $K$ there is exactly one $c$ between 0 and the smaller one of $A$ and $C$, if $D$ is positive. (What does the fraction do when $c$ grows?)
- *(d)* So what decides how much carbon monoxide leaves the last bed? What do the other beds do then?
- *(e)* The gas of @ex:rfm-tube-at-25-bar has $A = 0.802$, $C = 3.208$ and $D = 1.396$. Test that $c = 0.0196$ belongs to $K = 90$, the constant at 250 °C. How many percent of the dry gas is that? (There is still 0.198 mol of methane in it.)
:::
