---
title: How to find a bias
---

Back to the scale with the coin under the card. You lay the apple on the card, and the friend shows you 157.5 g. You take the apple off and put the cup there: 103.8 g. Neither number helps you, because you know neither the apple nor the cup. Now put both on the card together. The display says 253.8 g.

Something is odd here. The two displays add up to $157.5 + 103.8 = 261.3$ g, and the display of both is 7.5 g less. An apple and a cup do not lose mass when they stand side by side. So where are the 7.5 g? @fig:tru-hidden-coin-sum has the answer.

::: figure fig:tru-hidden-coin-sum {fig=f3-04-hidden-coin-sum width=1}
The apple and the cup are there once in each row. The coin is there two times above and once below. So the upper row is longer by one coin.
:::

Each display has the coin in it. Add two displays, and you have two coins. The display of both together has only one. What is left over is the coin.

::: derivation der:tru-hidden-offset (Two weighings and their sum) {lean="none: a sum and a difference of three displays"}
The scale adds the same unknown mass $z$ to each display. The apple has the mass $m_1$ and the cup $m_2$.

1. The apple shows $R_1 = m_1 + z$, and the cup shows $R_2 = m_2 + z$.
2. Both together show $R_{12} = m_1 + m_2 + z$, with $z$ only once.
3. In $R_1 + R_2 - R_{12}$ both masses cancel, and one $z$ stays:
$$ z = R_1 + R_2 - R_{12}. $$ {#eq:tru-hidden-offset}
:::

::: example ex:tru-coin (The coin under the card)
With the three displays of the story,
$$ z = \qty{157.5}{g} + \qty{103.8}{g} - \qty{253.8}{g} = \qty{7.5}{g}. $$
A new coin of one euro has 7.52 g on the average (@sec:what-repeating-cannot-do). Each display is rounded to a tenth of a gram, so the three roundings together can move the result by up to 0.15 g.
:::

You found a bias without a standard and without lifting the card. One weighing says nothing about $z$, and ten equal weighings of the apple say nothing either. What helped was a second group of readings in which the bias counts differently from the thing itself. All the tests of this section work like that.

## What the trick cannot see {#sec:tru-offset-or-factor}

Suppose the scale has another fault. Its zero is right, but it shows 2 percent too much of everything. The apple shows 153.0 g instead of 150.0, the cup shows 98.2 instead of 96.3, and both together 251.2 instead of 246.3. The sum of the first two is $153.0 + 98.2 = 251.2$ g. Nothing is left over, and the test finds no fault.

It cannot find one, because a factor passes through the sum. If all masses are multiplied by 1.02, then $R_1 + R_2$ and $R_{12}$ are multiplied too, and they stay equal. So this test sees a wrong zero and is blind to a wrong factor.

For the factor you need a mass that you know. Is one enough? Look at @fig:tru-offset-or-factor before you answer.

::: figure fig:tru-offset-or-factor {fig=f3-04-offset-or-factor width=0.8}
Two faulty scales. One has a wrong zero and shows 2 g too much for each mass. The other has a wrong factor and shows 2 percent too much. The numbers are made up.
:::

With 100 g on the pan both scales show 102 g. You know now that something is wrong, but not what. At 50 g one scale shows 52 g and the other 51 g. At 200 g they show 202 g and 204 g. So take two known masses that are far apart, and best of all two between which your samples lie. A test at 100 g says little about a sample of 5 g.

## Ask what you already know {#sec:tru-known-value}

Four scales and a standard of 100.0 g: that was the first test of this chapter, and it is the most direct one. Measure something with a known value, and compare. The difference between the mean and the known value is the bias, as far as the scatter lets you see it.

Where do known values come from? The simplest is nature. Ice that melts in pure water is at 0.0 °C, so a thermometer can be tested in a cup of ice and water. Ten millilitres of water at room temperature have a mass close to 9.98 g, and the lab at the end of the chapter tests a kitchen scale with that. For a chemical analysis you can buy a [reference material]{.idx}: milk powder, soil or steel in which several good laboratories have found the amounts. It comes with a certificate. Youden's rod was made to become such a standard.

Let the known sample go the whole way that your real samples go. If you dissolve, filter and boil your samples but not the standard, then the test checks only the instrument. Whatever gets lost in the filter stays hidden.

## Measure nothing {#sec:tru-blank}

A chemist looks for the acid in a vinegar. She takes a measured amount of it, adds water and a few drops of an indicator, and lets a base run in from a burette until the colour changes. It takes 20.87 mL. How much of this was for the vinegar?

Not all of it. The water may have taken up some carbon dioxide from the air, and this is an acid too. The indicator needs a little base before it changes its colour. And the chemist stops when she sees a colour, which is a little after the right moment. To find out, she does the whole work once more without the vinegar, with the same water, the same number of drops, the same flask and the same eye. The colour changes after 0.15 mL (@fig:tru-blank-bar).

::: definition def:tru-blank (Blank) {lean="none: a definition of a word, with nothing to prove"}
A **blank** goes through each step of the work like a sample, but the thing that you look for is not in it. What the instrument shows for it belongs to the water, the reagents, the vessels and the zero of the instrument, and not to the sample.
:::

::: figure fig:tru-blank-bar {fig=f3-04-blank-bar width=1}
An analysis and its blank. All that the two have in common goes away in the difference, also the things that nobody has thought of.
:::

::: example ex:tru-blank (What the blank is worth)
The vinegar itself needs
$$ \qty{20.87}{mL} - \qty{0.15}{mL} = \qty{20.72}{mL}. $$
Without the blank the result would be too high by $0.15/20.72 = 0.0072$, or 0.7 percent. The readings of a burette scatter by a few hundredths of a millilitre, so 0.15 mL is far outside the scatter.
:::

You know this idea from biology. The pot of cress without fertiliser is a blank. You also use it each time you weigh sugar in a cup and take off the empty cup.

The blank is so useful because you do not need a list of the faults. You need only the same work with one thing missing. But a blank is blind too. If the flask of the sample loses some drops, the blank knows nothing about it, since there is no vinegar in it that could get lost.

## Add a known amount {#sec:tru-known-addition}

Here is such a loss. A chemist measures the iron in an extract of leaves by a colour. (The numbers are made up.) The result is 2.7 mg in a litre. In pure water with iron the method works well, and the blank is zero. But is it right in this green soup, with many other substances in it?

He adds iron on purpose, 5.0 mg to each litre of extract, and measures again. He should find 7.7 mg/L. He finds 7.2, as @fig:tru-known-addition shows.

::: figure fig:tru-known-addition {fig=f3-04-known-addition width=0.8}
Of the 5.0 mg/L that were added, only 4.5 come back. The rest is there, but the method does not see it.
:::

So only $4.5/5.0 = 0.90$ of the added iron shows up. Something in the extract hides a tenth of it. If it hides a tenth of the leaf's own iron too, then the extract holds $2.7/0.90 = 3.0$ mg/L. Notice the "if". The added iron is dissolved and free, and the iron of the leaf may sit in some large molecule and behave in another way. A known addition can show that something is wrong. It cannot promise that all is well.

## Go by another road {#sec:tru-second-method}

The last test is the strongest one, and it costs the most work: find the same value by a different method. If the two agree within their scatter, a common bias is unlikely, because it would need the same error on two different roads. How different must the roads be?

Lord Rayleigh weighed nitrogen in a glass globe [@rayleigh1894]. He took air, removed the oxygen with hot copper, and dried the gas. Was there still a trace of oxygen in it? He tested this by another road and took the oxygen away with hot iron, and then by a third, with moist iron(II) hydroxide at room temperature. The three means are 2.3102, 2.3100 and 2.3102 g. He also added some hydrogen to the gas on purpose, a known addition, and found that his apparatus took it away again. What more can one do?

He made nitrogen that had never been in the air, from three compounds. @fig:tru-roads-that-share shows what came out.

::: figure fig:tru-roads-that-share {fig=f3-04-roads-that-share width=1}
Nitrogen in the same globe at the same pressure and temperature. Each dot is one filling, and the short lines are the means. Three roads from the air agree, and so do three roads from compounds, but the two groups are 0.011 g apart. Data: [@rayleigh1894].
:::

The three roads from the air agree within 0.0003 g, and still they are all wrong, if the question is the mass of nitrogen. They share a bias of 0.011 g, or half a percent. All three begin with air, and air holds a second gas that none of the three takes away. Nobody knew this gas. It is argon, and this gap between the two groups led to it.

So the rule for a second method is this. It finds only the bias that the two methods do not share. The hot copper and the hot iron had different ways to remove oxygen, and so they tested the removal of oxygen. They could not test the air.

## Which test for which bias? {#sec:tru-which-test}

@fig:tru-ways-to-find-a-bias puts the tests side by side. Think of the way from the sample to the number as a chain, and ask of each test which part of the chain it covers.

::: figure fig:tru-ways-to-find-a-bias {fig=f3-04-ways-to-find-a-bias width=1}
Five tests, and the part of the work that each of them can check. None of them covers all faults.
:::

Before you choose a test, say which bias you are afraid of. Is the zero of the scale wrong? Weigh two things and their sum. Are the reagents dirty? Run a blank. Does the sample hold something back? Add a known amount. Do you distrust the whole method? Take a known sample, or go by another road.

And the rod of magnesium? There nobody had asked for any test. The table shows the shift only because the bars were analysed two times, and because somebody looked at the results in the right order. That is the next section.

::: check chk:how-to-find-a-bias
1. A scale shows 40.2 g for a glass and 65.3 g for a bowl, and 105.5 g for both together. What do you know about its zero, and what about its factor?
2. A swimming pool is tested for chlorine with a tablet that colours the water. Describe the blank in one sentence.
3. In a laboratory the blank shows more and more from week to week. Name two possible causes.
4. Two students find the density of an oil and agree to 0.1 percent. Both have used the same 10 mL pipette from the same drawer. Which bias can their agreement not rule out?
:::
