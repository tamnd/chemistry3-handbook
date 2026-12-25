---
title: Three Ways to a Gap
---

Two peaks touch each other. The boss wants them apart by tomorrow. What can one do?

## A number for a gap {#sec:clm-gap-number}

First we need to say how good a gap is. Is one minute much? It depends on the peaks. Between two needles it is a wide valley, and between two hills of three minutes it is nothing.

::: definition def:clm-resolution (Resolution of two peaks) {lean="none: a definition, with nothing to prove"}
The **resolution of two peaks** is the distance of their times, divided by the mean of their widths at the foot:
$$ R_\mathrm{s} = \frac{2\,(t_2 - t_1)}{w_1 + w_2} . $$ {#eq:clm-gap}
:::

::: figure fig:clm-gap {fig=a3-09-gap-and-resolution width=1}
Two equal hills with a resolution of 0.75, 1.0 and 1.5.
:::

What do the numbers of @fig:clm-gap mean for your work? Cut the valley between two equal hills down the middle. With $R_\mathrm{s} = 1.0$ each half has lost 2.3 percent to its neighbour. With 1.5 it is 0.13 percent, and most people are content. With 0.75 it is nearly 7 percent, and the valley between the hills is no longer deep. These shares hold for hills of the same size. A small peak beside a large one needs more room.

::: figure fig:clm-gap-machine {fig=a3-09-three-ways-to-a-gap width=1 interactive=gap-machine}
One pair of peaks, and what three remedies make of it, a model. In the web edition you choose the plates and the time of the second peak yourself.
:::

The pair at the top of @fig:clm-gap-machine comes at 2.5 and 2.6 minutes, and the hump of $t_0$ stands at 1.5. With 10,000 plates each peak is about 0.10 minutes wide at the foot, so $R_\mathrm{s} = 0.98$. Now you have three offers.

## First offer: a longer tube {#sec:clm-longer}

A longer tube has more plates. Is that not what we want?

::: law law:clm-root-of-length (The root of the length) {evidence=lab:clm-coins-down-plates lean="none: follows from equal and independent steps, derived below"}
In a longer column of the same kind, with the same flow, the distance of two peaks grows with the length $L$, and their widths grow with $\sqrt{L}$. So
$$ R_\mathrm{s} \propto \sqrt{L} . $$ {#eq:clm-root}
:::

::: derivation der:clm-root-of-length (Why the root) {lean="none: sums of equal and independent steps"}
Take a tube of the length $2L$ as two tubes of the length $L$, one behind the other. A substance needs $t_\mathrm{R}$ for the first one and again $t_\mathrm{R}$ for the second. So all times double, and so does the distance $t_2 - t_1$.

The luck of a molecule in the first tube says nothing about its luck in the second. For independent parts the *squares* of the scatter add. So $\sigma^2$ doubles, and $\sigma$ grows by $\sqrt{2}$. The width $w = 4\sigma$ does the same. In @eq:clm-gap the upper side has the factor 2 and the lower side $\sqrt{2}$, so $R_\mathrm{s}$ grows by $2/\sqrt{2} = \sqrt{2}$. For $m$ tubes the factors are $m$, $\sqrt{m}$ and $m/\sqrt{m} = \sqrt{m}$.
:::

::: figure fig:clm-twice {fig=a3-09-twice-as-long width=1 interactive=stretch-the-tube}
Distance and width against the length of the column. The distance runs along a straight line, and the width along a root. In the web edition you stretch the tube and see what it costs.
:::

::: example ex:clm-twice-as-long (The answer to the prediction)
*Two peaks have $R_\mathrm{s} = 1.0$ in a tube of 150 mm. The pressure is 120 bar, and the second peak comes at 6 minutes. You put a second tube of the same kind behind the first and keep the flow. What do you get, and what does it cost?*

*Solution.* $R_\mathrm{s}$ becomes $\sqrt{2} \times 1.0 = 1.41$. The second peak comes at 12 minutes. The liquid has to be pushed through twice the length of powder, so the pump needs 240 bar.

*Check.* The distance has doubled, and the widths are 1.41 times as large: $2/1.41 = 1.41$.
:::

So choice A was right in the prediction. The peaks do get farther apart, and they get wider while they do it. And you pay twice, with time and with pressure. For twice the gap you would need *four* tubes.

In a gas a long tube costs less, because a thin open tube is easy to blow through. That is why columns for gases are tens of metres long and columns for liquids as long as a hand (@sec:clm-who-flies).

## Second offer: another chemistry {#sec:clm-another-chemistry}

In Chapter 8 the salt in the water and the kind of the liquid had their say about each spot. Here it is the same. Another filling or another mixture holds one of the two substances better than before, and the other one hardly so. The *distance* grows, and the widths stay.

::: example ex:clm-choice-pays (What one minute is worth)
*A column has 10,000 plates. Two peaks come at 10.0 and 10.5 minutes. How well are they parted? With another filling the second one comes at 11.0 minutes, and the plate number is the same. What does that bring? How many plates would you need to get the same at the old times?*

*Solution.* By @eq:clm-plates the width at the foot is $4\,t_\mathrm{R}/\sqrt{N}$, so 0.04 of the time. The widths are 0.40 and 0.42 minutes, and $R_\mathrm{s} = 2 \times 0.5/0.82 = 1.22$. With the new filling they are 0.40 and 0.44, and $R_\mathrm{s} = 2 \times 1.0/0.84 = 2.38$.

At the old times the gap would have to grow by the factor $2.38/1.22 = 1.95$. The plates grow with its square, so one needs $1.95^2 \times 10{,}000$, which is about 38,000.

*Check.* A tube with 38,000 plates is 3.8 times as long. The run takes 40 minutes instead of 11.
:::

A small shift in who holds on is worth a tube of nearly four times the length. The catch is that nobody can compute it well before the experiment. A longer tube is a sure thing with a small gain. Another chemistry is a bet, and it may even swap the two peaks.

## Third offer: more patience {#sec:clm-patience}

One can also make *all* substances sit longer, for instance with an eluent that offers them less company. Remember the row of cups. Two colours part badly when both of them run with the front. When they sit about half of the time, the difference between them can show.

In the last row of @fig:clm-gap-machine both substances are held three times as long as in the first row. The hump stays at 1.5, and the peaks move to 4.5 and 4.8 minutes. The widths are now 0.180 and 0.192, and $R_\mathrm{s}$ has gone from 0.98 to 1.61. That was cheap. But hold them eight times as long, and the peaks come at 9.5 and 10.3 minutes with $R_\mathrm{s} = 2.02$. More than double the time has bought another quarter. Patience pays well at first and badly later.

| Offer | What it changes | What it costs | What it brings in our model |
| ------------ | --------------- | --------------- | ------------ |
| a tube 4 times as long | more plates | 4 times the time and the pressure | 0.98 becomes 1.96 |
| another chemistry | the distance | trials, and no promise | 0.98 becomes 1.92 |
| more patience | both are held longer | 1.8 times the time | 0.98 becomes 1.61 |

Which one would you take? Most people try patience first, if the pair sits close behind $t_0$. Then they try another chemistry. The long tube comes last.

::: figure fig:clm-check-change {fig=a3-09-check-what-to-change width=1}
A bad pair in two columns, a model, for @chk:clm-change.
:::

::: check chk:clm-change
1. In column A of @fig:clm-check-change the pair stands close behind $t_0$. In column B it comes late. For each one, choose the first remedy that you would try.
2. Two peaks at 6.0 and 6.6 minutes are 0.30 and 0.34 minutes wide at the foot. Compute $R_\mathrm{s}$.
3. You have $R_\mathrm{s} = 0.75$ and want 1.5 with a longer tube of the same kind. How long must it be, and how long does the run take?
4. A friend says "With twice the length they must be twice as far apart." In what sense is he right?
:::
