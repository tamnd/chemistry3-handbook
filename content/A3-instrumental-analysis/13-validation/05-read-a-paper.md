---
title: What a Paper Leaves Out
---

## A perfect line and a wrong tea {#sec:vad-perfect-line}

"The line was excellent, $R^2 = 0.9999$." Sentences like this stand in most papers on methods. *Does it say that the result for your tea is right?*

Think of what made the line. Somebody dissolved pure caffeine in water, in five or six strengths, and measured them. The line says that the instrument answers evenly *to pure caffeine in water*. No tea has been near it.

::: figure fig:vad-line {fig=a3-13-line-is-not-truth width=1}
Left: a line of standards with hardly any scatter. Right: a tea that holds 30 mg/L, and the method reads 27. The filter kept a tenth of the caffeine back, and the line cannot know it. A model.
:::

Now think of the way of the tea. It was brewed, cooled, filtered and diluted. Something can get lost on each step. Other substances of the tea can lift the signal or press it down. The line sees none of this, because the standards never went that way. $R^2$ measures how well points follow a line (@def:fit-r2). It is no test of the sample.

## Put in what you know {#sec:vad-known-addition}

How can one catch the loss, if nobody knows how much caffeine the tea has? *A laboratory adds some.*

::: figure fig:vad-comes-back {fig=a3-13-known-amount-comes-back width=0.9}
One tea in two flasks of a laboratory. A known amount of caffeine goes into the second flask *before* all other steps. The difference of the two results is what came back. A model.
:::

A laboratory splits the tea into two flasks and puts a known amount into one of them. Both go through all steps. The two results differ by what came back of the addition:

$$ R = \frac{\text{found with the addition} - \text{found without it}}{\text{added}} . $$ {#eq:vad-recovery}

In @fig:vad-comes-back the tea gives 27 mg/L, and with 10 mg/L more it gives 36 mg/L. So 9 of 10 came back, and $R = 0.90$. Now we know that something takes a tenth. *We did not need to know the tea, and we needed no tea without caffeine.*

You know the trick from F3 (@sec:tru-known-addition). The addition must go in at the start. An amount that goes into the finished solution did not pass the filter, and it says nothing about the loss. And even at the start it is not perfect: caffeine that sits deep in a leaf comes out more slowly than caffeine that was stirred in a minute ago.

*This addition is work for a laboratory, and nobody drinks this tea.* Pure caffeine as a powder is not for a home. The FDA calls it a significant threat to health. The spoons and cups of a kitchen cannot measure it safely, and people have died from it [@fdacaffeinepowder2023].

::: example ex:vad-recovery (Is 93 percent a loss?)
The team with the coffee added five known amounts to roasted coffee and to raw coffee [@dasilva2025]. Of the caffeine they found again, in percent:

| Added, µg/mL | 20 | 30 | 40 | 50 | 60 | Mean |
| --- | --: | --: | --: | --: | --: | --: |
| roasted | 92.5 | 90.4 | 96.7 | 92.8 | 94.7 | 93.4 |
| raw | 96.6 | 97.0 | 96.5 | 97.0 | 98.5 | 97.1 |

*Roasted.* The five numbers scatter by 2.4, so the mean has the uncertainty $2.4/\sqrt5 = 1.1$. The distance to 100 is 6.6, six times the uncertainty. For five values the factor is 2.78. So the loss is real.

*Does it matter?* That depends on the demand. The paper names a rule that accepts 90 to 107 percent. For a question that needs 2 percent it would be too much, or one would have to correct for it.

*Compare a set of ten that gives 0.989 with a standard deviation of 0.032* (invented). The uncertainty of the mean is $0.032/\sqrt{10} = 0.010$, and the distance to 1 is 0.011. This is no loss that anybody can see.
:::

*Real* and *important* are two questions. The first one is answered with the scatter, and the second one with the list of demands.

## Read like a detective {#sec:vad-detective}

Now take a printed paper. You want to know if its number for tea may be compared with yours. You ask eight questions, and you look for the sentence that answers each. For three papers it looks like @fig:vad-tested.

::: figure fig:vad-tested {fig=a3-13-what-was-tested width=1}
Eight tests and three open papers. *Drink*: shown on the tea or the coffee itself. *Pure*: shown on the pure substance in water. A cross: the text says that it was not done, or we found no word on it. Trueness means here a sample whose content is known from elsewhere. From [@ayakdas2025], [@kalisz2024] and [@dasilva2025], without their supplements.
:::

The first paper is the one on 68 teas, which you know from @lab:clm-caffeine-in-tea. Look at its gap. No known amount was added, and nobody shook the method. The authors say so themselves, and they give a reason: there is no tea without caffeine to add it to. You have just seen that one can do without it.

The second paper looks better. It has a recovery of 97.9 percent [@kalisz2024]. Read on what it was measured: *on a solution of caffeine in water*, which went through all steps. So the filter lets caffeine pass. If the other substances of a tea disturb, nobody knows.

The third paper added to real coffee and shook the method. This is why it could teach us so much, and also why we could find a weak point in it. Its gap is another one: the repeats and the shaking were done with pure solutions, not with coffee. *A paper that shows more can be attacked more. It is still the better paper.*

What follows from a gap?

- It does not follow that the number is wrong. The caffeine of the 68 teas may be right to 2 percent.
- It does follow that *the paper does not show* that it is right. If your number differs by 10 percent, you cannot say which one is off.
- It follows what is still to do: a laboratory would add a known amount to the tea.

::: check chk:vad-missing-test
@fig:vad-check-missing has the summary of a paper that we made up. It makes four claims, and three tests are described in the text.

1. Which claim has no test behind it?
2. Which test would you ask for? Name the sample and what is compared.
3. Is the claim false?
:::

::: figure fig:vad-check-missing {fig=a3-13-check-missing-test width=1}
Check question. Four claims of an invented summary, and the tests that the text of the paper describes.
:::
