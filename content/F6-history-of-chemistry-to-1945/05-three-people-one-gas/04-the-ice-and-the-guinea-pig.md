---
title: The Ice and the Guinea Pig
---

## Three walls and a tap {#sec:tpo-three-walls}

How do you weigh heat? You cannot put it on a pan. In the winter of 1782 to 1783 Lavoisier worked with Pierre-Simon de Laplace, a mathematician of 33, and Laplace had an idea that is so simple that one is almost angry about it. Ice that melts does not get warmer. It takes up the heat and turns it into water. So let the heat do its work on ice, and weigh the water.

One trouble is easy to see. The room is warm, too, and it also melts ice. The machine on Plate VI has an answer to it (@fig:tpo-plate-six). It has three spaces, one inside the other. In the middle is a cage of wire, and in it goes the thing that gives off heat. Around the cage is a jacket of ice. Around this is a second jacket of ice, and it has a tap of its own.

::: figure fig:tpo-plate-six {fig=f6-05-plate-six width=1}
Plate VI of the *Traité* of 1789: the ice machine, whole at the right, cut open at the left, from the top in the middle. Lavoisier gave it the name *calorimeter*. At the lower edge there is a scale in feet, and at the lower right the small letters.
:::

::: figure fig:tpo-ice-machine {fig=f6-05-ice-machine-3d width=0.9 interactive=tpo-ice-machine}
The machine opened, drawn again in simple shapes. On paper you see it from one side; on the screen you can turn it. The outer ice is grey, the inner ice is blue.
:::

Follow the heat in @fig:tpo-heat-as-ice. The warmth of the room comes from outside. It meets the outer ice, melts some of it, and stops there, for behind melting ice nothing gets warmer than ice. This water runs away through the tap at the side, and nobody counts it. The heat of the cage comes from inside. It meets the inner ice, melts some of it, and stops there. This water runs down into a vessel, and each drop of it counts.

::: figure fig:tpo-heat-as-ice {fig=f6-05-heat-as-ice width=0.85}
Two heats and two waters. The outer ice is a guard. Only the water of the inner ice goes onto the balance.
:::

Ice that guards ice: this is the whole trick. A Swede, Johan Carl Wilcke, had thought of melting snow for this purpose before them, and he had given it up, because the room always melted some of the snow as well. Lavoisier and Laplace learned of it after they had read their paper to the Academy, and they put it into a footnote. The idea was his before it was ours, they say, and the outer jacket is what we have added [@lavoisierlaplace1783]. Compare this footnote with the sentence on the three discoverers in @sec:tpo-letter.

::: example ex:tpo-how-tall (How tall is the machine?)
The plate has a scale. Three feet on it are as long as 447 dots of a copy with 1100 dots from side to side, and the machine is 510 dots high from the lid to the floor. How tall was it? And how wide was the cage, which has 81 dots?

*One foot.* $447/3 = 149$ dots. The old French foot has 12 inches of 2.71 cm, that is 32.5 cm.

*The height.* $510/149 = 3.4$ feet, and $3.4 \times 32.5 = 111$ cm.

*The cage.* $81/149 = 0.54$ foot, which is 18 cm.

*Check.* The rim reaches to the belt of a grown-up, so one can look into it from the top, and ice can be filled in without a ladder. In the cage there is room for a pot, a lamp, or a small animal.
:::

## A heat in pounds of ice {#sec:tpo-pounds-of-ice}

Lavoisier gives his heats as so many pounds of ice for one pound of fuel. We can turn them into joules, because we know today what it takes to melt one gram.

::: derivation der:tpo-heat-from-ice (From melted ice to the heat of burning)
Let the fuel have the mass $m_\text{fuel}$, and let it melt the mass $m_\text{ice}$ of the inner ice.

*All the heat goes into the ice.* The burning body and its gases cool down to 0 °C inside the machine, and no heat goes past the ice. So the heat $Q$ is the heat that has melted the ice: $Q = L\, m_\text{ice}$. Here $L$ is the heat that melts one gram of ice, 334 J [@osborne1939].

*For one gram of fuel.* Divide by the mass of the fuel:

$$q = \frac{Q}{m_\text{fuel}} = L\,\frac{m_\text{ice}}{m_\text{fuel}}$$

*The old units go away.* On the right stands a mass divided by a mass. Pounds by pounds, ounces by ounces, grams by grams: the ratio is the same. So we never need to know how heavy a pound was.
:::

