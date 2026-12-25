---
title: Problems
---

One star is a first step. Two stars need two ideas, or an idea and data. Three stars can take an evening, and each of them has a hint in the solutions. *If it were not there:* say what the number would be without the substance. *Which box?* Find the part of the instrument that is to blame. *What would you pay for?* Choose with a reason, and say what you give up. Data with the word "model" are invented for the problem.

## First steps

::: exercise exr:msp-two-sugars-run {level=1 kind=computation}
In a spray sugar takes a sodium ion with it. The ion of glucose is $\ce{C6H12O6Na+}$ with 203.053, and the ion of table sugar is $\ce{C12H22O11Na+}$ with 365.105. The push is 15,000 V, and the tube is 1.500 m long.

- *(a)* Find the speed of each ion.
- *(b)* Find both times.
- *(c)* The mass grows by a factor of 1.80. By which factor does the time grow?
:::

::: exercise exr:msp-empty-enough {level=1 kind=computation}
At $10^5$ Pa and 25 °C the mean way of a molecule in air is 58 nm.

- *(a)* Find the mean way at 0.2 Pa and at 0.002 Pa.
- *(b)* An ion must fly 1.5 m. At which pressure is the mean way as long as this?
- *(c)* You want 9 of 10 ions to arrive without a hit. Which pressure do you need now?
:::

::: exercise exr:msp-two-charges {level=1 kind=context views=true}
Now and then a molecule of caffeine (194.0804) takes two protons in place of one (1.0073 each).

- *(a)* Where does this ion stand in the spectrum?
- *(b)* Where does the ion with one ¹³C atom stand, and how large is the step?
- *(c)* Which of the two ions, with one proton or with two, is faster after the same push?
- *(d)* Draw it three times: what a person sees on the screen, two ions on their way through the tube, and the formula with the charge.
:::

::: exercise exr:msp-which-room {level=1 kind=context}
*Which box?* Use @fig:msp-three-pumps-in-a-row. Four complaints come from one laboratory. Name for each the place that you look at first, and give a reason.

- *(a)* The signal gets smaller from day to day, for all substances.
- *(b)* The pressure in the last room is ten times too high.
- *(c)* All masses are too high by 0.3, in the standard too.
- *(d)* Pure water gives a strong line of caffeine, directly after a strong coffee.
:::

## Two ideas

::: exercise exr:msp-one-hill-two-formulas {level=2 kind=data}
A sample that smells of fruit gives the hill of @fig:msp-problem-two-ions (model). Its middle is at $131.1065 \pm 0.0030$. Three formulas are on the list.

| Ion | $\ce{C6H11O3+}$ | $\ce{C7H15O2+}$ | $\ce{C8H19O+}$ |
| --- | ---: | ---: | ---: |
| exact $m/z$ | 131.0703 | 131.1067 | 131.1430 |

- *(a)* Read the width of the hill at half of its height, and find the resolution.
- *(b)* Which formula fits, if only one ion is there?
- *(c)* A few percent of the lightest of the three could hide in the hill. How many percent, before the middle leaves the error?
- *(d)* Which resolution do you need to see two hills?
- *(e)* The formula is now sure. Do you know which fruit it is?
:::

::: figure fig:msp-problem-two-ions {fig=a3-10-problem-two-ions width=1}
For @exr:msp-one-hill-two-formulas. One hill, and three formulas below it (model).
:::

::: exercise exr:msp-a-scale-from-two {level=2 kind=data}
Look at @fig:msp-problem-flight-page. The page comes from a tube of unknown length, with an unknown push. Two hills are known: a piece of caffeine with 110.0712 arrives at 7.460 µs, and caffeine with 195.0877 at 9.912 µs. The scale is $\sqrt{m/z} = k\,(t - t_0)$.

- *(a)* Find $k$ and $t_0$.
- *(b)* The third hill lies at 10.111 µs. Find its $m/z$, and the error if each time is good to 0.001 µs.
- *(c)* Which ion of @exr:msp-two-sugars-run can it be?
- *(d)* Would you use this scale for an ion at 900?
:::

::: figure fig:msp-problem-flight-page {fig=a3-10-problem-flight-page width=1}
For @exr:msp-a-scale-from-two. A page of a time-of-flight instrument (model). Two hills are known, and one is not.
:::

::: exercise exr:msp-blank-after-coffee {level=2 kind=data}
*If it were not there. Which box?* An instrument with one set of rods watches 195. The areas are a model.

| Run | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sample | water | strong coffee | weak tea | water | water | water | weak tea |
| Area | 20 | 100,000 | 5,400 | 300 | 60 | 20 | 3,900 |

- *(a)* What would the number of the tea be if it had no caffeine? Give two answers, one for run 3 and one for run 7.
- *(b)* Where does the extra area in run 3 come from? Which of the five boxes is to blame?
- *(c)* May you subtract something from run 3 and keep it?
- *(d)* Write a better order for these samples.
:::

::: exercise exr:msp-tea-swallows {level=2 kind=data}
A tea and a standard in water both get the same amount of the twin with three ¹³C atoms. The areas are a model.

| | caffeine, 195 to 138 | twin, 198 to 140 |
| --- | ---: | ---: |
| standard, 1.00 mg/L | 8,000 | 10,000 |
| tea, diluted | 6,000 | 5,000 |

- *(a)* Which part of the signal does the tea swallow?
- *(b)* Which result do you get without the twin, and which one with it?
- *(c)* You dilute the tea ten times more and add the same amount of the twin. The twin now gives 9,500. What does this tell you?
- *(d)* What do you pay for this dilution?
:::

