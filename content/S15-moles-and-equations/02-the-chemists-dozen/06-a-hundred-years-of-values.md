---
title: A hundred years of values
---

**Not yet tested by a person.** This is a lab on paper. A small program computed the answers, and no person has gone through the steps yet.

## The question

Nine times between 1910 and 2015 somebody published a value for the number of things in a mole. Some of them also said how far off it could be. Did the later values come nearer to the number of today? And did the authors judge their own doubt well?

Guess first: how many of the bars reach the number of today?

::: lab lab:doz-history (A hundred years of values) {kind=data data=silicon-cell}

You need paper, a pencil and a calculator, and about 40 minutes. The table has the values in units of 10²³ for each mole. The number behind ± is the doubt that the authors gave.

| Year | Value and doubt | How it was found |
| ------: | --------------------------- | ----------------------------------------- |
| 1910 | 7.05 | grains in water [@perrin1910] |
| 1913 | 6.062 ± 0.012 | drops of oil [@millikan1913] |
| 1998 | 6.02214199 ± 0.00000047 | all good measurements of the time |
| 2002 | 6.0221415 ± 0.0000010 | all good measurements of the time |
| 2006 | 6.02214179 ± 0.00000030 | all good measurements of the time |
| 2010 | 6.02214129 ± 0.00000027 | all good measurements of the time |
| 2011 | 6.02214084 ± 0.00000018 | a ball of silicon, preprint [@andreas2011] |
| 2014 | 6.022140857 ± 0.000000074 | all good measurements of the time |
| 2015 | 6.02214076 ± 0.00000012 | two balls of silicon [@azuma2015] |

The values for "all good measurements of the time" come from the committee that looks after such numbers [@codata2022]. Since 2019 the number is 6.02214076, with no doubt at all.

1. Draw a line from 5.9 to 7.2 and mark the values of 1910 and 1913. Can you mark the others on it?
2. The last seven values need a line of their own. Use @fig:doz-data-lab-history. Write the year beside each dot.
3. For each value from 1913 on, compute how far it lies from 6.02214076. Leave out the digits that are the same.
4. Divide this distance by the doubt. If the result is smaller than 1, the bar reaches the number of today.
5. Count: how many bars reach it, and how many do not?

:::

::: figure fig:doz-data-lab-history {fig=s15-02-data-lab-history width=1}
Seven values without their years. The dashed line is the number of today.
:::

## Compare

Finish your own table before you read on. The distances from 1998 on are in units of the eighth digit behind the point, 0.00000001.

| Year | Distance | Doubt | Distance divided by doubt | Does the bar reach? |
| ---: | ---: | ---: | ---: | --- |
| 1913 | 0.040 | 0.012 | 3.3 | no |
| 1998 | 123 | 47 | 2.6 | no |
| 2002 | 74 | 100 | 0.7 | yes |
| 2006 | 103 | 30 | 3.4 | no |
| 2010 | 53 | 27 | 2.0 | no |
| 2011 | 8 | 18 | 0.4 | yes |
| 2014 | 9.7 | 7.4 | 1.3 | no |
| 2015 | 0 | 12 | 0 | yes |

Three of eight bars reach the number of today. That is few. A doubt of this kind is made so that about two bars in three reach the true value.

Were the authors careless? No. A doubt holds only what somebody has thought of. If a scale is a little wrong and nobody knows it, no bar can say so. Look at the years 1998 to 2014 once more. All five lie on the same side of the line. They are not five fresh starts, because each one uses many of the measurements of the one before. A shared mistake stays in all of them.

The value of 2015 agrees in all its digits. This was no luck of one afternoon. But be careful with this line: the number was fixed in 2018 with the help of this same measurement. So the two are related, and the agreement is no independent test.

## Change one thing

- Make each bar twice as long. How many reach the line now?
- Millikan was wrong by less than one percent. How many correct digits does his value have? How many does the value of 1998 have?
- Ask three friends to measure the length of a table, and to say how far off they can be. Do their bars reach each other?
