---
title: A boiler in winter
---

This lab has no flame. That is on purpose. A flame at home would teach you nothing in this chapter that is worth its danger. All that the technician knows is in two readings, and you can read them on paper as well as in a cellar.

**Not yet tested by a person.** We have done the sums, but no reader has gone through the pages for us yet.

## A hundred and twenty days {#sec:enr-winter}

**The question.** On one day of this winter somebody changed the air of the boiler. On which day, and what was it good for? Before you begin, guess what one more degree in the chimney costs in a whole winter: ______ m³ of gas.

::: lab lab:enr-chimney (Read a winter from a chimney) {kind=data data=boiler-days}

You only read, draw and calculate. It takes about 40 minutes.

**The numbers are made up.** We looked for an open set of readings like this and found none that we could use. So a small model of ours has made 120 days, with errors of chance as a real meter has them.

::: figure fig:enr-data-boiler {fig=t1-09-data-boiler width=1}
One reading a day over a winter: the oxygen in the dry smoke, the temperature of the smoke, and the gas of the day.
:::

| Day | Oxygen, % | Smoke, °C | Room, °C | Gas, m³ |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 7.6 | 143 | 19 | 8.8 |
| 10 | 7.6 | 144 | 19 | 8.2 |
| 20 | 7.1 | 148 | 17 | 9.1 |
| 30 | 7.5 | 146 | 17 | 13.6 |
| 40 | 7.5 | 146 | 18 | 9.8 |
| 46 | 7.6 | 148 | 18 | 11.4 |
| 47 | 3.3 | 141 | 19 | 10.6 |
| 48 | 3.8 | 141 | 19 | 9.5 |
| 60 | 3.4 | 145 | 18 | 11.6 |
| 80 | 3.6 | 144 | 17 | 11.4 |
| 100 | 3.6 | 148 | 18 | 10.3 |
| 120 | 3.4 | 151 | 17 | 9.2 |

In the whole winter the boiler burned 1293 m³ of gas, 484 of them before the change and 809 after it. All 120 days are in the data of this book, under the name `boiler-days`.

**Part 1. Look.**

1. On which day did somebody change the air? Which column shows it best?
2. Which column shows something else that goes on slowly, all winter long?

**Part 2. Compute.**

3. Find the excess air for day 46 and for day 47, with $e = 0.895\,y/(0.21 - y)$.
4. Find the loss of the chimney on both days. Use @eq:enr-loss-rule, and take the temperature of the room in place of 25 °C.
5. Do the same for day 1 and for day 120.

**Part 3. What does it mean?**

6. After day 47 the smoke is still getting warmer. What does one degree more cost in percent, and how many cubic metres are that in this winter?
7. In the ten days before the change the boiler burned 11.4 m³ a day, and in the ten days after it 10.5. "The technician has saved 8 percent!" says the owner. Do you agree?
8. Which one column is missing in the table, if you want to answer question 7 well?

:::

## What came out for us

Write down your own numbers before you read on.

**Part 1.** It was day 47. The oxygen jumps from 7.6 to 3.3 percent, and it stays there. The smoke gets colder on the same day, by about 7 degrees, but it jumps up and down by a degree or two on any day, so one would not see it so well. And slowly, over the whole winter, the smoke gets warmer, by about one degree in nine days. That is what happens when dirt settles on the walls between the smoke and the water.

**Part 2.** On day 46 the excess is $0.895 \times 7.6/13.4 = 0.51$, and on day 47 it is $0.895 \times 3.3/17.7 = 0.17$. The losses are
$$ (\qty{0.041}{} + \qty{0.035}{} \times \qty{0.51}{}) \times (148 - 18) = \qty{7.6}{} \quad\text{and}\quad (\qty{0.041}{} + \qty{0.035}{} \times \qty{0.17}{}) \times (141 - 19) = \qty{5.7}{} $$
percent. On day 1 it was 7.3 percent, and on day 120 it is 6.3. So a part of what the technician won was lost again by the dirt.

**Part 3.** One degree costs $0.041 + 0.035 \times 0.18 = 0.047$ percent. Of 1293 m³ this is 0.61 m³, or about 6 kWh. Was your guess larger? One degree is nearly nothing. The 13 degrees of dirt in this winter are worth more, and a boiler that nobody cleans for ten years goes on like this.

The owner is wrong with the 8 percent. The loss fell from 7.6 to 5.7 percent, so the change can save about 2 percent and no more. The rest is weather. It was less cold in the ten days after the change, and you cannot see this in the table, because the temperature *outside* is missing. A smaller bill says little about a boiler as long as nobody has looked at the winter.

## What you see, what the particles do, what the symbols say

**You see:** a meter that shows less oxygen from one day to the next, and smoke that is a few degrees colder.

**The particles:** fewer molecules of nitrogen and oxygen go through the flame without a job. So there are fewer that carry heat out through the roof.

**The symbols:** $e$ gets smaller in $(0.041 + 0.035\,e)(t - t_\mathrm{room})$, and the bracket with the temperature gets smaller, too.

## What the data can say, and what they cannot

They can say what warm smoke takes, day by day. They cannot say whether the flame is *safe*. The table has no column for carbon monoxide, and less oxygen in the smoke is good news only if this gas stays away. A technician measures it in the same minute, with another instrument. Remember this whenever somebody shows you one good number.
