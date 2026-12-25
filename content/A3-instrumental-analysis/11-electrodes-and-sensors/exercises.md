---
title: Problems
---

One star is a first step. Two stars need two ideas, or an idea and data. Three stars can take an evening, and each of them has a hint in the solutions. *If it were not there:* say what the number would be without the substance. *Which box?* Find the part of the instrument that is to blame. *What would you pay for?* Choose with a reason, and say what you give up. All readings are a model, invented for the problem. The temperature is 25 °C if nothing else is said.

## First steps

::: exercise exr:sen-first-scale {level=1 kind=computation}
A stick gives −4.0 mV in the buffer with pH 7.00 and 170.0 mV in the buffer with pH 4.00. In a cup of cold tea it gives 112.0 mV.

- *(a)* Find the slope, in millivolts and in percent of the perfect one.
- *(b)* Find the pH of the tea.
- *(c)* Each reading is uncertain by 1 mV. How uncertain is the pH?
:::

::: exercise exr:sen-cold-cup {level=1 kind=computation}
A perfect stick stands in a cold cup with pH 4.00 at 5 °C (@fig:sen-warm-and-cold). The liquid in the bulb has pH 7.00.

- *(a)* Find the slope at 5 °C from $RT\ln 10/F$.
- *(b)* Which voltage does the stick give?
- *(c)* The meter believes that the cup has 25 °C. Which pH does it show?
- *(d)* Which cup would be read rightly at every temperature?
:::

::: exercise exr:sen-which-charge {level=1 kind=context views=true}
Four electrodes go from a solution into another one with ten times more of their ion. The voltage changes by +59.2, −59.2, +29.6 and −29.6 mV.

- *(a)* Which charge has each ion?
- *(b)* Name an ion for each of the first three. Use only ions of water, food or salt.
- *(c)* Draw the second one three times: what a person sees at the box, ions on both faces of the membrane, and a point that moves along a line.
:::

::: exercise exr:sen-volt-or-ampere {level=1 kind=context}
Use @fig:sen-volts-or-amperes. Which kind of sensor would you take, one of voltage or one of current?

- *(a)* Fluoride in drinking water, between 0.1 and 10 mg/L. An error of 5 percent is allowed.
- *(b)* Oxygen in the tank of a fish shop, all day.
- *(c)* A single drop of juice on a small plate, and nothing of it may be lost.
- *(d)* Sugar in orange juice to 2 percent.
:::

## Two ideas

::: exercise exr:sen-pool {level=2 kind=data}
The stick at a swimming pool is five years old. @fig:sen-problem-swimming-pool has its readings: −12 mV in the buffer with pH 7.00, 138 mV in the one with pH 4.00, and −32 mV in the pool.

- *(a)* Find the slope in percent of the perfect one.
- *(b)* Find the pH of the pool.
- *(c)* The keeper has lost the buffer with pH 4 and uses the perfect slope. What does he write down?
- *(d)* He buys a buffer with pH 10. Which reading do you expect, if the line is straight?
- *(e)* The rule for this pool allows 7.2 to 7.6 (invented). Is the stick good enough to say that the pool is in order?
:::

::: figure fig:sen-problem-swimming-pool {fig=a3-11-problem-swimming-pool width=1}
For @exr:sen-pool. Two buffers and a pool (model). The dashed line has the perfect slope.
:::

::: exercise exr:sen-three-meters {level=2 kind=computation}
*Which box?* The glass of a stick has $2.0 \times 10^8$ Ω. In a cup with pH 5.00 its true voltage is 118.3 mV, and at pH 7.00 it is zero. Compare with @fig:sen-meter-against-glass.

- *(a)* What do meters with $10^7$, $10^9$ and $10^{13}$ Ω read, and which pH is this with the perfect slope?
- *(b)* Another stick shows 5.33 in the same cup, also with the best meter. Name two parts that could be to blame.
- *(c)* How do you find out if it is the meter or the stick? You have one more stick and one more meter.
:::

::: exercise exr:sen-hard-and-soft {level=2 kind=data}
A calcium electrode was in three solutions with known activity and in two waters (@fig:sen-problem-calcium-water).

| Sample | $a(\ce{Ca^2+})$ | Reading in mV |
| --- | ---: | ---: |
| known 1 | $10^{-4}$ | −38.0 |
| known 2 | $10^{-3}$ | −9.0 |
| known 3 | $10^{-2}$ | 20.0 |
| hard water | ? | −2.5 |
| soft water | ? | −25.2 |

- *(a)* Find the slope. Is it what you expect?
- *(b)* Find the activity in both waters.
- *(c)* Take activity as concentration. How many milligrams of calcium are in a litre?
- *(d)* The readings are uncertain by 1 mV. How large is the error in percent, and in milligrams?
- *(e)* The soft water has 1.0 mmol/L of magnesium, and $K$ is 0.032. How much of the answer in (c) is magnesium?
:::

::: figure fig:sen-problem-calcium-water {fig=a3-11-problem-calcium-water width=1}
For @exr:sen-hard-and-soft. Three known solutions, and the readings of two waters as lines (model).
:::

::: exercise exr:sen-never-still {level=2 kind=data}
The stick of @lab:sen-two-buffers stands in a glass with baking soda in water. Nobody touches it. The reading is written down every minute: −71.8, −73.6, −75.4, −77.2, −79.0 and −80.8 mV.