## An evening each

::: exercise exr:msp-the-push-takes-time {level=3 kind=derivation}
In @der:msp-flight the push takes no time. Now the ion starts at rest and is pushed evenly over a distance $d$ by the voltage $U$. Then it flies through the empty length $L$.

- *(a)* Show that the time in the push is $2d/v$, where $v$ is the speed at its end.
- *(b)* Show that $t = (L + 2d)\sqrt{m/2zeU}$.
- *(c)* By how much is a flight longer with $L = 1.000$ m and $d = 0.020$ m? Give it for caffeine of @ex:msp-flight-of-caffeine.
- *(d)* A laboratory makes its scale with two known ions and has never heard of $d$. Are its masses wrong?
:::

::: exercise exr:msp-longer-or-stronger {level=3 kind=derivation}
You want a better resolution from a tube, and the clock stays as it is: two arrivals are told apart when they differ by $\Delta t$.

- *(a)* Start from $t = L\sqrt{m/2zeU}$ and derive $R = t/2\Delta t$ for small differences.
- *(b)* Write $R$ with $L$, $U$ and $m$. What do you gain with a tube of double length, and what with half of the voltage?
- *(c)* With (b) a small voltage looks best. But the ions do not all start at rest. They have energies that differ by $\delta$. Show that this spread sets a limit: $R \le zeU/\delta$.
- *(d)* Compute both limits for caffeine with 1.000 m, $\Delta t = 1.0$ ns and $\delta = 0.5$ eV, at 20,000 V and at 2,000 V. Which push do you take?
:::

::: exercise exr:msp-how-far-does-it-fall {level=3 kind=estimation}
Do heavy ions fall down on their way?

- *(a)* How far does an ion fall in 7.11 µs? Compare it with the size of an atom.
- *(b)* Does the answer depend on the mass?
- *(c)* How long would the tube have to be for a fall of 1 mm, at the speed of 141,000 m/s?
- *(d)* An ion does not start quite at rest. Estimate how far the heat motion at 25 °C carries it to the side in the same time. The mean square speed in one direction is $k_\mathrm{B}T/m$. Compare it with (a).
- *(e)* What should the builder of a tube worry about?
:::

::: exercise exr:msp-ten-thousand-waters {level=3 kind=context}
*What would you pay for?* Look at @fig:msp-analysers-side-by-side. A waterworks wants to know the caffeine in 10,000 samples of river water in a year, as a sign of waste water. A second laboratory has 20 samples and wants to know *what* is in them.

- *(a)* Choose an instrument for the waterworks. Which of its properties do you pay for, and which ones do you give up?
- *(b)* Choose one for the second laboratory.
- *(c)* The line works on 250 days, for 20 hours each. One fifth of all runs are blanks and standards. How many minutes may one run take?
- *(d)* After a year somebody asks the waterworks for a second substance in the old records. Which of the two instruments could answer?
:::

::: exercise exr:msp-is-the-ratio-right {level=3 kind=data}
A laboratory watches two pairs, 195 to 138 and 195 to 110. In the standard the second one has 0.110 of the first (compare the middle record of @fig:msp-caffeine-breaks). It accepts a sample when the ratio is right within one fifth. Each count carries the root of itself as its error, and the ground of about 10 counts is already taken away. All counts of the samples are a model.

| Sample | 195 to 138 | 195 to 110 |
| --- | ---: | ---: |
| A | 5,000 | 560 |
| B | 4,200 | 1,400 |
| C | 90 | 25 |

- *(a)* Find the three ratios.
- *(b)* Which samples pass the rule?
- *(c)* What is a likely story for B? How much of the caffeine is still sure?
- *(d)* What may you say about C?
- *(e)* All three have the right time in the column. Does this change (c)?
:::

::: exercise exr:msp-a-leak {level=3 kind=data}
*Which box?* An instrument with an electron source runs without any sample. The heights are a model.

| $m/z$ | 18 | 28 | 32 | 40 |
| --- | ---: | ---: | ---: | ---: |
| last month | 900 | 40 | 2 | 0 |
| today | 950 | 3,900 | 1,050 | 46 |

- *(a)* Which substances stand behind the four lines?
- *(b)* Subtract last month. Which ratios do you get between the new parts of 28, 32 and 40?
- *(c)* Dry air has 78.1 percent nitrogen, 20.9 percent oxygen and 0.93 percent argon. What has happened?
- *(d)* Somebody says "the pump is too weak today". Which number speaks against it?
- *(e)* Why is water always there?
- *(f)* Where in @fig:msp-three-pumps-in-a-row would a small leak do the greatest harm?
:::

::: exercise exr:msp-banana-and-pear {level=3 kind=context views=true}
Two esters, both $\ce{C7H14O2}$, smell of banana and of pear drops. The first is made of acetic acid and an alcohol with five carbon atoms. The second is made of propanoic acid and butanol.

- *(a)* Draw both molecules. What does an instrument with a very high resolution say about them, before anything breaks?
- *(b)* An ester often breaks beside the C=O, and the part with the C=O keeps the charge (@sec:frg-oxygen). Which $m/z$ do you expect for each?
- *(c)* The ion $\ce{C4H9+}$ has 57.0699. Which instrument tells it from the piece in (b)? Give the resolution.
- *(d)* Name a second proof that needs no mass at all.
- *(e)* A newspaper writes: "The instrument smelled the banana." Write a better sentence.
:::
