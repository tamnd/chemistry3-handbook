---
title: Petrol, Ice and Blood
---

**Not yet tested by a person.** The numbers are real. The steps and the answers were computed by us, and nobody has worked through the page with a class.

## The question {#sec:hgm-petrol-lab}

A source is closed. How fast do the places behind it get clean? In I1 you compared the blood of children with one law (@sec:sil-law-lab). Here you compare *three* falls with each other, and the ice brings a second question that the blood cannot answer: was petrol the first large source at all?

Write three predictions before you start. The fall is fastest in (petrol, ice, blood). The ice had its first hill of lead in the years around (1850, 1910, 1960). From 1970 to 1992 the lead in the ice fell to about one (half, tenth, thousandth).

::: lab lab:hgm-petrol-and-blood (Three falls) {kind=data data=greenland-lead,blood-lead}

**The data.** Both sets lie beside the book. We made the means of five years from the yearly values of the ice, and the program that did it is there as well.

| Data set | What it holds | Where it comes from | Licence |
| --- | --- | --- | --- |
| `greenland-lead` | `lead-in-ice.csv`: 47 means of the lead in one core of ice, in ng/kg, 1772 to 2002 | [@mcconnell2008; @greenlandice2008] | free to use with the citation; the terms are beside the data |
| `blood-lead` | `children.csv`: 13 surveys of children of 1 to 5 years in the United States, the middle value and the value of the highest twentieth, in µg/dL | [@epaace2026] | a work of the government of the United States |

Here is the part that you need. For petrol there are two printed values: 200,000 tons in 1973 and 2000 tons in 1995 [@epa1996].

| Years of the ice | Lead, ng/kg | | Years of the blood | Middle, µg/dL |
| --- | --: | --- | --- | --: |
| 1800 to 1804 | 8.1 | | 1976 to 1980 | 15 |
| 1850 to 1854 | 13.8 | | 1988 to 1991 | 3.5 |
| 1880 to 1884 | 42.5 | | 1991 to 1994 | 2.6 |
| 1890 to 1894 | 115.8 | | 1999 to 2000 | 2.2 |
| 1910 to 1914 | 128.0 | | 2007 to 2008 | 1.43 |
| 1930 to 1934 | 42.9 | | 2017 to 2020 | 0.6 |
| 1950 to 1954 | 187.6 | | | |
| 1965 to 1969 | 237.9 | | | |
| 1975 to 1979 | 183.0 | | | |
| 1985 to 1989 | 45.9 | | | |
| 1990 to 1994 | 21.1 | | | |
| 1995 to 1999 | 31.6 | | | |
| 2000 to 2002 | 22.9 | | | |

**What to do.**

1. *Draw the ice.* Put the year across and the lead up, as dots. Take the middle of each stretch of years. How many hills do you see?
2. *The first hill.* Leaded petrol came in the early 1920s. Which dots cannot have to do with it? What burned in those years?
3. *Count in halves.* A number that falls from $a$ to $b$ has $\log_2(a/b)$ halvings behind it. Compute it for petrol from 1973 to 1995. Do the same for the ice, from the years 1965 to 1969 to the years 1990 to 1994. Then for the blood, from the first survey to the third.
4. *The time for one half.* Divide the years by the number of halvings, for all three. Take the middle of each stretch.
5. *Order them.* Which one falls fastest, and which one slowest? Give one reason for the blood and one for the ice.
6. *The end of the ice.* Look at the last three values. Does the ice go on falling? Compare them with 1800.

:::

## What we found {#sec:hgm-petrol-answers}

- *Two hills.* The first stands from 1890 to 1919 with 66 to 128 ng/kg, and the second from 1950 to 1979 with up to 238. Between them lies a valley with 43.
- *The first hill is coal.* Petrol had no lead in it before the 1920s. The authors find the marks of coal in these layers [@mcconnell2008]. So "before petrol the air was clean" is wrong by about 60 years.

| What | From | To | Halvings | Years | Years for one half |
| --- | --: | --: | --: | --: | --: |
| petrol, tons | 200,000 | 2000 | 6.6 | 22 | 3.3 |
| blood, µg/dL | 15 | 2.6 | 2.5 | 14.5 | 5.7 |
| ice, ng/kg | 237.9 | 21.1 | 3.5 | 25 | 7.2 |

- *The order.* Petrol, then blood, then ice. In blood, old lead comes back from the bones, and paint and pipes were still there. The ice has a wider sky above it: lead from many countries falls on it, and they did not all stop at the same time.
- *The end.* The last three values are 21, 32 and 23. The ice does not fall any more in these years. It has stopped at two to four times the amount of 1800. Something other than petrol brings the rest.

**What your result rules out.** "Close the source, and it is over." The drain is closed much faster than the stores get empty.

**What it does not say.** Three lines that fall together are no proof that one makes the others fall. In the same years the lead left the solder of cans and the paint, and works got filters. The petrol has two points only, so nobody can see its curve between them. And one core of ice is one place. In a year with little snow or another wind it can tell a different story, and this is why we took means.

**Change one thing.** The table has 13 of the 47 means of the file. Draw all of them. By how much do two neighbours differ at most? Now keep only one mean in each 20 years: 1800, 1820, 1840 and so on. Do you still see two hills, and how high are they?
