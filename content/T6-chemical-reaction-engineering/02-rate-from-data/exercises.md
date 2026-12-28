---
title: Problems
---

One star is one idea in a new case. Two stars need two ideas, or an idea and data. For three stars you find the way yourself, and there is a hint in the solutions. Write down a guess before you compute. All numbers are invented, except those of the enzyme. Take $R = \qty{8.314}{J/(mol.K)}$.

## First steps

::: exercise exr:rfd-name-the-tool {level=1 kind=context}
Batch, tank at rest, long tube or thin bed? Name the tool, and say in half a sentence why.

- *(a)* You have one flask of an expensive solution and one afternoon. You want to see how the reaction goes from the start to the end.
- *(b)* You want one rate at exactly 0.10 mol/L, and there is plenty of cheap feed.
- *(c)* You have grains of a catalyst and an instrument that sees 0.01 percent. You want the rate at the inlet mixture.
- *(d)* You want to know if a pipe that is already there will do the job at next month's flow.
- *(e)* Your instrument needs ten minutes for one reading, and the reaction is half over in two.
:::

::: exercise exr:rfd-order-from-two-rates {level=1 kind=computation}
At 0.20 mol/L a rate is 0.012 mol/(L min), and at 0.40 mol/L it is 0.034.

- *(a)* What is the order?
- *(b)* Each rate has an error of 4 percent. How large is the error of the order?
- *(c)* What rate do you expect at 1.0 mol/L?
- *(d)* Why should you measure at 1.0 mol/L all the same?
:::

::: exercise exr:rfd-slope-with-unit {level=1 kind=data}
::: figure fig:rfd-problem-slope {fig=t6-02-problem-slope width=1}
A batch with one tangent. The numbers are invented.
:::

- *(a)* Read two points of the tangent in @fig:rfd-problem-slope, far apart from each other. Give its slope with the unit.
- *(b)* Give the rate at the point of contact in mol/(L min) and in mol/(L s).
- *(c)* A friend takes two points of the tangent that are close together. What is wrong with this?
- *(d)* The law is of order one. Compute $k$ from the rate and the concentration at the point of contact.
:::

::: exercise exr:rfd-half-life-from-a-line {level=1 kind=computation}
A plot of $\ln c$ against the time is straight to the end, and its slope is −0.0231 per minute.

- *(a)* Give $k$ and the half-life.
- *(b)* What space time does a tube need for 90 percent?
- *(c)* And a stirred tank?
- *(d)* The true constant is 5 percent lower than this one. By how much is the conversion of the tank in (c) wrong? Use @eq:rfd-forgiven.
:::

## A little more

::: exercise exr:rfd-ea-from-four {level=2 kind=computation views=true}
::: figure fig:rfd-problem-four-temperatures {fig=t6-02-problem-four-temperatures width=1}
Four constants on the axes of Arrhenius. The numbers are invented.
:::

A first-order constant is 0.0040 at 300 K, 0.0110 at 310 K, 0.0220 at 320 K and 0.0540 at 330 K, all in 1/min.

- *(a)* Compute $E_\mathrm{a}$ from the two outer points.
- *(b)* Each constant has an error of 5 percent. How large is the error of your value?
- *(c)* Compute $E_\mathrm{a}$ from the two middle points only. Is there a contradiction to (a)?
- *(d)* What is $k$ at 340 K, and what space time does a tank for 90 percent need there?
- *(e)* Say in words what $E_\mathrm{a}$ tells about the molecules, about the line and about the vessel.
:::

::: exercise exr:rfd-measure-the-product {level=2 kind=derivation}
In a step A → B with $c_\mathrm{B} = 0$ at the inlet you may measure A at both ends, or B at the outlet. The instrument for A has the error $a\,c_0$ at each reading. The instrument for B has the error $b\,c_\mathrm{B}$, a share of what it reads.

- *(a)* Give $\Delta r/r$ for both ways.
- *(b)* For which $X$ are they equally good? Compute it for $a = b = 0.01$.
- *(c)* A real instrument for B also has a floor $f\,c_0$: it cannot see less. Write $\Delta r/r$ with both parts, and draw a sketch against $X$.
- *(d)* A tenth of A turns into a substance D that nobody looks for. What does each way report?
:::

::: exercise exr:rfd-repeat-that-does-not-repeat {level=2 kind=data}
::: figure fig:rfd-problem-drift {fig=t6-02-problem-drift width=1}
Seven rates in the order in which they were measured. Three of them belong to the same concentration.
:::

Seven runs were made one after the other. The rates are in mol/(L min).

| Run | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $c$, mol/L | 0.40 | 0.20 | 0.60 | 0.40 | 0.80 | 0.50 | 0.40 |
| rate | 0.0200 | 0.0097 | 0.0282 | 0.0183 | 0.0354 | 0.0215 | 0.0167 |

- *(a)* Which three runs show the drift? By how many percent does the rate fall with each run?
- *(b)* Bring all seven rates to the state of run 1.
- *(c)* What is the order, before and after the repair? Use runs 2 and 5.
- *(d)* The repair takes something for granted. What?
:::

::: exercise exr:rfd-three-flows {level=2 kind=computation}
A tank of 3.0 L has a feed of 1.00 mol/L. At rest its outlet shows 0.80 mol/L at 600 mL/min, 0.57 at 200 mL/min and 0.25 at 50 mL/min.

- *(a)* Compute the three rates.
- *(b)* Which order fits, and what is the constant?
- *(c)* How much feed did the three points cost, if you wait for three space times each?
- *(d)* The outlet at 50 mL/min was read after one hour. Would you use this point?
:::

