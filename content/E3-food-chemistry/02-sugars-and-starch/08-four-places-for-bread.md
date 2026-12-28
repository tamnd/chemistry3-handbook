---
title: Four Places
---

**Not yet tested by a person.** The numbers were measured by the authors of the study. An AI agent took them from the open paper, and a program compares them with the page. No reader has done this lab for us yet.

## The question {#sec:sta-data-lab}

In 2021 a group in Germany asked what a household should do with its bread. They took two breads, kept them in four ways for ten days, and measured the water and the firmness [@alpers2021]. *Which of the two decides how fast a bread gets firm: the water that it loses, or the temperature?*

::: lab lab:sta-staling-numbers (Dry or cold?) {kind=data data=staling}

You need a pencil and graph paper. The work takes about 40 minutes.

| Where | °C | Water lost, wheat | Firmer by, wheat | Water lost, sourdough | Firmer by, sourdough |
| ------------- | ---: | -----: | -------: | -------: | -------: |
| room, paper bag | 21.3 | 10.3 | 0.51 ± 0.07 | 13.5 | 1.30 ± 0.14 |
| room, bread box | 22.0 | 7.0 | 0.27 ± 0.07 | 8.9 | 1.27 ± 0.12 |
| room, plastic bag | 21.9 | 3.5 | 0.29 ± 0.03 | 5.7 | 0.92 ± 0.05 |
| fridge, plastic bag | 8.2 | 3.1 | 0.41 ± 0.08 | 5.5 | 1.38 ± 0.16 |

Table: Water lost in ten days in g for each 100 g of bread, and firming rate in newton per day. Each number is the mean of three. The ± is one standard deviation. The bags were opened once a day for a slice.

1. **Guess.** Cover the columns with the rates. In which place does the wheat bread get firm fastest?
2. **Water only.** Compare the three rows with the *room*. Here the temperature is the same, and only the water differs. Does more loss go with a higher rate?
3. **Temperature only.** Compare the last two rows. Which quantity is nearly the same in both? Compute the quotient of the rates for each bread.
4. **Is it a real difference?** The doubt of a difference is $\sqrt{s_1^2 + s_2^2}$. By how many such doubts do the two rates differ, for each bread?
5. **Decide.** Write one sentence that a friend could use at home, and one sentence on what the data do not tell.

:::

::: figure fig:sta-data-places {fig=e3-02-data-four-places width=1}
The eight rates as bars, with one standard deviation up and down. The two scales are different. Data: Alpers and others 2021 [@alpers2021], CC BY 4.0. We drew the figure from the table of the paper.
:::

## What came out for us

*Water only.* For the wheat bread the paper bag is the worst and the driest. Between box and plastic bag there is no difference that counts, 0.27 and 0.29, though the box lost twice as much water. For the sourdough bread the plastic bag is the best of the three rows. So drying does make bread firmer, and it is not the only cause.

*Temperature only.* The loss of water is nearly the same in both plastic bags, 3.5 and 3.1, or 5.7 and 5.5. The rates are not. The quotients are $0.41/0.29 = 1.41$ and $1.38/0.92 = 1.50$. The bread in the fridge got firm 40 to 50 percent faster, with the same water in it.

*The doubt.* For wheat it is $\sqrt{0.03^2 + 0.08^2} = 0.085$, and the difference 0.12 is 1.4 times this. As the only sign, that is weak. For sourdough it is $\sqrt{0.05^2 + 0.16^2} = 0.17$, and the difference 0.46 is 2.7 times this. Two breads that point the same way are more than one. But three loaves for each number are few.

**What the data say.** In a closed bag, bread gets firm faster at 8 °C than at 22 °C. Water cannot be the reason. This is the right side of the hill in @fig:sta-seed.

**What the data do not say.** There is no freezer in the study, so nothing here shows the left side of the hill. For this we have only the reports in the review: at −18 °C the order in the starch hardly grew after the third day [@loncaric2026]. The fridge was also a little warm. At 4 °C the difference could be larger.

**A trap.** The rate is the slope of a straight line through ten days. For the bread box and wheat the line is a poor one: it explains 61 percent of the spread. The authors say that this bread left the line after day five. So a single number, 0.27, hides a curve.

**Change one thing.** Mould decides, too. In this study the wheat bread in the closed bag at room temperature was among the softest, and it was also the first with visible mould, from day 4 or 5 on. In the fridge no mould was found in ten days [@alpers2021]. Which place would you choose for a family that eats a loaf in two days, and which for a person who needs ten?
