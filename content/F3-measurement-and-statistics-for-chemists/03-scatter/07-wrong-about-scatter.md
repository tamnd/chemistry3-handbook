---
title: Four ideas that lead you astray
---

Learning to compute $s$ is one thing, and learning what it is good for is another. In a study of first-year students of physics, most of them got better at taking and working out data during a laboratory course. Only about 20 percent showed the understanding that one needs to compare two sets of data [@volkwyn2008]. (We read the summary of this paper and not the whole of it.) The four ideas below stand between the two. In each box, answer the question before you read on.

::: misconception mis:sca-twice-the-same (Twice the same does not mean true)
You titrate and get 10.12, 10.17, 10.09 and 10.17 mL. The 10.17 came twice. Do you stop and write down 10.17?

The rod lets us test this rule. Read its results one after the other until a value has come twice, write this value down, and start again. The table is long enough for 23 rounds, with four or five results in each on the average. The values that came twice scatter by 0.0021 percent. The means of the same results scatter by 0.0014 (@fig:sca-twice-or-mean). The rule threw away all results that came once, and with them more than half of the work: $(0.0014/0.0021)^2 = 0.44$ is all that was left. Two equal results are chance, as @sec:sca-two-that-agree shows.
:::

::: figure fig:sca-twice-or-mean {fig=f3-03-twice-or-mean width=0.9}
Two rules for the same work. In each of 23 rounds the results of the rod were read until one value came twice. Top: this value. Bottom: the mean of all results of the round. The bars are the standard deviations. Data: [@youden1984, Table 6].
:::

::: misconception mis:sca-enough-repeats (More repeats do not make a result true)
A laboratory analyses a sample 1000 times, and $s/\sqrt{N}$ is tiny. Is the mean right?

It may be. The 1000 results do not say. They say that 1000 more, taken in the same way, would give nearly the same mean. If the standard solution is 1 percent too weak, the mean is off by 1 percent after ten results and after a thousand. The packages of coins show the same with real numbers: each mean of 250 coins is known well, and they do not agree (@sec:sca-eight-packages).
:::

::: misconception mis:sca-mean-is-enough (A mean without its scatter is half a result)
Brand A of a tablet has 500 mg of the active substance on the average, and so has brand B. Are they equally good?

You cannot tell. In A all tablets may have between 495 and 505 mg, and in B every second one may have 300 mg and the others 700. The mean says where the crowd stands. How wide it is needs a second number, and how well the mean is known needs the number of tablets (@sec:a-typical-distance and @sec:the-mean-of-many). @fig:sca-two-brands has ten tablets of each.
:::

::: figure fig:sca-two-brands {fig=f3-03-two-brands width=0.85}
Ten tablets of brand A and ten of brand B. The mean of both is 500 mg. The numbers are made up for this drawing.
:::

::: misconception mis:sca-small-sample (A small sample does not look like the whole)
Three readings have a standard deviation of only 0.6 thousandths of a percent. Is this a careful chemist?

Look at the ten groups of three at the start of @sec:how-well-do-you-know-s. Two of them have such a small $s$, and two have one of 4.5, and all ten come from the same chemist and the same rod. We expect a few readings to be a small copy of the whole crowd, with the same middle and the same width. They are not. With three readings the $s$ comes out below half of the true value more than one time in five.
:::
