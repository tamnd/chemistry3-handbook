---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. All foods, people and studies in these problems are invented, unless a source stands beside them. All of this happens on paper, and nobody eats anything for it.

## First steps

::: exercise exr:trl-pickled-plums {level=1 kind=computation}
A cohort of 1900 people is followed for ten years. Of the 400 who eat pickled plums each day 24 get a certain illness. Of the 1500 who never eat them 45 get it.

- *(a)* Compute the risk in each group, in people of 100.
- *(b)* What is the relative risk, and what is the absolute difference?
- *(c)* Among how many plum eaters is one more ill person?
- *(d)* Which word must not stand in your sentence about plums and the illness?
:::

::: exercise exr:trl-which-kind {level=1 kind=context}
Which kind of study is it: cells, animals, a cohort, or a trial with lots? Say for each what it can show about people.

- *(a)* "Extract of green tea halves the growth of tumour cells."
- *(b)* "Nurses who eat nuts have fewer heart attacks. 80,000 of them were followed for 14 years."
- *(c)* "A coin decided whether the 60 students got the drink with caffeine or the one without."
- *(d)* "Mice that were fed with cinnamon ran longer in the wheel."
:::

::: exercise exr:trl-forty-tests {level=1 kind=computation}
A group tests 40 spices against one illness, each with the limit 0.05. No spice does anything.

- *(a)* How many false hits come on the average?
- *(b)* How likely is at least one?
- *(c)* The group makes the limit stricter, $0.05/40$. How likely is a false hit now?
:::

::: exercise exr:trl-iron-is-none {level=1 kind=context views=true}
The body needs iron in small amounts, and it cannot make it. Vitamin C is needed in small amounts, too. Why does iron stand in the list of the minerals and not in the list of the vitamins? Tell it from three sides. What does a person notice who lacks one of them for long? What are the two particles, and what can happen to each of them in a hot pot? How do we write them, and what does the way of writing show at once?
:::

## Two ideas at once

::: exercise exr:trl-two-illnesses {level=2 kind=computation views=true}
A pill lowers two risks by the same ratio, $RR = 0.80$, in ten years. Without the pill illness A comes to 10 of 100 people, and illness B to 2 of 10,000.

- *(a)* How many of 10,000 people get each illness with the pill?
- *(b)* How many people must take the pill for ten years, so that one is spared A? And B?
- *(c)* Tell the result for B in three ways: in the words of an advertisement, in a picture of people, and with a formula. Which of the three would you show to somebody who has to decide?
:::

::: exercise exr:trl-hidden-by-age {level=2 kind=data}
In @fig:trl-problem-study a food seems to protect. The list of the study also has the age of the people.

| | People | ill |
| ------------------------ | -----------: | -----------: |
| eat the food, under 60 | 900 | 18 |
| eat the food, over 60 | 100 | 20 |
| do not eat it, under 60 | 200 | 2 |
| do not eat it, over 60 | 800 | 80 |

- *(a)* Compute the relative risk for all people together.
- *(b)* Compute it for the young and for the old.
- *(c)* How can the whole say the opposite of both parts?
- *(d)* What would a lot have done here?
:::

::: figure fig:trl-problem-study {fig=e3-14-problem-invented-study width=1}
For @exr:trl-hidden-by-age. The study as the newspaper prints it: 1000 people who eat the food and 1000 who do not. One thing is left out. Invented.
:::

::: exercise exr:trl-half-got-nothing {level=2 kind=context}
In a trial with a pill, half of the people got a pill with nothing in it. After a year 30 of 100 in the group with the real pill feel better, and 28 of 100 in the other group.

- *(a)* A reporter writes: "The pill helped 30 of 100 people." What did she leave out?
- *(b)* Why did 28 people feel better? Give two reasons.
- *(c)* A reader finds it cruel that half of the people got nothing. When is he right, and when is he wrong?
- *(d)* The same trial is planned for a soup. What is harder?
:::

::: exercise exr:trl-eight-studies {level=2 kind=data}
Eight studies asked the same question about one food and one illness. @fig:trl-problem-forest shows them.

- *(a)* Which study would have made a headline by itself, and what would it say?
- *(b)* Which two studies have the most people? How do you see it?
- *(c)* What does the line at the bottom say? Does it show that the food does nothing?
- *(d)* Suppose that no food has any effect. How likely is it that at least one of eight studies has a range that does not touch 1?
:::

::: figure fig:trl-problem-forest {fig=e3-14-problem-forest width=1}
For @exr:trl-eight-studies. Eight invented studies, one line each: the mark is the relative risk, and the length of the line is the 95 percent range. The scale has equal steps for equal factors. At the bottom all of them together.
:::

::: exercise exr:trl-what-changed {level=2 kind=context}
Before the trial of @sec:trl-beta-carotene many people thought that beta-carotene protects from cancer. Go through these four sentences. Which of them did the trial change, and which did it leave as they were?

