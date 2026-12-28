---
title: How Much Land?
---

**Not yet tested by a person.** This lab needs paper, a pencil and a pocket calculator. The harvests are data of others, and the areas you compute.

**The data.** Our World in Data has a page with the harvests of many crops, country by country, for each year since 1961 [@owidcropyields2026]. The numbers come from the Food and Agriculture Organization of the United Nations. The folder `data/T3/crop-yields` holds a small part of them as one table: cane, beet and maize, each in three countries and in the world.

::: lab lab:cgr-how-much-land (How much land for a million tonnes?) {kind=data data=T3/crop-yields materials=none}

One million tonnes of ethene is the work of one large plant in a year. Which area has to grow its sugar? Use @eq:cgr-hectares with $Y = 0.85$. For the product of $s$, $w$ and $Y$ take 0.0390 for cane, 0.0502 for beet and 0.1765 for maize. You need about 40 minutes.

| Crop | Country | Harvest in 1961, t/ha | Harvest in 2024, t/ha | Area in 1961, million ha | Area in 2024, million ha |
| --- | --- | ---: | ---: | ---: | ---: |
| cane | Brazil | 43.45 | 75.58 | | |
| cane | India | 45.59 | 78.95 | | |
| cane | Thailand | 31.75 | 55.28 | | |
| beet | France | 36.84 | 79.18 | | |
| beet | Germany | 29.89 | 83.90 | | |
| beet | Poland | 27.53 | 66.32 | | |
| maize | Brazil | 1.31 | 5.43 | | |
| maize | Nigeria | 0.81 | 2.03 | | |
| maize | United States | 3.92 | 11.25 | | |

: The first four columns are from [@owidcropyields2026].

1. *Guess first.* By which factor do the largest and the smallest area of 2024 differ: 2, 5 or more than 10?
2. Check the three factors 0.0390, 0.0502 and 0.1765 with the table in @sec:cgr-fields-and-years.
3. Fill the last two columns. The area for one tonne in hectares is also the area for a million tonnes in million hectares. Why?
4. Which field needs the least land in 2024? Which one needed the least in 1961?
5. For each crop, divide the largest area of 2024 by the smallest. For which crop does the *place* matter most?
6. Which row has won most since 1961? Which reasons can you think of? What else may have grown with the harvest and is not in the table?
7. Look into the file for the years 2018 to 2021. Find the worst year of each row. How much more land would the plant have needed in that year?
8. Somebody writes: "Beet needs less land than cane." Rewrite the sentence so that your table supports it.

:::

## What the table shows {#sec:cgr-what-the-table-shows}

| Crop | Country | Area in 1961, million ha | Area in 2024, million ha |
| --- | --- | ---: | ---: |
| cane | Brazil | 0.59 | 0.34 |
| cane | India | 0.56 | 0.32 |
| cane | Thailand | 0.81 | 0.46 |
| beet | France | 0.54 | 0.25 |
| beet | Germany | 0.67 | 0.24 |
| beet | Poland | 0.72 | 0.30 |
| maize | Brazil | 4.32 | 1.04 |
| maize | Nigeria | 6.99 | 2.79 |
| maize | United States | 1.45 | 0.50 |

The areas of 2024 differ by a factor of 11.7. Within one crop the factor is 1.4 for cane, 1.3 for beet and 5.5 for maize. So "maize" says little if the country is not beside it.

All rows have won since 1961, and maize in Brazil most, by a factor of four. Better sorts, water, machines and fertiliser come to mind. The last one matters for us: a harvest that has doubled with twice the fertiliser is not free. The table knows nothing about it, and in the problems you will count one gas that comes from it.

In a bad year the numbers jump. Thailand in 2020 needed 0.59 million hectares instead of 0.34 in 2018. France needed 0.32 in 2020, and 0.24 in 2018 and 2021. A plant cannot rent a third more land in August. It buys sugar from elsewhere, and then somebody else's field stands in its account.

A fair sentence reads: "In these three countries and in 2024 beet needed 0.24 to 0.30 hectares for a tonne of ethene, and cane 0.32 to 0.46, if both hold the sugar that we have assumed." It is long. It is also the only one that is true.
