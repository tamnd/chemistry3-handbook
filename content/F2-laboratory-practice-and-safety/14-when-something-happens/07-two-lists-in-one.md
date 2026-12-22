---
title: Two lists in one
---

**A lab on paper.** You need a computer with a spreadsheet, and no substance at all. No person has tested this page yet. A program computed the numbers under "Compare".

## The question

In @sec:emg-list-made the bars fell from 38 to 5 in one year, and we did not believe that the laboratories had changed. But some patterns in such a list may be true. How do you tell a pattern that comes from the laboratories from a pattern that comes from the hands that wrote the list?

::: lab lab:emg-csb-list (Two hundred and sixty-one lines) {kind=data data=csb-lab-incidents}

**Get the table.** It is the file `data/F2/csb-lab-incidents/extract/incidents.csv` in the folder of this series. Each of its 261 rows is one incident, with the year, the month, the kind of place, the dead and the injured. The names of the places are left out. Read the file `CITATION.md` beside it first. It says who made the list [@csblabincidents2018], from what, and what we added.

Write down two guesses before you open the table. In July and August together there are ______ incidents in schools, of 66 in the whole list. An incident in a school hurt ______ people as a mean from 2006 to 2008, and ______ from 2011 on.

**Your work.**

1. **The months.** Count the incidents of each month, once for the schools and once for the universities. Draw both as bars, one below the other, with the same scale.
2. **An even year.** Suppose that the month made no difference. How many incidents would the schools have in July and August together? How many would the universities have?
3. **Two parts.** Take the schools only. Make one group of 2006 to 2008 and one of 2011 to 2018. For each group write down the incidents, the injured, and the incidents in which nobody was hurt and nobody died.
4. **Two means.** Divide the injured by the incidents, for each group. Then leave out the incidents in which nobody was hurt and divide once more.
5. **The universities.** Do steps 3 and 4 for them.
6. **Your verdict.** You have two patterns now, one in the months and one in the means. For each of them write one sentence: does it come from the laboratories or from the list, and what makes you think so?

:::

## Compare

Finish your own count first. @fig:emg-lab-months shows step 1.

::: figure fig:emg-lab-months {fig=f2-14-lab-months width=1}
The incidents of all years by month, in schools and in universities.
:::

**The months.** The schools have one incident in July and none in August. In an even year two of twelve months would hold a sixth of the 66, which is 11. The universities have 23 in these two months, and an even year would give 24.

Can one instead of 11 be chance? If each of the 66 fell on a month by lot, then one or none in July and August would come about once in 12,000 such lists. So this is not chance. The likely reason is an easy one. Most schools in the United States are closed in these months, and in an empty room nobody drops a bottle. In the universities the research goes on in summer. This pattern comes from the laboratories. A newspaper has no reason to forget the schools in July and to remember the universities.

**Two parts.** @fig:emg-lab-two-lists shows the schools, one square for each incident.

::: figure fig:emg-lab-two-lists {fig=f2-14-lab-two-lists width=1}
The incidents in schools in two parts of the list. A dark square is an incident in which nobody was hurt.
:::

| | Incidents | Nobody hurt | Injured | Injured for each incident | Without the dark squares |
| --- | --- | --- | --- | --- | --- |
| schools, 2006 to 2008 | 27 | 13 | 47 | 1.7 | 3.4 |
| schools, 2011 to 2018 | 35 | 1 | 126 | 3.6 | 3.7 |
| universities, 2006 to 2008 | 80 | 43 | 87 | 1.1 | 2.4 |
| universities, 2011 to 2018 | 54 | 8 | 99 | 1.8 | 2.2 |

Look at the first two lines. The mean goes from 1.7 to 3.6. A newspaper would write that accidents in schools have become twice as bad. Now look at the last column. Among the incidents in which somebody was hurt, the mean hardly moves, from 3.4 to 3.7. So the accidents that hurt people stayed nearly the same. What disappeared are the others. In the first part 13 of 27 incidents hurt nobody, and in the second part it is 1 of 35.

Were there no more small fires without a victim in schools? That is hard to believe. More likely nobody wrote them down any more. This pattern comes from the list. The universities show the same, 1.1 and 1.8 in one column, 2.4 and 2.2 in the next one.

## What it is worth

We found the second result by looking at the numbers, and we chose the two parts because the bars of @fig:emg-by-year fell between them. Somebody who chooses a border after a look at the data finds a difference easily. But here the difference is large, and the universities, counted on their own, show it too.

What the table cannot tell is how dangerous a school is. For this you would need the number of hours that people spend in its laboratories, and nobody wrote that down. And the kind of place comes from the words in a name, so a few lines may stand in the wrong group.

One thing you can take to every other list of accidents. Before you compare two years, count the incidents in which nothing bad happened. If they disappear, it is probably the list that has changed.

## Change one thing

Take out the line of December 2007 with 4 dead, the chemical factory of @sec:emg-list-made. How many dead are left in the whole list, and what happens to the mean of 1.9 injured? Which of the two numbers rested on this one line, and which did not?
