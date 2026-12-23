---
title: When less does not matter
---

A small ferry takes twenty people over a river, and it goes four times in an hour. In the morning five hundred people wait. How many cross in the next hour? Eighty. In the afternoon two hundred are left, and still eighty cross in an hour. The length of the queue does not matter, because the ferry is full each time.

Late in the evening seven people wait. The ferry goes with seven.

This is all that there is to order zero. It is not a strange reaction. It is a full ferry, and it ends when the ferry is no longer full.

## Full places {#sec:fad-full-places}

Where are the ferries in chemistry? They are places. On the metal net of a factory a molecule must sit on the metal before it can react. In the body it must lie in the pocket of an enzyme. The number of places is fixed. If there are many more molecules than places, all places are taken, and a molecule more in the gas has to wait like the others.

::: figure fig:fad-full-surface {fig=p4-02-full-surface width=1}
A surface with eight places. Left, few molecules in the gas: two places are taken. Middle and right, all places are taken. Twice the gas changes nothing, because nothing more can sit down.
:::

P2 has the rate for the enzyme (@eq:cat-saturation). A surface with one kind of guest gives the same form:
$$ r = r_\mathrm{max}\,\frac{c}{K_\mathrm{M} + c}. $$ {#eq:fad-busy-rate}
The fraction is the share of the places that are taken. The constant $K_\mathrm{M}$ is the concentration at which half of them are. (Chapter 11 derives this law with care, and asks when it is fair.) What we want here is something that P2 did not ask. How does the substance fade in *time*?

::: derivation der:fad-busy-time (A place that gets less to do) {lean="none: a separation of variables with the integral of 1 over c"}
In each second $\mathrm{d}c/\mathrm{d}t = -r_\mathrm{max}\,c/(K_\mathrm{M} + c)$. Bring $c$ to the left and the time to the right:
$$ \frac{K_\mathrm{M} + c}{c}\,\mathrm{d}c = \left(\frac{K_\mathrm{M}}{c} + 1\right)\mathrm{d}c = -r_\mathrm{max}\,\mathrm{d}t. $$
Add up both sides from the start to the time $t$. The first term gives a logarithm and the second the difference itself:
$$ (c_0 - c) + K_\mathrm{M}\ln\frac{c_0}{c} = r_\mathrm{max}\,t. $$ {#eq:fad-busy-time}
:::

Two old friends stand side by side in this line. The part $c_0 - c$ is the straight line of order zero, and the logarithm is order one. At first $c_0 - c$ grows fast and the logarithm hardly moves. At the end it is the other way round.

::: example ex:fad-line-breaks (What is there when the line says empty?)
A substance starts at $c_0 = 100$ units, and an enzyme with $K_\mathrm{M} = 5$ units can take away $r_\mathrm{max} = 5$ units in a minute. How long does the first half take? And what is left after 20 minutes?

*A pure order zero* would need 10 minutes for the half, and after 20 minutes nothing would be left.

*The first half* by @eq:fad-busy-time: $(50 + 5\ln 2)/5 = 53.5/5 = 10.7$ minutes. This is only 7 percent more than the line says.

*After 20 minutes* the right side is 100, so $c = 5\ln(100/c)$. Try $c = 10$: the right side is 11.5. Try 11: it is 11.04. So $c = 11$ units. When the straight line says "empty", 11 percent of the substance is still there. From here the halves get shorter and shorter: 1.8 minutes, then 1.2, then 1.0. They come close to $5\ln 2/5 = 0.7$ minutes, and that is order one.
:::

::: figure fig:fad-line-that-must-break {fig=p4-02-line-that-must-break width=1}
The substance of @ex:fad-line-breaks. The straight line is order zero. The curve leaves it slowly and then bends, and it never touches zero. The small picture has the same curve on an axis of logarithms: there the *end* is straight. Computed with invented numbers.
:::

Why must a line of order zero break? Ask the law at the end. It says that the substance goes away at the full speed as long as there is any, and that it stops dead when there is none. One molecule would have to keep all the places busy. No molecule can.

## The order is the share of the empty places {#sec:fad-empty-places}

What is the order on the way, when the ferry is half full? P2 made the order a slope: on two axes with logarithms, it is the slope of the rate against the concentration (@sec:fas-order-is-a-slope). This works at each point of a curve, also when the slope changes from point to point.

::: derivation der:fad-empty-places (The order at one concentration) {lean="none: the derivative of a logarithm"}
The logarithm of @eq:fad-busy-rate is $\ln r = \ln r_\mathrm{max} + \ln c - \ln(K_\mathrm{M} + c)$. We want its slope against $\ln c$. When $\ln c$ grows by a small step $\mathrm{d}c/c$, the last term grows by $\mathrm{d}c/(K_\mathrm{M} + c)$. So
$$ n = \frac{\mathrm{d}\ln r}{\mathrm{d}\ln c} = 1 - \frac{c}{K_\mathrm{M} + c} = \frac{K_\mathrm{M}}{K_\mathrm{M} + c}. $$ {#eq:fad-empty-places}
:::

Read the result once more. The share of the taken places is $c/(K_\mathrm{M} + c)$. What is left, $K_\mathrm{M}/(K_\mathrm{M} + c)$, is the share of the *empty* ones. So on a full surface the order is zero, on an empty one it is one, and with half of the places taken it is one half. The order is no property of the substance. It tells you how much room is left.

::: figure fig:fad-order-is-room {fig=p4-02-order-is-room width=0.9}
The order against the concentration, in units of $K_\mathrm{M}$. At a concentration of $K_\mathrm{M}$ the order is one half. It takes 19 times $K_\mathrm{M}$ to bring it down to 0.05.
:::

A drug at a high dose can behave in this way: twice the amount stays more than twice as long. That is a good reason to read the paper in the box and to ask a doctor or a pharmacist, and never to work out a dose from a law. All numbers in this chapter that sound like medicine are invented.

::: figure fig:fad-busy-enzyme {fig=p4-02-busy-enzyme width=1}
A substance in the blood with an enzyme that is full (left), and one with an enzyme that has much room (right), each from a start and from twice the start. On the left, twice the amount needs a little more than twice the time. On the right, it needs one half-life more. Invented numbers.
:::

## Two reasons for a zero {#sec:fad-two-zeros}

There is another way to get order zero, and you have seen it. In the iodine clock the vitamin C falls on a line (@sec:what-the-clock-measures). No place is full there. The vitamin C waits for iodine, and the iodine comes from a slow step in which no vitamin C takes part. Such a line does not bend at its end. It breaks off, and the glass turns blue at once.

So look at the last tenth of a straight line. If it bends, something was full and is getting empty. If it ends like a cut thread, the substance had no part in the slow step. Both have order zero in the middle of the run. The end tells them apart, and this is not the last time in this chapter that the end does.

::: check chk:when-less-does-not-matter
1. In a pure order zero, how much of the whole time does the last quarter of the substance need?
2. An enzyme has $K_\mathrm{M}$ = 2 mmol/L, and the substance has 8 mmol/L. Which share of the pockets is busy? What is the order now?
3. @fig:fad-check-order-zero shows three runs that all begin on one line. Which one had a full surface, which one waited for another step, and which one was never of order zero?
4. Someone finds a straight line down to 60 percent and reports order zero. What would you ask?
:::

::: figure fig:fad-check-order-zero {fig=p4-02-check-order-zero width=0.9}
For the check question 3. Three runs that begin alike.
:::

An order of one half, somewhere between empty and full. Are there reactions that *keep* such an order from the start to the end? And if there are, what do their curves look like?
