---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. All of them are sums on paper. Work with acids, bases, silver salts or fluoride solutions belongs in a supervised laboratory, and no problem asks for it. The temperature is 25 °C where nothing else is said.

## First steps

::: exercise exr:elc-slope {level=1 kind=computation}
A stick gives 178.4 mV in the buffer with pH 4.01 and 5.9 mV in the buffer with pH 7.00.

1. What is its slope?
2. How many percent of the perfect slope is that?
3. At which pH does it give 0 mV?
:::

::: exercise exr:elc-read-sample {level=1 kind=computation}
The stick of @exr:elc-slope stands in a soap solution and gives $-98$ mV.

1. What is the pH?
2. Between which two buffers does this value lie? What would you do before you write it into a report?
:::

::: exercise exr:elc-which-is-old {level=1 kind=data}
Three sticks were put into three buffers. The voltages are in mV and invented.

| Stick | pH 4.01 | pH 6.86 | pH 9.18 |
| --- | --- | --- | --- |
| A | 171.9 | 4.1 | $-132.2$ |
| B | 150.0 | 2.5 | $-117.0$ |
| C | 170.5 | 3.0 | $-112.0$ |

1. Compute two slopes for each stick, below and above pH 6.86.
2. Which stick is healthy? Which one is old, but still usable with two buffers?
3. Which one is a danger, and for which samples?
:::

## Two ideas at once

::: exercise exr:elc-end-from-four {level=2 kind=data}
A weak acid was titrated with a base. Four lines can still be read: 8.00 mL and pH 4.18, 10.00 mL and 4.39, 12.00 mL and 4.64, 14.00 mL and 4.97.

1. Compute $V \cdot 10^{-\mathrm{pH}}$ for each.
2. Draw the points and lay a ruler on them. Where is the end point?
3. Compute $\mathrm{p}K_\mathrm{a}$ from the steepness.
4. The pH has two digits after the point. How many percent of a product is one unit in the last digit? Is your end point good to 0.1 mL?
:::

::: exercise exr:elc-lie {level=2 kind=data}
@fig:elc-lie is a page from a notebook. You are the judge.

1. Which line of the page should have stopped the writer?
2. Compute the slope of this stick from the page.
3. What is the pH of the juice? By what factor is the acid on the page wrong?
4. The page also has a milk with 6.70. Is this value ruined as well?
5. What is wrong with the reason that is given for "± 0.01"?
:::

::: figure fig:elc-lie {fig=a1-12-problem-lie-twelve width=1}
For @exr:elc-lie. A page from a notebook. The numbers are invented.
:::

::: exercise exr:elc-calcium-two-millivolts {level=2 kind=computation}
A calcium electrode with the perfect slope finds 1.20 mmol/L. The voltage may be wrong by 2 mV.

1. How wrong is the concentration, in percent? Between which values does it lie?
2. What would the same 2 mV do to the activity of hydronium with a pH electrode?
3. How well must you know the voltage if the calcium has to be right to 2 percent? Say whether an electrode can do it, and what you would use instead.
:::

::: exercise exr:elc-ions-to-voltage {level=2 kind=context views=true}
A stick goes from a solution with pH 5.0 into one with pH 8.0. Tell the story three times, as in @fig:elc-ball-views.

1. What do you see?
2. What happens to the protons on the two skins of the glass? Draw both skins before and after.
3. Draw the line, and mark the two readings. By how many millivolts does the voltage change, and in which direction?
4. Where in your three stories is the pH?
:::

::: exercise exr:elc-lost-label {level=2 kind=data}
@fig:elc-lost-label shows how the pH of three buffers changes when they do not have 25 °C.

1. A bottle has lost its label. In the refrigerator, at 5 °C, its pH is higher by about 0.2 than in the room. Which of the three is it?
2. Which buffer forgives a forgotten thermometer?
3. In a cold hut everything has 10 °C, and the meter knows it. The buffers have 6.923 (phosphate) and 9.333 (borax) there. Somebody types in the values for 25 °C, 6.864 and 9.180. Which slope does the meter report, in percent?
4. A lake has pH 8.00 at 10 °C. What does this meter show?
:::

::: figure fig:elc-lost-label {fig=a1-12-problem-unknown-buffer width=0.98}
For @exr:elc-lost-label. The change of the pH of three buffers against the temperature, counted from the value at 25 °C. Data: [@wu1988; @srm186g].
:::

::: exercise exr:elc-good-enough {level=2 kind=context}
A meter is good to ± 0.05.

