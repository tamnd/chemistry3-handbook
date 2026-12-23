---
title: The Table of Entropies
---

The powder from Washington is done. Its number, 167.59, now stands in a table beside a few hundred others. What can such a table tell you, before you compute anything with it?

## One zero for all {#sec:low-table}

::: definition def:low-standard-entropy (Standard entropy)
The **standard entropy** $S^\circ$ of a substance is the entropy of one mole of it at a pressure of 1 bar, counted from the perfect crystal at 0 K. Tables give it at 25 °C.
:::

Three things are worth a look. It is an $S$ and not a $\Delta S$, because the third law gives the start. The elements do *not* have zero. One mole of iron or of oxygen has been warmed like everything else. And if a crystal keeps a rest, the rest belongs to the number. So water has 69.95 J/(mol K), with the 3.4 of the ice inside.

::: figure fig:low-entropy-table {fig=p3-05-entropy-table width=1}
Sixteen substances on one scale, in J/(mol K) at 25 °C. The gases stand high, and helium, the lightest of the four, stands lowest among them. Values from [@cox1989; @robie1995; @furukawa1951].
:::

@fig:low-entropy-table sorts itself. The hard crystals are at the bottom, then come soft crystals and liquids, and the gases are at the top. Only helium stands lower than its neighbours, and you see soon why. The largest molecule of the solids, benzoic acid, reaches up to the gases with 15 atoms in each molecule. This is not a law, but it is a good first guess.

## Heavy, soft and large {#sec:low-size}

Why does lead have 64.8 and diamond only 2.4? Both are elements, and both are crystals. Look at how their atoms shake. In lead a heavy atom hangs on weak springs. It shakes slowly, and a slow shaking takes small packets of energy. So even in the cold there are many packets to hand out, and many ways to do it. In diamond a light atom hangs on stiff springs. It shakes fast, and one packet is so large that at 25 °C most of the shakings have none (@fig:low-heavy-soft).

::: figure fig:low-heavy-soft {fig=p3-05-heavy-soft-hard width=1}
Two crystals at 25 °C. The springs of lead are soft and its atoms are heavy, so the energy comes in many small packets. Diamond is hard and light, and its packets are few and large. The number of packets is drawn as an idea.
:::

You can hear the difference on a guitar. The heavy string has a low tone, and the light one has a high tone. Low tones are cheap, and that is what entropy counts.

For gases the mass has its own rule. @fig:low-size has 13 gases. The five noble gases lie on a line, if you give each step of the mass the same factor. Each of their molecules is one atom. It cannot turn or bend, so only the mass is different. The rule is $\tfrac{3}{2}R\ln M$. From helium to xenon the mass grows by a factor of 32.8, and
$$ \tfrac{3}{2} \times \qty{8.314}{} \times \ln \qty{32.8}{} = \qty{43.5}{J/(mol K)}. $$
The table has $169.69 - 126.15 = 43.5$.

::: figure fig:low-size {fig=p3-05-entropy-and-size width=1}
The entropy of gases at 25 °C against the mass of one mole. The line belongs to gases of single atoms. All other molecules lie above it, because they can turn and shake too. Values from [@cox1989].
:::

There is a catch in this agreement. The numbers of the noble gases in the table were *computed* with the formula of Sackur and Tetrode, which has this term in it. So they cannot test it. And this is not special to the noble gases. For the small gases of the table, such as nitrogen, hydrogen and ammonia, somebody counted the ways to fly, to turn and to bend, and took the steps of the energy from their light. A test needs the other way too: to measure the heats from near zero, and to compare. For oxygen William Giauque did it, and heat and light agree exactly [@giauque1949]. For hydrogen they do not, and @sec:low-slope tells what came of it.

Look at argon and carbon dioxide in the figure. Their masses are nearly the same, 40 and 44. But carbon dioxide has 59 J/(mol K) more. A molecule of three atoms can turn and bend, and an atom of argon can only fly.

## The entropy of a reaction {#sec:low-reaction}

Now the table begins to work for you. $S$ depends only on the state, so you may add up both sides:

