---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, squared paper and a calculator. All of them are work on paper, and nobody needs to touch a substance for them. Where the numbers are invented, the problem says so.

Guess the size of each answer before you compute it. In this chapter the guess is often a single division.

## First steps

::: exercise exr:wdg-lake {level=1 kind=computation}
A lake holds 2.0 km³ of water. A river brings 8.0 m³ in each second, and as much flows out (@fig:wdg-lake). The numbers are invented.

1. How much water flows through the lake in a year? A year has $3.16\times 10^{7}$ seconds.
2. How long does the water stay?
3. A salt that nothing destroys got into the lake once, and it is mixed well. How much of it is left after 8 years, and after 24 years?
4. In summer the upper quarter of the lake is warm. It floats on the cold water, and the river flows through this quarter only. What is the residence time now? Which part of the model broke?
:::

::: figure fig:wdg-lake {fig=e2-01-problem-lake width=1}
For @exr:wdg-lake. The lake with its river, from the side. The broken line is the border between the warm and the cold water in summer. A drawing, not to scale.
:::

::: exercise exr:wdg-five-ppb {level=1 kind=computation}
The newspaper gives gases in a street in micrograms per cubic metre. An instrument gives them in ppb. Take 24.5 L for one mole of gas.

1. How many moles of air are in one cubic metre?
2. Compute the mass of 5 ppb of ozone, $\ce{O3}$, in one cubic metre, in micrograms.
3. Do the same for 5 ppb of sulfur dioxide, $\ce{SO2}$, and for 1 ppb of nitrogen dioxide, $\ce{NO2}$.
4. A friend says: "13 µg of the one gas and 10 µg of the other one, so there are more molecules of the first." What do you answer?
5. The same street is measured on a cold day, at 5 °C. The instrument still shows 5 ppb. Does the number in micrograms get larger or smaller?
:::

::: exercise exr:wdg-sort-the-ledger {level=1 kind=context}
Here are six sentences from this chapter. Say for each of them if the thing is *measured*, *calculated* or *still argued about*.

1. In 2025 the air held 1936 ppb of methane, as a mean.
2. The air held 5324 Tg of methane.
3. A molecule of water stays in the air for 8.9 days.
4. CFC-11 stays for 52 years.
5. The methane grew again after 2007 because more of it was given off.
6. In the year 2020 the methane in the air grew by 14.8 ppb.

Then take one of the calculated ones. Name the measured numbers that went into it, and one assumption.
:::

::: exercise exr:wdg-money {level=1 kind=context views=true}
At the end of each year a savings club takes a fee of 5 percent of all that you have there. Then you put in 100 coins. You begin with nothing.

1. Draw the account as a box with two arrows. What is the source, and what is the loss?
2. Write down what you have after the first three payments.
3. At which sum does the account stop growing? How long is the residence time of a coin?
4. After 20 payments you have 1283 coins. @eq:wdg-approach gives 1264. Where does the difference come from?
5. Draw both curves into one picture: what you paid in, all together, and what you have. In which year do they begin to part?
:::

## Two ideas at once

::: exercise exr:wdg-ninety-five {level=2 kind=derivation}
The source of a substance has stopped.

1. Show that the share $f$ is left after the time $t = \tau\,\ln(1/f)$.
2. When are 95 percent gone? When are 99.9 percent gone? Give both in units of $\tau$.
3. How many half-lives are in one residence time?
4. A report says: "The substance has a lifetime of 50 years, so the problem ends in 50 years." Write one better sentence with a number in it.
:::

::: exercise exr:wdg-dust-and-gas {level=2 kind=data}
After a storm the wind falls asleep. An instrument beside a field counts dust, and another one measures a gas that was in the same cloud. The numbers are invented, each in its own unit.

| Day | Dust | Gas |
| ---: | ---: | ---: |
| 0 | 200 | 120 |
| 1 | 156 | 9.9 |
| 2 | 121 | 0.8 |
| 3 | 94 | |
| 4 | 74 | |
| 6 | 45 | |
| 8 | 27 | |

