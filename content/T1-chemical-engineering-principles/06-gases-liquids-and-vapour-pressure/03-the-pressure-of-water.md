---
title: The pressure of water
---

Close a bottle with a little water in it and nothing else, not even air. A gauge on the bottle goes up and then stops. At 25 °C it stops at 3.17 kPa. Take a bottle that is twice as large, or put in twice the water: it stops at the same place. Warm the bottle to 35 °C and it climbs to 5.63 kPa.

## A table with one row for each temperature {#sec:vap-pressure-table}

This is the *vapour pressure* of water, $p^*$. Volume P3 has its own chapter on the reason (@fig:ice-vapour-line). For an engineer it is first of all a table. Two agreements between water and its vapour stand in it: at this temperature this pressure, and at this pressure this temperature.

| Temperature, °C | $p^*$, kPa | Temperature, °C | $p^*$, kPa |
| ---: | ---: | ---: | ---: |
| 0 | 0.61 | 40 | 7.38 |
| 5 | 0.87 | 50 | 12.35 |
| 10 | 1.23 | 60 | 19.95 |
| 15 | 1.71 | 70 | 31.20 |
| 20 | 2.34 | 80 | 47.41 |
| 25 | 3.17 | 90 | 70.18 |
| 30 | 4.25 | 100 | 101.4 |
| 35 | 5.63 | 120 | 198.7 |

::: figure fig:vap-vapour-pressure-of-water {fig=t1-06-vapour-pressure-of-water width=1}
The numbers of the table as a line. From 20 °C on it takes about twelve degrees to double. Computed with the formulas of the international association for water and steam [@iapws2012], which were fitted to measurements.
:::

The line in @fig:vap-vapour-pressure-of-water is flat on the left and steep on the right. Do not draw a straight line in your head between far points. From 20 to 32 °C the pressure doubles, and from 32 to 44 °C it nearly doubles again. So ten degrees on a summer day are worth much more water than ten degrees in winter. Half of this chapter follows from this bend.

## Reading in both directions {#sec:vap-read-both-ways}

*From left to right:* at 30 °C, how much? You find 4.25 kPa. *From right to left:* the vapour has 1.90 kPa. At which temperature is this the pressure of the table? It lies between 15 °C with 1.71 and 20 °C with 2.34. The step has 0.63 kPa, and you need 0.19 of it, a third. So you guess $15 + 5 \times 0.19/0.63 = 16.5$ °C. The true value is 16.7.

Why is the guess too low? The line is bent, and it hangs *below* the straight line between two of its points. With points that are five degrees apart you miss 0.2 degrees at most, and that is good enough for a glass. The table in @sec:vap-lab-glass has a row for each degree.

## Water does not need the air {#sec:vap-no-air-needed}

Now put air into the bottle, too, as much as in the room. How much vapour is there now?

You may expect less, because the air is in the way. Or you may expect more, because the air "takes up" the water. Neither is right.

::: figure fig:vap-water-does-not-need-the-air {fig=t1-06-water-does-not-need-the-air width=1}
Two bottles at 25 °C, long after they were closed. Left: water and its vapour. Right: water, vapour and air. Count the molecules of water above the surface: ten here and ten there.
:::

In @fig:vap-water-does-not-need-the-air each bottle has the same number of water molecules above the liquid. A gas is nearly empty space. At 1 bar the molecules themselves fill about a thousandth of the room. A water molecule that breaks away from the liquid finds a place, whether there is air or not. The air slows the *way*: with air it takes much longer until the vapour is spread out. It does not change the *end*.

So in a mixture the water behaves as if it were there by itself. It has its own part of the pressure, $p_\mathrm{w}$, and the air has the rest, $p - p_\mathrm{w}$. The part of the water can never stay above $p^*$ of the table while there is a surface where it can condense.

::: remark rem:vap-no-sponge
**The air is a companion and no sponge.** People say that warm air "can hold more water" than cold air. The sentence gives the right number for the wrong reason. The empty space above the water would hold the same amount. What counts is the *temperature*: warm water molecules leave the liquid more often. Say "at 30 °C there can be more vapour", and you are safe.
:::

## Boiling is a crossing {#sec:vap-boiling}

When you warm water in an open pan, its vapour pressure climbs along the line. At first the vapour only leaves from the surface. At one temperature $p^*$ is as large as the pressure of the air on the water. From now on a bubble of vapour inside the water can push the water away and grow. That is boiling (@sec:ice-boiling).

So the question "when does water boil?" has a partner: "under which pressure?" You answer it by reading the table from right to left (@fig:vap-boiling-is-a-crossing).

::: figure fig:vap-boiling-is-a-crossing {fig=t1-06-boiling-is-a-crossing width=1}
Three pressures and one line. Where the pressure on the water crosses the line, the water boils: high on a mountain, at the sea, and in a pressure cooker with a working valve. Nobody opens a pressure cooker that is hot.
:::

::: example ex:vap-mountain (Tea at 3000 metres)
*The question.* On a mountain of about 3000 m the barometer shows 70 kPa. At which temperature does water boil there?

*Read from right to left.* The table has 70.18 kPa at 90 °C. So the water boils at 90 °C, 10 degrees earlier than at the sea.

*Look back.* A stronger flame does not help. While water boils, its temperature stays where the pressure wants it, and more heat makes only more steam. Tea turns out weak up there, and beans need much longer. The 70 kPa are our round number for this height. The next question is whether you can turn the trick round. Under 199 kPa, in a pot with a valve, water boils at 120 °C.
:::

::: figure fig:vap-three-pots {fig=t1-06-three-pots width=1}
The same water under three pressures. It boils in all three, and in each at another temperature.
:::

Plants use the crossing in both directions. The closed pans of Rillieux in Chapter 1 had each a little less pressure than the one before, so that the steam of one could boil the next. Other plants put water under pressure, so that it stays liquid far above 100 °C. Each time somebody chose a pressure to get a temperature.

::: figure fig:vap-check-read-the-line {fig=t1-06-check-read-the-line width=1}
For the questions below. A part of the line, large enough to read.
:::

::: check chk:vap-pressure-of-water
1. Read in @fig:vap-check-read-the-line: what is the vapour pressure at 28 °C? At which temperature is it 3.0 kPa?
2. A closed bottle has water, vapour and air at 20 °C, and its gauge shows the whole pressure, 103.3 kPa. How much of it belongs to the water, and how much to the air?
3. Somebody pumps on a flask with water of 20 °C until the water boils. What does the gauge show at that moment?
4. A bottle has 1 mL of water at 25 °C, and a second one, of the same size, has 100 mL. In both some liquid is left. In which is the pressure of the vapour larger?
:::
