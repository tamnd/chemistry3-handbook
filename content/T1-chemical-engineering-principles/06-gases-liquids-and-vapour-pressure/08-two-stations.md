---
title: Two stations, one day
---

## The question {#sec:vap-lab-two-stations}

On a summer day the humidity in Potsdam fell from 94 to 30 percent between the early morning and the afternoon. Has the air lost two thirds of its water? And what does the same day look like on the coast?

You need no instruments. The German weather service has them, and it gives its readings away [@dwdcdc2026].

::: lab lab:vap-two-stations (What the percentage hides) {kind=data data=two-stations}

You work with a table of 48 rows: 24 hours at two places. It takes about 40 minutes with a spreadsheet, or a little longer with paper and six hours of your choice. You only read and compute.

The day is 12 August 2026. Potsdam lies inland. Warnemünde lies on the Baltic Sea, about 200 km north of it. The hours are in UTC, and the clocks on the wall showed two hours more. Here are four of the 24 hours.

| Hour, UTC | Potsdam, °C | Potsdam, percent | Warnemünde, °C | Warnemünde, percent |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 10.6 | 94.1 | 15.1 | 73.5 |
| 8 | 19.6 | 49.6 | 16.7 | 62.4 |
| 14 | 25.8 | 29.7 | 18.2 | 59.9 |
| 20 | 18.2 | 53.4 | 16.5 | 65.8 |

1. Before you compute: at which hour is there most water in the air of Potsdam? Write it down.
2. Take the file `data/T1/two-stations/extract/two-stations.csv`. For each hour find $p^*$ at the temperature. Use the table of @sec:vap-lab-glass and read between the lines.
3. Multiply by the relative humidity. You have $p_\mathrm{w}$.
4. Compute the humidity ratio with @eq:vap-humidity-ratio. The pressure of the air stands in the file, too.
5. Draw two pictures one above the other with the same hours: at the top the relative humidity of both places, at the bottom the grams of water for each kilogram of dry air.
6. Find the largest and the smallest number of each curve. Divide the largest by the smallest.

:::

## What comes out

::: figure fig:vap-data-two-stations {fig=t1-06-data-two-stations width=1}
The day at both places. At the top the relative humidity, at the bottom the water. Readings of the German weather service [@dwdcdc2026], and the water computed from them with @eq:vap-humidity-ratio.
:::

| | Potsdam | Warnemünde |
| --- | ---: | ---: |
| Temperature, °C | 10.6 to 25.8 | 13.5 to 18.7 |
| Relative humidity, percent | 30 to 94 | 57 to 81 |
| largest divided by smallest | 3.2 | 1.4 |
| Water, g/kg of dry air | 5.7 to 7.5 | 7.0 to 8.3 |
| largest divided by smallest | 1.3 | 1.2 |

In Potsdam the percentage falls to a third, and the water changes by a quarter only. So nearly the whole swing is the *frame*. The night was cold, the frame was small, and 7 grams filled it. In the afternoon the frame was more than two and a half times as large.

At the coast the temperature moves by 5 degrees and not by 15, because the sea warms and cools slowly. So the frame stays nearly the same. There is also a little more water in the air of the coast in nearly every hour. Two stations and one day cannot show why, but you can ask a good question: from where does the wind come?

## How sure is it?

The service gives its own value for the pressure of the water, one decimal in hPa, in the column `vapour_pressure_hPa`. Compare it with yours. For 14 hours in Potsdam you get $0.297 \times 3.32 = 0.99$ kPa, and the file has 9.9 hPa, the same. When yours differ by more than 0.05 kPa, look at your reading of $p^*$.

The readings have the mark "automatic control and correction". The service says that its control of the last months is not finished, so a number may still change. And we *chose* this day, because it shows the effect well. On a day with rain or with a new wind the grams move, too.

## Change one thing

Take the hour with the most water in Potsdam and warm this air to 25.8 °C without adding water. Which humidity would it have? If it is close to the 30 percent of the afternoon, the heat explains the day. If not, some water has left.
