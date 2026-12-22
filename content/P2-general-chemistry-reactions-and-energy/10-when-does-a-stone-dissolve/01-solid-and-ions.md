---
title: The solid that never sleeps
---

Put a big spoon of salt into half a glass of water and stir. Some of it stays on the floor of the glass, and it stays there tomorrow and next week. The water is full: it is a [saturated]{.idx key="saturated solution"} solution. You could write "nothing happens" into your notebook and go home.

What do the ions do in that week? One answer is that they rest. The other one is that they never stop: ions leave the crystal all the time, and as many come back. Both answers give the same glass with the same crystals. No scale and no pair of eyes can tell them apart. So how did anybody find out?

## A count with a pencil {#sec:sto-pencil}

Start with the second answer and see where it leads. Take a sheet of paper and play a stone in water by two rules. In each minute 10 ions leave the stone. And in each minute one tenth of the ions in the water meet the stone again and stay on it.

In the first minute 10 leave. In the second minute 10 more leave and 1 of the first comes back, so there are 19. Go on. The numbers in the table have one decimal, because we took the exact tenth.

| After minute | leave | come back | in the water |
| --- | --- | --- | --- |
| 1 | 10 | 0 | 10 |
| 2 | 10 | 1 | 19 |
| 3 | 10 | 1.9 | 27.1 |
| 4 | 10 | 2.7 | 34.4 |
| 10 | 10 | 6.1 | 65.1 |
| 30 | 10 | 9.5 | 95.8 |
| 50 | 10 | 9.9 | 99.5 |

Nobody told the ions where to stop. The rule for leaving never changes, and the stone does not know how full the water is. Only the way back becomes busier. At 100 ions, 10 leave and 10 come back, and the number in the water stays. @fig:sto-pencil-count has the whole game.

::: figure fig:sto-pencil-count {fig=p2-10-pencil-count width=1}
The game with the pencil. The ions that leave are always 10 in a minute, and the ions that come back grow in number until they are 10 as well. Computed from the two rules, for no real stone.
:::

Try to break it. Start with 200 ions in the water. Now 20 come back in the first minute and 10 leave, so the number falls, again to 100. Take a stone with twice the surface: 20 leave, and two tenths come back. The end is 100 once more. It only comes sooner. So this game explains two facts that you know from the kitchen. A saturated solution has a fixed strength, and a bigger heap of salt on the floor does not make it saltier.

## Paint some of the ions {#sec:sto-paint}

A game can explain a fact and still be wrong. The two answers differ in one thing. If the ions rest, then the ions in the water stay the same individuals. If they come and go, then an ion that is in the water now can be in the stone tomorrow. Mark some of them, and you can see who is right.

The mark came out of a failure. In 1911 Ernest Rutherford had several hundred kilograms of lead with a radioactive substance in it, called radium D. He told the young George de Hevesy to separate the two. Hevesy tried for almost two years. In Vienna Fritz Paneth had tried too. Nothing worked, because radium D *is* lead, a radioactive form of it. So they turned the failure around. What cannot be separated from lead is a perfect label for lead. It goes where lead goes, and you can count it in amounts that no scale would feel [@hevesy1944].

Now lead sulfate, a white solid that hardly dissolves, is shaken with its own saturated solution, in which some of the lead is marked. (Lead is a poison and the marks are radioactive, so this was work for their laboratory.) On balance nothing dissolves and nothing falls. But the marks go from the water into the solid. In his Nobel lecture Hevesy calls this a "constant kinetic exchange" between the solution and the surface of the solid.

It goes on until the marks are spread evenly: the ratio of marked to unmarked lead is then the same on the surface as in the water. @fig:sto-tagged-crystal plays it for a small case.

::: figure fig:sto-tagged-crystal {fig=p2-10-tagged-crystal width=1 interactive=painted-ions}
A computed example, not the data of the experiment. The water holds 100 ions, all marked at the start, and the outer layer of the crystal holds 300. In each minute 10 ions leave and 10 come, so both numbers stay. The marks move until a quarter of the ions is marked everywhere.
:::

So the solid does not sleep. A saturated solution is a border with traffic in both directions, as in @fig:sto-saturation-traffic. Chapter 5 calls such a state a dynamic equilibrium, and Chapter 6 has the two rates.

::: figure fig:sto-saturation-traffic {fig=p2-10-saturation-traffic width=1}
The edge of a crystal in three kinds of water. In thin water more ions leave than come. In full water as many come as leave. In water that is too full more ions come.
:::

Paneth got something for free. The exchange stopped at the uppermost layer of the crystal, and so the lost marks count the ions that lie at the surface. From this he had a method to measure the surface of a powder [@hevesy1944]. You would not get that number with a ruler.

::: simulation sim:sto-painted-ions (Measure a surface with paint) {sim=painted-ions}
The program plays the game of @fig:sto-tagged-crystal with chance. Each ion that leaves is taken at random, marked or not. Every five minutes it writes the number of marks in the water, beside the mean that you expect. The last line turns the marks into the number of ions at the surface, as Paneth did.

- Without any change the layer holds 300 ions, but the last line says 245. Run it again with `-seed 2` and more numbers. How far apart are the answers, and is the method wrong or only unsure?
- Take ten times more of everything, with `-water 1000 -layer 3000 -swap 100`. How much closer do the answers lie now? Why would a real powder, with far more ions, give a sure number?
- Stop too early, with `-minutes 10`. Guess first: does the layer come out too large or too small?
- In the column "never out of the water" you see how many of the first 100 ions have stayed there all the time. What would it say if the ions rested?
:::

::: pitfall pit:sto-equal-rates (Equal rates are not equal amounts)
"At equilibrium there is as much salt in the water as in the crystal." No. In @fig:sto-tagged-crystal there are 100 ions in the water and 300 in the layer. Below that layer there are millions. What is equal is the number that goes and the number that comes, in each minute.
:::

## Three ways to see one crust {#sec:sto-crust}

Now to limestone. It is calcium carbonate, $\ce{CaCO3}$, and so are chalk, marble, the crust of your kettle and nearly all of an eggshell. In @fig:sto-three-views you see the crust as the eye does, as the ions do, and as we write it.

::: figure fig:sto-three-views {fig=p2-10-three-views-limestone width=1}
Limestone and water in three views. The grey discs are carbonate, the others calcium. The water is not drawn.
:::

::: reaction rxn:sto-limestone (Limestone and its ions)
$$
\ce{CaCO3(s) <=> Ca^2+(aq) + CO3^2-(aq)}
$$
:::

The double arrow is the traffic. To the right, one calcium ion and one carbonate ion leave the stone. To the left, the two come back. And here a stone differs from our game. A lone calcium ion cannot settle down on its own, because its charge would pile up on the stone. It needs a carbonate ion with it. The way back needs *two* partners.

That is a small change of the second rule, and it changes the answer. In the game the end was a fixed number of ions. For a salt the end is something else that is fixed. What is it?

::: check chk:solid-and-ions
1. In the game, change the second rule: one fifth of the ions in the water comes back in each minute. How many ions are in the water at the end?
2. You crush the salt on the floor of a saturated solution to a fine powder. Does the water become saltier? What does change?
3. In the example of @fig:sto-tagged-crystal, how many marked ions sit in the layer at the end?
4. A friend says: "The marks went into the solid because radioactive lead is heavier." Which fact of the text speaks against it?
:::
