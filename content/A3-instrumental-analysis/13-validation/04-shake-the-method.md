---
title: Shake the Method
---

## A hot day in another town {#sec:vad-hot-day}

Your recipe for caffeine in tea works. You send it to a friend in another town. Her column comes from another box, her room is warm, and her filters are from another maker. She did all that you wrote, and she gets less caffeine than you. *What did you forget to write?*

You did not know that it mattered. Nobody can write down everything. But you can find out before you send the recipe. You make her small changes yourself, on purpose, on a sample that you know.

::: definition def:vad-robustness (Robustness) {lean="none: a definition of a property of a method"}
The **robustness** of a method is its power to give the same result when small things in it change that nobody can hold perfectly still.
:::

Robustness has no number of its own. Its report is a list: these things may change by this much, and this one must not.

A1 found the first trick for such a list. In @ex:qua-four-runs four runs answered three questions. Now there are seven.

## One switch after the other {#sec:vad-one-at-a-time}

Here are seven things in the recipe for tea. Think of each one as a switch with two positions, the usual one and a slightly changed one.

::: figure fig:vad-one-at-a-time {fig=a3-13-one-at-a-time width=1}
Seven switches, one by one. In the first run all of them stand in the usual position. In each other run one switch is changed.
:::

The plain way is to do one run with everything as usual, and then seven runs with one change each (@fig:vad-one-at-a-time). *What is wrong with it?*

Nothing is wrong. It is only weak. Say that a run scatters by 2 mg/L. The effect of the filter is the difference of *two* results, so it scatters by $\sqrt 2 \times 2 = 2.8$ mg/L. The other six results know nothing of the filter. They were expensive, and they are not used.

## Eight runs, and each result counts seven times {#sec:vad-eight-runs}

Change several switches at once, but by a plan (@fig:vad-eight-runs).

::: figure fig:vad-eight-runs {fig=a3-13-eight-runs width=1}
The plan. A plus means the usual position, a minus the changed one. Each row has four of both. The last line has the results of a model, in mg/L.
:::

Look at two rows, for example A and B. In the four runs where A is usual, B is usual twice and changed twice. In the four runs where A is changed, it is the same. So when you compare the four with the four, B weighs the same on both sides, and it falls out. This holds for each pair of rows. Check it for one more pair.

::: law law:vad-eight-runs (Four against four) {lean="none: a mean of four less a mean of four, in a plan whose rows are balanced"}
In a balanced plan with eight runs the effect of a switch is
$$ E = \frac{\text{sum of the four results at plus} - \text{sum of the four results at minus}}{4} . $$ {#eq:vad-effect}
If one run scatters by $s$, the effect scatters by $s/\sqrt 2$. The effects of the switches must add.
:::

::: example ex:vad-seven-in-eight (The filter and the other six)
The model results are 99.1, 96.3, 97.4, 100.3, 96.0, 99.9, 101.2 and 97.4 mg/L.

*The filter, row G.* It is usual in the runs 1, 4, 6 and 7. The sum is 400.5. The other four give 387.1. So $E = 13.4/4 = 3.35$ mg/L. With the other filter you find about 3 mg/L less.

*The warmth, row B.* It is usual in the runs 1, 2, 5 and 6. The sums are 391.3 and 396.3, and $E = -1.25$ mg/L.

*Which one counts?* A run scatters by 2 mg/L, so an effect scatters by $2/\sqrt2 = 1.4$ mg/L. We take twice this as the border, 2.8 mg/L. The filter is above it. The warmth is not, and neither are the other five (@fig:vad-which-count).

*Is the filter proven?* Not yet. With seven effects mere luck passes such a border in 28 of 100 plans in which nothing matters. You know this from the four numbers of the morning (@ex:vad-false-alarm). The filter is a good reason to look again.
:::

::: figure fig:vad-four {fig=a3-13-four-against-four interactive=shake-seven-things width=1}
The effect of the filter from eight results. The four full dots have the usual filter, and the four open ones the other filter. The two lines are their means. A model.
:::

Why does it work so well? Because each effect is a mean of four less a mean of four, and all eight results work for each of the seven questions. To be as sure with one switch after the other, you would need each of the runs in @fig:vad-one-at-a-time four times. *Eight runs do the work of 32.*

::: figure fig:vad-which-count {fig=a3-13-which-effects-count width=1}
The seven effects of the model. The grey band is twice the scatter of an effect. Only the filter stands outside it.
:::

## What the plan hides {#sec:vad-hidden-pairs}

A gift of this size has a price. Look at @fig:vad-eight-runs once more and multiply the signs of row A with the signs of row B, run by run. Plus times plus is plus, and plus times minus is minus. You get the row D.

So if A and B do something *only together*, it shows up as an effect of D. For example a warm column may do no harm by itself, and more of the second solvent may do no harm by itself, but both together may push two peaks into one. The plan then blames the wrong switch.

Each switch has three such pairs behind it. For the filter they are A with F, B with E, and C with D.

That is why the plan is a net and not a proof. It tells you which switch is worth a second look. After it you do the plain thing: a few runs with only this switch changed. In @fig:vad-four you can give the switches A and B a common effect and see where it lands.

And one more condition. The number $s$ must come from somewhere else, from repeats that you did before. Eight results with seven effects and one mean leave nothing over for the scatter.

## A real method on the shaker {#sec:vad-coffee}

Does anybody do this? A team in Brazil made a method for caffeine and two other substances in coffee, and tested seven changes in eight runs [@dasilva2025]. They changed the mixture of the solvent, the warmth of the column, the flow, the wavelength, the maker of a solvent, the acid and its amount.

::: experiment xp:vad-coffee (Seven changes and three substances)
For each of the three substances they looked at two things: the time of the peak and its area [@dasilva2025]. That makes $7 \times 6 = 42$ effects. For each one they computed a p-value (@def:two-p-value) and called the effect real if it was under 0.05.

Two of the 42 were under 0.05. Both belong to the wavelength: one for the *area* of caffeine, 0.013, and one for the *time* of 5-caffeoylquinic acid, 0.032. The authors conclude that the method is robust, except for the wavelength.
:::

::: figure fig:vad-forty-two {fig=a3-13-forty-two-tests width=1}
The 42 p-values of the coffee method. The two dark dots lie under the border of 0.05. Data of [@dasilva2025].
:::

*Do you believe both?*

::: example ex:vad-forty-two (Two out of 42)
Suppose that none of the changes does anything. Then each test still falls under 0.05 with the chance 1 in 20 (@sec:two-twenty-tests). From 42 tests we expect $42 \times 0.05 = 2.1$ false hits. They found 2.

So the number of hits proves nothing. We need chemistry. The wavelength is set at the detector, *behind* the column. It decides how much light a substance takes away, so it can change an area. It cannot change the time at which a substance leaves the column, because by then the substance is already out. So the hit for the time is most probably a false one. The hit for the area has a good reason.
:::

This is no blame for the authors. They published all 42 numbers, and so everybody can do this sum. In a paper that only says "robust" nobody can.

::: check chk:vad-find-the-effect
In @fig:vad-check-effect the plan of @fig:vad-eight-runs was used for another method. One run scatters by 1 mg/L.

1. Which switch has an effect? Compute it.
2. How large is the border, twice the scatter of an effect?
3. Which pairs of switches could have made the same picture?
:::

::: figure fig:vad-check-effect {fig=a3-13-check-find-the-effect width=1}
Check question. Eight results of another method with the same plan, in mg/L. The numbers are invented.
:::
