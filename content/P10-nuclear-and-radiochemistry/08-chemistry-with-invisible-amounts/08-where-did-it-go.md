---
title: Where Did It Go?
---

The bottle of the opening page has come back, four times over. Somebody has counted everything that the water touched. Now you keep the books, and at the end something is missing.

**Not yet tested by a person.** A program did the arithmetic of this lab, and nobody else.

::: lab lab:inv-where-did-it-go (Where did it go?) {kind=data data=P10/four-bottles materials=none}

*The story.* Four equal bottles were filled with one pipette from the same clear liquid, which held a trace of lanthanum-140. Bottle 0 was opened at once, and the others after one, two and three days. Each time the liquid was poured through a filter. Then four things were counted: the liquid, the emptied bottle, the filter and the pipette. Each bottle had received 10,000 counts per minute at the beginning. All this is *invented*, and so are the counts.

*Before you start.* After three days the liquid shows about an eighth of what it had. Of what is gone, how much is decay, and how much is loss? My guess: ______.

| Day | Liquid | Bottle | Filter | Pipette |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 9004 | 97 | 199 | 315 |
| 1 | 3904 | 2068 | 272 | 199 |
| 2 | 2041 | 1697 | 238 | 146 |
| 3 | 1231 | 1235 | 239 | 99 |

: Counts per minute for each part, without the blank. Invented.

*What you do.*

1. Lanthanum-140 has a half-life of 1.679 days. Compute the share that has not decayed after 1, 2 and 3 days.
2. Divide each count by the share of its day. Now all sixteen numbers speak about the same moment, the time zero.
3. Turn them into percent of the 10,000.
4. Add up each row. What is missing?
5. Draw four bars, one for each day, and cut each bar into its parts.

*Questions.*

- *(a)* Which part takes the most, and when does it take it?
- *(b)* Is the pipette a loss that grows with time?
- *(c)* What does the filter do from day to day? Think of @sec:inv-dust.
- *(d)* How much is missing in each row? Does the missing part grow? What does this say about *when* it was lost?
- *(e)* What would you count next?

*What we found with a program.*

| Day | Not decayed | Liquid | Bottle | Filter | Pipette | Sum | Missing |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 1.000 | 90.0 | 1.0 | 2.0 | 3.2 | 96.2 | 3.8 |
| 1 | 0.662 | 59.0 | 31.3 | 4.1 | 3.0 | 97.4 | 2.6 |
| 2 | 0.438 | 46.6 | 38.8 | 5.4 | 3.3 | 94.1 | 5.9 |
| 3 | 0.290 | 42.5 | 42.6 | 8.2 | 3.4 | 96.8 | 3.2 |

: Percent of the first activity, corrected for decay.

:::

## What the books say {#sec:inv-books}

Of what is gone from the liquid after three days, decay explains the greater part: 71 percent of all atoms have decayed. Of the 29 percent that have not, the liquid holds only 42 of 100. The wall did most of its work on the first day. Then the curve gets flat, as if the wall and the water had come to an agreement. The seats are not full, for a trace never fills them. It is the *share* that has settled (@sec:inv-gram).

The pipette has held about three percent since the first minute. It touched the liquid once, before the clock began, and it says the same thing each day. The filter catches more each day. A filter that takes more and more from a clear liquid tells that something in the liquid has changed: the trace has found dust, and the dust stays on the filter.

And the books do not close. About four percent are missing, in every row. The scatter of the counts makes one or two percent of it, up and down. But the loss is there each time, and it does not grow. So it happened once and at the start, before the bottles stood. We have not counted the vessel from which all four were filled, nor the stoppers. *A balance that does not close is a result.* It says that there is one more place to look at.

::: check chk:inv-books
1. A colleague forgets the correction for decay. What does he say about the bottle on day 3, compared with day 1?
2. Why must the sum be made *after* the correction and not before?
3. The four bottles are filled a second time after a wash with plain lanthanum. Which numbers of the table should change, and how?
:::