$$ \Delta S^\circ = \sum S^\circ(\text{products}) - \sum S^\circ(\text{reactants}), $$ {#eq:low-reaction}

and each value is multiplied by its number in the equation.

::: example ex:low-ammonia-entropy (The entropy of making ammonia)
For $\ce{N2(g) + 3H2(g) -> 2NH3(g)}$ at 25 °C:
$$ \Delta S^\circ = 2 \times \qty{192.77}{} - \qty{191.609}{} - 3 \times \qty{130.680}{} = \qty{-198.11}{J/(mol K)}. $$
*Is the sign right?* Four moles of gas become two. A mole of small gas molecules has about 100 to 200 J/(mol K), so two moles less cost a few hundred. The sign and the size are what you expect.
:::

::: figure fig:low-reaction-bars {fig=p3-05-reaction-entropy-bars width=1}
Before and after. Most of the entropy of the left side is in the three moles of hydrogen. Computed from [@cox1989].
:::

The most common mistake here is to put zero for nitrogen and hydrogen, because they are elements. Then ammonia would have a *positive* $\Delta S$ of 386. @fig:low-reaction-bars shows how much would be forgotten.

## A furnace that measures an entropy {#sec:low-slope}

Is −198 true? The three numbers in it were counted from light. And if you take the heats, you meet a disagreement. In 1930 Giauque added up the heats of hydrogen from the cold end. He found 124.4 J/(mol K), and the count from its light gives 130.7 [@giauque1930]. For three moles of hydrogen the difference is 19 J/(mol K). With the hydrogen from the heater, $\Delta S^\circ$ would be $-198.1 + 18.8 = -179.3$ J/(mol K). Which one is right? You would like a judge who uses neither a heater in the cold nor a lamp.

There is a judge. You know $\Delta G = \Delta H - T\Delta S$. If you draw $\Delta G$ against $T$, the line falls or climbs with $-\Delta S$. (In Chapter 6 this becomes an exact law.) And you can get $\Delta G$ from a yield: $\Delta G^\circ = -RT\ln K$. So measure how much ammonia a furnace makes at different temperatures. The slope is an entropy.

In 1923 A. T. Larson and R. L. Dodge did the measurements [@larson1923]. They sent nitrogen and hydrogen through a hot tube full of catalyst and measured how much ammonia came out. We take their eight values at 10 atm, from 325 °C to 500 °C.

::: figure fig:low-slope {fig=p3-05-slope-check width=1}
Gibbs energy of the ammonia reaction, from eight yields of 1923. The slope of the line is an entropy with the sign turned round. Computed from [@larson1923].
:::

::: example ex:low-slope (A furnace as a judge)
The points of @fig:low-slope lie on a line. It climbs by 39.6 kJ/mol over 175 K, so
$$ \Delta S = -\frac{\qty{39600}{J/mol}}{\qty{175}{K}} = \qty{-226}{J/(mol K)} $$
in the middle, at 686 K. The table has −198 at 298 K. *Do they disagree?* No, for the temperature is another one. When you warm both sides, the four moles on the left take up more than the two moles on the right. With the heat capacities of the three gases the tables give −227.5 at 686 K [@janaf1998]. With the hydrogen from the heater it would be 18.8 less negative, about −209.
:::

So the furnace says −226, the light says −227.5, and the heater says −209. The judge is clear. The furnace and the light are 0.7 percent apart, and the heater missed something.

What did it miss? Hydrogen has two kinds of molecules, three of one kind for each one of the other. The nuclei spin in the same direction or in opposite directions. In the cold the two kinds do not change into each other, so the solid at 13 K is a mixture that cannot sort itself, and the molecules of the larger part still have a choice of direction. It keeps a rest of 6.3 J/(mol K), for the same reason as ice: *when it had to, it could not*. Giauque counted this rest, and with it the heats fit the light [@giauque1930]. So the third law stands, and it told him that solid hydrogen is not in order.

Think of how different the two witnesses are. On one side somebody looked at the light of single molecules. On the other side somebody let gas flow through a hot tube and measured what came out. *The two have nothing in common except the laws.* And between them they found 6 joules that were missing in a cold thimble.

This also answers the question of the first page. How do you find an entropy without an instrument for it? You add up all the heats from the cold end. You compare the sum with the count from the light. And if the two do not agree, you ask a reaction.

::: check chk:low-sign
1. @fig:low-check-sign has three reactions as small pictures. In which one does the entropy grow, in which one does it fall, and in which one does it hardly change?
2. Which one has the larger $S^\circ$ at 25 °C, and why: $\ce{Ne}$ or $\ce{Kr}$; $\ce{H2O(l)}$ or $\ce{H2O(g)}$; $\ce{CO}$ or $\ce{CO2}$?
3. A line of $\Delta G$ against $T$ falls by 17 kJ/mol over 100 K. How large is $\Delta S$?
4. Why does the table have a number for $S^\circ$ of nitrogen, and zero for its $\Delta_\mathrm{f}H^\circ$?
:::

::: figure fig:low-check-sign {fig=p3-05-check-sign width=1}
For @chk:low-sign. Each box shows a small piece of gas or solid before and after.
:::
