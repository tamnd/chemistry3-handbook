---
title: The Right Product
---

So far a catalyst has made things go faster. If this were all, one could often do without it and wait, or warm the vessel. But a catalyst does a second thing, and for the heap it can be the greater one. It *chooses*.

## One vapour, two ends {#sec:cbr-two-ends}

In December 1912 Paul Sabatier stood in Stockholm and told of a trial with the vapour of one alcohol, C₅H₁₂O. He had led it over copper, and he had led it over the oxide of the metal thorium (it is radioactive), both at the same temperature [@sabatier1912]. Over copper the vapour lost hydrogen:
$$ \mathrm{C_5H_{12}O \rightarrow C_5H_{10}O + H_2}. $$
Over the oxide it lost water:
$$ \mathrm{C_5H_{12}O \rightarrow C_5H_{10} + H_2O}. $$

Same vapour, same heat, and two quite different things came out at the other end. Copper pulls hydrogen to itself. The oxide pulls water. Each opens a low road to its own valley, and the other valley stays behind its high hill.

::: figure fig:cbr-side-road {fig=t3-05-side-road width=1}
From one start two roads lead to two products. The catalyst makes one of the hills lower. How much more goes there hangs on the *difference* of the two heights.
:::

Look at the picture and forget the heights for a moment. What decides about the mixture that comes out? It is not how low the hill is. It is how much lower it is than the one beside it. A catalyst that lowers both hills by the same amount is fast, and it chooses nothing.

The share of the used-up starting material that becomes the *wanted* product is the *selectivity*, $S$. From 10 molecules that react, 9 go the right way: $S = 0.9$. It is another number than the conversion, which says how many reacted at all.

## What a side road costs {#sec:cbr-side-road-costs}

::: example ex:cbr-selectivity (From 90 to 98 percent)
The side product weighs as much for a mole as the product. How much of it comes with one kilogram of product at $S = 0.90$, and how much at 0.98?

For $S$ kilograms of product there are $1 - S$ kilograms of side product. So one kilogram of product comes with
$$ m_\mathrm{side} = 1\ \mathrm{kg} \times \frac{1 - S}{S} = 1\ \mathrm{kg} \times \left(\frac{1}{S} - 1\right). $$ {#eq:cbr-side}
At 0.90 it is $1/0.90 - 1 = 0.111$ kg. At 0.98 it is $1/0.98 - 1 = 0.020$ kg.

*Look back.* The selectivity went up by eight points, less than a tenth. The side product went down to less than a fifth. It is the lesson of the loop from @sec:svt-look-at-the-loss again: look at the ten that go wrong, and not at the ninety that go right.
:::

A tenth of a kilogram does not look like much beside the 1.39 kg of the chromium way. But the side product does not lie in its own bin. It is *in* the product, like salt in sugar, and it must come out. One washes, dissolves, lets crystals grow and filters, and all this takes solvent.

::: figure fig:cbr-saves-twice {fig=t3-05-selectivity-saves-twice width=1}
Side product, and the solvent that is lost while it is taken out. Five kilograms of lost solvent for one kilogram of side product is our round number.
:::

And there is a third part that no picture of one step shows. The side product was made from the *starting material*. If this came from five steps before, then each kilogram that goes wrong takes the waste of five steps along. Near the end of a long synthesis a point of selectivity is worth much more than at its beginning. Where in a synthesis would you put your best catalyst?

## Turn or choose? {#sec:cbr-turn-or-choose}

A team has one year. It can look for a catalyst that does twice as many turns, or for one that makes half as many mistakes. Which saves more? Put both on one balance. For one kilogram of product,
$$ m = L_m \cdot P + \left(\frac{1}{S} - 1\right)(1 + k). $$ {#eq:cbr-two-heaps}
Here $L_m$ is the catalyst by *mass*, which is lost after the filling, $P$ is its past in kilograms for a kilogram, and $k$ is the solvent that is lost for each kilogram of side product.

::: example ex:cbr-halve-the-larger (Halve the larger one)
Take $P = 100$ and $k = 5$, two round numbers. The team stands at $L_m = 0.5$ percent and $S = 0.90$.

*Now.* The catalyst adds $0.005 \times 100 = 0.50$ kg. The mistakes add $0.111 \times 6 = 0.67$ kg. Together it is 1.17 kg.

*Half of the catalyst.* It saves 0.25 kg.

*Half of the mistakes.* With $S = 0.95$ they add $0.0526 \times 6 = 0.32$ kg, and 0.35 kg are saved.

*Look back.* So here one should choose better before one turns longer. But it was close, and the reason is plain: to halve the larger of two heaps saves more than to halve the smaller. With a catalyst of 1 percent the answer would be the other way round, 0.50 against 0.35.
:::

::: figure fig:cbr-saves-more {fig=t3-05-cbr-which-saves-more width=1 interactive=cbr-which-saves-more}
Two regions on one map. On the line both heaps weigh the same. On the screen you move the selectivity and the loading and see which half saves more.
:::

"Less catalyst!" is a good call when the catalyst is the larger heap. Often it is not. Somebody who saves half of the metal and gets three points less selectivity in return may have *added* to the heap. In our example at $S = 0.90$ three points less add 0.23 kg and half of the catalyst saves 0.25 kg. The whole year of work was nearly for nothing.

::: check chk:cbr-choose (Check yourself)
1. How many kilograms of side product come with one kilogram of product at a selectivity of 0.75? And at 0.995?
2. A new catalyst makes the wanted reaction ten times faster, and the side reaction too. What happens to the selectivity, and what to the heap?
3. Selectivity goes from 0.98 to 0.99. By how much does the side product fall, in percent of what it was?
4. In @ex:cbr-halve-the-larger, at which loading do the two heaps weigh the same if $S$ is 0.90?
:::
