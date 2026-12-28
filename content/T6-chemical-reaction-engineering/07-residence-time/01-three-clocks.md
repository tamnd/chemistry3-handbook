---
title: How long is a stay?
---

A swimming pool holds 300 m³ of water, and pumps send 50 m³ through it in an hour. "So the water stays for six hours," says the person at the desk. A boy has just seen a red ball float in at one end and out over the edge at the other end, in four minutes. And in the corner under the ladder lies a leaf from last week. Who is right about the pool?

## Three clocks {#sec:rtd-three-clocks}

All three are, because they read three different clocks (@fig:rtd-three-clocks).

::: figure fig:rtd-three-clocks {fig=t6-07-three-clocks width=1}
Three clocks for one vessel. The first needs two meters and no molecule. The second belongs to one molecule. The third is the mean over all of them.
:::

*The clock of the pump.* It is the space time, $\tau = V/\dot V$. For the pool it is $300/50 = 6$ h. You can compute it before the first drop of water is in, and it says nothing about the way that the water takes.

*The clock of one molecule.* It starts when the molecule comes in, and it stops when the molecule leaves. This is the *residence time* $t$ of the molecule. Each molecule has one, and no two need be the same.

*The clock of the crowd.* Add up the residence times of many molecules, and divide by their number. This is the mean residence time $\bar t$.

The first clock and the third one often show the same number, and so many books use one word for both. In this volume they stay apart. When they do *not* agree, something is wrong with the vessel or with the measurement, and this is the most useful thing that a test can tell you (@sec:rtd-mean-is-tau).

## A crowd in a museum {#sec:rtd-museum}

A museum lets people in all day. Some come out of the rain, look at one room and go. Some have a grandmother in the group who stops at each picture.

::: figure fig:rtd-crowd-at-a-museum {fig=t6-07-crowd-at-a-museum width=1}
Twelve visitors and the minutes that they stay. The mean is 70 minutes, and nobody stays for just this time. The numbers are invented.
:::

The mean of the twelve stays is 70 minutes. Eight of the twelve are out before that, and the middle of the crowd is out after 45. A few long stays pull the mean up. This is the rule for most vessels, too: *more than half of the molecules leave before the mean time*. Somebody who hears "70 minutes on average" and plans a tour of 70 minutes for each visitor has not understood the museum.

The mean is still good for something. The museum lets in twelve people in an hour. How many are inside at one time? In an hour 12 people come, and each brings 70 minutes with them on average. That is 840 minutes of being there, for each 60 minutes of the clock. So at each moment there are 14 people in the rooms. The number inside is the number that comes in a minute, times the mean stay:
$$ \text{inside} = \text{flow} \times \text{mean stay} . $$ {#eq:rtd-inside}

Turn this round, and you have the mean stay without a single watch. Count the people inside, divide by the flow at the door: $14/(12\ \text{per hour}) = 70$ min. For water the number inside is the volume $V$ and the flow is $\dot V$. So the clock of the crowd should show $V/\dot V$, and this is the clock of the pump. We come back to it with a proof, and with the conditions under which it holds.

## Why the crowd matters {#sec:rtd-why}

If only the mean counted, this chapter could stop here. But a mean hides who leaves early. Think of three tasks:

- *A dye should fade* before the water leaves. The molecules that leave early are still coloured, and no other molecule can fade for them (@sec:tnk-who-stays).
- *Germs in water* should stay with the chlorine for long enough. A person who drinks the glass with the early water has no use for the mean.
- *Milk* is made safe by heat. The hot part of the plant must hold each drop for long enough, and not only the mean drop.

There are also tasks for which the late ones count. A product that stays too long in a hot vessel reacts on to something that nobody wants. For this one must know the tail of the crowd.

So we need the whole crowd: which share of the molecules stays for how long. How do you ask water a question like this? You mark some of it.

::: figure fig:rtd-check-which-clock {fig=t6-07-check-which-clock width=1}
For the first question below. Which clock does each sentence read: the one of the pump, of a molecule, or of the crowd?
:::

::: check chk:three-clocks
1. Give each sentence of @fig:rtd-check-which-clock its clock.
2. A library lends out 400 books each day, and at each moment 8000 of its books are in the homes of readers. How long does a reader keep a book on average? Do you know now how long the fastest reader keeps one?
3. The pump of a tank is set to half its flow. What happens to the clock of the pump? Does the molecule that came in one minute ago notice it?
:::
