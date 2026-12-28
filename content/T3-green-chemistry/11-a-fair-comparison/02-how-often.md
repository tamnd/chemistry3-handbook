---
title: How Often?
---

A thing that lasts begins with a debt. Much was spent on it before its first use. Each use pays a little of the debt back, because one thing for a single use stays in the shop. When is the debt paid?

## Two lines that cross {#sec:fpr-two-lines}

Draw the sum that has been spent against the number of uses. For things that are thrown away, the line starts at zero and climbs by one thing for each use. For the lasting thing it starts high, and climbs only by what one use costs: a wash, a charge, a new blade.

::: figure fig:fpr-two-lines {fig=t3-11-two-lines-cross width=1}
A china cup against paper cups, with our round numbers. The step at the left is the making of the china cup. The slope is the wash.
:::

::: definition def:fpr-break-even (Break-even number of uses) {lean="none: a definition, with nothing to prove"}
Two things do the same job. One of them lasts, and the other one is made anew for each use. The **break-even number of uses** $n^*$ is the number of uses for which both have the same impact. After more uses, the lasting thing has the smaller one.
:::

::: theorem thm:fpr-break-even-uses (When the debt is paid) {lean="none: two straight lines and one division, which the text shows in full"}
The lasting thing counts $I_0$ once, for its making and its end, and $I_\mathrm{w}$ for each use. The other thing counts $I_1$ for each use. If $I_1 > I_\mathrm{w}$, then

