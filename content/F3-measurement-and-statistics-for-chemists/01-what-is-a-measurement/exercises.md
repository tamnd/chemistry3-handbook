---
title: Problems
---

Problems with one star use one idea of the chapter, and those with two stars join two. Three stars can take an evening, and each of these has a hint in the solutions. Ask first in each problem: is this about the question, the step, the zero, the factor or a mistake?

## First steps

::: exercise exr:val-which-measurand {level=1 kind=context}
Which of these name a measurand well enough for a stranger? Say what is missing in the others. (a) The salt in the soup. (b) The mass of water that one litre of air holds at 20 °C, when no more goes in. (c) The boiling point of ethanol. (d) The mass of this coin at noon today. (e) The length of the coast of Vietnam. (f) How sour vinegar is.
:::

::: exercise exr:val-three-instruments {level=1 kind=data views=true}
@fig:val-problem-three-instruments has a ruler, a glass cylinder and a display. Read all three. Guess tenths of a step where you can. Write each result with its unit and with the standard uncertainty that comes from the reading, and say which step you used. Then draw the range of the display on a number line.
:::

::: figure fig:val-problem-three-instruments {fig=f3-01-problem-three-instruments width=1}
For @exr:val-three-instruments. (a) A bar at a ruler with marks at each millimetre. (b) Water in a cylinder with marks at each millilitre. (c) A display that rounds.
:::

::: exercise exr:val-thermometer-step {level=1 kind=computation}
A digital thermometer has steps of 0.1 °C, and it rounds. What is the standard uncertainty that the step leaves in one reading? You read 21.4 °C in the morning and 21.5 °C at noon. What are the smallest and the largest rise that these two displays allow?
:::

::: exercise exr:val-kilogram-of-water {level=1 kind=computation}
What is the volume of 1.000 kg of water at 10 °C and at 30 °C? The densities are 0.99970 and 0.99565 g/mL. A cook measures 1 L of water with a jug that has marks at each 50 mL. Does the temperature of the water matter to the cook?
:::

::: exercise exr:val-which-way {level=1 kind=context}
Some displays round, some cut off, and some jump up at the start of a new step. What do these five do, and where does the true value lie? (a) The taximeter, which adds the next 0.50 euros when you begin a new piece of the way. (b) A clock with hours and minutes. (c) The kilometre counter of a car. (d) The age of a person. (e) A postage table: "up to 20 g, up to 50 g, up to 100 g".
:::

::: exercise exr:val-stopped-clock {level=1 kind=context}
"My clock stands still, and it is better than one that is a minute slow", says a friend. "Mine is exactly right twice a day." What is the error of each of the two clocks during a day, and what is its uncertainty for somebody who looks at it? Which one do you want?
:::

## Two ideas at once

::: exercise exr:val-zero-and-factor {level=2 kind=computation}
A scale shows 106.0 g for a standard of 100.0 g and 514.0 g for a standard of 500.0 g (@fig:val-problem-zero-and-factor). Find its factor and its zero. A box gives the display 310.0 g. What is its mass? By how much would you be wrong if you only pressed "zero" and trusted the factor?
:::

::: figure fig:val-problem-zero-and-factor {fig=f3-01-problem-zero-and-factor width=0.8}
For @exr:val-zero-and-factor. Two standards and a box on one scale. The dashed line is a scale without a fault. The numbers are made up.
:::

::: exercise exr:val-one-mass-is-not-enough {level=2 kind=derivation}
Show that a single known mass can never give you both the factor $c$ and the zero $z$ of a scale, however carefully you weigh it. Then find the formulas for $c$ and $z$ from two known masses $m_1$ and $m_2$ with the displays $R_1$ and $R_2$. Which two masses would you choose, and why?
:::

::: exercise exr:val-three-tares {level=2 kind=data views=true}
You bake, and the scale stays on all the time. @fig:val-problem-three-tares has its display. A bowl goes on, you press "tare", flour comes in, you press "tare", milk comes in. At the end you take everything off at once. Find the masses of the bowl, the flour and the milk. Why is the last display negative, and what does it tell you? Draw the mass that lies on the pan during the same time.
:::