1. Which share of the dust is left after each day? Is it the same share each time?
2. Find the residence time of the dust from the day on which 37 percent are left. Find the one of the gas from one step.
3. When will the dust be below 10?
4. A wind of 8 m/s takes the cloud with it. How far does each of the two get in one residence time?
5. From day 6 on the dust stays at 40 and does not fall any more. Name two things that this can mean.
:::

::: exercise exr:wdg-desert-and-forest {level=2 kind=context}
Two places on the earth, with invented numbers. Above a desert the air holds 15 mm of water, and 60 mm of rain fall in a year. Above a rain forest it holds 50 mm, and 2500 mm fall in a year.

1. Divide the store by the rain for both places. Compare with 8.9 days.
2. Somebody concludes: "A molecule of water stays above the desert for three months." Which assumption of the box is broken? Draw the arrow that he forgot.
3. For which kind of box is the division right? Why is it right for the whole earth?
4. Above the desert there is a third as much water as above the forest, but it hardly ever rains. So what does *not* decide how much it rains?
:::

::: exercise exr:wdg-a-tenth-less {level=2 kind=context}
"If the world gave off a tenth less methane from now on, the methane in the air would go down." Is this true? In the year 2020 the sources were 608 Tg and the sinks 575 Tg, seen from above [@saunois2025]. The mean of the year was about 1880 ppb.

1. The sources fall by a tenth, and the sinks are still as they were. Is the source now above or below the loss? By how much does the store change in the first year, in ppb?
2. What is the smallest cut that stops the growth, in percent?
3. The sources stay at the lower value for a long time. At how many ppb does the store settle? Take the residence time from the sinks of 2020.
4. The same sentence is printed about another gas, with sources that are twice as large as its sinks. Is it true for this one?
:::

::: exercise exr:wdg-vapour-column {level=2 kind=estimation}
Can you find the 24 mm of water in the air on your own? Suppose that a cubic metre of air at the ground holds 7.7 g of vapour. This is a day with 15 °C and a humidity of 60 percent. Going up, the air gets colder, and the vapour falls to a half with each 2 km.

1. Take a column of air with a floor of one square metre. Cut it into slices of 2 km. How much vapour is in the lowest slice, if you use its value in the middle?
2. Add up the slices. When may you stop?
3. How deep is this water, if it lies on the floor of one square metre? One kilogram makes one millimetre.
4. In which way is this a day of a mean place? Name two places where the answer would be another one.
:::

::: exercise exr:wdg-two-sinks {level=2 kind=computation}
Methane has two ways out. In the years 2010 to 2019 the reactions in the air took 602 Tg a year, and the soils took 31 Tg, counted from below [@saunois2025]. The store was 5033 Tg.

1. Compute a residence time for each way, as if it were the only one.
2. Compute the real one, with both ways open. Is it the mean of the two?
3. Show that $1/\tau = 1/\tau_1 + 1/\tau_2$ when both losses are shares of the store.
4. Suppose that the soils took twice as much. By how much would the residence time change?
5. Say in one sentence what a slow way out does next to a fast one. Compare with the *chain* of @sec:wdg-two-tubs, where the slow box decides.
:::

## For an evening

::: exercise exr:wdg-two-boxes {level=3 kind=derivation views=true}
In @sec:wdg-two-tubs the upper tub had one day and the lower one ten days. Now somebody changes the two tubs: ten days above, one day below. The claim of the chapter is that the *lower* tub shows the same percentages as before.

1. Follow both orders by steps. Both tubs begin in the steady state of a source of 1 unit a day. Which stores do they have at the beginning, in both orders?
2. Take steps of half a day, and in each step let every tub lose half a day divided by $\tau$ of its store. Do four steps for both orders. Compare the lower tubs in percent.
3. Now find the reason without a sum. Each molecule has two waits, one in each tub. When does it leave the lower tub? What does the order change?
4. The *upper* tub is not the same in the two orders. For which order does a person who measures only there get a wrong picture?
:::