1. How many millivolts is that, and how many percent of the acid?
2. The owner of a fish tank asks whether the water lies between 6.5 and 7.5. The meter says 7.1. Is the meter good enough?
3. Healthy blood lies between 7.35 and 7.45 [@tucker2025]. The meter says 7.38. What can you tell the doctor?
4. A river has 7.2 above a factory and 7.9 below it, with this meter. Do the two values differ?
:::

## An evening each

::: exercise exr:elc-derive-gran {level=3 kind=derivation}
A flask holds the volume $V_0$ of a weak acid HA. The base has the concentration $c_\mathrm{b}$.

1. Write the concentrations of HA and $\ce{A-}$ in the flask after the volume $V$ of base. Leave out what splits by itself.
2. Show that the volume $V_0 + V$ drops out, and find @eq:elc-gran.
3. For a *strong* acid there is no $K_\mathrm{a}$. Which quantity falls on a straight line now? Does the volume $V_0 + V$ still drop out?
4. After the end point only the free hydroxide counts. Find a quantity that *rises* on a straight line from the end point on.
:::

::: exercise exr:elc-derive-error {level=3 kind=derivation}
An electrode for an ion with the charge $z$ has the slope $S/z$, and its voltage is wrong by $\delta$.

1. Show that the activity gets the factor $10^{z\delta/S}$, whatever the activity is.
2. For small errors, find the rule "four percent for each millivolt and each charge". Which number stands exactly in the place of the four?
3. How large may $\delta$ be before the rule is wrong by a tenth of the error itself?
4. A balance with an error of 1 mg is good for a large portion and bad for a small one. Why is this not so for an electrode?
:::

::: exercise exr:elc-how-many {level=3 kind=estimation}
How many ions must move until the ball of glass shows 100 mV? The ball is as wide as a fingernail, 1.0 cm, and its glass is 50 µm thick.

Two charged skins with glass between them hold the charge $Q = C E$, with $C = \varepsilon A/d$. For glass take $\varepsilon = 6 \times 10^{-11}$ F/m.

1. Estimate the area $A$ of the ball, then $C$ and $Q$.
2. How many ions with one charge is that? How many moles?
3. Compare with the ions in one drop (0.05 mL) of salt water with 0.1 mol/L.
4. So does the electrode change the sample? And could you *weigh* what has moved?
:::

::: exercise exr:elc-fluoride {level=3 kind=data}
@fig:elc-problem-fluoride has four standards of fluoride and the line through them. The points are at 175.1, 117.9, 60.2 and 2.7 mV for $10^{-5}$, $10^{-4}$, $10^{-3}$ and $10^{-2}$ mol/L. (Invented numbers.) A laboratory shook 1.00 g of toothpaste with water and the salt mixture, and filled up to 100 mL. The electrode gives 67.0 mV.

1. Compute the slope of the line. Is it the slope of a healthy electrode for a minus ion?
2. Read the concentration in the flask from the figure, then compute it.
3. How many milligrams of fluoride are in 1 kg of the paste?
4. The reading is good to ± 1 mV. Between which two values does the result lie?
5. The label says 1450 mg/kg. The next tube gives 1100 mg/kg with this electrode, and its label also says 1450 mg/kg. Name two honest reasons.
:::

::: figure fig:elc-problem-fluoride {fig=a1-12-problem-fluoride width=0.98}
For @exr:elc-fluoride. The voltage of a fluoride electrode against the concentration, on an axis with powers of ten. Invented numbers.
:::

::: exercise exr:elc-calcium-addition {level=3 kind=computation}
A mineral water gets a portion of idle salt. A calcium electrode with the slope 29.0 mV stands in 100.0 mL of it. After 1.00 mL of a calcium solution with 0.100 mol/L, the voltage is higher by 8.7 mV.

1. Compute the calcium in the water, in mol/L and in mg/L.
2. How large is the mistake if you forget that 100 mL became 101 mL?
3. The difference of 8.7 mV may be wrong by 1 mV. Between which two values does the result lie?
4. Would a larger addition help? Find how the error depends on the factor $k$ by which the concentration grows.
:::

::: exercise exr:elc-distilled {level=3 kind=context views=true}
A good pH meter stands in a glass of distilled water. It says 5.9, a minute later 6.2, and when somebody stirs, 5.7. Two fresh buffers read well before and after.

1. What do you see, and what do the ions do? Draw one small box of the buffer and one of the water, with ten ions in the first.
2. Water that has stood in the air holds a little carbon dioxide and has a pH near 5.6. How many mol of hydronium are in a litre? Compare this with a buffer of 0.05 mol/L.
3. Give two reasons why the number wanders. Think of the plug, and of what one drop from the stick brings with it.
4. "The meter is broken." "Distilled water has pH 7, so the meter is wrong." Answer both people.
5. How could a laboratory get a better number?
:::
