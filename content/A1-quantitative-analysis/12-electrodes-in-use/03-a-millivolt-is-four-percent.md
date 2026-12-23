---
title: A Millivolt Is Four Percent
---

A cheap voltmeter reads a battery of 1.5 V to a millivolt. That is better than a tenth of a percent, and we call it precise. How precise is one millivolt when it comes from an electrode?

## A logarithm gives and takes {#sec:elc-one-millivolt}

The voltage goes with the logarithm of the activity. This is a gift: a stick reads a strong acid and a weak base on one small scale, and the numbers never get long. But the gift has a price, and you pay it on the way back.

::: figure fig:elc-log-stretches {fig=a1-12-log-stretches width=1}
Equal steps in millivolts, and what they are in concentration. Above, a scale in mV. Below, the same marks on a scale of concentration. The steps grow, and each is larger than the last one by the same *factor*.
:::

On the way back from the voltage to the concentration you must raise ten to a power (@fig:elc-log-stretches). A small step in the voltage becomes a *factor* in the concentration. It is the same factor everywhere, in thin and in strong solutions.

::: example ex:elc-one-millivolt (What one millivolt costs)
The reading of a perfect electrode at 25 °C is wrong by 1.0 mV. How wrong is the activity?

*One charge:* $10^{1.0/59.16} = 1.040$, so 4.0 percent.

*Two charges:* the slope is only 29.58 mV. $10^{1.0/29.58} = 1.081$, so 8.1 percent.
:::

As a rule for the head: *four percent for each millivolt and each charge*. It is good up to two or three millivolts. For larger errors, use the power (@fig:elc-percent). In units of pH: 0.01 is 2.3 percent, 0.02 is 4.7 percent, 0.05 is 12 percent, and 0.1 is 26 percent.

::: figure fig:elc-percent {fig=a1-12-millivolt-to-percent width=0.98}
The error of the activity against the error of the voltage, for ions with one and with two charges at 25 °C. Both axes go in factors of ten. The dots are at 0.1, 1 and 5 mV.
:::

How large is the error in a real measurement? The same stick in the same glass repeats to about 0.1 mV on a good day. That is 0.4 percent. But you compare two glasses, the buffer and the sample, and at the plug of the reference each of them makes its own small voltage. David Harvey gives ±1 mV for this comparison in the best case [@harveyacpotentiometry2026]. So 4 percent is a good result, and a burette with a clear end point does ten times better.

So why do people use electrodes at all? Because many questions do not need better. "Is this river sour?" "Has the milk turned?" A pH between 4 and 9 is a range of 100,000 in the acid. Against that, 5 percent is nothing. When the question needs a percent or less, use the electrode in another way: to find an *end point*. There the voltage does not have to be right. It only has to jump (Chapter 5), or to lie on a line (@sec:elc-gran).

## It counts the eager ones {#sec:elc-activity}

Here is an experiment on paper. Two glasses hold 1.00 mmol/L of calcium chloride each. In the second there is also 0.10 mol/L of table salt. A calcium electrode stands in one and then in the other. What do you expect?

::: figure fig:elc-activity {fig=a1-12-activity-not-amount width=0.98}
A calcium electrode in the same amount of calcium, in water and in salt water. The voltage is counted from the one at an activity of 1. Computed with the rule of Davies.
:::

The amount of calcium is the same, and the voltage falls by 9.7 mV (@fig:elc-activity). In the first glass the ionic strength is 0.003 mol/L, and $\gamma = 0.787$. In the second it is 0.103 mol/L, and $\gamma = 0.370$ (@eq:act-davies). The electrode sees activities, $0.79 \times 10^{-3}$ and $0.37 \times 10^{-3}$. Someone who takes the first glass for the standard and the second for the sample finds 0.47 mmol/L. The electrode did nothing wrong. The question was asked badly.

There is a cure, and you were promised it in Chapter 6. You do not have to know $\gamma$. You only have to make it *the same* in all glasses. Put so much of an idle salt into each standard and into each sample that the salt of the sample no longer counts. Then the activity is a fixed part of the concentration, everywhere the same part, and it goes into the zero of the line. After that the line gives concentrations.

What must the salt not do? It must not bring the ion itself, it must not bind it, and it must not be a rival for the electrode. Laboratories sell such a mixture for fluoride. It holds the ionic strength, it holds the pH, and it holds the iron and the aluminium that would hide fluoride. You meet it in @sec:elc-fluoride.

## The number walks {#sec:elc-drift}

You calibrate at nine, and at ten the same buffer reads 6.93 in place of 6.86. Nobody touched anything. The glass got a little warmer, some potassium chloride leaked out, protein from the milk sat down on the skin. The line has moved. This slow walk is called [drift]{.idx}.

::: figure fig:elc-drift {fig=a1-12-drift-in-an-hour width=0.98}
An hour with one stick. The large dots are readings of the same buffer at the start and at the end. The small dots are samples as they were read, and the crosses are the corrected values. Invented numbers.
:::

You cannot see the drift in the sample, because you do not know the sample. You see it in the buffer. So measure the buffer again at the end, and in a long row also in the middle (@fig:elc-drift). When the buffer comes back within your need, say 0.02, everything between the two is good. When it does not, you can share the difference out over the time. After 20 of the 60 minutes a third of the 0.07 has come, so you take 0.02 off. This assumes that the stick walked evenly, and nobody has promised that. If the drift is large, do the row again.

The habit has a much wider use. Chapter 14 makes a whole system of it.

## On the table {#sec:elc-on-the-table}

Between the ball of glass and the box runs a wire that carries nearly no current. Such a wire is an antenna. A hand near the cable, a lamp, a motor or a sleeve of nylon move charges about, and with a hundred megohms in the way even a few charges are millivolts (@fig:elc-table).

::: figure fig:elc-table {fig=a1-12-cable-near-the-lamp width=1}
What disturbs a reading on the table, and what helps. A drawing.
:::

What helps? The cable has a metal net round it. Keep it short and still, and away from the mains. The ball must be wet on the outside, up to above the plug, and never dry in the drawer: the swollen skin is the part that works. Rinse the stick between two glasses and touch off the last drop. Do not rub it, because rubbing brings charges. Stir gently, and always in the same way, because the plug feels the stream. And wait until the number stands. In thin solutions this can take minutes.

What can a meter promise, then? The window has two digits after the point, or three. Yung Chi Wu and his colleagues write that a meter can be read to 0.001, and that the meaning of the number is much less sure than that. For acid rain and for liquids from the body, they quote reports that the error is often as large as 0.5, and they blame the plug [@wu1988]. So write the pH with two digits only when you have calibrated with two buffers round the sample, at its temperature, and when a buffer at the end came out right.

::: check chk:elc-how-sure
Use @fig:elc-check-sure.

1. Your meter repeats to 0.02 of a unit. How many percent of the acid is that?
2. A question needs the acid to 10 percent. How well must you know the pH?
3. A calcium electrode is wrong by 1 mV. Read the error in percent. Why is it not the one of a pH electrode?
4. A friend measures pH 7.00 and pH 5.00 and says: "The second is known better, because the number is smaller." What do you say?
:::

::: figure fig:elc-check-sure {fig=a1-12-check-how-sure width=0.98}
For the check. The error of the activity in percent, against the error of the pH (below) and of the voltage (above), for ions with one and with two charges.
:::
