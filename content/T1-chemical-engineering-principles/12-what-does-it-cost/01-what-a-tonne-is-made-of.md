---
title: What a tonne is made of
---

You stand in a shop, and a loaf of bread costs 3 euros. Where do the 3 euros go? A little goes to the farmer. More goes to the mill, the oven, the driver, the rent of the shop and the people who work there. The price on the label is one number, and behind it stands a list.

With ammonia it is the same, but the list is shorter.

## Price and cost {#sec:cos-price-and-cost}

Two words first. The *price* is what the buyer pays. The *cost* is what the maker spends for it. In everyday talk they are one, and in this chapter they are not. When the price is higher than the cost, the maker earns something. When it is lower, the maker loses with every tonne that leaves the gate. The two numbers are made in different places: the cost comes from the plant, the price from a market, where somebody else also sells.

A price has three labels: a currency, a year and a source. A number without them is no price. It is a rumour.

::: example ex:cos-five-years (Five years, one unit)
*The question.* The bars of @fig:cos-opening-five-bars stand in dollars for a *short ton*, which has 907.18 kg. What are they for a tonne of 1000 kg? And by which factor did the price grow from 2020 to 2022?

*One bar.* A tonne is more than a short ton, so it must cost more. For 2024:
$$ \frac{440 \text{ dollars}}{\qty{0.90718}{t}} = 485 \text{ dollars for a tonne.} $$

*All five:*

| Year | Dollars for a short ton | Dollars for a tonne |
| ---: | ---: | ---: |
| 2020 | 213 | 235 |
| 2021 | 578 | 637 |
| 2022 | 1070 | 1179 |
| 2023 | 470 | 518 |
| 2024 | 440 | 485 |

*The factor.* $1070/213 = 5.0$. It is the same in both units, because the unit falls out.

*Look back.* Who overlooks the word "short" is wrong by 10 percent, and no balance will warn him. The number for 2024 is an estimate of the source [@usgsnitrogen2025].
:::

## The bar of a tonne {#sec:cos-bar-of-a-tonne}

Now look inside. We take a plant that makes 1000 t of ammonia in a day, on 350 days of the year. The numbers are our round numbers. They are not the numbers of any firm.

- *Gas:* 30 GJ for each tonne. At 5 dollars for a gigajoule this makes 150 dollars.
- *People, repairs, insurance:* 17.5 million dollars in a year. The plant makes 350,000 t in a year, so this is 50 dollars for each tonne.
- *The plant itself:* 168 dollars for each tonne. How a plant that was paid once can cost something in each tonne is the subject of @sec:cos-one-axis. Take the number as it is for now.

Together it is 368 dollars (@fig:cos-bar-of-a-tonne).

::: figure fig:cos-bar-of-a-tonne {fig=t1-12-bar-of-a-tonne width=1}
A tonne of ammonia taken apart, in our round numbers. On the left with gas at 5 dollars for a gigajoule, on the right with gas at four times this price. Only one part has grown.
:::

Let the gas become four times as dear. The people earn the same, the plant is the same plant. The gas goes from 150 to 600 dollars, and the tonne from 368 to 818. It does not become four times as dear, only 2.2 times. So a price that moves is a question to the bar: *which part of you moves?*

::: figure fig:cos-three-views-cost {fig=t1-12-three-views-cost width=1}
The same tonne in three views. What a visitor sees from the road, what the flow sheet knows, and what the account of money knows. The widths of the parts are those of @fig:cos-bar-of-a-tonne.
:::

## Why gas? {#sec:cos-why-gas}

30 GJ of gas for one tonne is a lot. It is the energy of about 900 L of petrol. Is this waste? Are the plants badly made? The balance of the hydrogen has the answer.

::: example ex:cos-hydrogen-in-ammonia (The hydrogen in a tonne)
*The question.* How much hydrogen is in 1000 kg of ammonia? How much heat could this hydrogen give, if somebody burned it?

*The amount.* $1000/17.031 = 58.7$ kmol of $\ce{NH3}$. Each molecule has 3 atoms of hydrogen, so 1.5 molecules of $\ce{H2}$ went into it: $1.5 \times 58.7 = 88.1$ kmol, or 177.6 kg.

