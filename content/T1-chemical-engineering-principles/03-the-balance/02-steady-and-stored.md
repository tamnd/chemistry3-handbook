---
title: Steady and stored
---

Stand on a bridge and look at the river in the morning. Come back in the evening. The river looks the same: the same width, the same stone in the middle, half under water. Yet no drop from the morning is still there.

::: figure fig:mbl-steady-river {fig=t1-03-steady-river width=1}
The same stretch of a river in the morning and in the evening. The level is the same, and the water is new.
:::

@fig:mbl-steady-river has the idea that saves the most work in this whole volume. If the content of a box does not change, the term *stored* is zero. Then the sentence gets shorter: *what goes in comes out*.

## The word steady {#sec:mbl-steady}

::: definition def:mbl-steady-state (Steady state) {lean="none: a definition of a word, with nothing to prove"}
A box is in a **steady state** when no number inside it changes with time: not the mass, not the composition, not the temperature. Then nothing is stored, of any substance, and
$$ \text{in} + \text{made} = \text{out} + \text{used up} . $$ {#eq:mbl-steady}
:::

Most large plants run steady for weeks. Somebody starts them, and it takes hours or days until the numbers rest. Then they stay, day and night, because each start costs time and spoils product. This is why nearly all flow sheets in this book have flows and no clock.

Steady does *not* mean that nothing happens. The river runs. The evaporator boils. Each minute new juice comes in and syrup goes out. Only the picture stands still.

::: figure fig:mbl-steady-or-at-rest {fig=t1-03-steady-or-at-rest width=1}
Four sinks. In two of them the level does not change. Which of these two is steady with a flow, and which one is at rest?
:::

In @fig:mbl-steady-or-at-rest the first two sinks have the same level all day. In the first one the tap is open and the drain is open, and both pass the same flow. In the second one tap and drain are closed. A photograph cannot tell them apart. You need to look at the arrows and not at the level.

## The store that changes {#sec:mbl-store}

::: definition def:mbl-accumulation (Accumulation) {lean="none: a definition of a rate, with nothing to prove"}
The **accumulation** is what is stored in each unit of time. For a content $m$ that has a flow in and a flow out, and no reaction,
$$ \text{accumulation} = \dot m_\mathrm{in} - \dot m_\mathrm{out} . $$ {#eq:mbl-accumulation}
If it is positive, the content grows. If it is negative, the content shrinks.
:::

Take a water tower of a small town. Pumps lift 50 m³ of water into it in each hour, day and night. The town takes 20 m³ in an hour at night, and 100 m³ in an hour when everybody gets up. The numbers are ours, but each town has a curve like this.

::: figure fig:mbl-store-in-a-day {fig=t1-03-store-in-a-day width=1}
Top: water that comes into the tower and water that leaves it, hour by hour. Bottom: the water in the tower. Where the town takes more than the pumps give, the content falls.
:::

Read @fig:mbl-store-in-a-day from the top to the bottom. At midnight the tower has 200 m³. Until six o'clock it stores $50 - 20 = 30$ m³ in each hour, so it has $200 + 6 \times 30 = 380$ m³ at six. Then the town wakes up. From six to nine the accumulation is $50 - 100 = -50$ m³ in each hour. After three hours 150 m³ are gone, and 230 m³ are left.

Look at the highest point of the lower curve. It is not at the hour when the most water comes in. It is where the two upper lines *cross*: until then in is larger than out, and after that it is smaller. The content has its top where the accumulation is zero. If you know this, you can read many curves in science without a formula.

Now look at the two ends of the curve. At midnight there are 200 m³ again. So for a *whole day* nothing is stored, and what goes in comes out: 24 times 50 is 1200 m³, and the town used 1200 m³. The tower is not steady from hour to hour. Over a day its account closes as if it were. When you choose the time of an account, choose one that begins and ends with the same content.

## Steady for each substance {#sec:mbl-steady-each}

One number that stands still is not enough. Think of a fish tank. Water goes into the air, and once a week somebody fills it up with tap water to the same mark. The level is steady from week to week. Is the tank?

Look at the salts. Tap water has a little of them, and each week some more comes in. The water flies away, and the salts cannot. They have an arrow in and no arrow out. So the salt in the tank grows week by week behind a level that never moves. People who keep fish know this. They take a part of the old water out, and that makes the missing arrow.

This story comes back in Chapter 5 with another name, and there it decides whether a plant can run at all.

::: figure fig:mbl-check-steady {fig=t1-03-check-steady width=1}
Check question. The content of four tanks over one day. For which of them is *stored* zero over the whole day? Which one is steady?
:::

::: check chk:mbl-steady
1. Answer the two questions of @fig:mbl-check-steady.
2. Take the water tower at 20 o'clock. It takes in 50 m³ in an hour and gives 90 m³. What is the accumulation, and how much is stored in half an hour?
3. A shop has 40 customers inside all afternoon. Is it at rest or steady? What would you count to find out?
4. A bath tub is filled with the drain half open, and the water rises. Later it stops rising, although nobody has touched the tap. What has become equal?
:::