- *(a)* Turn the first and the last reading into a pH.
- *(b)* Look at the steps. In what way are they different from the steps in the rain water?
- *(c)* Is it the stick or the glass of water that changes? Which test decides?
- *(d)* A solution of baking soda holds dissolved carbon dioxide. What happens to it in an open glass, and to which side does the pH go?
:::

## An evening each

::: exercise exr:sen-best-place {level=3 kind=derivation}
@eq:sen-width gives the error of a pH between two buffers.

- *(a)* Derive it. Begin with the line through two points, and add the squares of the three errors.
- *(b)* For which $t$ is the error smallest? How large is it?
- *(c)* Where is it twice as large as in the best place?
- *(d)* You read the *cup* a hundred times and take the mean, and each buffer only once. What becomes of the formula? How much do you win in the middle?
:::

::: exercise exr:sen-loss-that-cancels {level=3 kind=derivation}
A meter with the resistance $R_\mathrm{m}$ hangs on a glass with $R_\mathrm{g}$.

- *(a)* Derive @eq:sen-divider.
- *(b)* The scale is made with the same meter and two buffers. Show that the pH of a cup comes out right for each $R_\mathrm{m}$, if $R_\mathrm{g}$ stays the same.
- *(c)* Now the cup is cold, and the glass has $3 \times 10^8$ Ω in place of $1 \times 10^8$. The true voltage is 177.5 mV, for pH 4.00. (Forget that the slope changes too.) What does a meter with $10^9$ Ω say?
- *(d)* And one with $10^{12}$ Ω?
:::

::: exercise exr:sen-ions-for-one-reading {level=3 kind=estimation}
How many ions does one reading of the pH take from the cup? Take 177.5 mV, a meter with $10^{12}$ Ω, a time of ten seconds and a cable that stores charge like a capacitor of 100 pF.

- *(a)* Estimate the ions that flow through the meter.
- *(b)* Estimate the ions that charge the cable once.
- *(c)* How many hydrogen ions are in 100 mL with pH 4? Which share is taken?
- *(d)* An oxygen sensor takes 1.0 µA. How many molecules does it use in the same ten seconds?
:::

::: exercise exr:sen-where-sodium-spoils {level=3 kind=derivation}
A glass has the selectivity coefficient $K$ for sodium, and the solution has the activity $a$ of sodium ions. See @fig:sen-sodium-error.

- *(a)* Derive the pH at which the reading is too low by $\delta$.
- *(b)* Find it for $K = 10^{-12}$ and $\delta = 0.1$, with 1 mol/L and with 0.1 mol/L of sodium.
- *(c)* To which value does the reading go when the pH gets as high as it can?
- *(d)* A salesman offers a glass with $K = 10^{-13}$. How far does the limit move?
:::

::: exercise exr:sen-stick-or-buffer {level=3 kind=context}
*What would you pay for?* A laboratory measures lake water with a pH between 8.3 and 9.2. It has the buffers 7 and 4, and each reading is good to 1 mV. There is money for one thing:

- *Offer A:* a better stick with a quieter meter, good to 0.3 mV.
- *Offer B:* a bottle of buffer with pH 10, for a twentieth of the price.

The results must be right to 0.05.

- *(a)* Find the error for a lake with pH 8.8 now, with A and with B.
- *(b)* The laboratory borrows some buffer with pH 10. The old scale is 0.0 mV at pH 7 and 177.5 mV at pH 4, and the new buffer gives −170.0 mV. What does this say?
- *(c)* A lake gives −102.0 mV. Which pH does it have on the old scale, and which one between the buffers 7 and 10?
- *(d)* Choose, and say what you give up.
:::

::: exercise exr:sen-hot-day-strip {level=3 kind=context views=true}
A factory for juice tests its thin, watered samples with strips that have an enzyme on them. The scale was made at 20 °C. In this model the current grows by 4 percent for each degree, because the enzyme works faster and everything wanders faster. On a hot day the room and the juice have 32 °C.

- *(a)* The box shows 8.0 g/L of glucose. How much is it?
- *(b)* *Which box* of the five has changed?
- *(c)* A pH stick on the same table is wrong too, if nobody tells it the temperature. For a cup with pH 4, compare the size of its error in the *amount* of hydrogen ions.
- *(d)* Name two ways to repair the test of the juice without a cooler.
- *(e)* Draw the strip three times: what a person holds, molecules at the enzyme, and the current against the sugar with both temperatures.
:::

::: exercise exr:sen-river-at-noon {level=3 kind=context}
*If it were not there.* On a sunny day in May the sensor in a slow river shows 12.0 mg/L of oxygen at noon. The water has 20 °C, and at this temperature it can hold 9.1 mg/L in balance with air. Look at @fig:sen-river-for-a-day.

- *(a)* How many percent of the balance is this? Can it be true?
- *(b)* What would the sensor show if there were no oxygen in the water? How would you test this?
- *(c)* What would the river have if there were no green plants in it?
- *(d)* A colleague says that green slime on the film makes the extra oxygen. Which reading, at which time, tells who is right?
- *(e)* Write one sentence for the report that a person can check.
:::
