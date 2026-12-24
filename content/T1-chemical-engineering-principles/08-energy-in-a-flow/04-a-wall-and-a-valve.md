---
title: A wall and a valve
---

Two things stand in each plant and look as if they did nothing. One is a wall with a stream on each side. The other is a valve: a pipe that is a little narrower at one place. The first one can save more energy than most machines in the plant. The second one changes a stream completely, and its second book is empty.

## Two streams that never touch {#sec:enf-exchanger}

A dairy warms milk, holds it warm for a short time to kill germs, and cools it down again. So it needs heat first and cold afterwards. Do you see what could be done?

::: figure fig:enf-two-streams-one-wall {fig=t1-08-two-streams-one-wall width=1}
A heat exchanger. Two streams run past each other with a wall between them. If the line goes round the whole, no heat crosses it. If it goes round one stream, the heat through the wall crosses it.
:::

A *heat exchanger* is a box with a wall in it. The hot stream gives heat to the wall, the cold one takes it, and not a drop is mixed. Look at the line in @fig:enf-two-streams-one-wall. Round the whole box, $\dot Q$ is zero, because the heat stays inside. So one stream has less by just as much as the other one has more:
$$ \dot m_\mathrm{hot}\,(h_\mathrm{hot,in} - h_\mathrm{hot,out}) = \dot m_\mathrm{cold}\,(h_\mathrm{cold,out} - h_\mathrm{cold,in}) . $$ {#eq:enf-exchanger}

This is the old game from Chapter 3. The line round the whole does not see what goes on between the parts. A line round one stream does.

::: example ex:enf-milk (Milk warms milk)
*The question.* Milk of 4 °C has to reach 72 °C. How much heat does one kilogram need? How much does it need when the outgoing milk hands nine tenths of it back? The heat capacity is 3.9 kJ/(kg K). All numbers are our round numbers.

*Without the exchanger:*
$$ \qty{3.9}{kJ/(kg.K)} \times \qty{68}{K} = \qty{265}{kJ/kg} . $$

*With it.* The cold milk goes along the wall first, and on the other side runs the hot milk that has done its work. Nine tenths of the 68 K are 61.2 K. So the cold milk leaves the exchanger with $4 + 61.2 = 65.2$ °C. The heater only has to do the rest, from 65.2 to 72 °C:
$$ \qty{3.9}{kJ/(kg.K)} \times \qty{6.8}{K} = \qty{26.5}{kJ/kg} . $$

*Check* with the other stream. The hot milk loses as much as the cold one takes: it leaves with $72 - 61.2 = 10.8$ °C.

*Look back.* A tenth of the heat is left to pay for. And the milk is nearly cold again, so the cooling costs only a tenth, too. One wall has saved on both bills.
:::

::: figure fig:enf-milk-warms-milk {fig=t1-08-milk-warms-milk width=1}
The dairy of @ex:enf-milk. The wide red band goes round in a circle inside the plant. Only a thin one comes in from outside.
:::

Can the cold milk get warmer than half way? The two streams are equally large. If you think of a mixture, you expect 38 °C, the middle between 4 and 72. But they do not mix. It depends on which way they run.

::: figure fig:enf-enthalpy-handed-over {fig=t1-08-enthalpy-handed-over width=1}
Temperatures along the wall for equal streams. Left, both run in the same direction: they meet in the middle at best. Right, they run against each other: at each place the hot one is a little hotter, and the cold one can leave nearly as hot as the hot one came in.
:::

When both run in the same direction (@fig:enf-enthalpy-handed-over, left), the two temperatures come together, and at 38 °C it is over. When they run against each other, the cold milk meets hotter and hotter milk on its way. There is always a small difference that drives the heat, all along the wall. So the exchanger can go to 90 percent and beyond. It only has to be longer. How long, you learn in Volume T2.

Your own body does this too. In the legs of a duck that stands on ice, the warm blood on its way down runs beside the cold blood on its way up.

## Heat goes in, and nothing goes out {#sec:enf-houston}

::: figure fig:enf-exchanger-with-closed-doors {fig=t1-08-exchanger-with-closed-doors width=1}
The exchanger of Houston in 2008 as an account. Steam brings heat in. The two ways out on the other side are closed. What does the second book say?
:::

On the morning of 11 June 2008, in a plant for synthetic rubber in Houston, Texas, steam went through the tubes of a heat exchanger to clean them. On the other side of the wall, in the shell, there was still liquid ammonia. For a repair on the day before, the way from the shell to the relief valve had been closed, and nobody had opened it again. A second valve, on the way to the control of the pressure, was closed as well [@csbgoodyear2011].

Write the account of the shell. In: heat, minute after minute. Out: nothing. So the energy stored inside grows, and with it the temperature and the pressure. An account like this has no steady state. The shell burst. One worker was killed, and six others were hurt.

The arrow for the heat was on everybody's drawing. What was missing was the sentence "and by which way does it leave?" The report names several things that failed: the handover from one shift to the next did not say in clear words that the way was still closed, and the count of the people was wrong. The woman who had died was found hours after everybody had been called safe [@csbgoodyear2011]. The report has no single guilty person in it, and neither has this page.

Two lessons belong to this chapter. *Heat that goes into a closed box is a stored heat.* And *a way out that protects people is never closed without another one that stands open, and a person who watches it.* Chapter 10 comes back to accounts that grow with time.

## The valve that does nothing {#sec:enf-valve}

Steam of 10 bar comes to a valve that is nearly closed. Behind it there is only the pressure of the air. The steam squeezes through. What is it like on the other side: hotter, colder, or the same?

Put the line round the valve. Is there a shaft? No. Does heat go through the wall? Next to nothing, because the steam is gone in a moment. One stream in, one stream out, equally many kilograms. @eq:enf-flow gives
$$ 0 = \dot m\,(h_2 - h_1) , \qquad h_2 = h_1 . $$ {#eq:enf-valve}

::: figure fig:enf-valve-does-nothing {fig=t1-08-valve-does-nothing width=1}
Before and after the valve. The pressure has fallen to a tenth, and the enthalpy is the same. We look at places a little away from the narrow part, where the stream is slow again.
:::

A valve leaves the enthalpy as it was. That is all that the second book says, and it is enough.

::: example ex:enf-valve (Two streams through the same valve)
*The question.* Dry steam of 10 bar (180 °C) goes through a valve to the pressure of the air. What temperature does it have then? And what becomes of *water* of 180 °C that goes through such a valve?

*Steam.* It has 2777 kJ/kg before, and so it has 2777 kJ/kg after. But dry steam of 100 °C has only 2676 kJ/kg. The other 101 kJ/kg have to be somewhere, so the steam is hotter than 100 °C. Steam near 100 °C has $c_p = 2.0$ kJ/(kg K). So it is hotter by
$$ \frac{\qty{101}{kJ/kg}}{\qty{2.0}{kJ/(kg.K)}} = \qty{50}{K} . $$
It has 150 °C. It is no longer at the edge: it can cool by 50 K before a drop appears.

*Water.* It has 763 kJ/kg. Water of 100 °C can hold only 419. The other 344 kJ/kg turn a part of it into steam. If the share is $x$,
$$ \qty{419}{} + x \times \qty{2257}{} = \qty{763}{} , \qquad x = \qty{0.15}{} . $$
So 15 percent of the water turns into steam at once, and the rest is water of 100 °C.

*Look back.* One valve, one rule, two different results: steam gets drier, and water becomes a mixture (@fig:enf-valve-on-the-steam-picture).
:::

::: figure fig:enf-valve-on-the-steam-picture {fig=t1-08-valve-on-the-steam-picture width=1}
Both ways through the valve run straight down, along the axis of temperature, because $h$ does not change. The steam lands to the right of the edge and is dry and hot. The water lands between the two edges and is a mixture.
:::

The second case is the tank of Chapter 7, in which a part of the liquid turns into vapour. It is also the reason why hot water under pressure is dangerous. If a vessel with water of 180 °C breaks, a seventh of the water becomes steam in a moment, and the steam needs more than a thousand times as much room.

Why does the steam cool from 180 to 150 °C, when no heat has left? In dense steam the molecules are near each other, and they attract each other a little. Behind the valve they are far apart. To go apart takes energy, and they take it from their own motion. A gas whose molecules do not attract each other at all would keep its temperature. Air at room temperature comes close to that.

::: figure fig:enf-check-valve {fig=t1-08-check-valve width=1}
Check question. A stream has gone through a valve. Which of the five sentences are true for each stream, which ones for some, and which ones for none?
:::

::: check chk:enf-wall-and-valve
1. Answer the question of @fig:enf-check-valve.
2. In a counterflow exchanger the hot stream is twice as large as the cold one. Both are water. The cold one gets warmer by 40 K. By how much does the hot one cool?
3. Write the account of the shell in Houston with the four words *stored*, *in*, *out* and *zero*. What changes in it when one way out is open?
4. Water of 150 °C under pressure goes through a valve to the pressure of the air. How much of it becomes steam?
:::
