---
title: Four sentences that sound right
---

You will hear each of these sentences from people who know their work. Each one is close to something true, so it is worth finding the point where it goes wrong. Give your own answer to the question in a box before you read on.

::: misconception mis:rep-overlap ("The ranges overlap, so there is no difference")
One laboratory reports 11.0 ± 1.0 and another one 12.6 ± 1.0, both with ranges for 95 in 100. The first range ends at 12.0 and the second begins at 11.6. May the two samples be the same?

Hardly. The difference is 1.6, and its own range is not 2.0 wide to each side but $\sqrt{1.0^2 + 1.0^2} = 1.4$. So it goes from 0.2 to 3.0 and does not hold zero. For the ranges to miss each other, both errors would have to be large at the same time and against each other. That is rarer than one large error, and this is what the sum of the squares knows (@der:rep-overlap).

Two ranges of the same length can overlap by $2 - \sqrt{2} = 0.59$ of one arm before the difference stops being clear. For ten readings or more, the rules for error bars that we met in @sec:rep-bars put it at half an arm [@cumming2007, Figure 6]. The sentence has one true half: if ranges for 95 in 100 do *not* overlap, the difference is clear. With bars of one standard uncertainty not even that is so.
:::

::: misconception mis:rep-chance-of-this-one ("The true value lies in this range with a chance of 95 percent")
A blank of pure water is tested for iron. The result is −0.7 mg/L, and the range for 95 in 100 goes from −1.3 to −0.1 mg/L. With which chance does the true content lie in it?

With none. The water cannot have less than no iron. And still nobody made a mistake. Such a range comes out for pure water in 2 or 3 of 100 cases, and the recipe has promised no more than that (@sec:rep-what-95-promises). It misses in 5 of 100 cases, and here you can see that this is one of them (@fig:rep-impossible-range). Usually you cannot see it. The 95 tells how good the recipe is, and not how good your range has turned out.

The mistake is not one of beginners. In a study, 118 researchers in psychology were told that the range for a mean goes from 0.1 to 0.4. Of six sentences about it, all false, one said that the true mean lies between 0.1 and 0.4 with a probability of 95 percent. 59 percent of the researchers ticked it as true, and so did 58 percent of 442 students in their first year [@hoekstra2014, Table 1].

What may you say? "We computed this range in a way that holds the true value in 95 of 100 cases." If you know something beyond the readings, such as that a content is never negative, then use it. There are methods that put such knowledge into the computation, and they may speak of a chance. But they need more than the readings.
:::

::: figure fig:rep-impossible-range {fig=f3-07-impossible-range width=0.85}
Three chemists test the same pure water with the same recipe. The first range holds the true value, zero. The second misses it from above. The third lies where no iron content can be. The numbers are made up.
:::

::: misconception mis:rep-next-reading ("95 percent of the readings lie in the range")
The hundred results of Youden's rod have the mean 0.0678 percent. The range for 95 in 100 goes from 0.0672 to 0.0684 percent. How many of the hundred results lie in it?

Only 15. The range belongs to the *mean*, and the mean of a hundred is known ten times better than one result. If you analyse the rod a thousand times more, the range becomes narrower still, and even fewer results fall into it. They do not move together because you know their middle better.

A range for single results needs $s$ and not $s/\sqrt{N}$. By the way of @sec:rep-what-95-promises it goes here from 0.0617 to 0.0738 percent, and 97 of the 100 results lie in it (@fig:rep-two-ranges). Ask yourself what your reader will do with the number. Somebody who buys the whole rod needs the first range. The second is for a person who will cut off one small piece.
:::

::: figure fig:rep-two-ranges {fig=f3-07-two-ranges width=0.85}
The hundred results of the rod, one dot for each, and two ranges for 95 in 100. The narrow one is for the mean, and the wide one is for one more result. Data: [@youden1984, Table 6].
:::

::: misconception mis:rep-calculator-digits ("The calculator gives eight digits, so they are the result")
Vinegar A of @fig:rep-good-table needed 20.87 mL of sodium hydroxide solution with 0.1000 mol/L for 2.00 mL of vinegar. The calculator says 62.662175 g/L. Which of the eight digits come from the vinegar?

There is a test that needs no theory at all. Change one input by one in its last digit, compute again, and see which digits stay. With 20.88 mL you get 62.6922. With 0.1001 mol/L it is 62.7248, and with 2.01 mL for the pipette it is 62.3504. @fig:rep-shake-the-inputs has the four results below each other. Only the 62 stays every time. The next digit already depends on whether the last drop came out of the pipette.

So the calculator has divided well, and its digits are the digits of a division. Where a result ends is the subject of @sec:rep-where-the-value-ends, and a calculator has never read it. The shaking also tells which input decides. In our case it is the pipette, and a better burette would have been a waste of money. It does not replace a real uncertainty, because an input can be wrong by less or by more than one in its last digit. The standard uncertainty in the table is 0.33 g/L, and the pipette has most of it.
:::

::: figure fig:rep-shake-the-inputs {fig=f3-07-shake-the-inputs width=0.85}
The same computation five times. In each line below the first, one input has been changed by one in its last digit. The digits that agree with the first line, up to the first difference, are dark.
:::
