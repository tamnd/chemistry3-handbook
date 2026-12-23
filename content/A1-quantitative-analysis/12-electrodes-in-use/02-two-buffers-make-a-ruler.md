---
title: Two Buffers Make a Ruler
---

The stick gives a voltage, and we want a pH. What do we have to know about the stick?

## Zero and slope {#sec:elc-zero-slope}

The equation of Nernst says how a voltage goes with an activity. For the glass it says: each time the activity of hydronium outside falls by a factor of ten, the voltage falls by the same step. One factor of ten is one unit of pH. So the voltage is a straight line in the pH, and it falls.

A straight line needs two numbers. The best pair for us is the place where the line crosses zero, and its steepness.

::: law law:elc-slope (Slope of an electrode) {evidence=lab:elc-buffer-with-temperature lean="none: a law of nature; its reason comes in P7"}
The voltage $E$ of a pH electrode against its reference is
$$ E = S\,(\mathrm{pH}_0 - \mathrm{pH}). $$ {#eq:elc-line}
Here $\mathrm{pH}_0$ is the pH at which the voltage is zero, and $S$ is the *slope*, the voltage for one unit of pH. For a perfect electrode at the temperature $T$
$$ S = \frac{RT \ln 10}{F} = \qty{0.19842}{mV/K} \times T, \qquad S = \qty{59.16}{mV} \text{ at 25 °C.} $$ {#eq:elc-slope}
:::

For an ion with the charge $z$ the slope is $S/z$. A plus ion makes the voltage go up when there is more of it, a minus ion makes it go down. Why the factor is $RT/F$ is a matter for P7, Chapter 5. That real electrodes follow it is a matter of measurement. In 1988 the National Bureau of Standards reported a test with one glass stick and five buffers from pH 3.6 to 10.0. All five lay on one straight line, and none was more than 0.002 of a unit off [@wu1988]. You will meet the five numbers in @lab:elc-buffer-with-temperature. In a second test they set the zero with one buffer, took the perfect slope of @eq:elc-slope as given, and measured all the others. The two tests agreed, and the report trusts its scale to 0.003 of a unit. So the slope of a good stick has the right size, too.

But *which* line? A perfect stick with the same liquid inside as outside would have its zero at the pH of that liquid, near 7. A real one has its zero somewhere near it. The two skins of the glass are not alike, one is older or dirtier. The plug adds its few millivolts. All of this shifts the line, and it changes from day to day. The slope changes, too. A tired skin has lost places for protons, and it gives perhaps 56 mV where 59 would be right.

No table can know this about your stick. So you ask the stick itself.

## Two points make a line {#sec:elc-two-points}

A [buffer]{.idx} for a meter is a solution whose pH somebody else has measured with much more care than you. Dip the stick into two of them. You get two points, and two points fix a line (@fig:elc-two-buffers).

::: figure fig:elc-two-buffers {fig=a1-12-two-buffers-one-line interactive=zero-and-slope width=0.98}
Two buffers, the line through them, and a sample between them. The voltages are invented. In the web edition you age the electrode and shift its zero, and the meter that was not told goes wrong.
:::

::: example ex:elc-two-buffers (Two buffers and a sample)
At 25 °C a stick gives 5.4 mV in the buffer with pH 6.86 and 172.0 mV in the buffer with pH 4.01. In the sample it gives 91.0 mV.

*Slope:* the voltage rises by $172.0 - 5.4 = 166.6$ mV, and the pH falls by 2.85 units. So $S = 166.6/2.85 = 58.46$ mV for one unit.

*Judge it:* $58.46/59.16 = 0.988$. The stick has 98.8 percent of the perfect slope.

*Sample:* from pH 4.01 the voltage has fallen by $172.0 - 91.0 = 81.0$ mV. That is $81.0/58.46 = 1.386$ units. So the pH is $4.01 + 1.39 = 5.40$.

*Zero:* the line is at 0 mV for pH $6.86 + 5.4/58.46 = 6.95$.
:::

You did nothing in this example that the meter does not do. When you press "calibrate", it stores two voltages. When you dip the stick into the sample, it draws the line.

Choose the two buffers so that the sample lies between them. Beyond them you trust the line without having looked. Lemonade at 2.4 is such a case: 4.01 and 6.86 are both on the same side of it. A better second bottle would be the buffer with pH 1.68.

Now you can explain the first page of this chapter. The old stick gives 242 mV in the lemonade. A meter that believes in a zero at 7.00 and in the perfect slope says $7.00 - 242/59.16 = 2.91$. The two bottles show that the zero has moved to 6.72 and that the slope is only 56.14 mV. So the same voltage means $6.72 - 242/56.14 = 2.41$.

Why two bottles and not one? With one buffer you set the zero, and you must believe the slope. @exr:elc-lie shows what this belief can cost.

A look at the slope is also the cheapest health check of a stick. Write it down each time. When it falls week after week, the skin of the glass is getting tired or dirty. How low is too low? This depends on your question. With two buffers round the sample even an old stick gives a right number, because its line is measured. It only stretches your errors a little more.

## The slope feels the cold {#sec:elc-temperature}

There is a $T$ in @eq:elc-slope. At 5 °C the slope is 55.19 mV and at 55 °C it is 65.11 mV (@fig:elc-slope-temperature).

::: figure fig:elc-slope-temperature {fig=a1-12-slope-with-temperature width=0.98}
The slope of a perfect electrode between 0 and 55 °C. Left: the slope against the temperature. Right: the line itself at three temperatures. All three cross at the zero of the stick, here 7.00. Computed from @eq:elc-slope.
:::

::: example ex:elc-slope-in-the-cold (The slope at 5 °C)
What is the perfect slope in a stream at 5 °C?

$T = 278.15$ K, so $S = 0.19842 \times 278.15 = 55.19$ mV. That is 6.7 percent less than at 25 °C.

A meter was set at 25 °C, and nobody tells it that the water is cold. The sample gives 110.4 mV, and the zero of the stick is 7.00. The true pH is $7.00 - 110.4/55.19 = 5.00$. The meter computes $7.00 - 110.4/59.16 = 5.13$.
:::

Near the zero the mistake is small, because there the voltage is small. The farther from 7, the larger it gets. Most meters have a thermometer in the stick and turn the line by themselves. This is called temperature compensation, and it is a good thing with a bad name. It corrects the slope. It does not correct the *sample*. When you warm a cup of tea, its pH changes for real, and the meter shows the change.

## The buffer feels it too {#sec:elc-buffer-temperature}

The number on a bottle of buffer is true at one temperature. The bottle with 6.86 has 6.95 in the refrigerator (@fig:elc-buffer-temperature).

::: figure fig:elc-buffer-temperature {fig=a1-12-buffer-with-temperature width=0.98}
The certified pH of a buffer of two phosphates from 5 to 50 °C. The bars are the uncertainty of the certificate, 0.010. Data: [@srm186g].
:::

::: example ex:elc-cold-buffer (A buffer from the refrigerator)
The certificate gives 6.951 at 5 °C, 6.864 at 25 °C and 6.833 at 50 °C [@srm186g]. Somebody takes the bottle out of the refrigerator, dips the stick into it at once and tells the meter "this is 6.86".

The meter learns a wrong zero. It calls 6.86 what is 6.95. From now on every reading is too low by 0.09. In the activity of hydronium this is a factor of $10^{0.087} = 1.22$, so 22 percent too much.
:::

Two habits follow. Let buffers and samples come to the same temperature. And use the value for this temperature, from the table on the bottle.

## Who tells the buffer? {#sec:elc-chain}

Your line comes from two bottles. Where does the bottle have its number from? If the answer were "from a pH meter", we would run in a circle.

::: figure fig:elc-chain {fig=a1-12-where-does-ph-come-from width=1}
Where a pH comes from. The chain begins with a cell that has no plug and no ball of glass, and ends in your glass. At each step the possible error grows. The numbers are explained in the text.
:::

At the head of the chain (@fig:elc-chain) stands a cell with a hydrogen electrode and a silver electrode with its coat, both in the *same* solution. There is no plug, so there is no junction potential. The hydrogen electrode in it repeats itself to 0.02 mV [@wu1988]. Such cells were used for the certificate of @fig:elc-buffer-temperature. The measurement itself adds only about 0.001 to the uncertainty.

But then the certificate gives 0.010. Why so much more? The cell measures hydronium and chloride together, as a product. To pull the two apart, somebody must say what the activity coefficient of chloride *is*, and nobody can measure this for one kind of ion (@def:act-mean-activity-coefficient). So chemists have agreed on a formula for it, a cousin of the rule of Davies. The 0.010 is the price of the agreement [@srm186g].

This is worth a moment. The pH is one of the most measured numbers of chemistry. And its last digits are not found in nature. They come from a rule on which people have agreed. The bottle on your shelf is a copy of a copy of such a standard. With your meter, you copy once more.

::: check chk:elc-old-electrode
@fig:elc-check-old has the lines of three sticks at 25 °C.

1. Which stick is the healthiest? Which has a good slope and a shifted zero?
2. Can you still use the shifted one?
3. All three are set with one buffer only, at pH 6.86. Which one gives a large error at pH 4?
4. The meter says "slope 103 percent". What do you think of first?
:::

::: figure fig:elc-check-old {fig=a1-12-check-old-electrode width=0.98}
For the check. The voltage of three sticks against the pH. The lines are invented.
:::
