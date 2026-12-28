---
title: What the counter misses
---

So far all numbers belonged to the counter. But nobody asks how often a counter clicks. People ask how much caesium is in the mushrooms, or how much carbon-14 is left in a bone. For that we need the decays, and the counter sees only some of them.

## Most rays go elsewhere {#sec:sur-most-miss}

A source has no front. It sends its rays to all sides, and the counter stands on one side only. Even if the sample lies on the window, half of the rays go down into the table.

::: figure fig:sur-rays-miss {fig=p10-04-rays-that-miss width=1}
A small source sends 24 rays to all sides. The window catches those that happen to go its way. Twice as far away, it catches far fewer.
:::

For a small source in front of a round window with the radius $a$, the share of directions that hit it is $\frac{1}{2}\bigl(1 - d/\sqrt{d^2 + a^2}\bigr)$, where $d$ is the distance. With a window of $\qty{1}{cm}$ radius you get:

| Distance | on the window | 1 cm | 2 cm | 5 cm | 10 cm | 20 cm |
| :-- | --: | --: | --: | --: | --: | --: |
| Share of the rays, percent | 50 | 14.6 | 5.3 | 0.97 | 0.25 | 0.062 |

From 10 to 20 cm the share falls to a quarter. Far from the source this is the old rule of the square: twice the distance, a quarter of the rays. Near the window the rule fails, and there one millimetre more can change the result by some percent. *That is why a sample always sits in the same holder.*

And not each ray that arrives makes a click. An alpha particle may stop in the window, or even in the sample itself. A gamma ray may fly through the counter as if it were not there. Chapter 5 tells how the three kinds of rays lose their way.

::: definition def:sur-efficiency (Counting efficiency) {lean="none: a ratio of two measured numbers"}
The **counting efficiency** $\varepsilon$ is the share of the decays in the sample that make a click:
$$ \varepsilon = \frac{\text{clicks of the sample in some time}}{\text{decays of the sample in the same time}} . $$ {#eq:sur-seen}
:::

## From clicks to becquerels {#sec:sur-to-becquerel}

The efficiency is not looked up in a book. It is measured, with a standard: a sample of the same shape in the same holder whose decays per second are known from somebody else's careful work. Count it, divide, and you have $\varepsilon$ for this ray, this shape and this place. For another ray it is another number.

::: example ex:sur-to-becquerel (Three hundred clicks)
*The question.* A sample gives a net rate of 300 per minute. A standard showed that the counter sees 5 percent of the decays. What is the activity?

*Per second.* $300/60 = 5$ clicks per second.

*Per decay.* $5/0.05 = 100$ decays per second. So $\mathcal{A} = \qty{100}{Bq}$.

*Look back.* Three hundred looks larger than one hundred. But the first number counts clicks in a minute, the second one decays in a second. A number without its unit would have deceived you. And if $\varepsilon$ itself is known to 4 percent only, no night of counting can make the activity surer than 4 percent.
:::

The last sentence is worth a second look. Time makes the root smaller, but it cannot repair a wrong standard or a sample that sits two millimetres too high. When you read "$\pm$ 0.5 percent" in a report, ask if this is the doubt of the clicks only, or of everything.

## Two clicks in one {#sec:sur-two-in-one}

There is a loss of another kind, and it grows when the source is strong. A ray hits a Geiger counter, and for a moment the whole tube is full of charge. Until this has gone, the counter is blind. A second ray in this moment is not counted. For a usual tube the blind time is 50 to 100 microseconds [@wikipediageigermullertube2026].

::: figure fig:sur-two-in-one {fig=p10-04-two-clicks-in-one width=1}
Nine rays arrive, and after each click the door is closed for a while. The counter shows six clicks.
:::

::: definition def:sur-dead-time (Dead time of a counter) {lean="none: a property of an instrument"}
The **dead time of a counter** $t_\mathrm{d}$ is the time after a click in which it cannot count another one.
:::

::: derivation der:sur-dead (What it should have shown) {lean="none: a count of blind seconds"}
*We need:* a counter that is blind for exactly $t_\mathrm{d}$ after each click, and does not care about rays that come while it is blind.

1. Let the counter show $R_\mathrm{seen}$ clicks in each second. Then it was blind for $R_\mathrm{seen}\,t_\mathrm{d}$ of this second.
2. All that it showed came in the rest of the second, $1 - R_\mathrm{seen}\,t_\mathrm{d}$.
3. So the rays really came at the rate
$$ R_\mathrm{true} = \frac{R_\mathrm{seen}}{1 - R_\mathrm{seen}\,t_\mathrm{d}} . $$ {#eq:sur-dead}

*What it says.* At low rates nothing changes. At high rates the counter lags more and more, and it can never show more than $1/t_\mathrm{d}$.
:::

With $t_\mathrm{d} = \qty{100}{µs}$ a display of 100 per second stands for 101. A display of 1000 stands for 1111, and 5000 stands for 10,000. Half of the rays were lost.

::: figure fig:sur-lags {fig=p10-04-rate-that-lags width=1}
Shown rate against true rate for a dead time of 100 microseconds. The thin straight line would be a perfect counter. The blue line follows @eq:sur-dead. The dashed line is a counter in which each new ray, also an uncounted one, starts the blind time again.
:::

Look at the dashed line in @fig:sur-lags. Some counters behave like this [@wikipediadeadtime2026]. When the rays come very fast, such a counter hardly wakes up, and its display goes *down*. One number on the display then belongs to two true rates, a harmless one and a very high one. No formula can tell you which.

So here is when you must not correct. If the correction is more than some percent, it rests on how well you know $t_\mathrm{d}$ and on how the counter behaves. Better take a sample that is further away or a faster counter. *A correction is a good servant for small losses and a bad one for large ones.*

::: pitfall pit:sur-clicks-and-dose (Clicks are no dose)
A cheap counter often has a second number on its display, a dose. It is computed from the clicks with one fixed factor, as if all rays were those of the source used in the factory. A click does not tell which ray came or how much energy it left behind. So this number can be wrong by a large factor in both directions. What a dose is, and who can measure one, comes in Chapter 6.
:::

::: figure fig:sur-check-counters {fig=p10-04-check-same-stone-two-counters width=1}
For the check questions. The same stone in two counters, invented numbers.
:::

::: check chk:sur-what-the-counter-misses
1. In @fig:sur-check-counters the two counters show different rates for one stone. Is one of them broken? Compute the activity from each.
2. Which of these three can you compare between two laboratories: clicks per minute, net rate, becquerels?
3. A counter has a dead time of 200 microseconds and shows 500 clicks per second. What is the true rate?
4. You move a small source from 10 cm to 30 cm. About how does the count rate change?
:::