::: exercise exr:rfd-stopped-at-thirty {level=2 kind=data}
A run was stopped when 30 percent of A had reacted. It has eight readings with an error of 1 percent. The computer says: "Second order fits better than first order."

- *(a)* Read from @fig:rfd-how-far-to-run how often the *wrong* law fits better at 30 percent. The figure is for a true second order. For a true first order the share is nearly the same.
- *(b)* Before the run you thought that both orders were equally likely. How sure may you be now that it is second order?
- *(c)* Two more flasks are made in the same way, and both say "second order" too. How sure are you now?
- *(d)* What would have been cheaper than two more flasks?
:::

::: exercise exr:rfd-check-r-squared {level=2 kind=context}
*Check a sentence.* We wrote this for the book. "We followed the reaction for 40 minutes and drew $\ln c$ against the time. $R^2$ is 0.99, so the reaction is of first order. We therefore built the tank for 95 percent of conversion with this constant."

- *(a)* What does $R^2 = 0.99$ say, and what does it not say?
- *(b)* Which number is missing, without which nobody can judge the sentence?
- *(c)* The word "therefore" makes two steps at once. Which ones?
- *(d)* Write the sentence so that you would sign it.
:::

## Find the way

::: exercise exr:rfd-best-step {level=3 kind=derivation}
A first-order reaction runs in a thin bed. Each reading has the error $a\,c_0$, and the rate is given to the *inlet* concentration.

- *(a)* Show that the bend makes the rate too small by about $X/2$ of itself.
- *(b)* Add noise and bend as squares, and find the step $X$ with the smallest sum.
- *(c)* Show that noise and bend are equal at this step.
- *(d)* Compute the best step and its error for $a = 0.01$ and for $a = 0.001$. Compare with @fig:rfd-error-against-step and with the 5 percent of the textbook.
:::

::: exercise exr:rfd-side-reaction-that-hides {level=3 kind=data}
Two students follow one flask with $c_0 = 1.00$ mol/L. One measures A, and the other measures B.

| $t$, min | 0 | 20 | 40 | 60 |
| --- | ---: | ---: | ---: | ---: |
| A, mol/L | 1.00 | 0.77 | 0.59 | 0.46 |
| B, mol/L | 0.00 | 0.18 | 0.31 | 0.42 |

- *(a)* The first student fits A and finds a constant of order one. Which one?
- *(b)* The second one takes the first step of B and says that the constant is 0.009 per minute. Who is right?
- *(c)* What is missing in the sum of A and B? How does the missing part grow?
- *(d)* Give the two constants of A → B and A → C, both of order one.
- *(e)* A tube shall make 0.70 mol/L of B from this feed. Which answer does each student give, and which is right?
:::

::: exercise exr:rfd-agree-in-one-vessel {level=3 kind=derivation views=true}
A stirred tank turns half of A into B. Somebody says that the reaction is of order one, and somebody else says order two. Both choose their constant so that this tank comes out right.

- *(a)* Give $k\tau$ and $k_\mathrm{II}c_0\tau$.
- *(b)* What does each of them say for a *tube* with the same $\tau$? Could you tell them apart with one reading of 1 percent?
- *(c)* What does each of them say for the space time of a tank with 90 percent, in units of the old $\tau$?
- *(d)* Name one measurement that ends the quarrel, and say how large the difference will be.
- *(e)* Explain with molecules why the two tanks for 90 percent are so different. Use the word "partner".
:::

::: exercise exr:rfd-same-dye-later {level=3 kind=data}
::: figure fig:rfd-problem-same-dye-later {fig=t6-02-problem-same-dye-later width=1}
Runs 802 and 1003 of the enzyme. The second one is drawn once as it is, and once moved to the left by 36 s. Data: [@frere2023].
:::

Run 1003 began with 63.5 µmol/L of dye. After 36 s it has 50.90 left. Run 802 began with 50.76. So the two solutions now hold the same dye, but one of them also holds 12.6 µmol/L of *product*, and its enzyme has worked for 36 s.

- *(a)* Compute how much dye each of the two loses in the next 24 s. Use the table of @lab:rfd-eighteen-runs.
- *(b)* What would you see if the product slowed the enzyme down?
- *(c)* What would you see if the enzyme died within a minute?
- *(d)* What do the two runs say about both ideas, and how surely? The error between two runs is about 5 percent.
- *(e)* Why is this a good test before one builds a tank for this enzyme?
:::

::: exercise exr:rfd-how-many-for-two {level=3 kind=estimation}
A constant has an error of 5 percent, and you want $E_\mathrm{a}$ to 2 kJ/mol. The temperatures lie round 320 K.

- *(a)* You can go 5 K up and down. How many pairs of runs do you need?
- *(b)* And if you can go 10 K, 15 K or 20 K up and down?
- *(c)* Write a rule: how does the number of runs depend on the distance?
- *(d)* What is the danger of the widest pair?
- *(e)* You have only 10 K, and time for four pairs. By how much must the error of a constant shrink?
:::

::: exercise exr:rfd-warm-thermometer {level=3 kind=derivation}
A thermometer always reads 1 K too high. The true activation energy is 80 kJ/mol.

- *(a)* The bath shows 321 K. By how much is the constant wrong that you write down for 321 K?
- *(b)* You measure at two readings, 306 and 336 K. Which $E_\mathrm{a}$ do you find?
- *(c)* Show that the error of $E_\mathrm{a}$ is about $2\,\delta/T$ of itself, with $\delta$ for the error of the thermometer.
- *(d)* A tank is built from your constant, and it has the same thermometer. Is it wrong?
- *(e)* What does (d) teach about the instruments of a laboratory and of a works?
:::
