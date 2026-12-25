---
title: A Meter That Takes Nothing
---

## A hundred million ohms {#sec:sen-divider}

Take an ordinary voltmeter from a drawer and join it to a perfect pH stick. In the buffer with pH 4 it should read 177.5 mV. It reads 16. Is the stick broken?

No. Glass is a very bad conductor, also when it is thin. The wall of a bulb has between 50 and 500 million ohms [@wikipediaglasselectrode2026]. We take 100 million, $10^8$ Ω, for our examples. And a voltmeter needs a little current to read anything at all. This current must go through the glass, and there it uses up voltage.

::: figure fig:sen-voltage-divider {fig=a3-11-voltage-divider width=1}
One voltage and two resistances in one circle. The current is the same everywhere, so each resistance takes its share. The meter shows only the share that lies over itself.
:::

The same current $I$ flows through the glass with the resistance $R_\mathrm{g}$ and through the meter with $R_\mathrm{m}$. So $I = E/(R_\mathrm{m} + R_\mathrm{g})$, and the meter shows $R_\mathrm{m}I$:

$$ E_\text{read} = E\,\frac{R_\mathrm{m}}{R_\mathrm{m} + R_\mathrm{g}} . $$ {#eq:sen-divider}

::: example ex:sen-poor-meter (Three meters and one stick)
The glass has $10^8$ Ω, and the true voltage in the buffer with pH 4.00 is 177.5 mV.

*A drawer meter, $10^7$ Ω.* The share is $10^7/(1.1 \times 10^8) = 0.091$. It shows 16.1 mV, and with the perfect slope this is pH 6.73.

*A better one, $10^9$ Ω.* The share is 0.909. It shows 161.4 mV, and this is pH 4.27.

*A pH meter, $10^{12}$ Ω.* The share is 0.9999. The loss is 0.02 mV, a hundredth of a percent.
:::

::: figure fig:sen-meter-against-glass {fig=a3-11-meter-against-glass width=1}
The share of the voltage that is read, for a glass of $10^8$ Ω. When the meter has the same resistance as the glass, half is lost. With ten thousand times more, nothing is lost that you could see.
:::

So the detector of this instrument is no better *scale* than the one in the drawer. It has a better door. It asks the glass for its voltage and takes nearly nothing for the answer. For 177.5 mV over $10^{12}$ Ω the current is $1.8 \times 10^{-13}$ A. In ten seconds this is a charge of eleven million ions. The cup holds a million million times more.

## A trick, and where it fails {#sec:sen-poor-meter-trick}

Perhaps you have seen a way out. The poor meter loses 9.1 percent of *every* voltage. If you set it with two buffers, it finds a slope of 53.8 mV in place of 59.2 and works with it. The loss drops out!

This is true, and on a good day it works. But the resistance of the glass is not a constant. It is another one in the cold, and another one in the next stick. The slope would follow each of these changes, and nobody would see it. With $10^{12}$ Ω the glass may do what it likes between 50 and 500 million: the loss stays below 0.05 percent.

This is a good way to think about each box of an instrument. A known loss can be corrected. A loss that changes by itself cannot. So build the box in such a way that the loss is small.

A dirty plug can spoil it again. A trace of salt and water between the two pins is a second way for the current, beside the meter. If this way has $10^9$ Ω, your meter for $10^{12}$ Ω works like the one for $10^9$. Nobody sees it on the screen, but the slope in two buffers tells you: 91 percent.

## A wire is an antenna {#sec:sen-cable}

Behind a hundred million ohms even a few charges are a voltage. Somebody walks by, a sleeve of wool moves, the lamp hums. A bare wire between the stick and the meter feels all this, and the charge has no quick way to run off.

::: figure fig:sen-shake-the-cable {fig=a3-11-shake-the-cable width=1}
The same reading with a bare wire and with a wire in a net of metal, a model. A hand moves near the wire three times. The mean value is the same.
:::

The cure is a net of metal around the wire. The net catches the charges, and the wire inside stays quiet. This is the same idea as in Chapter 2: first keep the disturbance out, and only then take means. The cable of a pH stick is thick for this reason, and it is short.

## Wait {#sec:sen-wait}

Go back to the first page of this chapter. The stick comes out of one cup and goes into the next. The number runs, slows down and stands. Why does it need time?

The electric part is quick. Glass and cable together store a little charge, and with $10^8$ Ω this runs off in some hundredths of a second. The slow part is water. A thin film of the last cup hangs on the glass and in the small opening, and ions have to wander through it.

::: figure fig:sen-drift-to-the-value {fig=a3-11-drift-to-the-value width=1}
A stick goes from a buffer with pH 4 into tap water with pH 7, a model with a time of 8 s. Three people read it at three moments and write down three numbers.
:::

In the model the distance from the true value shrinks by the same factor in each second. After 10 s the stick shows 6.14, after 20 s 6.75 and after 40 s 6.98. Nobody has made a mistake with the instrument. The first two have read the last cup.

When may you read? Not "when the number looks quiet". Set a rule before you begin: two readings with ten seconds between them differ by less than 0.5 mV. Then write down the number *and* the rule. Between two cups the stick is rinsed, and in thin solutions it needs more time than in thick ones.

::: check chk:sen-poor-meter
Use @fig:sen-check-poor-meter. Four people measured the same buffers with the same stick, and each had another meter.

1. Who had the cheapest meter? How do you see it?
2. Whose meter can be used after a scale with two buffers? What is the danger?
3. One line has the right slope and lies too high. Which box do you look at?
4. The number falls slowly all the time, for ten minutes. Is this the meter, the glass or the cup? How would you find out?
:::

::: figure fig:sen-check-poor-meter {fig=a3-11-check-poor-meter width=1}
For @chk:sen-poor-meter. Four meters at one stick, a model.
:::
