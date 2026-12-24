---
title: An office in the evening
---

The last person closes the door and goes home. What does the air do then? In this lab you read it from real numbers. You need paper, a pencil and something to calculate with.

**Not yet tested by a person.** We have done the sums, but no reader has gone through the pages for us yet.

## Five evenings {#sec:tim-office}

**The question.** How long is the mean time of the air in this office, and is it the same each evening? Before you begin, guess: ______ hours.

::: lab lab:tim-room (The breath that stays behind) {kind=data data=room-co2}

You only read, draw and calculate. It takes about 45 minutes.

Somebody put a sensor into an office in February 2015 and wrote down the carbon dioxide once a minute. The set is free for everybody [@candanedo2016]. We have taken five evenings from it. For each one we count the hours from the minute in which the last person left.

::: figure fig:tim-data-room {fig=t1-10-data-room width=1}
Five evenings in one office, minute by minute. Time zero is the minute in which the last person left. Below the same data with a logarithmic scale, after 440 ppm have been taken away.
:::

| Hours after the last person | 0 | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 5 |
| --------------------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2 February, ppm | 809 | 707 | 628 | 582 | 540 | 490 | 467 | 449 |
| 3 February, ppm | 1205 | 1030 | 904 | 807 | 743 | 640 | 581 | 563 |
| 5 February, ppm | 846 | 706 | 593 | 522 | 486 | 471 | 458 | 442 |
| 6 February, ppm | 780 | 647 | 562 | 498 | 472 | 445 | 441 | 440 |
| 9 February, ppm | 1788 | 1495 | 1276 | 1120 | 986 | 754 | 627 | 543 |

The whole table is in the data of this book, under the name `room-co2`.

**Part 1. Look.**

1. Which evening begins highest, and which one ends lowest?
2. The air outside has carbon dioxide, too. Nobody measured it for this set. Which number do you take for it, and from which evenings do you get it?

**Part 2. The mean time.**

3. Take 5 February. Subtract your value for outside from each number. When is only 37 percent of the first difference left?
4. Do the same for 9 February.
5. Draw both evenings on paper with a logarithmic scale, or draw the logarithm of the difference. Is it a straight line? Up to which hour?
6. Read the mean time from the slope: $\tau = \Delta t/\ln(c_1/c_2)$, where $c_1$ and $c_2$ are differences to outside. Take the first two hours.

**Part 3. What does it mean?**

7. Suppose that the room had 60 m³. How much fresh air came in in an hour, on both evenings?
8. Name three things that could make the difference between the two evenings. Which of them can you test with this table?
9. Repeat question 6 for 5 February with 420 and with 460 ppm for outside. How much does the mean time move?

:::

## What came out for us

Write down your own numbers before you read on.

**Part 1.** 9 February begins highest, with 1788 ppm. 6 February ends lowest after five hours, with 440 ppm. For the air outside we take 440 ppm. On 2, 5 and 6 February the room goes down to 440 to 450 ppm and then hardly changes. This number comes from the same sensor, and that is better than a number from a book.

**Part 2.** On 5 February the first difference is 406 ppm, and 37 percent of it are 150. After one hour 153 are left, so the mean time is about 1.0 h. On 9 February the first difference is 1348 ppm, and 37 percent of it are 499. After two hours 546 are left, and after three hours 314. So it is about 2.2 h.

With the logarithmic scale 9 February is nearly straight over all five hours. 5 February is straight for about two hours. Then a tail begins, and there the difference is about as large as the doubt about outside. The slopes of the first two hours give $2/\ln(406/46) = 0.92$ h for 5 February and $2/\ln(1348/546) = 2.2$ h for 9 February.

**Part 3.** In a room of 60 m³ this is $60/0.92 = 65$ m³ of fresh air in an hour on 5 February, and $60/2.2 = 27$ m³ on 9 February. The difference could come from a door or a window that stood open, from a fan that ran, or from wind. None of them can be tested with this table.

How sure is the 0.92? With 420 ppm for outside it is $2/\ln(426/66) = 1.07$ h, and with 460 ppm $2/\ln(386/26) = 0.74$ h. So it moves by up to a fifth. The difference to 9 February is larger than that, and the finding stands.

## What you see, what the particles do, what the symbols say

**You see:** a curve that falls fast at first and then more and more slowly. It does not go to zero.

**The particles:** molecules from the breath leave through gaps, and others come in from outside with the fresh air. At the end as many go as come.

**The symbols:** nobody breathes in the room any more. So the *difference* to outside washes out like the salt in a tank: $c - c_\mathrm{out} = (c_0 - c_\mathrm{out})\,\mathrm{e}^{-t/\tau}$.

## What the data can say, and what they cannot

They can say that the room had two *different* mean times within five days. This is a finding. A single evening would have given you one number, and you would have written it down as "the" mean time of the office.

They cannot say *why*. The page of the set says nothing about doors, windows, a fan or the size of the room. Perhaps a door stood open on some evenings. Perhaps there was wind. We do not know, and nobody can find it in this table. If you ever measure something yourself, write down such things too, even if they look unimportant on the day. Nobody can add them ten years later.

One evening has a jump. On 9 February, a little more than four hours after the last person left, the sensor shows about 900 to 1400 ppm for four minutes, and in the next minute 622 ppm again. The table says that nobody was in the room. Air in a whole room cannot change so fast and back again. So the number belongs to the air close to the sensor, or to the sensor itself. Which of the two it was, the table does not say. We have left the four points in the picture, because a point that somebody takes away in silence is a worse mistake than a strange one.

Look at the end of the curves as well. On 5 February the first two hours lie nearly on a line, and later there is a slow tail. Is this the dead corner of @sec:tim-dead-corner? It could be. Or your value for outside is 20 ppm too low. Near the end you divide two small numbers, and then each of these mistakes looks like a discovery.
