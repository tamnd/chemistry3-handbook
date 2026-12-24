---
title: Find the Hole Yourself
---

This is a lab on paper with real numbers. NASA puts them on the web, one line for each spring since 1979 [@nasaozonewatch2026]. You have read that the hole was found in 1985, and that it may be healing. Now you are the judge.

## Two rows of numbers {#sec:ozn-find}

::: lab lab:ozn-find-the-hole (In which year could you be sure?) {kind=data data=ozone-watch}

You need the table, squared paper and an hour. The *area* is the region with less than 220 DU, in million square kilometres, as a mean from 7 September to 13 October. The *lowest* value is the least ozone found anywhere in the south on a day, in DU, as a mean from 21 September to 16 October. In 1995 no satellite measured it.

| Year | Area | Lowest | Year | Area | Lowest | Year | Area | Lowest |
| --- | ---: | ---: | --- | ---: | ---: | --- | ---: | ---: |
| 1979 | 0.1 | 225 | 1995 | none | none | 2011 | 24.7 | 106 |
| 1980 | 1.4 | 203 | 1996 | 22.8 | 109 | 2012 | 17.8 | 139 |
| 1981 | 0.6 | 210 | 1997 | 22.1 | 109 | 2013 | 21.0 | 133 |
| 1982 | 4.8 | 185 | 1998 | 25.9 | 99 | 2014 | 20.9 | 129 |
| 1983 | 7.9 | 173 | 1999 | 23.3 | 103 | 2015 | 25.6 | 117 |
| 1984 | 10.1 | 164 | 2000 | 24.8 | 99 | 2016 | 20.7 | 123 |
| 1985 | 14.2 | 146 | 2001 | 25.0 | 101 | 2017 | 17.4 | 142 |
| 1986 | 11.3 | 158 | 2002 | 12.0 | 157 | 2018 | 22.9 | 112 |
| 1987 | 19.3 | 123 | 2003 | 25.8 | 109 | 2019 | 9.3 | 167 |
| 1988 | 10.0 | 171 | 2004 | 19.5 | 124 | 2020 | 23.5 | 103 |
| 1989 | 18.7 | 127 | 2005 | 24.4 | 114 | 2021 | 23.3 | 103 |
| 1990 | 19.2 | 124 | 2006 | 26.6 | 98 | 2022 | 23.2 | 112 |
| 1991 | 18.8 | 119 | 2007 | 22.0 | 116 | 2023 | 23.1 | 115 |
| 1992 | 22.3 | 114 | 2008 | 25.2 | 114 | 2024 | 19.6 | 121 |
| 1993 | 24.2 | 113 | 2009 | 22.0 | 108 | 2025 | 18.7 | 138 |
| 1994 | 23.6 | 92 | 2010 | 19.4 | 128 |   |  |  |

1. **Predict.** In which year would you have said, "Something is wrong"? And in which year would you say, "It heals"? Write both down before you draw.
2. **Draw.** Put the years along the bottom, from 1979 to 2025. Draw the area as dots with one colour, and the lowest value above it with another.
3. **The start.** Take the mean of the first three years, for both rows. This is your picture of the sky as it was.
4. **The scatter.** How far do single years lie from their neighbours? Take the ten years from 2010 to 2019. Find their mean and their standard deviation (@def:sca-standard-deviation).
5. **The alarm.** You may call a year strange if it is further from the start than twice the scatter. Which is the first such year in each row? Do all later years stay strange?
6. **The healing.** Take the means of 2000 to 2009, of 2010 to 2019 and of 2016 to 2025. Is there a difference that is larger than chance could make?
7. **The two warm years.** Leave out 2002 and 2019, and do step 6 again. What changes? Are you allowed to do that?

:::

## What we found

These are our own results from the table. Do yours first.

*The start.* From 1979 to 1981 the mean area was 0.7 million square kilometres, and the lowest value was 212 DU.

*The scatter.* From 2010 to 2019 the mean area is 20.0 with a standard deviation of 4.6. For the lowest value it is 130 DU with 17. The ten years before give nearly the same scatter, 4.3 and 17.

*The alarm.* Twice the scatter above the start is $0.7 + 9.2 = 9.9$ million square kilometres. The first year above it is 1984, with 10.1. Twice the scatter below the start is $212 - 34 = 178$ DU. The first year below it is 1983, with 173. From then on each year of the table is strange in at least one row, up to 2025 (@fig:ozn-area). Even 2019, with its area of 9.3, was so in the other row. So with this rule you give the alarm in 1984 or 1985. The three who wrote about the hut in 1985 were not slow at all.

::: figure fig:ozn-area {fig=e2-04-hole-area-and-minimum width=1}
The two rows of the lab. Above, the area of the hole; below, the lowest ozone. The grey band is the start, with twice the scatter of later years. The short lines are means of ten years. Measured by satellites [@nasaozonewatch2026].
:::

*The healing.* Now it gets hard.

| Years | Area, all years | Lowest, all years | Area, without 2002 and 2019 | Lowest, without 2002 and 2019 |
| --- | ---: | ---: | ---: | ---: |
| 2000 to 2009 | 22.7 ± 1.4 | 114 ± 6 | 23.9 ± 0.8 | 109 ± 3 |
| 2010 to 2019 | 20.0 ± 1.5 | 130 ± 6 | 21.2 ± 0.9 | 126 ± 4 |
| 2016 to 2025 | 20.2 ± 1.4 | 124 ± 6 | 21.4 ± 0.8 | 119 ± 5 |

The number after ± is the standard uncertainty of the mean, which is the scatter divided by the root of the number of years. With all years the area went down by $2.7 \pm 2.0$. That is a hint and no more. Without the two warm years it went down by $2.7 \pm 1.2$, a bit more than twice its uncertainty. And after 2010 to 2019 nothing more was won. The last ten years of the table are no better than the ten before.

*Are you allowed to leave out 2002 and 2019?* You may never leave out a year because it does not suit you. But here there is a reason that does not come from this row: in both years a measured wave of warm air broke the ring of wind. If you leave years out, say so, say why, and show both results, as we did.

**What the data rule out.** "The ozone hole was always there." In 1979 the region with less than 220 DU was hardly there at all. And "the hole is still growing". Its largest mean area in this table is 26.6 million square kilometres, in 2006, and since then no year has reached it.

**What they do not tell.** They do not say *why* the hole came, and they do not name chlorine. For that one needs the flights of 1987 and the laboratory. And by themselves they do not yet show a healing that one could be sure of. The assessment is surer, because it looks at September, at each height and at the temperature of each year [@wmo2022].

*How good are the numbers?* Three kinds of instruments follow each other in this row, on several satellites, and a model fills their gaps. The table gives no uncertainty for a single year. But most of the scatter is no fault of the instruments. It is the weather over the pole, and no better instrument will take it away.
