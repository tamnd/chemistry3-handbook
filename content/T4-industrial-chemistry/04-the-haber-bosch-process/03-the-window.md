---
title: The window
---

The last section said: build it cold. Now ask the other question. How *fast* does the gas come to rest? And who holds it together while it does?

## Two curves against each other {#sec:hab-window}

::: figure fig:hab-far-and-fast {fig=t4-04-how-far-how-fast width=1}
Above, the ammonia that is possible at 200 bar. Below, the speed of the reaction, with 1 at 450 °C. Both have the same temperature axis.
:::

A reaction gets faster when it gets hotter (@law:fas-arrhenius). In @fig:hab-far-and-fast you see what this means here. From left to right the upper curve falls and the lower one climbs. There is no temperature at which both are good.

::: example ex:hab-window (What 50 degrees cost and bring) {assume="constant-Cp"}
*The question.* A converter runs at 450 °C and 200 bar. Somebody wants to run it at 400 °C. What does he win, and what does he lose?
$$ \ce{1/2 N2(g) + 3/2 H2(g) <=> NH3(g)} $$

*The equilibrium.* With @eq:hab-share-solved the possible share is 23.3 percent at 450 °C and 34.1 percent at 400 °C. At 500 °C it would be 15.5. So he wins almost half as much again.

*The speed.* Take a hill of 100 kJ/mol. This is a round number of our own, of the right size for iron. The speed changes by the factor
$$ \exp\left[-\frac{\qty{100000}{}}{\qty{8.314}{}}\left(\frac{1}{\qty{673.15}{}} - \frac{1}{\qty{723.15}{}}\right)\right] = \mathrm{e}^{-\qty{1.235}{}} = \qty{0.29}{} . $$

*Look back.* For 11 more molecules of ammonia in a hundred he pays with a reaction that needs three and a half times as long. He could buy a converter three and a half times as large. At 350 °C it would be fourteen times, and at 25 °C no tower on this planet is large enough.
:::

This answers the question on the first page. *The plant is not hot because heat gives more ammonia. It is hot because the catalyst is asleep in the cold.* The heat is a price, and the plant pays it with ammonia that it does not get.

So why not run it at 600 °C and be done? Because at 200 bar only 7 percent would be possible there. And the catalyst does not like it either: its fine grains of iron grow together in the heat, and the surface gets small [@appl1997].

## Pressure costs steel {#sec:hab-steel}

Pressure is the one thing that helps both ways. More of it gives more ammonia, and it makes the reaction faster, because more molecules hit the iron. So why not a thousand bar?

The work to press the gas is not the worst part. From 25 to 200 bar, one mole of gas takes at least $RT\ln 8 = 5.2$ kJ at 25 °C. To go on to 300 bar takes only 1.0 kJ more. But the wall must hold. If you double the pressure, you must about double the thickness of the wall, and every pump, every flange and every valve gets heavier too.

And hot hydrogen does something nasty to steel.

::: figure fig:hab-steel {fig=t4-04-steel-and-hydrogen width=1}
Left, what happened to the first tubes. Right, Bosch's answer. The picture shows the idea and has no scale.
:::

Bosch's first two tubes were of good steel. Each held for about 80 hours, and then it burst [@bosch1932]. When his people looked at the pieces, the inner side had changed. Hydrogen atoms are so small that they walk into hot steel. There they meet the carbon that makes steel strong, and they take it away as methane. The methane is too large to get out. It presses from inside, and the steel cracks (@fig:hab-steel, left).

Bosch did not look for a better steel. He split the task. A thin inner tube of soft steel, which has little carbon to lose, keeps the gas in. A thick outer tube of steel carries the pressure. The little hydrogen that comes through the soft tube finds small holes in the outer one and leaves before it does harm [@bosch1932]. *One wall for tightness, one wall for strength.* The first converter of this kind ran in March 1911, and without it there would have been no works.

## Four sides {#sec:hab-four-sides}

::: definition def:hab-window (Operating window) {lean="none: a definition, with nothing to prove"}
The **operating window** of a process is the region of temperature and pressure in which it is fast enough, goes far enough, and does not harm its catalyst or its vessel.
:::

::: figure fig:hab-operating-window {fig=t4-04-operating-window width=1 interactive=hab-window-that-moves}
The window for ammonia. The left, the right and the upper side are round numbers of our own. The lower side is computed. In the moving version you move the sides.
:::

Go round @fig:hab-operating-window once.

- *The left side is speed.* Below some 400 °C an iron catalyst is too slow. Bosch says "not less than 400 to 450 °C" for his best ones [@bosch1932].
- *The right side is the catalyst.* Above some 530 °C it ages too fast.
- *The upper side is money.* We put it at 300 bar.
- *The lower side is the equilibrium.* It is not straight, because it is computed: here at least 15 percent of ammonia must be possible. This needs 53 bar at 400 °C, 105 at 450, and 192 at 500.

What is left over is a small patch, and plants stand in it. A study of three beds in a row takes 350 to 500 °C and 150 to 300 bar as the usual range [@cheema2018]. Newer plants with better catalysts work at 60 to 180 bar [@wikipediahaberprocess2026].

A picture like this is a tool for thinking. When somebody has a new idea, ask which side of the window it moves. A better catalyst moves the left side. A better steel lifts the upper one. No idea moves the lower side, unless you want less ammonia. That one belongs to nature.

::: figure fig:hab-check-side {fig=t4-04-check-close-a-side width=1}
For @chk:hab-window. Four sides and three pieces of news.
:::

::: check chk:hab-window
1. For each card in @fig:hab-check-side: which side of the window moves, and in which direction?
2. Take the catalyst of card A. It works from 350 °C on. How far can the pressure go down there, if 15 percent must be possible? Use the numbers in @fig:hab-operating-window or the moving version.
3. A friend says: "They heat it so that more ammonia forms." What is right about this sentence, and what is wrong?
4. Why may the inner tube of Bosch's converter be of soft steel with little carbon, although carbon makes steel strong?
:::
