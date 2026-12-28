---
title: Draw a Lot
---

A confounder is in the group before you start. The people who choose the coffee bring their cigarettes with them. So take the choice away from them. Take it away from the doctor too, and from yourself. Give it to a coin.

## What a lot does {#sec:trl-what-a-lot-does}

::: definition def:trl-randomised-trial (Randomised trial) {lean="none: a definition, with nothing to prove"}
In a **randomised trial** a lot decides which people get the thing that is tested and which people get something else to compare. After a time that was fixed before, the same thing is counted in both groups.
:::

Look at what the lot does to the smokers. It does not know who smokes. So about half of the smokers land in each group. The same is true of the early risers, of those with a bad heart, of those who fibbed in the interview, and, this is the great thing, of everything that nobody has thought of. A table can take out only what was asked. A lot spreads out all of it.

::: figure fig:trl-lots {fig=e3-14-draw-a-lot width=1 interactive=lots-for-two-groups}
Forty people, twelve of them smokers (dark). Lots put them into two groups of twenty. Drawn with a computer's random numbers. On the web page you choose how large the groups are and draw again.
:::

"About half" is the weak word. With small groups the lot can go wrong. Take a crowd in which 30 of 100 smoke, and draw two groups of ten. The shares of smokers in the two groups then differ by 20 percentage points as a rule. With two groups of 100 it is 6.5 points, and with 1000 it is 2. The gap goes down with the square root of the number, as with every mean (@def:tru-trueness has the other kind of error, the one that more people do not cure).

$$\text{typical gap} = \sqrt{\frac{2\,p\,(1-p)}{n}}$$ {#eq:trl-gap}

Here $p$ is the share in the crowd and $n$ the number of people in each group. For $p = 0.30$ and $n = 100$ it is $\sqrt{0.42/100} = 0.065$. Now you see the first hole in Lind's trial. His groups had two men each.

## The pill with nothing in it {#sec:trl-placebo}

The second hole was that everybody knew. People who know that they got the new thing feel better, eat better and tell the doctor so. The doctor who knows it looks more kindly at them. Nobody has to cheat for this.

So the other group gets something that looks the same and has no effect, a *placebo*. For a pill this is easy. And neither the people nor those who examine them know who has what until the end. This is called *double blind*. For food it is hard. You cannot give people a cabbage that looks, smells and chews like a cabbage and is none. So trials with food mostly lack this part, and you should know it when you read one.

Is it fair to give a pill with nothing in it to half of the people? It is fair as long as nobody knows whether the real one helps. When it is known, it is no longer fair, and the trial must stop.

## A pill that did harm {#sec:trl-beta-carotene}

In 1981 four researchers looked at what was known about cancer and food. The more beta-carotene there was in the food of people, the less cancer they had. The authors wrote down several ways in which the orange pigment could protect. And they said what was missing: controlled trials [@peto1981]. You know beta-carotene from @sec:rgo-long-row, and you know that it reacts with radicals (@sec:rgo-carotene-and-air). So why not give it as a pill to those who needed help most?

A large trial did this in the United States. 18,314 people took part. They were smokers, former smokers, or workers who had breathed asbestos. A lot gave one half beta-carotene with vitamin A, and the other half a placebo. The trial ended 21 months before its time. The people with the pill got lung cancer *more* often, 1.28 times as often as the others, and more of them died [@omenn1996].

::: figure fig:trl-pill {fig=e3-14-beta-carotene-trial width=1}
What the trial found, as ratios between the group with the pill and the group with the placebo. A ratio of 1 means no difference. The lines are the 95 percent ranges. Everything lies to the right of 1. Data: [@omenn1996].
:::

What went wrong? Not the trial. It did what it was made for. What was wrong was the step from "people who eat vegetables" to "beta-carotene". A carrot holds hundreds of other substances. People who eat carrots smoke less. And a large amount of one pigment in the lung of a smoker is not a small amount of it in a salad. We do not say here how the harm comes about, because it has been explained in more than one way.

Notice what kind of question the lot has answered. It was about *this pill*, in *these people*. The trial says nothing about carrots.

And lots do not always bring bad news. A British trial with women who had a high risk gave some of them folic acid, one of the B vitamins, before and at the start of a pregnancy. Of 1195 pregnancies that came to their end, 27 had a certain severe fault of the child's nerve tube. Six of these were in the groups with folic acid and 21 in the others. A mixture of seven other vitamins made no clear difference [@mrc1991]. Only a comparison could tell the one from the others.

## Two weeks and two diets {#sec:trl-two-weeks}

Can one draw lots for whole meals? Yes, if people are willing to live in a clinic. In 2019 a group around Kevin Hall published such a trial. Twenty adults stayed for four weeks. For two weeks they got meals from highly processed foods, and for two weeks meals from foods that were little processed. A lot decided which came first. The meals of both kinds offered the same energy, sugar, fat, salt and fibre, and everybody could eat as much of them as he liked [@hall2019diets].

::: figure fig:trl-two-diets {fig=e3-14-two-weeks-two-diets width=1}
Two weeks with each diet, twenty adults. Left, how much more energy they ate each day with the highly processed food, and in which nutrients. Right, the change of the body mass. The lines are the uncertainties that the study gives. Data: [@hall2019diets].
:::

With the processed food people ate 508 kcal a day more, with an uncertainty of 106. Their mass went up by 0.9 kg. With the other food it went down by the same amount [@hall2019diets].

::: example ex:trl-two-weeks (Do the two numbers fit?)
*Question.* 508 kcal a day more for two weeks: does this fit a gain of 0.9 kg?

*Plan.* Add up the energy. Compare it with the energy in a kilogram of body fat. Fat has about 9 kcal in a gram.

*Work.* $14 \times 508 = 7100$ kcal, or 29.8 MJ. As pure fat this would be $7100/9 = 790$ g.

*Check.* The study found $0.9 \pm 0.3$ kg. 0.79 kg lies inside. Energy that was eaten and mass that was gained tell the same story, although they were measured in two different ways.

*What it means.* The sum does not say that all of the gain was fat. In two weeks the water in the body changes as well. It says that the two results do not contradict each other. This is a question about twenty people in a study. It is no rule for a person who wants to count.
:::

Why did they eat more? The trial cannot tell. The processed food may have been softer and faster to eat, or it was something else. The energy in each gram is one suspect. It was nearly the same for both diets when the drinks were counted in. Without the drinks, a gram of the processed food had about 85 percent more [@godsey2025]. And two weeks in a clinic are not forty years at home. A trial gives a sure answer to a small question. A cohort gives an unsure answer to a large one. You need both.

## What a lot may not decide {#sec:trl-not-by-lot}

For some questions there will never be a trial. Nobody may give people something that is known to do harm, only to count the dead. Nobody can tell ten thousand people to eat no fruit for thirty years, and if somebody did, they would not obey. So for the slowest and most important questions the cohort stays, with all its holes, and the lot helps with the short ones.

::: figure fig:trl-check-trial {fig=e3-14-check-why-not-a-trial width=1}
Four questions about food. For which of them could you draw lots? For the check questions below.
:::

::: check chk:trl-lots
1. Which of the four questions in @fig:trl-check-trial can be asked with a lot, and which not? Give one reason for each.
2. In a trial people may choose their own group, because this is more polite. What is lost?
3. In a trial with 2 × 20 people one group has eleven smokers and the other one three. Did somebody cheat?
:::

**If it were not there.** Take the lot away, and the pill with beta-carotene would have gone on sale with the best of reasons: a clear cohort, a good story about radicals, and an orange colour that everybody trusts.
