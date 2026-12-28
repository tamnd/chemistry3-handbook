---
title: Split the tonne
---

**Not yet tested by a person.** The numbers were computed by a program from the data set and the boxes of the chapters.

"Our product is carbon-free." "Electric is always better." "It depends on the country." You can now test such sentences with one sheet of paper.

::: lab lab:twn-split-the-tonne (Equation, fire or plug?) {kind=data data=T4/grid-carbon}

**Guess first.** Five ways to make a tonne of something are in the table below. Take the electricity of the whole world. Which way sends out the most carbon dioxide? And which one in Norway?

**What is known.** The first two columns are in tonnes of carbon dioxide for one tonne of product, and the third is in megawatt hours. They come from the sections of this chapter. We left out small amounts of current, for example for pumps.

| One tonne of | Equation | Fire | Electricity, MWh |
| --- | --: | --: | --: |
| quicklime, kiln with a flame | 0.78 | 0.21 | 0 |
| quicklime, kiln with a coil | 0.78 | 0 | 0.88 |
| ammonia, from natural gas | 1.13 | 0.41 | 0 |
| ammonia, from water | 0 | 0 | 8.88 |
| chlorine | 0 | 0 | 2.82 |

The data set has the carbon dioxide of a kilowatt hour for thirteen countries and the world, from 2000 to 2025 [@owidcarbonintensity2026]. These are the lines that you need, in g:

| | 2000 | 2010 | 2018 | 2019 | 2022 | 2023 | 2025 |
| --- | --: | --: | --: | --: | --: | --: | --: |
| Norway | 26 | 43 | 33 | 33 | 30 | 30 | 28 |
| Denmark | 628 | 540 | 297 | 204 | 204 | 152 | 114 |
| World | 527 | 544 | 519 | 506 | 490 | 483 | 458 |
| India | 740 | 739 | 738 | 723 | 706 | 713 | 670 |

**Compute.**

1. For 2025, compute the third part, the *plug*, for each of the five ways in Norway, in the world and in India. One gram for a kilowatt hour is one kilogram for a megawatt hour.
2. Add the three parts. Make a table with five lines and three columns.
3. At how many grams does the coil of the lime kiln beat the flame? And the water of the ammonia plant beat the gas?
4. Look at Denmark. In which year of the table is it first below each of the two limits?

**Now judge.** Which of the three sentences at the top of the page is true? Write a better one for each that is not.
:::

## What you should find {#sec:twn-tonne-found}

Cover this part until your table is full.

| One tonne of, 2025 | Norway | World | India |
| --- | --: | --: | --: |
| quicklime, flame | 0.99 | 0.99 | 0.99 |
| quicklime, coil | 0.81 | 1.19 | 1.38 |
| ammonia, gas | 1.54 | 1.54 | 1.54 |
| ammonia, water | 0.25 | 4.07 | 5.95 |
| chlorine | 0.08 | 1.29 | 1.89 |

With the current of the world the ammonia from water is the worst of the five, by far. In Norway it is the second best. No other line moves so much, because no other one takes so much current.

Your last digit can differ by one, because the first table is rounded.

*The limits.* The coil saves 0.21 t and takes 0.88 MWh. So it wins below $206/0.883 = 233$ g. The ammonia plant changes sides at 173 g, by @eq:twn-even. In the table Denmark is below the first limit from 2019 on, and below the second from 2023 on. The full data set agrees: 2018 was the last year above 233 g, and 2022 the last one above 173.

Look at the coil in Norway once more. With the cleanest current of the table the lime still sends out 0.81 t, and 0.78 of them are stone. That line can never come near zero without the third way of @sec:twn-three-ways.

*The sentences.* The first cannot be judged without a place and a year. The second is wrong. The third is true, but lazy. A better one is: "It depends on the grams for a kilowatt hour, and the limit for this product is so and so."

## It did not work? {#sec:twn-tonne-trouble}

- *Your numbers are a thousand times too large.* 458 g for a kilowatt hour are 458 kg for a megawatt hour, and that is 0.458 t.
- *Ammonia from water is zero.* You looked at the first two columns only. The plug is the third.
- *You get 0.60 for lime in Norway.* You took the coil and forgot the stone.

## Change one thing {#sec:twn-tonne-change}

The kiln with a coil is built in 2025 and runs for forty years. In the year of its start it stands on the grid of the world, and each year the grid gets 9 g cleaner. In which year does the coil begin to win? What does this say about the question when to build?
