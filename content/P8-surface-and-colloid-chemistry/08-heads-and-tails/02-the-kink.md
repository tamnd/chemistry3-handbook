---
title: The kink
---

Three people measure the same soap solution. One of them measures the pull of the surface, one the electric current, and one sends light through it. They sit in three rooms and do not talk to each other. In the evening they compare their curves, and each has a bend in it. All bends are at nearly the same amount of soap. What happens there?

## First the surface {#sec:mcl-below}

Take a glass of clean water and add our guide, sodium dodecyl sulfate, in small portions. Where does the first molecule go? Its tail costs the water something wherever it is, except at the top. There it can stick out into the air. So the first ones go up (@fig:mcl-where-first).

::: figure fig:mcl-where-first {fig=p8-08-where-they-go-first width=1}
Three amounts of soap in water. Little: most of it is at the surface. More: the surface is nearly full, and some molecules are single in the water. Still more: the surface takes no more, and balls form in the water.
:::

The pull of the surface falls with each portion, from 72 to about 40 mN/m (@sec:soa-surface). *This* is the part of the soap's work that you see at the sink: water that spreads on a plate, and an edge of fat that lets go. And it is over *before* the first ball exists. Remember it, because many people believe the opposite (@mis:mcl-below).

When the surface is full, the water has to take the rest. In the water each tail costs something. From a certain amount on there is a cheaper way.

::: definition def:mcl-micelle (Micelle) {lean="none: a definition, with nothing to prove"}
A **micelle** is a group of surfactant molecules in water that forms by itself, with the heads outside and the tails inside. It is in balance with single molecules: they leave it and join it all the time.
:::

You have met this ball in @def:soa-micelle. New is the second sentence, and the whole theory of this chapter is in it.

::: definition def:mcl-cmc (Critical micelle concentration) {lean="none: a definition, with nothing to prove"}
The **critical micelle concentration**, or *cmc*, is the small range of concentration in which micelles begin to form in number. Below it nearly all the surfactant is single. Above it nearly all that you add goes into micelles.
:::

Mark the words *small range*. A table prints one number, and nature has a bend that is a little round. The people who collected the values for the Bureau of Standards say it without a doubt: a jump without any width is excluded [@mukerjee1971].

## Three rooms, one place {#sec:mcl-three-rooms}

::: figure fig:mcl-three-kinks {fig=p8-08-three-kinks width=1}
The same solution seen by three instruments. Left: the surface tension, measured. Middle and right: the current and the scattered light, drawn by us from what is written about them. The upright band is the range of the cmc.
:::

Why does each of the three curves bend?

*The surface.* From the cmc on, the number of single molecules hardly grows. Only single molecules feed the surface, so its pull stays (@fig:mcl-three-kinks, left).

*The current.* A salt with more ions carries more current, and so does the soap. Above the cmc the current goes on growing, but more slowly [@perinelli2020]. The new soap goes into balls, and a ball takes many of its sodium ions along. They pull in the other direction, and what they do together is less than what they did as single ions.

*The light.* A single molecule is much too small to disturb a wave of light. Sixty together are still small, but the scattered light of a grain grows with the *square* of its size in molecules. Sixty in one ball scatter sixty times as much as sixty single ones. So the light is dark up to the cmc and then goes up.

The three do not give exactly the same number. In 2020 a laboratory measured sodium dodecyl sulfate in six ways and used one rule for all [@perinelli2020].

| What was measured | Bend at, mmol/L | Spread |
| -------------------------------- | -----: | -----: |
| surface tension | 6.5 | 1.1 |
| electric current | 8.4 | 1.1 |
| density | 8.8 | 0.1 |
| speed of sound | 8.6 | 0.2 |
| loss of sound | 9.0 | 0.8 |
| light of a dye in the balls | 9.2 | 0.8 |

Table: Six ways to the same bend, for sodium dodecyl sulfate [@perinelli2020]. The old collection has 8.1 to 8.4 for good measurements at 25 °C, and we use 8.2 [@mukerjee1971].

From 6.5 to 9.2: is one of them wrong? Not at all. Each instrument watches something else, and in a bend that is a little round each finds its own middle. The tension has a trouble of its own. A trace of a longer alcohol in the soap goes to the surface first and pulls the curve down too early. So if you read "cmc = 8.2" somewhere, ask two questions: *measured how, and how clean?*

## How to find a cmc in a graph {#sec:mcl-find}

::: figure fig:mcl-kink {fig=p8-08-kink-of-sds interactive=mcl-kink-of-sds width=1}
The pull of the surface against the amount of soap, on a scale where each step to the right is a factor. The points are measured [@mukerjee1971]. Two lines, one for each side, meet at the cmc. On the website you choose which points each line may use.
:::

The way is always the same.

1. Plot against the logarithm of the amount, if you measure the tension. Then both sides are nearly straight.
2. Choose the points that lie well to the left and those that lie well to the right. Leave out the round part in the middle.
3. Lay a line through each group. Where they meet is the cmc.
4. *Choose again, a little differently.* What moves is your error.

::: example ex:mcl-kink (The cmc from thirty points)
*The question.* The open table `data/E1/sds-cmc` has thirty points. What cmc do they give, and how sure is it?

*Left.* The nine points from 4.9 to 7.8 mmol/L lie on $\gamma = 75.9 - 39.3 \log_{10} c$, with $\gamma$ in mN/m and $c$ in mmol/L.

*Right.* The eighteen points from 9 to 76 mmol/L lie on $\gamma = 42.5 - 2.95 \log_{10} c$.

*Together.* Both give the same tension when $75.9 - 42.5 = (39.3 - 2.95)\log_{10} c$. So $\log_{10} c = 33.4/36.35 = 0.919$, and $c = \qty{8.3}{mmol/L}$. The tension there is 39.8 mN/m.

*How sure?* We chose the points in twenty-four ways and got 8.2 to 8.4 each time. So the points give 8.3 ± 0.1.

*Look back.* This error is only that of the lines. It knows nothing about a trace in the soap or about the temperature, and the source gives no temperature for these points. The six ways in the table differ by much more. An honest answer is "8.3, and other methods lie between 6.5 and 9.2".
:::

::: figure fig:mcl-check-drop {fig=p8-08-check-drop-more width=0.95}
For question 2. A glass at 5 mmol/L and one at 20 mmol/L. One more spoon goes into each.
:::

::: check chk:mcl-kink
1. Why does the surface tension stay the same above the cmc, although you add more soap?
2. Look at @fig:mcl-check-drop. Where does the next spoon of soap go in the left glass, and where in the right one?
3. Why can nobody find the cmc of a sugar soap with the electric current?
4. Two laboratories report 8.1 and 8.4 mmol/L. Must one of them have made a mistake?
:::