::: exercise exr:wdg-growing-source {level=3 kind=derivation}
The source of a gas grows by the share $g$ each year, for a long time, and the store grows with it by the same share.

1. Start with the law of the store. Put $g\,m$ for its change and $m/\tau$ for its loss. Show that $\dfrac{m}{S} = \dfrac{\tau}{1 + g\tau}$.
2. Somebody divides the store of today by the source of today. What does he get for a gas with $\tau = 9$ years and $g = 1$ percent? What does he get for $\tau = 52$ years?
3. Which share of the source is lost again in the same year? Which share stays in the air? Do it for both gases.
4. A gas has no sink at all. What do the two formulas say, and does it make sense?
:::

::: exercise exr:wdg-bend-of-methane {level=3 kind=data}
Can one box with a *constant* source explain the methane of the last forty years? The table has the measured growth of methane in the air, as means of a few years. They were computed from the yearly numbers of the NOAA [@noaach42026]. Some years between the rows are left out, and one of them is unusual: in 1998 the growth was 12.1 ppb.

| Years | Middle | Growth, ppb in a year |
| --- | ---: | ---: |
| 1984 to 1986 | 1985 | 12.7 |
| 1989 to 1991 | 1990 | 11.3 |
| 1994 to 1996 | 1995 | 4.5 |
| 1999 to 2006 | 2002.5 | 0.7 |
| 2007 to 2010 | 2008.5 | 6.0 |
| 2014 to 2018 | 2016 | 9.1 |
| 2020 to 2022 | 2021 | 15.2 |
| 2023 to 2025 | 2024 | 6.8 |

1. Suppose that the source has not changed since 1985, and take $\tau = 9.1$ years. Show with @eq:wdg-approach that the *growth* falls as $\mathrm{e}^{-t/\tau}$.
2. Compute the growth that this model foretells for each row.
3. Draw both, the measured growth as dots and the model as a line. Add the year 1998. Which dots lie near the line, and which do not?
4. What must have happened after 2006? Name two different answers, and say which of them the chapter calls "still argued about".
5. Give one good reason for which even the good rows do not prove the model.
:::

::: exercise exr:wdg-haze-valley {level=3 kind=data}
In a valley the wind stands still in the evening. At 22:00 all the stoves go out, and an instrument measures the smoke in the air. The numbers are invented.

| Hours after 22:00 | Smoke, µg/m³ |
| ---: | ---: |
| 0 | 48 |
| 2 | 38 |
| 4 | 30 |
| 6 | 24 |
| 8 | 19 |
| 10 | 15 |
| 12 | 12 |

1. Is the loss a share of the store? Test it with the table.
2. Find the residence time.
3. On another day the stoves burn all day, and together they add 3.0 µg to each cubic metre in each hour. At which value does the smoke settle?
4. The health office wants no more than 15 µg/m³ as a mean of the day. By which share must the stoves burn less? Compare with a wind that empties the valley twice as fast.
5. The haze in this valley answers within hours. Why does this not mean that the smoke is harmless?
:::

::: exercise exr:wdg-closes-for-the-wrong-reason {level=3 kind=context}
An island has an account of its methane, in invented units a year. The truth, which nobody on the island knows, is this: animals 60, swamps 50, sinks 100, growth 10. The office of the island has counted animals 80, swamps 30, sinks 100. The growth in the air was measured: 10.

1. Does the account of the office close? How large are its two mistakes, and why does nobody notice them?
2. The island plans to halve the methane of its animals. What does the office expect for the growth, and what will come?
3. Which one measurement would have shown the mistake *before* the plan?
4. Now the real air. Turner and colleagues found that two stories fit the same methane [@turner2017]. In one of them the sources got smaller by 25 Tg a year, and the OH by 7 percent. Take a sink of 560 Tg a year. How much does the difference of source and sink change? Which change of the sources would do the same with a sink that stays?
5. Write the rule that you learn from the island in one sentence, for the wall of an office.
:::
