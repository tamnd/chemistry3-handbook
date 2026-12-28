---
title: Twenty Tests and One Hit
---

Two groups are never equal to the last person, not even when a lot has made them and nobody gets anything. So a study needs a rule that says from which gap on we stop believing in luck. The usual rule is a $p$-value below 0.05 (@def:two-p-value). It sounds strict. This section shows what happens to it when somebody asks many questions.

## A rule with a hole {#sec:trl-five-percent}

Read the rule backwards. When nothing is going on, a gap that passes for real comes in 5 of 100 studies. This is what the 0.05 *means*. It is the share of false alarms that we accept in advance.

One false alarm in twenty is a fair price for one question. But who asks one question? A cohort that has asked its people about 100 foods and has counted 10 illnesses holds a thousand pairs. If food had no effect on anything, there would still be about fifty hits. Each of them has a small $p$, and each could be a headline.

## Twenty times nothing {#sec:trl-twenty-times}

How likely is at least one false hit?

::: law law:trl-many-tests (Many tests) {lean="none: the multiplication rule for independent events" evidence=lab:trl-twenty-foods}
Let $n$ tests be independent of each other, and let each of them give a false hit with the chance $\alpha$ when there is nothing to find. Then the chance of at least one false hit is
$$P = 1 - (1-\alpha)^n .$$ {#eq:trl-many}
:::

The reason is short. One test stays quiet with the chance $1-\alpha$. All $n$ stay quiet with the chance $(1-\alpha)^n$, because the chances of independent events multiply. "At least one hit" is all the rest.

::: example ex:trl-twenty-tests (Twenty foods and no effect)
*Question.* Twenty foods do nothing at all. Each is tested once, with the limit 0.05. How likely is at least one hit? How many hits come on the average?

*Plan.* Put $n = 20$ and $\alpha = 0.05$ into @eq:trl-many. For the average, multiply.

*Work.* $0.95^{20} = 0.36$, so $P = 1 - 0.36 = 0.64$. The average is $20 \times 0.05 = 1$.

*Check.* For $n = 1$ the formula gives 0.05, as it must. For $n = 100$ it gives 0.994, almost sure and never more than 1.

*What it means.* In about two of three such rounds somebody can write: "Study finds effect of food." The sum in the study is right. What is missing is the sentence "and nineteen others showed nothing".
:::

This answers the second question from the opening page: in about 64 of 100 rounds.

::: figure fig:trl-twenty {fig=e3-14-twenty-tests width=1 interactive=twenty-tests-again}
Twenty foods without any effect, tested once each. Each mark is the gap between two groups, in units of its uncertainty. The marks outside of the band look real. Drawn with a computer's random numbers. On the web page you choose how many foods are tested and draw again.
:::

::: figure fig:trl-false-hit {fig=e3-14-chance-of-a-false-hit width=1}
The chance of at least one false hit against the number of tests, for the limit 0.05. It passes one half at 14 tests.
:::

There are two honest ways out. One can name the *one* question before the study starts, in a public list, and answer that one. Or one can ask many and make the limit stricter, for instance 0.05 divided by the number of tests. For twenty tests this is 0.0025, and by @eq:trl-many the chance of any false hit is then again about 0.05.

## The whole cookbook {#sec:trl-cookbook}

How does this look in the real papers? In 2013 two researchers took a cookbook, opened recipes by chance and wrote down fifty common ingredients. Then they looked for studies on cancer and each of them. For 40 of the 50 they found some. They collected 264 single results. In 103 of these the ingredient went with more cancer, in 88 with less, and only 73 found nothing clear. Three of four of the effects had weak support by the numbers, or none. And when several studies on one ingredient were put together, the effect mostly became small [@schoenfeld2013].

So nearly each thing in the kitchen has been reported to cause cancer or to protect from it, and for many the reports go both ways. This does not say that no food matters. It says what the first report on a food is worth.

You can see why your newspaper changes its mind each Monday. It prints *first* reports. The larger, later and duller study that puts them together has no headline in it.

## One study is one study {#sec:trl-one-study}

What do careful people do with ten studies on one question? They draw them under each other. Each study is a line. The mark is its result, and the length of the line is its 95 percent range. Small studies have long lines and jump from left to right. Large ones have short lines and stand close together. At the bottom stands the common result. Such a drawing is called a *forest plot*, and @exr:trl-eight-studies has one.

The common result can still be wrong. If all ten are cohorts, they may all carry the same confounder, and then the line at the bottom is exact and false. And studies that found nothing often stay in a drawer. A pile of studies is as good as its worst habit.

There is one more hole. Sometimes a study is too small to see what it looks for. Then it finds nothing, and the newspaper writes "no effect". But "we found no gap" and "there is no gap" are two sentences. To see 5 of 100 against 5.9 of 100 in most of the attempts one needs about 10,000 people in each group (@exr:trl-how-many-people). A study with 200 cannot say anything about it, in either direction.

::: check chk:trl-many-tests
1. A firm tests one tea against 14 complaints, each with the limit 0.05. The tea does nothing. How likely is at least one hit?
2. A paper reports that chocolate goes with fewer colds in women above 50 who live in towns, $p = 0.04$. What would you ask first?
3. "A study with 30 people found no effect of the food. So the food has no effect." What is wrong?
:::

**If it were not there.** Take away the habit of asking twice. True gaps and lucky ones would be printed side by side, and nobody could tell which are which. What separates them is dull: somebody does the same thing again.