$$n^* = \frac{I_0}{I_1 - I_\mathrm{w}} .$$ {#eq:fpr-tie}

If $I_1 \le I_\mathrm{w}$, the lasting thing never catches up.
:::

*Why.* After $n$ uses the sums are $I_0 + n\,I_\mathrm{w}$ and $n\,I_1$. The first one minus the second one is $I_0 - n\,(I_1 - I_\mathrm{w})$. At the start this difference is $I_0$. Each use makes it smaller by $I_1 - I_\mathrm{w}$, and it is zero after $I_0/(I_1 - I_\mathrm{w})$ uses. If one use of the lasting thing counts as much as a new thing or more, the difference never becomes smaller, and there is nothing that pays the debt.

The numerator is the debt, and the denominator is one instalment. The end belongs to $I_0$ too, because a lasting thing is thrown away once.

::: example ex:fpr-cup (A china cup and paper cups)
A china cup counts 0.30 kg CO₂e for its making, a paper cup 0.030 kg for its whole life, and one wash 0.020 kg. (These are our round numbers.) After how many uses do they tie?

*The instalment.* $0.030 - 0.020 = 0.010$ kg for each use.

*The tie.* $n^* = 0.30/0.010 = 30$. So the third answer of the prediction was right. Who forgets the wash finds $0.30/0.030 = 10$, and this is the first answer.

*Look back.* After 30 uses both stand at 0.90 kg. After 300 uses the china cup stands at 6.3 kg and the paper cups at 9.0 kg. That is 30 percent less and not 99 percent less, because by then nearly everything is washing.
:::

Can a wash count so much? Four researchers in South Korea give 30.9 watt hours and 0.35 L of water for one cup in a machine [@lee2025cups]. With the electricity of the United Kingdom this is 5.5 g CO₂e [@ukfactors2025]. In Puerto Rico, where a kilowatt hour counts 0.70 kg, it is 22 g [@egrid2023]. So our 20 g belong to a grid that burns much oil and coal. With 5.5 g the same china cup would tie after 13 uses.

## The tie runs away {#sec:fpr-runs-away}

::: figure fig:fpr-when {fig=t3-11-fpr-when-they-tie interactive=fpr-when-they-tie width=1}
Two lines and their crossing. The sliders change the making of the lasting cup and its wash. The paper cup stays at 0.030 kg.
:::

Look at the wash and not at the making. If the making is twice as large, the tie comes after twice as many uses. That is fair and easy to foresee. But if the wash grows from 0.020 to 0.028 kg, the tie moves from 30 to 150 uses. At 0.029 it lies at 300. At 0.030 it does not exist.

::: figure fig:fpr-runs {fig=t3-11-tie-runs-away width=1}
The break-even number against the wash. On the left it hardly moves. Near the paper cup it climbs without end.
:::

The reason stands in the denominator. A small change $\Delta I_\mathrm{w}$ of the wash moves the tie by

$$\frac{\Delta n^*}{n^*} \approx \frac{\Delta I_\mathrm{w}}{I_1 - I_\mathrm{w}} .$$ {#eq:fpr-runs}

You compare the change with the *difference* of two numbers, and this difference can be tiny. When the instalment is only a tenth of the wash, a wash that is wrong by one percent makes the tie wrong by ten percent. So a printed number of uses without the wash beside it is worth little.

## One report, four numbers {#sec:fpr-four}

Now back to Mai and Nam. The cotton bag has its debt, 271.5 kg CO₂e for the pile of one month. The report counts nothing for its use, so $I_\mathrm{w} = 0$. The authors ask four questions, and what changes from one to the next is the life of the *thin* bag [@ukbags2011].

::: example ex:fpr-one-report-four-numbers (131, 173, 327 and 393)
A month of thin bags counts 2.08 kg CO₂e. If 40.3 of 100 bags serve once more as a bin liner, it counts 1.578 kg, because so many liners need not be made. Find the four numbers.

1. *Each thin bag goes into the bin after one trip.* $271.5/2.08 = 130.5$, so 131 uses.
2. *40.3 of 100 bags line a bin.* $271.5/1.578 = 172.1$, so 173 uses.
3. *Every bag lines a bin.* The 40.3 percent save $2.08 - 1.578 = 0.502$ kg. All of them save $0.502/0.403 = 1.25$ kg, and 0.83 kg are left. So $271.5/0.834 = 325.4$, and that is 326 uses.
4. *Each thin bag makes three trips.* $2.08/3 = 0.693$ kg, and $271.5/0.693 = 391.6$, so 392 uses.

*Look back.* The report prints 327 and 393 for the last two, because it was computed with rounded numbers on the way. One use more or less is nothing here. The step from 131 to 393 is a factor of three, and not one gram of cotton has changed.
:::

::: figure fig:fpr-four {fig=t3-11-one-report-four-numbers width=1}
Four questions and four right answers. The years are for one trip in a week.
:::

So the four numbers do not quarrel. Each of them answers its own question. The number 131 is for Nam if he throws his bag away at home. The number 327 is for a kitchen where every bag ends in the bin with potato peel in it.

::: figure fig:fpr-liner {fig=t3-11-second-life-as-a-liner width=1}
A second life. The thin bag takes the place of a liner that would have been bought.
:::

The second life is worth so much because it replaces something. A bin liner of the report weighs 9.3 g, a little more than the bag. If nobody would have bought a liner, then nothing is saved.

## The tie has to fit into the life {#sec:fpr-fits}

A tie after 173 uses says nothing about your bag. It becomes useful when you ask how long 173 uses take. With one trip a week they take 3.3 years, and 393 take 7.6 years. One of the experts who checked the report wrote that 173 times seems very ambitious.

Two more numbers belong to the picture. The first one is your washing machine. Suppose the cotton bag is washed after *every* trip, with 0.12 kWh for each kilogram, as in Chapter 10. This is 3.9 g CO₂e for each trip. The thin bags for the load of one cotton bag count 45.6 g. The tie moves from 131 to 143 uses. If the bag goes into the dryer each time too, it moves to 234. The report says nothing about washing.

The second one is the number of columns. The report counts nine kinds of harm. Even after 173 uses, the cotton bag has the larger number in seven of the nine. The tie for the climate is not a tie for everything.

And which bag should Mai use? The one she has. Its debt is spent, whatever she does. A bag that hangs in the hall counts nothing more for the next trip, and a new bag of any kind does. The authors say the same in their own words: use the bag again, whichever kind it is, as often as you can.

::: figure fig:fpr-check-tie {fig=t3-11-check-does-it-tie width=1}
Three pairs of lines. In which of them does the lasting thing catch up?
:::

::: check chk:fpr-tie (Check yourself)
1. In which pair of @fig:fpr-check-tie do the lines cross, and after how many uses? What do you know about $I_1$ and $I_\mathrm{w}$ in the two others?
2. A steel bottle counts 2.4 kg. A bottle for one use counts 0.080 kg, and one rinse with cold water nearly nothing. After how many uses do they tie? How many if the rinse is hot and counts 0.050 kg?
3. A cloth bag ties after 131 uses. Its owner loses it after 50. What should the sentence on the bag have said?
:::