That is why his results can be read today without any table. He had asked for a universal language of shares, and here he speaks it.

::: example ex:tpo-charcoal-and-ice (The heat of charcoal)
One pound of charcoal melted 96 pounds and 8 ounces of ice [@lavoisier1789, page 103]. What is the heat of burning for a gram? Today carbon has 32.8 kJ/g.

*The ratio.* 8 ounces are half a pound, so it is 96.5.

*The heat.* $96.5 \times 334 = 32{,}200$ J/g, or 32.2 kJ/g.

*Today.* One mole of carbon, 12.01 g, gives 393.5 kJ when it burns to carbon dioxide [@nistcarbondioxide2026]. That is $393.5/12.01 = 32.8$ kJ/g.

*Check.* The number of 1789 is lower by 2 percent. This was done with ice, in a cold room, more than two hundred years ago.
:::

Wonderful? Wait for the next one.

::: example ex:tpo-hydrogen-and-ice (The heat of hydrogen)
One pound of hydrogen melted 295 pounds, 9 ounces and 3 1/2 *gros* of ice [@lavoisier1789, page 104]. What is the heat for a gram? Today it is 141.8 kJ/g.

*The ratio.* 9 ounces are $9/16 = 0.5625$ pound. 3 1/2 *gros* are $3.5/128 = 0.0273$ pound. Together 295.59.

*The heat.* $295.59 \times 334 = 98{,}700$ J/g, or 98.7 kJ/g.

*Today.* 2.016 g of hydrogen give 285.8 kJ when liquid water forms [@nistwater2026]. That is $285.8/2.016 = 141.8$ kJ/g.

*Check.* The old number is lower by 30 percent, although it is given to half a *gros*. So many digits, and nearly a third of the heat is missing.
:::

Two numbers stand on neighbouring pages. One is wrong by 2 percent, the other by 30. Which one would *you* have trusted in 1789? Nothing on the page helps you. The bad number has even more digits than the good one. And for phosphorus the book has 100 pounds, which you can check yourself in @chk:tpo-ice.

::: figure fig:tpo-slider {fig=f6-05-melted-ice-slider width=0.9 interactive=tpo-melted-ice}
From pounds of ice to heat. The line is the formula of @der:tpo-heat-from-ice. Open marks are the values of 1789, full marks are those of today. On the screen you can move along the line.
:::

::: check chk:tpo-ice
One pound of phosphorus melted 100 pounds of ice. Today its heat of burning is 24.3 kJ/g [@nistphosphorusoxide2026]. By how many percent is the old number off, and in which direction? Find it with a calculation, and look then at @fig:tpo-check-ice.
:::

::: figure fig:tpo-check-ice {fig=f6-05-check-ice width=0.8}
For @chk:tpo-ice. Three fuels: the bar is the heat from the ice of 1789, the line across it is the value of today. The bar for phosphorus has no number on it.
:::

## One good number is not a good method {#sec:tpo-one-good-number}

So the machine gave one result that was too low, one that was too high, and one that was right. Is the right one skill or luck?

We can ask the authors. In the paper of 1783 they say about the charcoal, in our words: "We could do only one experiment on the heat that is set free in this burning." They say that it was done under rather good conditions, but that they will not be sure of it until they have done it again several times. And they add what they have to offer: less the result than the method [@lavoisierlaplace1783].

There is one more reason for care. For this single experiment we have found three numbers. The paper of 1783 has 6 pounds and 2 ounces of ice for one ounce of charcoal, which is a ratio of 98. The book of 1789 has 96 pounds and 6 ounces on page 68, and 96 pounds and 8 ounces on page 103. They lie close together, and the book does not say why they are not the same.

Three lessons follow, and they are good for each measurement that you will ever make.

- A single good agreement can be luck. Two tests with other fuels would have shown it.
- Digits are no proof. They show how somebody has reckoned and not how well he has measured.
- "They got it right" is something that only we can say, because we have a better number. In 1789 nobody had one.

In the book the hydrogen number goes on to be used. Lavoisier computes from it how much heat is still hidden in water. A wrong number does not stay at home.

## The animal in the cage {#sec:tpo-animal}

Now comes the other experiment, the one for which the machine has become famous. In place of the lamp they put a guinea pig.

