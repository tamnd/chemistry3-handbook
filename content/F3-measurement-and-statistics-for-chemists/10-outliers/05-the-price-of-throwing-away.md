---
title: The price of throwing away
---

Three titres: 24.31, 24.12 and 24.14 mL. Two agree to 0.02 mL, and the first lies 0.18 mL away from them. "The first one was a mistake", says the student, and he reports 24.13. Most of us have done this. The far one looks wrong because the other two look right. But do they look right, or do they only look alike?

## Count it with a die {#sec:odd-count-it}

We can find out without a laboratory, because we can make readings whose true value we know. Throw a die. A one or a two means that the reading is 1 too low, three or four that it is right, and five or six that it is 1 too high. So each reading is $-1$, 0 or $+1$, with equal chances, and the truth is 0.

Three throws make one set. There are $3 \times 3 \times 3 = 27$ different sets, all equally likely, and @fig:odd-coins-best-two has them all. For each we compute two answers, the mean of all three and the mean of the two that lie closest.

::: figure fig:odd-coins-best-two {fig=f3-10-coins-best-two width=1}
All 27 sets of three readings that can be $-1$, 0 or $+1$. Above: the mean of all three. Below: the mean of the two that lie closest together. Each dot is one set, and the truth is at 0. In the six sets with $-1$, 0 and 1 both gaps are equal, and either choice lies half a step from the truth. Here half of these sets take the lower pair and half the upper one.
:::

::: example ex:odd-best-two (All three, or the best two)
Which of the two answers lies closer to the truth?

**All three.** One reading has the mean square $\frac{1}{3}(1 + 0 + 1) = \frac{2}{3}$. The mean of three has a third of this, $\frac{2}{9} = 0.22$.

**The best two.** Count the 27 sets. In 3 of them all are equal: the answer is $-1$, 0 or 1, and the squares add to 2. In 18 sets two are equal and one is different. The equal pair is the answer, and it is $-1$ in 6 of them, 0 in 6 and 1 in 6. That adds 12. The last 6 sets have $-1$, 0 and 1, the answer is half a step off, and the squares add to $6 \times \frac{1}{4} = 1.5$. Together that is 15.5, and the mean square is $15.5/27 = 0.57$.

**Compare the roots.** One reading: $\sqrt{0.667} = 0.82$. The mean of all three: $\sqrt{0.222} = 0.47$. The best two: $\sqrt{0.574} = 0.76$. So the "best two" are nearly as bad as one single reading.
:::

What went wrong? Look at the set 1, 1, $-1$. The pair says 1, and the odd one out says $-1$. The pair agrees, and both are wrong in the same direction. The third reading would have pulled the answer back, and it was sent away.

## The same with a bell {#sec:odd-best-of-bell}

The scatter of a method looks more like a bell than like a die. So we let a computer draw a million sets of three from a bell with the scatter 1. The mean of all three scatters by 0.58, as it must, $1/\sqrt{3}$. The mean of the closest two scatters by 0.80. Even two readings that are taken blindly, for example always the first two, do better, with $1/\sqrt{2} = 0.71$. In @fig:odd-price the three stand side by side.

::: figure fig:odd-price {fig=f3-10-price width=0.8}
How far the answer scatters around the truth, if one reading scatters by 1. The best two are worse than any two.
:::

Why are the closest two worse than a blind pair? To choose the pair, you look at the third reading and use it against itself. If two are high by chance and one is low, you keep the high ones. In 78 of 100 sets the truth lies on that side of the pair where the reading stands that you threw away. @fig:odd-best-two-of-three has twenty sets to look at.

::: figure fig:odd-best-two-of-three {fig=f3-10-best-two-of-three width=1 interactive=best-two-of-three}
Twenty simulated sets of three readings, with the truth in the middle. The open ring is the reading that would be struck out. The bar marks the mean of the closest two and the small triangle the mean of all three.
:::

The loss is not the worst part. The pair also looks good. Compute $s$ from the two that you kept, in many sets, and take the root of the mean of $s^2$. You get 0.42 where the truth is 1 (@fig:odd-looks-better). In the same way the uncertainty of the mean comes out as $0.42/\sqrt{2} = 0.29$, and the answer scatters by 0.80. So you report a value that is worse than it could be, with an uncertainty that is much too small, and nobody can see it from your report.

::: figure fig:odd-looks-better {fig=f3-10-looks-better width=1}
What the report says and what is true, for the two closest of three readings. The scatter of one reading is 1.
:::

Julius Lieblein worked all this out in 1952 at the National Bureau of Standards. William Youden, whom you know from the magnesium rod, had drawn his attention to it. His numbers for the bell are 0.80 for the closest two, 0.58 for all three, and 0.71 for a true pair [@lieblein1952, Table 1b]. He also thinks of schools. If the grade depends on how well two results agree, a student may be tempted to make a third analysis in silence, to report the best two and "omit to mention the remaining one" [@lieblein1952, page 255].

## And if one was a real mistake? {#sec:odd-if-it-was-wrong}

So far all readings were honest. In a real laboratory a flask is sometimes filled wrongly. Does the pair win then?

Suppose that in one run out of 20 something goes wrong and shifts the reading by five times the scatter, up or down. We let the computer draw such sets too:

| answer from three readings | all honest | 1 run in 20 goes wrong |
| --- | --- | --- |
| mean of all three | 0.58 | 0.87 |
| mean of the closest two | 0.80 | 0.88 |
| the median | 0.67 | 0.77 |

The mean of all three gets much worse, as you expect, and it is now as bad as the closest two. With larger mishaps the closest two do better than the mean. But look at the last line. The median is not the best when all is well, and it is the best of the three when things go wrong now and then. It needs no decision from you. If you distrust one of three readings and have no time for a fourth, report the middle one, and say so (@fig:odd-three-answers).

::: figure fig:odd-three-answers {fig=f3-10-three-answers width=0.9}
Three answers from three readings, simulated, and how far they scatter around the truth. Left: all readings are honest. Right: 1 run in 20 is off by five times the scatter. Low is good.
:::

Better than all this is a fourth reading and a fifth one. Two rules keep them honest. Decide how many before you look, and use them all.

::: pitfall pit:odd-until-two-agree (Until two agree)
"Titrate until two results agree within 0.1 mL, and report their mean." Many of us have learned it so. If one titre scatters by 0.1 mL, then this rule stops after 2.6 titres on the average, and its answer scatters by 0.078 mL. The mean of all titres that you made on the way scatters by 0.064 mL. The rule is good for finding out that you work badly. As a rule for the result, it throws away readings that you have already paid for.
:::

::: check chk:the-price-of-throwing-away
1. A set from the die is $-1$, 1, 1. Give both answers. Which is closer to the truth?
2. Is there a set from the die for which the best two are better than all three? Find one.
3. A student always leaves out the last of three titres, without looking at it. Is that better or worse than leaving out the odd one?
4. In a report you read: "Two concordant titres, 24.12 and 24.14 mL." What do you ask?
:::

Suppose now that you have done everything right. You looked for a cause, you tested, and you know the price. A decision is still a decision, and the reader of your report has a right to see it.
