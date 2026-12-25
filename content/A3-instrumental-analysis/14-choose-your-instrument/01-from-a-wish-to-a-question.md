---
title: From a Wish to a Question
---

## Five numbers before a machine {#sec:pik-five-numbers}

"Is this tea good?" That is a wish. No instrument can answer it, because no instrument knows what the person means by good.

Ask back. Good for what? The person says: "I want to know if one cup has more caffeine than my morning coffee." This is better. Now you know the substance, and you know that a *comparison* will be made. If the coffee has twice as much, an answer with an error of a fifth would show it.

Go on until you have five answers, and try to give each of them a number:

1. **What?** Which substance or element, and in which sample?
2. **How much** do you expect, about? A percent, a thousandth, a millionth?
3. **How sure** must the answer be? Which error may it have?
4. **How many** samples will come, today and next month?
5. **How soon**, and for how much money?

::: figure fig:pik-wish-and-question {fig=a3-14-wish-and-question width=1}
A wish goes in on the left, and five numbers come out on the right. None of them is the name of a machine.
:::

The third answer is the one that people forget. It is also the one that decides most. If the tea may be wrong by a quarter, a cheap way will do. If it may be wrong by one percent, you need many cups, good standards and a long day.

How do you find the error that is allowed? Do not ask "how good can it be?" Ask "what will somebody *do* with the number?" If the answer 20 and the answer 25 lead to the same act, then an error of 5 does no harm. @sec:vad-question-to-number did this with a border that must not be crossed. There the rule was: the error may be a third of the distance to the border (@eq:vad-third).

::: figure fig:pik-five-numbers {fig=a3-14-five-numbers width=1}
The five answers for the three people at the counter. The numbers in the third row were found by asking what will be done with the result.
:::

## One tea, two questions {#sec:pik-one-tea-two-questions}

Here is a trap. The person says: "I want to know how much caffeine is in the tea." What is *the tea*?

It can be the liquid in this one cup. Then you take a little of it and measure, and the work is done. It can also be "a cup of this tea, as I make it each morning". That is another question. The cup of tomorrow will not be the same: another spoon of leaves, a minute more, water that is a little hotter.

In a study of 2025 the same green tea was made twice in the same way. The two amounts of caffeine scattered by 12.7 percent of their mean [@ayakdas2025]. An excellent instrument finds the caffeine in one cup to a few percent. It does not help here at all, because the *cups* differ. To answer the second question you must make more cups.

How many? Let one cup scatter by 12.7 percent, and let all the work of the instrument have an error of 3 percent (a model). The mean of $n$ cups has the error

$$ u = \sqrt{\frac{12.7^2}{n} + 3^2}\ \text{percent}. $$ {#eq:pik-cups}

One cup gives 13 percent, two cups give 9.5, four give 7.0 and nine give 5.2. If ± 10 percent is good enough, two cups will do. This number comes from *one* pair of cups, so it is itself a rough guide.

Look at what happened. The first question needs one cup and one run. The second needs at least two cups. The machine is the same in both. The words of the question changed the plan, and nobody would have seen it by looking at the machine.

::: law law:pik-rule (What comes first) {lean="none: a rule of the craft, not a statement of mathematics"}
When you choose an instrument, look at three things before you look at its limit of detection: the error that the answer may have, the matrix of the sample, and the number of samples. The limit counts only if the amount that you expect is close to it.
:::

"Close" means less than about ten times the limit. Near the limit the noise of the blank is a large part of the reading. Far above it the noise is nothing. @sec:det-low-enough told this story for iron in tap water.

::: check chk:pik-better-question
Look at @fig:pik-check-better-question.

1. Which of the three questions can be measured as it stands?
2. What is missing in each of the other two?
3. Your friend wants to know "the iron in the river". Ask two questions back.
:::

::: figure fig:pik-check-better-question {fig=a3-14-check-better-question width=1}
For @chk:pik-better-question. Three people ask about water.
:::
