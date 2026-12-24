---
title: One Year of a Street
---

This is a lab on paper with real numbers. In Salt Lake City a public station writes down the air of a street, hour by hour. The city lies in a valley between mountains. We took the 8784 hours of 2024 from the open files of the Environmental Protection Agency [@epaairdata2026]. You already know the lid that lay on this valley in December. What does the same street do in July?

## Two days made of sixty-two {#sec:smg-year}

::: lab lab:smg-one-year-of-a-street (Which smog lives here?) {kind=data data=street-hours}

You need the table, squared paper and an hour. The numbers are means: for each hour of the clock, the mean of the 31 days of the month. The hours are those of the winter clock. The gases are in ppb, and the fine dust is in µg/m³.

| | December | | | | July | | | |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Hour** | **NO** | **$\ce{NO2}$** | **$\ce{O3}$** | **Dust** | **NO** | **$\ce{NO2}$** | **$\ce{O3}$** | **Dust** |
| 1 | 23.4 | 23.0 | 7.2 | 11.0 | −0.2 | 3.7 | 44.6 | 11.3 |
| 3 | 24.4 | 24.0 | 6.1 | 9.5 | −0.1 | 4.8 | 40.1 | 10.5 |
| 5 | 33.3 | 24.5 | 7.1 | 10.2 | 0.3 | 8.8 | 33.9 | 11.4 |
| 7 | 49.0 | 26.3 | 7.3 | 10.3 | 2.2 | 10.9 | 34.2 | 12.6 |
| 9 | 43.3 | 25.5 | 10.3 | 13.6 | 1.0 | 6.4 | 50.3 | 12.7 |
| 11 | 16.1 | 17.0 | 20.4 | 14.4 | 0.3 | 4.6 | 63.8 | 12.0 |
| 13 | 12.5 | 17.5 | 23.7 | 16.2 | 0.1 | 3.3 | 65.7 | 11.6 |
| 15 | 7.7 | 16.6 | 22.5 | 13.7 | 0.0 | 3.1 | 63.9 | 10.4 |
| 17 | 8.9 | 25.7 | 10.4 | 14.5 | 0.0 | 3.3 | 60.5 | 10.6 |
| 19 | 23.9 | 25.9 | 8.3 | 15.6 | −0.2 | 5.2 | 51.3 | 11.3 |
| 21 | 31.7 | 25.2 | 8.5 | 15.2 | −0.2 | 4.4 | 49.1 | 11.7 |
| 23 | 26.9 | 24.1 | 8.2 | 12.6 | −0.2 | 5.1 | 46.3 | 11.2 |

1. **Predict.** In which month is there more ozone, and in which one more NO? In which month is the dust worse? Write it down before you look for it.
2. **Draw.** Put the hours along the bottom. Draw ozone and NO for December on one sheet and for July on another one, with the same scale.
3. **Name it.** Which month has the marks of a winter smog, and which one those of a summer smog? Use the table of @fig:smg-two-smogs, and give two marks for each.
4. **The sum.** Add ozone and $\ce{NO2}$ for 7 h and for 13 h, in both months. In which month did something *make* ozone, and in which one did it only come out of hiding (@sec:smg-sum)?
5. **The formula.** Try to compute the ozone of 13 h in July with @eq:smg-steady. What stops you?
6. **The mean and the days.** The dust of December has a mean of 13.0 µg/m³, and that of July 11.4. This looks like two months of one kind. Now take the eight days under the lid, 1 to 8 December: 18.9, 22.7, 26.5, 29.4, 34.1, 33.5, 31.9 and 21.2. What was the mean of these days, and what was it on the other 23?

:::

## What we found

These are our own results from the table. Do yours first.

::: figure fig:smg-one-street {fig=e2-05-one-street-two-smogs width=1}
The street of the lab in December and in July, both with the same scale. In December NO rises high over the morning, and ozone stays low. In July there is hardly any NO, and ozone fills the day. Measured [@epaairdata2026].
:::

*The names.* This one street has both smogs. In December there is much NO, little ozone and, on some days, much dust. In July there is hardly any NO, and at noon there are 66 ppb of ozone. In December the bad hour is in the morning, and in July it is after noon.

*The sum.* In December ozone and $\ce{NO2}$ are 33.6 ppb at 7 h and 41.2 ppb at 13 h. In July they are 45.1 and 69.0. So in December most of the ozone of the noon was there before, hidden in $\ce{NO2}$. In July the sum grows by 24 ppb. A part of it was made in the light, and a part came down from above when the lid of the night broke up.

*The formula.* In July NO at 13 h is 0.1 ppb, and at 1 h it is −0.2 ppb. No air has less than nothing. The instrument is uncertain by some tenths of a ppb around zero. Whoever divides by 0.1 ± 0.3 gets any number that he likes. *Do not divide by a number that is as small as its error.*

*The mean hides the lid.* The eight days have a mean of 27.3 µg/m³. The other 23 days have 8.0, and this is less than in July. So December is not a dusty month. It is a clean month with a lid on some days.

**What the data rule out.** "Bad air is a thing of the winter," and "bad air is a thing of the summer." In this street the mean over eight hours was above 70 ppb of ozone on twelve days of 2024, one in June, seven in July and four in August. And 17 days had more than 20 µg/m³ of fine dust. Fourteen of them were from December to March, one was in July and two were in September. For the dust of July the station gives a reason of its own: it marked 20 days of this month as "wildfire". So some dust of this street comes neither from a chimney nor from a car. It is smoke of burning forests, and the mean of 11.4 µg/m³ in July has it inside.

**What they do not tell.** They do not say where the gases came from. They say nothing about the next street, or about what one person breathed who sat indoors most of the day. They do not even say whether 2024 was a good or a bad year, because one year is one year (@sec:ozn-one-year).

*How good are the numbers?* Some hours are missing, when somebody cleaned or tested an instrument. A mean over 31 days still moves by a few units when you take another year. For the twelve days we cut off the digits behind the point, so a day with 70.8 ppb is not one of them. With such days it would be fourteen. A count at a sharp limit always depends on such small print. The files are in `data/E2/street-hours`, with two more streets, one in Los Angeles and one in Riverside. You meet them again in @exr:smg-two-stations.
