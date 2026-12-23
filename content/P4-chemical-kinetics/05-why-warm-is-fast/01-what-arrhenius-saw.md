---
title: What Arrhenius saw
---

In water with a little acid, cane sugar falls apart into two smaller sugars. A chemist named Spohr measured how fast, at five temperatures. In 1889 Svante Arrhenius printed his numbers again [@arrhenius1889, page 229]. The unit is Spohr's own, and here only the ratios count.

| Temperature, °C | 25 | 40 | 45 | 50 | 55 |
| --- | --- | --- | --- | --- | --- |
| Constant | 9.67 | 73.4 | 139 | 268 | 491 |

From 25 to 55 °C the constant became 51 times as large. In the paper there are more tables like this one. Arrhenius made none of these measurements. He collected them from others, eight sets for seven reactions, and he asked what they have in common.

::: figure fig:war-sugar-of-1889 {fig=p4-05-sugar-of-1889 width=1}
The eight sets of 1889, drawn from the tables of the paper. In each one the logarithm of the constant runs along a line against $1/T$. The numbers are our slopes in kJ/mol. The lines are moved up and down so that you can see them all.
:::

You know this picture. What the paper asks next is not in P2, and it is the better part.

## Too steep for the speed {#sec:war-too-steep}

At 25 °C one degree more makes the sugar reaction 15 percent faster. Arrhenius speaks of about 10 to 15 percent per degree for reactions near room temperature [@arrhenius1889]. The ester with lye in his own table has less, 6 to 7 percent. What else changes so much when the water gets one degree warmer?

He goes through the list. The *speed* of molecules grows with $\sqrt{T}$, and so does the number of their meetings. That makes about $\tfrac16$ of a percent per degree. How thick the liquid is does change more, by about 2 percent per degree. Nothing comes near to 10 or 15.

Do the sum for the whole table. From 25 to 55 °C the speed grows by the factor $\sqrt{328.15/298.15} = 1.049$. If speed were the reason, the 9.67 would become 10.1. Spohr measured 491.

::: figure fig:war-too-steep {fig=p4-05-too-steep-for-speed width=0.85}
The sugar in acid. The points are the measured constants, and the dashed line is what faster molecules would do. It leaves the bottom of the graph only when you look closely.
:::

So the common sentence "warm molecules move faster, therefore they react faster" is not wrong in its first half. It is wrong by a factor of fifty in its second half.

## A small part that is ready {#sec:war-active}

What can grow by 15 percent per degree? Arrhenius knew one thing that does: a chemical equilibrium that takes up heat. Its constant $K$ can grow this fast, by the equation of van 't Hoff (@der:far-van-t-hoff in P2). So he made a guess. Not the cane sugar reacts, but something that forms from it, a hypothetical "active cane sugar". It stands in balance with the ordinary sugar, there is always only a trace of it, and it takes up heat when it forms. Warm the water, and there is more of it. The acid only ever meets the few that are ready.

::: figure fig:war-active-molecules {fig=p4-05-active-molecules width=1}
The idea of 1889. Most of the sugar is not ready. A few molecules are, and they are in balance with the rest. When it gets warmer the crowd looks the same, but the ready ones are several times as many. The numbers of dots are far too large for a real solution.
:::

Look at what this guess does. It takes the question "why does the *rate* grow so fast?" and turns it into "why does the *number* of ready molecules grow so fast?" For the second question there was an answer already. An equilibrium constant follows $\mathrm{d}\ln K/\mathrm{d}T = \Delta H/(RT^2)$. If the rate follows the number of ready molecules, then its constant follows the same law, with the heat of getting ready in the place of $\Delta H$.

::: law law:war-arrhenius (The law of Arrhenius, with its condition) {lean="none: a statement about measured rate constants, and the condition is about the range of a measurement"}
Over a range of temperature in which one and the same step decides the rate,
$$ k = A\,\mathrm{e}^{-E_\mathrm{a}/(RT)}, \qquad\text{or}\qquad \ln k = \ln A - \frac{E_\mathrm{a}}{RT}, $$ {#eq:war-arrhenius}

with two numbers $A$ and $E_\mathrm{a}$ that do not change with the temperature.
:::

This is @law:fas-arrhenius again, with a condition in front. Most of this chapter is about that condition. @sec:slope-and-factor-are-tied asks what five points can tell about the two numbers. @sec:what-the-slope-means asks what $E_\mathrm{a}$ is the energy *of*. @sec:lines-that-bend looks at cases in which more than one step decides.

Today we say it with energies. Molecules hand energy to each other all the time, and at each moment a few have a lot of it. The share with at least the energy $E$ is $\mathrm{e}^{-E/(RT)}$ in the simplest model (@der:fas-fraction-above). Compare the two effects of ten degrees, from 25 to 35 °C, for a barrier of 52.9 kJ/mol:

- the number of meetings grows by the factor $\sqrt{308.15/298.15} = 1.017$, which is 1.7 percent;
- the share of meetings with enough energy grows from $5.40 \times 10^{-10}$ to $1.079 \times 10^{-9}$, and that is a factor of 2.00.

::: figure fig:war-hits-against-share {fig=p4-05-hits-against-share width=0.85}
Ten degrees more, from 25 to 35 °C, with a barrier of 52.9 kJ/mol. The meetings hardly change. The share of the strong ones doubles.
:::

If you keep one sentence from this section, take this: warm is fast because *more molecules are ready*, not because they meet more often.

One more thing about the old tables. For sugar there is a second set, by Urech, and in it the constant at 1 °C is printed as 0.434, while the one at 10 °C is 0.217. A reaction that slows down when it gets warmer, and only there? With his own formula Arrhenius computed 0.491 for this place, and his formula gives in truth 0.0491. So a zero is missing in the print, two times. We used 0.0434. You can find such a slip only if you compute the old numbers again.

::: check chk:what-arrhenius-saw
1. At 15 °C one of the reactions in the paper gets 7 percent faster per degree, and another one gets 17 percent. Which one has the larger barrier?
2. A friend says: "At 55 °C the sugar molecules hit the acid much more often than at 25 °C." By how much more often, about?
3. In the guess of 1889 the ready molecules are always few. Suppose half of all sugar were ready. Could the rate still become 51 times as large by warming?
4. @fig:war-check-1889 has three observations. Which one *needs* ready molecules, and which ones does a small change of the speed explain?
:::

::: figure fig:war-check-1889 {fig=p4-05-check-1889 width=1}
For the check question 4. Three things that change with ten degrees more.
:::

The sugar and the glow sticks tell you that warm is much faster. The kitchen has a rule that says how much.