An animal is warmer than the ice around it. It gives off heat for ten hours, and it is as warm at the end as it was at the beginning. A hot stone cannot do this. So the animal must *make* heat all the time. From what? An animal breathes in good air and breathes out fixed air, which is our carbon dioxide. Charcoal takes in good air and gives fixed air, too. The two men had a bold question: is it the same thing? Then the same amount of fixed air must go with the same amount of ice.

::: example ex:tpo-guinea-pig (Does the animal burn like charcoal?)
In ten hours the guinea pig melted 13 ounces, 1 *gros* and 13 1/2 grains of ice, as a mean of two experiments. In another vessel such an animal gave off about 224 grains of fixed air in ten hours. Charcoal melts 26.692 ounces of ice for each ounce of fixed air [@lavoisierlaplace1783]. Compare the two.

*The ice of the animal.* 1 *gros* and 13 1/2 grains are $85.5/576 = 0.15$ ounce. So it is 13.15 ounces.

*Its fixed air.* $224/576 = 0.389$ ounce.

*The ice of charcoal for the same fixed air.* $0.389 \times 26.692 = 10.4$ ounces.

*The ratio.* $10.4/13.15 = 0.79$. The burning of charcoal explains 79 percent of the heat.

*In units of today.* 13.15 ounces are 403 g of ice, and they take 134 kJ. In 36,000 seconds this is 3.7 W.

*Check.* A small lamp of a bicycle has about this power. And 79 percent is far too close to be an accident, and too far from 100 to be the end of the matter.
:::

::: figure fig:tpo-animal {fig=f6-05-animal-and-ember width=0.9}
The same fixed air, and nearly the same ice. The left bar is the glowing charcoal, the right bar is the guinea pig. The gap has three reasons. They knew two of them, the cold feet and the water of the breath, and they did not know the third one, the hydrogen in the food.
:::

They looked for the missing part. The feet and ears of the animal had become colder in the machine, and this heat was no new heat. Some water of its breath had run into the vessel. So they say that one should take off an ounce or two, or even more. Then the two numbers lie close together. Their sentence has become famous, and here it is in our words: "So breathing is a burning, a slow one, it is true, but otherwise perfectly like that of charcoal" [@lavoisierlaplace1783].

::: remark rem:tpo-today-breath (What we know today)
The sentence was right in the main point and wrong in two details. The burning is not in the lungs, as they thought. It goes on in the cells of the whole body, and the blood carries the gases. And the food is not pure carbon. It has hydrogen in it, which burns to water and gives heat without any fixed air. For glucose the heat is 468 kJ for each mole of carbon dioxide [@nistglucose2026], and for charcoal it is 393.5. With glucose the 224 grains would stand for 12.4 ounces of ice, and that is 94 percent of what they found.
:::

They write that the animal did not seem to suffer in these experiments. It sat in a cage between walls of ice for more than ten hours, and it did not choose this. We report it because the numbers cannot be told without it. Today the same question is asked with a gas meter in a room where the animal, or the athlete, is warm.

## The substance that was none {#sec:tpo-caloric}

What did they think they were measuring? In the paper of 1783 the two authors give two answers side by side. Perhaps heat is a fluid that goes into bodies and comes out again. Perhaps heat is the motion of the smallest parts, which we cannot see. They do not choose, for their sums are the same in both cases. That is wise. In the book of 1789 Lavoisier has a name for the first answer, and the name stands in his list of substances.

::: definition def:tpo-caloric (Caloric)
**Caloric** was the name for a fluid without a weight that was thought to be the cause of heat. It goes between the parts of a body and drives them apart; so ice melts and water turns into steam. No such substance exists.
:::

It explained many things at once. A gas was for Lavoisier a base joined with much caloric. When oxygen gas goes into the metal, the caloric comes free, and the fire is hot. This is why he says that the metal takes "the base" of the good air. In his system the heat of a flame does not come from the fuel but from the oxygen gas.

He was careful with it all the same. One is not obliged to take it for a real substance, he writes; it is enough to think of it as "the repulsive cause, whatever that may be, which separates the particles of matter from each other" [@lavoisier1790, part I, chapter I].

Which of the two answers has won? The second one. Heat is no substance. It is energy that goes from a hot body to a colder one, and in the bodies it is the motion of the particles and the energy of their bonds. Only the unit has kept the old word: a calorie is a piece of caloric. The conversion of ice to joules in @der:tpo-heat-from-ice does not care what heat is, and so it has outlived the theory.

So here is a man who has driven the phlogiston out of chemistry, and he lets another weightless thing in by the back door. It even has a place of honour in his most famous table. What else is in it?
