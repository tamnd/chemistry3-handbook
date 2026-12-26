---
title: Eleven years of prices
---

## The question {#sec:cos-lab-question}

Ammonia is made from gas. So when the gas gets dear, the ammonia should get dear, too. In which years does the price of gas explain the price of ammonia, and in which years does it not?

Two offices have the numbers, and both give them away. The U.S. Geological Survey writes down the price of ammonia each year, and Eurostat asks what large users pay for gas in the European Union.

::: lab lab:cos-ammonia (Does the gas explain the price?) {kind=data data=ammonia-and-gas}

You work with a table of eleven years. It takes about 45 minutes with paper, or less with a spreadsheet. You only read, compute and draw.

The ammonia is in dollars for a short ton, as the source has it. The gas of the United States is in dollars for a million British thermal units, and one such unit is 1.055 GJ. The gas of the European Union is in euros for a gigajoule, without taxes, one number for each half of the year. Here are five of the eleven years.

| Year | Ammonia, U.S., dollars for a short ton | Gas, U.S., dollars for a million Btu | Gas, EU, first half, euros for a GJ | Gas, EU, second half, euros for a GJ |
| ---: | ---: | ---: | ---: | ---: |
| 2019 | 232 | 2.60 | 5.86 | 4.66 |
| 2020 | 213 | 2.07 | 3.95 | 3.78 |
| 2021 | 578 | 4.12 | 5.65 | 13.62 |
| 2022 | 1070 | 6.63 | 21.92 | 29.55 |
| 2023 | 470 | 2.60 | 15.14 | 11.31 |

1. Before you compute: which part of the price of a tonne is gas, do you think? Write down a number in percent.
2. Take these five years, or all eleven from the file `data/T1/ammonia-and-gas/extract/ammonia-and-gas.csv`. Turn the ammonia into dollars for a tonne and the gas of the United States into dollars for a gigajoule. Take the mean of the two halves for the European gas.
3. A tonne of ammonia needs 30 GJ. Compute what this gas costs, in each year and in both places.
4. For the United States, divide the gas for a tonne by the price of a tonne. You have the share of the gas.
5. Draw two pictures, one above the other with the same years: at the top the price of ammonia, at the bottom the two costs of gas.
6. For each step from one year to the next, write "both up", "both down" or "not together", once for each of the two gases.

:::

## What comes out

::: figure fig:cos-data-prices {fig=t1-12-data-prices width=1}
The numbers of the lab. On the left the price of a tonne of ammonia in the United States and the gas inside it. On the right the same gas in the European Union, in euros. Sources: U.S. Geological Survey [@usgsnitrogen2020; @usgsnitrogen2021; @usgsnitrogen2022; @usgsnitrogen2023; @usgsnitrogen2024; @usgsnitrogen2025; @usgsnitrogen2026] and Eurostat [@eurostatgas2026].
:::

| Year | Ammonia, U.S., dollars for a tonne | 30 GJ of gas, U.S., dollars | Share, percent | 30 GJ of gas, EU, euros |
| ---: | ---: | ---: | ---: | ---: |
| 2019 | 256 | 74 | 29 | 158 |
| 2020 | 235 | 59 | 25 | 116 |
| 2021 | 637 | 117 | 18 | 289 |
| 2022 | 1179 | 189 | 16 | 772 |
| 2023 | 518 | 74 | 14 | 397 |
| 2024 | 485 | 60 | 12 | 296 |
| 2025 | 496 | 98 | 20 | 317 |

*They go up and down together.* From 2020 to 2022 both gases and the ammonia rise, and after 2022 all three fall. So far the idea is right.

*But the sizes do not fit in the United States.* The gas there became three times as dear, and the ammonia five times. In 2022 the gas for a tonne cost 189 dollars, and the tonne brought 1179. The gas of the United States cannot explain that.

*The other gas can help.* In the European Union the gas for one tonne cost 772 euros in that year. A plant there could not sell for less without losing money on each tonne. Many plants stopped, ammonia got scarce, and ammonia travels by ship. So a buyer in Texas may have paid a price that was made by the gas of Europe. This fits the numbers. They do not prove it.

This is the answer to the question of the first page, as far as we can give it. The plants had not changed. The *price* was not the *cost* of the plant that made the tonne. It lay closer to the cost of the dearest plant that somebody still needed.

## How sure is it?

- The 30 GJ are our round number for each year and each plant. An old plant needs more. Take 36 GJ for Europe and see which of your sentences change.
- The price of ammonia for 2025 is an estimate of the source, and the prices of American gas were written down before each year was over.
- The two gases do not have the same kind of price. One is a price at a trading place. The other one is what large users paid, also with contracts that were signed years before.
- A mean over a year hides a lot. The price of European gas was highest in the summer of 2022.
- Dollars and euros stand side by side here. In these years a euro was worth a little more than a dollar, or about the same.
- Nothing is corrected for inflation. A dollar of 2015 bought more than a dollar of 2025.
- Eleven pairs of numbers that move together are a hint and not a cause. The spring of 2022 had a war in Europe, and before it came the first years of a pandemic. Both moved much more than gas.

*What the table cannot tell at all.* Who paid the 1179 dollars? In September 2022 farmers in the European Union paid 149 percent more for nitrogen fertilizer than one year before [@eufertilisers2022]. Who stopped working, in which plant, and for how long? And who went without fertilizer, and harvested less? For these people there is no column. An account of prices has a line, too, and they stand outside it.

## Change one thing

Look at 2023 and 2024. The gas of the United States was as cheap as in 2019 and 2020, and the ammonia was twice as dear as then. Write down two possible reasons, and for each of them the number that you would look for next.