- *(a)* "People whose food has much beta-carotene get less cancer."
- *(b)* "Beta-carotene is the reason for it."
- *(c)* "Beta-carotene reacts with radicals in a glass."
- *(d)* "A pill with it cannot do harm, because it comes from carrots."
:::

::: exercise exr:trl-a-chemist-proved {level=2 kind=context}
**Check a sentence.** An advertisement that we made up says: "A chemist proved that our berry juice is healthy. It has 40 times as many antioxidants as apple juice."

- *(a)* Which part of this can a chemist measure? What would she have to say about the 40, so that it is a complete result?
- *(b)* Which steps are missing between the 40 and the word *healthy*?
- *(c)* Write a sentence for the bottle that is true.
:::

## A long evening

::: exercise exr:trl-derive-the-hit {level=3 kind=derivation views=true}
- *(a)* Derive @eq:trl-many for two tests with a table of four fields: hit or no hit in the first test, hit or no hit in the second one. Then go from two to $n$.
- *(b)* Show that for a small $n\alpha$ the chance is nearly $n\alpha$, and that it is never more than $n\alpha$.
- *(c)* Which limit $\alpha_1$ must each test have, so that the chance of any false hit in $n$ tests is 0.05? Compare with $0.05/n$ for $n = 20$.
- *(d)* A cohort tests the same people for "apples", "fruit" and "vitamin C". Why does @eq:trl-many give too much here?
- *(e)* Tell the result of (a) from three sides: what a newspaper reader sees in a year, what happens in the single studies, and what the formula says.
:::

::: exercise exr:trl-how-many-people {level=3 kind=estimation}
A study with two equal groups shall find a true gap between the risks $p_1$ and $p_2$ in 8 of 10 attempts, with the usual limit 0.05. A formula of statistics gives the number of people in each group:

$$n = \qty{7.84}{}\,\frac{p_1(1-p_1) + p_2(1-p_2)}{(p_1-p_2)^2}.$$

- *(a)* Compute $n$ for 5 against 10 of 100, and for 5 against 5.9 of 100.
- *(b)* Compute it for a rare illness, 5 against 5.9 of 10,000.
- *(c)* The gap becomes half as large, and the risks stay nearly the same. What happens to $n$? Show it in @fig:trl-problem-people.
- *(d)* A cohort loses a part of its people each year, and most of the others stay healthy. Estimate what it means for (b), if you have to find, ask and follow all of these people for ten years. Why are there so few good studies on rare illnesses?
:::

::: figure fig:trl-problem-people {fig=e3-14-problem-how-many-people width=1}
For @exr:trl-how-many-people. How many people each group needs against the size of the gap, when 5 of 100 get ill without the food. Both scales go in powers of ten. Computed.
:::

::: exercise exr:trl-who-paid {level=3 kind=context}
A maker of a yoghurt pays a university for a trial. A lot is drawn, 300 people take part, and the trial finds that the yoghurt helps against bloating.

- *(a)* Name three things that you can check in the paper, and for each one the answer that would calm you.
- *(b)* Somebody says: "The maker paid, so it is false." What is wrong with this?
- *(c)* Somebody else says: "A lot was drawn, so who paid does not matter." What is wrong with that?
- *(d)* In the review of the studies on drinks [@lesser2007] no paid trial had a bad result. Think of two explanations. One of them must do without any dishonest person.
:::

::: exercise exr:trl-nova {level=3 kind=context}
A city wants to take "ultra-processed food", by the groups of Nova, out of its schools. You are asked for one page.

- *(a)* Find two arguments for the use of this class and two against it. Take them from @sec:trl-two-weeks and @sec:trl-nova.
- *(b)* A bread from a factory, with an emulsifier, lands in the last group. The same bread without it lands one group lower. What does a chemist say to this?
- *(c)* Which of your four arguments could a study decide, and which not?
- *(d)* Write the last sentence of the page. It must not say what the city should do.
:::

::: exercise exr:trl-twelve-recipes {level=3 kind=data}
A firm wants a cheaper recipe for its lemonade and hopes that nobody notices. It tries twelve recipes. For each one 40 people get three cups, two alike and one with the new recipe, and look for the odd one, as in @lab:nos-odd-one-out. The firm says "people notice it" from 19 right answers on. Luck brings 19 or more with a chance of 0.044. @fig:trl-problem-cups shows the twelve results.

- *(a)* How many right answers does luck give on the average, if nobody notices anything?
- *(b)* Which recipe passes the limit? How likely is it that at least one of twelve does so by luck?
- *(c)* What should the firm do with this recipe before it says anything?
- *(d)* The firm writes: "Eleven recipes cannot be told from the old one." Which mistake from @sec:trl-one-study is this? With 40 people the test finds a recipe that 30 of 100 people notice in only 82 of 100 attempts (@exr:nos-how-many-tasters).
:::

::: figure fig:trl-problem-cups {fig=e3-14-problem-three-cups width=1}
For @exr:trl-twelve-recipes. The right answers of 40 people for each of twelve recipes. The line is the limit of the firm, and the band shows where two of three results of pure luck fall. Invented.
:::
