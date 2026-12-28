---
title: Which Points May Stay
---

We took the points from 0.05 to 0.30, and we did not say why. Nobody asked. *What happens to the area when somebody takes other points?*

## Move the ends {#sec:bet-move-the-ends}

Take the silica again, and choose four windows.

| Window | Points | $C$ | $R^2$ | Area, m²/g |
| :--- | ---: | ---: | ---: | ---: |
| 0.05 to 0.30 | 9 | 20.8 | 0.9998 | 217 |
| 0.05 to 0.20 | 7 | 21.1 | 0.9994 | 216 |
| 0.02 to 0.25 | 10 | 25.4 | 0.997 | 209 |
| 0.01 to 0.10 | 5 | 62.7 | 0.991 | 164 |

The points are the same, and so is the equation. Each line looks straight. Yet the last area is a quarter smaller than the first. *A line through points that do not belong to the equation is still a line.*

::: figure fig:bet-choose {fig=p8-06-choose-the-window interactive=which-points-may-stay width=1}
The silica in its straight form, with two ends that you may move. In the reader the area, $C$ and the four rules follow your hand. In print you see two windows.
:::

For the silica any sensible choice is good. Not each solid is so kind. Here is a zeolite, a crystal with holes hardly wider than a molecule.

::: example ex:bet-zeolite (A friendly line with a wrong answer)
*Question.* Nitrogen on the zeolite NaY [@pygaps2026] in the usual window, 0.05 to 0.30: what comes out?

*Work.* The line has the slope 0.166 and the cut $-0.0023$ g/mmol, with $R^2 = 0.997$. So $n_\mathrm{m} = 6.11$ mmol/g, the area is 596 m²/g, and $C = -71$.

*Check.* $C$ is a quotient of two constants of balances. Both are positive (@sec:bet-what-c-tells). A negative $C$ means nothing.

*What it means.* The program printed an area with three digits and $R^2 = 0.997$. The number is waste. Another window, 0.002 to 0.035, gives $C$ = 8100 and 701 m²/g.
:::

## A negative *C* {#sec:bet-negative-c}

How can a line do this? Look at @fig:bet-negative-c. The points climb so well that the line meets the axis at the right side of zero. Then its cut is below zero.

::: figure fig:bet-negative-c {fig=p8-06-negative-c width=1}
The zeolite in the straight form, in the usual window. The line hits the points and crosses the axis below zero. Right: the same corner, much larger.
:::

At $x = 0.05$ the seats of this zeolite are long full. The holes have no room for a second layer, and the curve only creeps upward. So these points know nothing about how the first layer filled. We asked them all the same, and they gave an answer. *A fit does not refuse.* You must do it.

## The sentence behind the rule {#sec:bet-the-sentence}

Is there a sign that warns us before we draw a line? There is, and it hides in the derivation. From @eq:bet-floors

$$ n\,(1-x) = n_\mathrm{m}\,\theta_1. $$ {#eq:bet-rouquerol}

Read it slowly. On the left are two measured numbers. On the right is the share of the seats that have at least one molecule. When the pressure goes up, this share can only grow. So $n(1-x)$ must grow, too. *If it falls, the equation says that seats get empty while more gas comes in.* That is absurd. Then the equation does not hold there, and the window has to end before.

::: figure fig:bet-rouquerol {fig=p8-06-rouquerol-curve width=1}
The product $n(1-x)$ for three solids, each divided by its largest value. The silica climbs to 0.34, the carbon to 0.09 and the zeolite to 0.035. To the right of its top no point may stay.
:::

This idea belongs to Rouquerol and colleagues. A study of many laboratories uses it as the first rule of four [@osterrieth2022].

::: law law:bet-window-rules (Four rules for the window) {lean="none: rules of a craft and no law of nature"}
Fit the BET line only to points for which all four are true.

1. The product $n(1-x)$ grows from each point to the next.
2. $C$ is positive.
3. The amount $n_\mathrm{m}$ that comes out lies between the first and the last point of the window.
4. The pressure at which the measured curve has $n_\mathrm{m}$ agrees with $x_\mathrm{m} = 1/(1+\sqrt{C})$. We ask for 20 percent.
:::

Rules 3 and 4 are common sense. If you want to know where the first layer is full, you must have points on both sides of this place. The window 0.01 to 0.10 of the silica breaks rule 3. It says 1.68 mmol/g, and its last point has only 1.63. It tells of a place that it has not seen.

::: figure fig:bet-four-rules {fig=p8-06-four-rules width=1}
Each rule with its reason and with one window of this chapter that breaks it.
:::

They are not a law of nature. They are rules of a craft, as with the four coins of a scale. They catch the worst, and they do not choose for you.

## Four solids, four windows {#sec:bet-four-solids}

::: figure fig:bet-four-windows {fig=p8-06-windows-of-four-solids width=1}
Where the rules let you work. The usual window from 0.05 to 0.30 fits the silica and the MCM-41. For the carbon and the zeolite it lies almost wholly on the wrong side.
:::

::: example ex:bet-carbon (Two allowed windows)
*Question.* A carbon with fine holes gives in the usual window $C = -91$ and 970 m²/g. Its product $n(1-x)$ has its top at 0.093. What area does it have?

*Work.* The window 0.01 to 0.05 keeps all four rules. It gives $C = 449$ and 1092 m²/g. The window 0.005 to 0.05 keeps them too, with $C = 532$ and 1082 m²/g. And 0.01 to 0.093 gives 1111 m²/g.

*Check.* Is 0.002 to 0.02 better, as it is further away from the top? It gives 1007 m²/g and breaks rules 3 and 4.

*What it means.* Three honest windows and three answers, from 1082 to 1111. The rules make the choice smaller. They leave some of it to you.
:::

Do the rules catch each bad window? They do not. A solid named MCM-41 has pores that are all alike, and at $x$ near 0.33 they fill in one jump. In @sec:bet-lab62-found you will meet a window that runs over this jump, keeps all four rules, and is still 15 percent too high. There $R^2$ falls to 0.95, and the picture shows the jump at once. *So look at the curve first, then at the rules, and at $R^2$ last.*

One case we can test against the literature. LiChrospher Si-1000 is a silica with wide pores that is used as a standard. The value in the file is 26.1 m²/g [@pygaps2026]. The windows from 0.05 to 0.30, to 0.25 and to 0.20 give 25.8, 26.2 and 26.4. Only the last one keeps all four rules. *On a kind solid the method is good to about 1 percent.*

::: check chk:bet-window
1. A fit gives $n_\mathrm{m} = 3.2$ mmol/g, and the window runs from 1.1 to 2.9 mmol/g. Which rule is broken?
2. A fit gives $C = 25$. At which $x$ should the curve have the amount $n_\mathrm{m}$?
3. The amount goes from 8.4 mmol/g at $x = 0.24$ to 8.7 at 0.31. May both points stay?
4. Somebody writes: "BET area 596 m²/g, $R^2 = 0.997$." Which one number do you ask for first?
:::
