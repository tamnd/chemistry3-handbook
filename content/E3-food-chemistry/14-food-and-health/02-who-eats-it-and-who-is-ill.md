---
title: Who Eats It, and Who Is Ill
---

With scurvy the answer came in six days. The illnesses that fill the newspapers today are slower. They come after thirty years, they come to some people and not to others, and no single food is missing. How do you ask a question that takes thirty years?

## Four ways to ask {#sec:trl-four-ways}

There are four kinds of answers in the news about food, and they are not worth the same.

- *Cells.* A substance is put on cells in a dish. This is quick, and one can see what happens inside. But a dish has no stomach and no liver, and the amount on the cells is often far more than any meal brings.
- *Animals.* Now there is a whole body, and one thing can be changed while the rest stays equal. But a mouse is no small person. You saw this in @sec:trl-what-vitamin-c-does: a mouse makes its own vitamin C.
- *People who are watched.* They eat what they like, and somebody counts who gets ill.
- *People who draw a lot.* The lot decides who gets what. Then somebody counts.

::: figure fig:trl-four-studies {fig=e3-14-four-kinds-of-studies width=1}
Four kinds of studies, with what each can show and what stays open. The amount of work goes up from left to right.
:::

A headline mostly leaves out which kind it was. "Substance in broccoli kills cancer cells" was a dish. So is vinegar on cells: it kills them too, and nobody makes a headline of it.

## Ask, wait, count {#sec:trl-ask-wait-count}

The third kind is the great workhorse of the science of food, and it has a name.

::: definition def:trl-cohort-study (Cohort study) {lean="none: a definition, with nothing to prove"}
A **cohort study** asks a large group of people how they live, waits for a named time, counts who gets ill, and then compares the people who lived in different ways. Nobody is told what to do.
:::

::: figure fig:trl-cohort {fig=e3-14-cohort width=1}
Ask, wait, count. The question comes first and the illness later, so the illness cannot have changed the answer. Drawn as an idea.
:::

It is strong in three ways. It looks at people and not at dishes. It can be large: hundreds of thousands of people have taken part in a single one. And the question comes *before* the illness. If you ask people who are ill already what they used to eat, they think harder about it than the healthy ones, and the two answers cannot be compared.

It is weak in two ways. The first one is the answer itself. How many times a month did you eat carrots in the last year? You see the trouble. The second weakness is deeper, and it needs a town.

## A town with coffee {#sec:trl-coffee-town}

We invent a town. A thousand of its people drink coffee, and a thousand do not. We wait some years and count. In the first group 55 people are ill, and in the second group 19. The coffee drinkers got ill nearly three times as often. The headline writes itself.

::: figure fig:trl-coffee {fig=e3-14-coffee-and-smoke width=1 interactive=slide-the-smokers}
An invented town. Left, all people together: coffee drinkers are ill about three times as often. Right, the same people in two groups, smokers and others: coffee makes no difference in either of them. On the web page you change how many of the coffee drinkers smoke, and what coffee does.
:::

Now somebody asks a second question: do you smoke? Among the coffee drinkers of this town 500 of the 1000 smoke. Among the others only 100 do.

::: example ex:trl-coffee (Coffee that does nothing)
*Question.* In the invented town 10 percent of the smokers and 1 percent of the others get ill, whether they drink coffee or not. How many are ill in each group, and how large does the harm of coffee *look*?

*Plan.* Count smokers and others one after the other, in each group. Then add.

*Work.* With coffee: $500 \times 0.10 + 500 \times 0.01 = 50 + 5 = 55$. Without coffee: $100 \times 0.10 + 900 \times 0.01 = 10 + 9 = 19$. The ratio is $55/19 = 2.9$.

*Check.* Among the smokers the shares are 50 of 500 and 10 of 100. Both are 10 percent, so the ratio is 1. Among the others they are 5 of 500 and 9 of 900. Both are 1 percent, and the ratio is 1 again.

*What it means.* No one was made ill by coffee. The number 2.9 is a true count and a wrong story. The coffee drinkers were not like the others, and the count said so.
:::

The thing that hides behind the pair has a name.

::: definition def:trl-confounder (Confounder) {lean="none: a definition, with nothing to prove"}
A **confounder** is a third thing that goes together with what people do, and that changes their risk by itself. It makes two things look tied that are not, or it hides a tie that is there.
:::

::: figure fig:trl-arrows {fig=e3-14-arrows-of-a-confounder width=1}
The confounder as arrows. Smoking goes together with coffee, and smoking causes the illness. So coffee and the illness appear together, and people draw the third arrow, which does not exist in our town.
:::

The cure is the one from the example. Do not compare the whole groups. Compare smokers with smokers, and the others with the others. People who do statistics say that they *adjust* for smoking. They have finer methods for many things at once, but the idea is this one: like with like.

## It happened with real coffee {#sec:trl-real-coffee}

This is not only a game with an invented town. In 2012 a study was published that had followed 229,119 men and 173,141 women in the United States, between 50 and 71 years old at the start. During the study 33,731 of the men and 18,784 of the women died. When only the age was taken into account, coffee drinkers died *more* often than people who drank none. But they also smoked more. After smoking and many other things were taken into account, the sign turned. Now the coffee drinkers had died a little *less* often [@freedman2012].

So does coffee make you live longer? The authors do not say so. They write that it cannot be decided from their data whether coffee is the cause, or only goes together with something else [@freedman2012]. That is not modesty. It is the exact truth about this kind of study.

## What nobody asked {#sec:trl-not-asked}

You can only take out what you have measured. In our town somebody had asked about smoking. Suppose that nobody had. Then the number 2.9 would stand in the paper, and nothing in the table would warn you.

And food is a hard case. People who eat much of one thing eat less of another. Those who eat many vegetables may also walk more, sleep more, earn more and see a doctor sooner. Each of these can be asked, roughly. What is measured roughly can be taken out only roughly, and a rest stays. If the effect that you look for is large, the rest does not matter. If it is small, the rest can be as large as the effect.

So how did anybody find out that smoking harms, without a lot? The ratio was large, it was found again and again in many countries, more cigarettes went with more illness, the risk went down in those who stopped, and the substances in the smoke did the same in animals. One cohort is a hint. A row of different kinds of studies that all point the same way is a case. For most questions about food the ratios are far smaller, so the case is harder to make.

::: figure fig:trl-check-third {fig=e3-14-check-find-the-third width=1}
Three pairs that go together. What hides behind each of them? For the check questions below. All three are invented.
:::

::: check chk:trl-cohorts
1. Look at @fig:trl-check-third. Name for each pair a third thing that could move both.
2. In the invented town, how many of the coffee drinkers would have to smoke, so that coffee looks harmless?
3. A study asks 500 people *with* an illness and 500 healthy ones what they ate ten years ago. Which weakness does it have that a cohort study does not have?
:::

**If it were not there.** Suppose that people chose their food with dice and not by habit, money and taste. Then the coffee drinkers would smoke as often as the others. No confounder could hide, and counting would be enough. Nobody lives like this. But a study can be built like this, and that is the next section.