*The heat.* One kmol of hydrogen gives 241.8 MJ, when the water leaves as vapour. So
$$ \qty{88.1}{kmol} \times \qty{241.8}{MJ/kmol} = \qty{21.3}{GJ} . $$

*The answer.* A tonne of ammonia is made with hydrogen that is worth 21.3 GJ as a fuel.

*Is there a floor?* Yes. The ammonia itself still gives 18.6 GJ when it burns. (That is 58.7 kmol with 316.8 MJ each. The rest of the 21.3 GJ left as heat when the hydrogen became ammonia.) A plant that took less than 18.6 GJ of gas would make energy out of nothing.

*Look back.* A good plant of the 1990s took about 28 GJ for a tonne [@appl1997]. So the hydrogen is three quarters of it. The rest drives the machines and makes up for what is lost.

*Two ways of counting.* All three numbers of this example count heat with the water as vapour. The gas bill counts otherwise. It adds the heat that comes when the water condenses, and for the methane of natural gas this is $0.890/0.802 = 1.11$ times as much. So the 28 GJ of the good plant are 31 GJ on the bill. Our 30 GJ are paid by the bill. They are a round number for a good plant, counted as the gas is sold.
:::

So the ammonia plant is, seen from far away, a machine that turns gas into another form. When the price of gas moves, the price of ammonia must follow sooner or later. Does it? @fig:cos-gas-and-ammonia has eleven years of both.

::: figure fig:cos-gas-and-ammonia {fig=t1-12-gas-and-ammonia width=1}
At the top the price of ammonia in the United States. Below it the price of 30 GJ of gas, for large users in the European Union and at the Henry Hub in the United States. Not corrected for inflation. Sources: U.S. Geological Survey [@usgsnitrogen2020; @usgsnitrogen2024; @usgsnitrogen2025; @usgsnitrogen2026] and Eurostat [@eurostatgas2026].
:::

The hump is at the same place. But look at the sizes. In 2022 the gas for one tonne cost 189 dollars in the United States, and the tonne was sold for 1179. Where did the other 990 dollars go? Keep this question. You can work on it with the numbers in @lab:cos-ammonia.

## A ruler from one cent to a hundred thousand dollars {#sec:cos-ruler}

How dear is ammonia among other things? Put them all on one ruler, with a power of ten for each step (@fig:cos-ruler-of-prices).

::: figure fig:cos-ruler-of-prices {fig=t1-12-ruler-of-prices width=1}
What one kilogram cost in the United States in 2024, before taxes and at the gate or on a market. All are estimates of the U.S. Geological Survey [@usgsstone2025; @usgssulfur2025; @usgssalt2025; @usgscement2025; @usgslime2025; @usgssodaash2025; @usgsnitrogen2025; @usgs2025; @usgscopper2025; @usgsnickel2025; @usgssilver2025; @usgsplatinum2025; @usgsgold2025].
:::

Between a kilogram of crushed stone and a kilogram of gold lie more than six powers of ten. Three things push a substance to the right.

- *How rare it is in the rock.* Whoever wants a kilogram of gold must dig up and grind far more rock than for a kilogram of copper.
- *How much energy it takes.* Aluminium is one of the most common metals of the earth's crust. It costs more than cement, because each kilogram must be pulled out of its oxide with electricity.
- *How much work there is in it.* Rock salt is dug, and vacuum salt is dissolved, cleaned and boiled dry. It is the same $\ce{NaCl}$, and it costs four times as much.

At the left end something else rules. A tonne of stone costs 17.50 dollars at the quarry. Drive it far enough, and the truck costs more than the stone. That is why there are quarries everywhere and gold mines are few.

::: figure fig:cos-check-which-part {fig=t1-12-check-which-part width=1}
For question 1 below. The same tonne before and after a change. Three changes, and in each of them one part has grown.
:::

::: check chk:cos-tonne
1. In @fig:cos-check-which-part, which part has grown in A, in B and in C? Invent a reason for each.
2. A price stands in a report: "ammonia, 500". Which three things do you ask?
3. The price of gas falls by half, from 5 to 2.50 dollars for a gigajoule. What does our tonne cost now? By how many percent did it fall?
4. A friend says: "In 2022 ammonia had a cost of 1179 dollars." Which word is wrong, and why?
:::