::: figure fig:val-problem-three-tares {fig=f3-01-problem-three-tares width=0.85}
For @exr:val-three-tares. The display of a kitchen scale during ten minutes of baking. The two arrows are the moments when "tare" was pressed. The numbers are made up.
:::

::: exercise exr:val-last-digits {level=2 kind=data}
@fig:val-problem-last-digits counts how often each digit stands at the last place of the 95 results of the class. If a die with ten sides had thrown these digits, each would come about 9.5 times, and such a count typically misses this by about 3. Do the counts look like throws of a die? What does this say about the fourth decimal of the class? Would you expect the same for the second decimal?
:::

::: figure fig:val-problem-last-digits {fig=f3-01-problem-last-digits width=0.85}
For @exr:val-last-digits. The last digits of 95 results for the thickness of one sheet. The dashed line is what a fair die with ten sides gives on the average. Data: [@youden1984, Table 2].
:::

::: exercise exr:val-how-many-sheets {level=2 kind=estimation}
You read a ruler to the nearest millimetre and guess no tenths. How many sheets must be in the stack, so that the step leaves only 0.0001 mm for one sheet? How thick is this stack? Would you then know the thickness of one sheet to 0.0001 mm?
:::

::: exercise exr:val-without-the-low-one {level=2 kind=data}
Student D has the four results 0.0655, 0.0683, 0.0714 and 0.0746 mm, and her mean is the lowest of the class. (The 0.0466 of student U is left out of all means here.) Without her four the mean of the class goes from 0.0771 to 0.0774 mm. A friend says: "Leave her out, she did it badly." Look at the four numbers in the order in which she got them. What could have happened? Is the class better without her?
:::

## An evening's work

::: exercise exr:val-cut-off {level=3 kind=derivation}
A display cuts off and does not round. It shows $R$ for all values from $R$ to $R + d$. Find the mean of the distance between the true value and $R$, and the root of its mean square. Then do the same for the distance from the middle $R + d/2$. You can cut the step into $K$ pieces as in @der:val-step. Show that the squares fit together: the mean square from the edge is the mean square from the middle, plus the square of half a step.
:::

::: exercise exr:val-grain-of-rice {level=3 kind=estimation}
You have one kitchen scale with steps of 1 g and a bag of rice. Find the mass of a single grain to about 5 percent. How many grains do you need, if a grain has about 0.02 g? And what is the measurand: the mass of a grain, or something else?
:::

::: exercise exr:val-letter-by-drops {level=3 kind=computation}
How can a scale with steps of 1 g weigh a letter to a few hundredths of a gram? @fig:val-problem-letter-by-drops shows the way. A cup of water stands on the scale. You add drops until the display jumps from 100 to 101 g. Now you lay the letter on the pan beside the cup, and the display says 119 g. You add drops again, and after the 13th it jumps to 120 g. From an earlier count you know that one drop has 0.048 g. What is the mass of the letter? How uncertain is it?
:::

::: figure fig:val-problem-letter-by-drops {fig=f3-01-problem-letter-by-drops width=1}
For @exr:val-letter-by-drops. The mass on the pan, drop by drop, and the two moments when the display jumps. The numbers are made up.
:::

::: exercise exr:val-at-most-fifty {level=3 kind=context}
A rule says that a parcel of a certain kind has "at most 50 g". A shop has a scale with steps of 1 g that rounds. At which displays is the parcel surely allowed, at which is it surely too heavy, and where can you not tell? The shop must never send a parcel that is too heavy. What should it do, and what does this cost the honest customer? What would change with a scale whose steps are 0.1 g?
:::

::: exercise exr:val-finer-is-worse {level=3 kind=context}
Invent a case in which a display with more digits makes a result worse, though the instrument behind it is the same. Think of the person who reads it, and of what he or she does next. Then invent a case in which the last digits, which "mean nothing", are of great use.
:::
