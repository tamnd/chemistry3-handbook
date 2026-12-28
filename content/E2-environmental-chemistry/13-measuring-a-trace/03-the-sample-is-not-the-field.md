---
title: The Sample Is Not the Field
---

The bottle is clean, the limit is low, and the instrument is the best that one can buy. It measures what is in the vial. You wanted to know something about the hill, the river or the year. In between lies a chain of spoons.

## One gram for a hill {#sec:trc-one-gram}

Behind an old works lies a hill of 5000 tonnes. Somebody brings a bag of one kilogram from it. A spoon out of the bag goes into the mill, and one gram out of the mill goes into a vial. The report has three digits. It speaks about one part in five thousand million of the hill (@fig:trc-one-gram).

::: figure fig:trc-one-gram {fig=e2-13-one-gram-of-a-hill width=1}
From the hill to the vial. At each step somebody chose, and at each step most of the material stayed behind. The instrument sees only the last gram.
:::

Volume A1 has the theory of the spoon: a good sample is one in which each grain had the same chance (@def:qst-representative). Here we need the part of it that hurts most with traces. A trace in soil or in dust is often not spread like sugar in tea. It sits in a few grains, like raisins in a cake: a flake of old paint, a drop of tar, a crumb of a pill.

::: example ex:trc-one-grain (The flake that is not there)
In a bag there is one flake of old lead paint in each kilogram, among a million grains of sand. You take one gram. How likely is it that the flake comes with it? And how is it if there is one flake in each gram, on average?

*A guess first.* For the second question many people say: then I have it for sure.

*The sum.* One gram is a thousandth of a kilogram. So the chance is 1 in 1000, and in 999 of 1000 cases your report says "clean". With one flake per gram on average, some spoons have two or three, and some have none. The chance for none is
$$ P_0 = \mathrm{e}^{-1} = \qty{0.37}{} . $$

*What this means:* even if you expect one flake, you miss it in 37 of 100 spoons. And a spoon that has it by luck shows much more than the bag. Neither of the two spoons tells the truth, and no instrument can mend it (@fig:trc-grains).
:::

::: figure fig:trc-grains {fig=e2-13-grains-in-a-spoon width=1}
Six spoons from one bag with one flake in each spoon on average. The spoons were filled by a computer with a fixed start, so the picture is simulated. Count the flakes, and think of the report for each spoon.
:::

If you expect $n$ grains of the rare kind in your spoon, the chance to have none of them is $\mathrm{e}^{-n}$. It holds when the grains lie about by chance and the spoon is a small part of the bag.

| Expected in the spoon, $n$ | 0.1 | 1 | 2 | 3 | 5 |
| --- | --: | --: | --: | --: | --: |
| Chance to have none, percent | 90 | 37 | 14 | 5 | 0.7 |

There are two remedies. Take a larger spoon. Or grind the bag fine and mix it, before you take the gram. The flake then becomes a thousand crumbs, and each gram gets some. This is why a good laboratory for soils has a mill at the door and why the mill is cleaned between two bags.

## The hour is a place too {#sec:trc-days}

A river and the air of a street mix themselves. There you need no mill. But they change with time, and a bottle is filled in a minute. Whoever comes at nine each morning learns much about nine o'clock (@sec:qst-river).

How bad is this with real air? We can try it, because there are places where somebody looked at each hour. Take the station in Riverside from Chapter 5, with the fine dust of the year 2024 [@epaairdata2026]. It has a mean for 359 days. Now suppose that the town had less money, and a person came to change a filter on every sixth day only. There are six ways to begin, on 1 January, on 2 January and so on. Each gives an honest series of sixty days.

::: figure fig:trc-six-starts {fig=e2-13-six-starts width=1}
One year of one street, and six towns with less money. Each row is a series with one filter on every sixth day, begun on another day of January. The left scale is the mean of the series, and on the right you see how many days above 35 µg/m³ it caught. The whole year had eight. Computed from hours that were measured [@epaairdata2026].
:::

For the *mean of the year* the six series are good. They give 12.0 to 13.5 µg/m³, and the whole year gives 12.6 (@fig:trc-six-starts). Sixty days are enough to know the mean within a tenth.

For the *worst days* they are bad. The year had eight days above 35 µg/m³. One series caught none of them, two caught one, and three caught two. Multiply by six, as one must, and the towns report 0, 6 or 12 bad days. The highest day of the year had 56 µg/m³, and five of six towns never heard of it.

So one plan is good for one question and bad for the other. A rare day is like the flake in the spoon.

## First the question, then the bottle {#sec:trc-question}

A plan for samples is the answer to a question. Before you ask "how many?" you ask "what for?"

| The question | What it needs | What it does not need |
| --- | --- | --- |
| How much was in the river in the year? | many small samples, spread over all hours and floods, also mixed in one vessel | the highest value |
| Was the limit broken on any day? | each day, or a sampler that never stops | three digits |
| Is there any of it here at all? | samples from the places where it would be worst | a fair mean |
| Which half of the field is worse? | the same plan in both halves, with the same spoon on the same day | the true value |
| Did the repair help? | the same places before and after, and a place without the repair beside them | a new, better method in the middle |

Look at the last row. A better method in the middle of a series is a gift that breaks the series. In @sec:trc-limit-moves you saw what it does. If the method must change, measure with both for a while.

How do you find out where your largest error is? Take two bottles at one place, one after the other. Take two vials from one bottle. If the bottles differ more than the vials, a better instrument will not help you (@law:qst-two-scatters). For most fields it is so. The money belongs into more walks.

::: check chk:trc-plans
In @fig:trc-check-samples four people have a plan, and each has a question.

1. Which plan fits its question? For the others, say what goes wrong.
2. The person at the pond finds nothing in three bottles. Write the sentence that she may say.
3. You expect three flakes in your spoon. How often will the spoon have none?
:::

::: figure fig:trc-check-samples {fig=e2-13-check-samples width=1}
For the check. Four questions, and the places or times where somebody took samples. The dots are samples. The dark places are what nobody knew. A drawing.
:::
