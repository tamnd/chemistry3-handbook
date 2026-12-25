---
title: Read the Breath of a River
---

**Not yet tested by a person.** We planned this lab on paper. All numbers in the table are measured. No reader has worked through it yet.

## The question

You have seen three days of the river Stour in @fig:bod-day-and-night. Here are three weeks. What can you read about a river from two numbers a day, if you have never been there?

Write down before you start: at which hour do you expect the lowest value? And in a week in which the water is green with algae, will the lowest value of the night be lower than in a clear week, or higher?

::: lab lab:bod-river-breath (Three weeks of the Stour) {kind=data data=stour-oxygen-2018}

**The data.** The river Stour at Bures Mill, England, from 31 August to 20 September 2018. An instrument in the water made one value each half hour. The table has the lowest and the highest of each day, with the share of the saturation in percent, and the mean of the chlorophyll. Chlorophyll is the green of the algae. The Environment Agency marks the values as "unchecked", so nobody has looked for a dirty sensor. The times are the times of the file. When a day has its lowest or its highest value more than once, the table gives the last time. Source: Environment Agency [@eastour2018], Open Government Licence v3.0. All 1008 rows are in `data/E2/stour-oxygen-2018`.

| Day | Lowest, mg/L | At | Share, % | Highest, mg/L | At | Share, % | Green, µg/L |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 31 August | 6.78 | 06:31 | 70 | 8.40 | 15:01 | 88 | 4 |
| 1 September | 6.79 | 05:31 | 69 | 8.99 | 16:31 | 95 | 4 |
| 2 September | 7.35 | 07:31 | 75 | 9.81 | 17:01 | 103 | 5 |
| 3 September | 7.72 | 07:31 | 78 | 10.73 | 17:01 | 113 | 6 |
| 4 September | 8.06 | 08:01 | 82 | 10.49 | 16:31 | 109 | 8 |
| 5 September | 8.27 | 06:31 | 85 | 10.16 | 15:31 | 105 | 12 |
| 6 September | 8.47 | 07:31 | 87 | 12.51 | 16:31 | 132 | 16 |
| 7 September | 9.34 | 07:31 | 95 | 14.50 | 17:01 | 150 | 37 |
| 8 September | 10.19 | 06:01 | 103 | 15.34 | 16:31 | 157 | 48 |
| 9 September | 10.72 | 07:01 | 108 | 15.60 | 17:31 | 161 | 45 |
| 10 September | 10.64 | 07:31 | 108 | 15.14 | 16:31 | 156 | 41 |
| 11 September | 10.59 | 08:01 | 108 | 14.00 | 15:31 | 146 | 36 |
| 12 September | 9.77 | 07:31 | 100 | 12.06 | 15:01 | 125 | 30 |
| 13 September | 9.01 | 08:01 | 91 | 12.34 | 17:01 | 128 | 25 |
| 14 September | 8.36 | 08:01 | 84 | 10.72 | 16:01 | 109 | 21 |
| 15 September | 7.58 | 08:01 | 76 | 10.28 | 17:01 | 105 | 15 |
| 16 September | 6.63 | 08:31 | 67 | 8.50 | 17:31 | 88 | 8 |
| 17 September | 5.87 | 08:31 | 60 | 7.67 | 18:01 | 80 | 5 |
| 18 September | 5.55 | 05:31 | 57 | 7.02 | 18:01 | 73 | 4 |
| 19 September | 5.35 | 09:31 | 55 | 6.92 | 20:31 | 72 | 4 |
| 20 September | 5.58 | 08:01 | 58 | 6.47 | 19:31 | 68 | 4 |

**What to do.**

1. *The hour.* Mark the five earliest and the five latest times of the lowest value. Between which hours does it lie? Do the same for the highest value.
2. *The swing.* Compute for each day the highest value minus the lowest one. In which week is the swing largest? Take 31 August to 6 September as week 1, then 7 to 13, then 14 to 20.
3. *The curve.* Draw the lowest values and the highest values of all days in one picture, as two lines of dots. Draw the green below it.
4. *Over the full.* On which days does the river have more than its saturation even at its lowest? In which direction does oxygen go through the surface then?
5. *The danger.* On which day is a fish worst off? Is this day in the green week?
6. *Judge.* Write three sentences. The first begins with "The data show that". The second begins with "I believe, but the data do not show, that". The third begins with "To find out, I would measure".

:::

## What we found

*The hour.* The lowest value came between 05:31 and 09:31, and on most days between six and shortly after eight. The highest one came between 15:01 and 20:31, and on most days between four and six in the afternoon. No lowest value lies near midnight.

*The swing.* In week 1 it went from 1.6 to 4.0 mg/L, in week 2 from 2.3 to 5.2, and in week 3 from 0.9 to 2.7. The largest swings are the greenest days. This is what you expect if the green things breathe the river.

*Over the full.* From 8 to 12 September the water had its saturation or more even at the end of the night. On the afternoon of 9 September it had 161 percent. Then oxygen leaves for the air, all day and all night.

*The danger.* On 19 September, with 5.35 mg/L and 55 percent. This is not in the green week. It comes six days after its end, when the green is nearly gone.

Were you right? If you expected the lowest nights in the greenest week, this river did the opposite. The green week had so much oxygen in the evening that the night could not use it up.

**What your result rules out.** "More algae mean less oxygen, at once." In these three weeks the greenest days have the most oxygen, by day and by night. "The warmth does it." The mean temperature of the three weeks was 16.8, 16.4 and 16.5 °C.

**What it does not say.** It does not say *why* the oxygen fell after the green week. The story of the last section fits: the algae died, and what rots takes oxygen. But a cloudy week would also give less oxygen, and so would rain that washes something in. The instrument saw neither the sun nor the rain. We found a good story and no proof. This is a hard thing to write below a nice curve, and it is the most useful sentence of the lab.
