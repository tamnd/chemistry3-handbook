---
title: A page of counts
---

**A lab on paper.** You need a pencil and a pocket calculator with a key for powers.

## The question {#sec:tfp-counts-question}

A notebook has six counts of radioactivity on one page, and they were taken on different days. Read without care, the page says that nearly all of the DNA is lost. Is it? I expect that ______ percent of the phosphorus came off the cells.

::: lab lab:tfp-two-labels (A page of counts) {kind=data data=B3/two-labels}

**These counts are invented.** They follow the two shares that the abstract of 1952 gives, with the decay of the labels and the scatter of a counter. We have not read the tables of the paper.

Phages with one of the two labels sat on the cells, and a blender pulled off what it could. "All" is the count of everything on day 0. The water and the cells were counted later, since the counter was busy.

| Label | Glass | Day | Counts in a minute |
| ----- | ----- | ---: | ---: |
| ³⁵S | all | 0 | 39,960 |
| ³⁵S | water | 28 | 23,880 |
| ³⁵S | cells | 42 | 7150 |
| ³²P | all | 0 | 39,990 |
| ³²P | water | 28 | 1520 |
| ³²P | cells | 42 | 4530 |

The half-lives are 87.37 days for ³⁵S and 14.27 days for ³²P.

**Your work.**

1. **The naive sum.** Add water and cells for the phosphorus, without any correction. Which part of "all" seems to be missing?
2. **The factors.** Compute $2^{t/T}$ for each label after 28 and after 42 days. These are the four factors that bring a count back to day 0.
3. **Back to day 0.** Correct the four late counts.
4. **Do the books close?** Add water and cells again for each label, and compare with "all".
5. **The shares.** Which part of each label came off the cells?
6. **The scatter.** A count of $N$ has a scatter of about $\sqrt{N}$. What is this for 1520 counts, in percent? Which of the six counts is the least sure?
:::

## Compare {#sec:tfp-counts-compare}

::: figure fig:tfp-data-label-table {fig=b3-01-data-label-table width=1}
The six counts. The pale part of each bar is what decay has taken, and the bars with it are the counts of day 0.
:::

*Step 1.* 6050 of 39,990 are found, and 85 percent seem to be missing.

*Step 2.* For sulfur 1.249 and 1.395. For phosphorus 3.897 and 7.692.

*Step 3.* Sulfur: 29,820 in the water and 9980 with the cells. Phosphorus: 5920 in the water and 34,840 with the cells.

*Step 4.* Sulfur: 39,800 against 39,960. Phosphorus: 40,760 against 39,990. Both agree to 2 percent. The books close, and nothing was lost.

*Step 5.* For sulfur 75 percent, and for phosphorus 15 percent. These are the two numbers of the abstract, so the page was made from them, and you have found them again.

*Step 6.* $\sqrt{1520} = 39$, or 2.6 percent. This is the least sure of the six counts.

One factor of 7.7 stands between "the DNA is gone" and "the DNA is in the cells". No atom of DNA had left the glass.

## What these numbers cannot do {#sec:tfp-counts-limits}

They cannot tell you anything new about a phage, because we made them. They train one step: *no label is compared before it is brought back to one day.* A real page would also have the counts of an empty glass, for each counter hears something from the room. And real books close less well.
