---
title: Nobody makes one thing
---

You go to a baker, and he says: "With each loaf you have to take half a litre of soup, for my oven always makes both." In a kitchen this would be odd. In a chemical plant it is the normal case.

## Three words for the second thing {#sec:fed-three-words}

Look at the equation for a large product, phenol. The start is cumene, a liquid from benzene and propene, and oxygen from the air. Added up, the steps are

$$\ce{C9H12 + O2 -> C6H5OH + C3H6O}.$$ {#eq:fed-phenol-and-propanone}

The last formula is propanone, which people also call acetone. For each molecule of phenol there is one of propanone. You cannot order one without the other, as little as you can order one side of a coin. The atoms of cumene have to go somewhere.

::: figure fig:fed-co-by-waste {fig=t4-02-co-by-waste width=1}
Three words for what comes out beside the product. The first is a matter of the equation, the second of a side reaction, and the third of the market.
:::

::: definition def:fed-co-product (Co-product) {lean="none: a definition, with nothing to prove"}
A **co-product** is a second product that the same reaction makes in a fixed ratio to the first one, because the equation says so. A *by-product* comes from another reaction that runs beside it, so its amount depends on how the plant is run.
:::

The difference is a practical one. A by-product can be made smaller with a better catalyst or a milder furnace. Volume T1 calls this *selectivity* (@def:rxb-selectivity). A co-product cannot be made smaller at all, as long as you keep the reaction.

The third word, *waste*, is not about chemistry. The same substance is a co-product when somebody buys it, and waste when you have to pay for its removal. Chapter 1 told of coal tar, which was a nuisance first and a treasure later. Things also go the other way.

## One tonne of naphtha, many doors {#sec:fed-one-tonne-many-doors}

A cracker for naphtha is the champion of this. The naphtha enters by one door, and there are six doors to leave (@fig:fed-naphtha-comes-apart).

::: figure fig:fed-naphtha-comes-apart {fig=t4-02-naphtha-comes-apart width=1}
What comes out of 1000 kg of naphtha in a steam cracker [@doeethylene2000]. The uses are examples.
:::

This is the answer to the question at the start of the chapter. Of one tonne of naphtha, 310 kg come out as ethene. If you wrote 30 percent, you were right. If you wrote 90, you thought of a machine that makes *one* thing. The furnace breaks long chains, and it has no way to break all of them at the same place.

So the owner of a cracker sells six things. If the world wants more ethene, it gets more propene too, wanted or not. For one tonne of ethene the plant needs 3.2 t of naphtha, and 2.2 t of other things come with it (@ex:crk-naphtha-tonne). Are these co-products or by-products? They are in between. No single equation fixes the ratio, but the furnace can move it only a little. Chapter 9 shows how much (@sec:crk-four-feeds).

## Who pays for the run? {#sec:fed-who-pays}

Now to the money. A process gives 1 t of A and always 0.62 t of B. One run costs 131, in some unit of money. That includes the feedstock, the energy, the people and the share of the plant. What must a tonne of A cost?

You cannot say, and this is not for lack of numbers. The run has *one* cost and *two* products. The two together must bring 131:

$$ p_{\text{A}} + \qty{0.62}{}\,p_{\text{B}} = 131. $$ {#eq:fed-two-prices}

One equation, two unknowns. Each pair of prices on the line of @fig:fed-two-products-one-price pays for the run.

::: figure fig:fed-two-products-one-price {fig=t4-02-two-products-one-price width=1 interactive=fed-two-products}
Left: what a tonne of A must bring, for each price of B. Right: who pays the 131. If B has to be taken away for money, its price is below zero. The numbers are invented.
:::

::: example ex:fed-two-products (B loses its buyer)
*The question.* B sells for 50 a tonne. What must A bring? Then the only buyer of B closes, and B is given away. What must A bring now? And if somebody has to be paid 40 for each tonne of B to take it?

*The plan.* Put the price of B into @eq:fed-two-prices, and solve for A.

*With a buyer.* $p_{\text{A}} = 131 - 0.62\times50 = 100$.

*Given away.* $p_{\text{A}} = 131 - 0 = 131$. That is 31 percent more.

*For money.* $p_{\text{A}} = 131 + 0.62\times40 = 156$.

*The answer.* The price of A goes from 100 to 131 to 156. Nothing in the reaction, the plant or the price of the feedstock has changed.

*Look back.* A buyer of A may ask what he has to do with B. He has much to do with it. And a competitor who makes A by another way, without any B, may win now, although his process looked dearer before.
:::

This is why the price of a chemical can jump for a reason that has nothing to do with the chemical itself. When you read such news, ask: *what else came out of the same plant?*

> **Read the whole right side.** Before you say what a product costs, read all that stands on the right side of its equation. Then ask for each of these: who takes it, and at which price?

::: figure fig:fed-check-who-pays {fig=t4-02-check-who-pays width=0.97}
For the check. Two processes for the same product A. P makes much of B beside it, and Q makes little. The numbers are invented.
:::

::: check chk:nobody-makes-one-thing
1. A better catalyst cuts the second product to a half. Was it a co-product or a by-product?
2. Phenol sells well, and propanone finds no buyer. Can the plant make only phenol?
3. Use @fig:fed-check-who-pays. Which process makes the cheaper A when B sells for 80? And when it sells for 20?
4. At which price of B are the two processes equal?
:::
