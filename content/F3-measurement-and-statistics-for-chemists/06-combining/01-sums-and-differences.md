---
title: Sums and differences
---

You have subtracted two doubtful numbers before. In the lab of Chapter 5 the scale showed 649 g for the jug with its water and 142 g for the empty jug. The water has the difference, 507 g. A display with steps of 1 g leaves a standard uncertainty of 0.29 g, by @eq:val-step. It does so two times, once in each reading. What is left in the 507 g?

You might hope that the two doubts cancel, because we subtract. They could. If both readings are 0.2 g too high, the difference is right. But if the first is 0.2 g too high and the second 0.2 g too low, the difference is off by 0.4 g. And you do not know which of the two has happened.

## Four boxes {#sec:prp-four-boxes}

Make the world as small as possible. Each of two errors is either $+1$ or $-1$, and neither knows of the other. Then there are four cases, and they are equally likely. @fig:prp-four-boxes has all of them.

::: figure fig:prp-four-boxes {fig=f3-06-four-boxes width=0.9}
Two errors that do not know of each other. (a) In the sum, two boxes add them and two boxes cancel them. (b) In the difference it is the same, but in the other boxes.
:::

Look at the sum first. In two boxes the errors help each other, and the sum is off by 2. In the other two they cancel, and it is off by 0. Now the difference. Again two boxes have 2 and two have 0. They are other boxes, but there are as many of them. So a minus sign brings no better luck than a plus sign.

How far off is it, typically? As in Chapter 3 we take the root of the mean square. The squares are 4, 4, 0 and 0, with the mean 2. So the typical error is $\sqrt{2} = 1.41$. This is more than 1 and less than 2.

::: law law:prp-squares (Squares add) {lean="none: a rule for uncertainties; its step from separate errors to the mean square is der:prp-squares"}
Let $x$ and $y$ have the standard uncertainties $u(x)$ and $u(y)$, with separate causes. Then the sum and the difference have the same uncertainty:
$$ u(x \pm y)^2 = u(x)^2 + u(y)^2. $$ {#eq:prp-squares}
:::

::: derivation der:prp-squares (Why the sign does not matter) {lean="none: the statement for readings is checked at eq:sca-squares-add; this is the same algebra with a minus sign"}
1. Let $e_x$ and $e_y$ be the errors of the two inputs. The error of the sum is $e_x + e_y$, and the error of the difference is $e_x - e_y$.
2. Square them:
$$ (e_x \pm e_y)^2 = e_x^2 + e_y^2 \pm 2\,e_x e_y. $$ {#eq:prp-cross}
3. Now take the mean over all that could have happened. The first two terms give $u(x)^2$ and $u(y)^2$.
4. The product $e_x e_y$ is as often positive as negative, because neither error knows of the other. In the four boxes it is $+1$, $-1$, $-1$, $+1$. Its mean is zero.
5. So the last term is gone, and with it the only place where the sign $\pm$ stood.
:::

In Chapter 3 we had this rule for readings that scatter, as @eq:sca-squares-add. Nothing in the four steps asks where an error comes from. It may be the scatter of a hand, a mark on a flask or a guess about a room. Only step 4 asks for something: the causes must be separate. Later in this chapter we shall take this away and see what happens.

For the water in the jug the rule gives $\sqrt{0.29^2 + 0.29^2} = 0.41$ g, so the water has $507.0 \pm 0.4$ g. That is less than 0.1 percent, and it does no harm.

## A square corner {#sec:prp-right-angle}

You know another place where squares add: the two short sides of a triangle with a square corner. So draw the two doubts as two sides, as in @fig:prp-right-angle. The total is the distance from the start to the end.

::: figure fig:prp-right-angle {fig=f3-06-right-angle width=1 interactive=right-angle}
Two doubts of 3 g and 4 g. (a) Separate causes: a square corner, and the total is 5 g. (b) One shared cause pushes both the same way: a straight line, and the total is 7 g. (c) One shared cause pushes them against each other: the total is 1 g.
:::

The picture is more than a trick for the memory. It shows at once that a small side hardly makes the long one longer. It also shows two cases that we have not met yet, in which the corner opens to a straight line or folds up. We come back to them.

## Why a difference can be worthless {#sec:prp-worthless}

The rule speaks of grams and not of percent. This is where the trouble in the opening comes from. The grams stay, and the thing that they belong to gets smaller.

::: example ex:prp-difference (The gap of Rayleigh)
Nitrogen from the air has a mean of 2.31017 g with $u = 0.00004$ g, and nitrogen from compounds has 2.29947 g with $u = 0.00049$ g. How well is the difference known?

*In grams.* $\sqrt{0.00004^2 + 0.00049^2} = 0.00049$ g. The first doubt does not count.

*In percent.* The difference is 0.01070 g, so the doubt is $0.00049/0.01070 = 4.6$ percent.

The result is $0.0107 \pm 0.0005$ g.
:::

@fig:prp-three-views-difference looks at the same work from three sides.

::: figure fig:prp-three-views-difference {fig=f3-06-three-views-difference width=1}
Three views of the gap. You see two weighings that differ in the third digit. The particles are nearly all nitrogen in both globes, and one in about 85 is argon in the first. The symbols subtract the masses, and they add the squares of the doubts. Particles not to scale.
:::

Is a gap that is known to 5 percent bad? Not at all, if you ask the right question. It is 22 times larger than its uncertainty, so nobody can doubt that it is there. If you ask how *much* argon there is, the 5 percent will stay in your answer. We shall compute it in @sec:prp-argon.

You can foresee all this before you weigh. Say that both masses are known to 0.1 percent. @fig:prp-difference-gets-worse shows how good their difference is, for a second mass that comes closer and closer to the first.

::: figure fig:prp-difference-gets-worse {fig=f3-06-difference-gets-worse width=0.9}
The uncertainty of a difference $x - y$, in percent of the difference, when $x$ and $y$ are each known to 0.1 percent. As long as $y$ is small, the difference is as good as $x$. When $y$ reaches 99 percent of $x$, the doubt is a seventh of the difference.
:::

With $y$ at half of $x$ the difference is good to 0.2 percent. At 90 percent of $x$ it is 1.3 percent, and at 99 percent it is 14 percent. So before you plan a measurement, look at your formula. If it subtracts two numbers that are nearly equal, all the work is decided there.

## The price of a diamond {#sec:prp-diamond}

Chemists meet this again and again, because heats of reaction are mostly found as differences. Here is the most famous one. Diamond and graphite are both carbon. How much more energy is in the diamond?

In a calorimeter graphite does not turn into diamond, so nobody could measure this heat directly. But both burn. So the chemists of a national laboratory burned one after the other in a closed steel vessel and measured the heat. Both give the same gas, $\ce{CO2}$. If the diamond has more energy at the start, it must give more heat (@fig:prp-diamond-levels).

::: figure fig:prp-diamond-levels {fig=f3-06-diamond-levels width=0.9}
Two ways down to carbon dioxide. (a) The heats of burning, drawn to scale. (b) The two upper levels, 200 times larger, with the ± of the authors as bands. Data: [@prosen1944].
:::

::: example ex:prp-diamond (Diamond minus graphite)
In 1944 the best values for burning one mole of carbon were these, in the kilojoules of that time [@prosen1944]:

| Carbon burned | Heat given, kJ/mol | ±, kJ/mol | ±, percent |
| ------------- | -------- | ------ | ------ |
| diamond | 395.343 | 0.096 | 0.024 |
| graphite | 393.447 | 0.045 | 0.011 |

*The value.* $395.343 - 393.447 = 1.896$ kJ/mol.

*The uncertainty.* If the two have separate causes, it is $\sqrt{0.096^2 + 0.045^2} = 0.106$ kJ/mol. This is 5.6 percent of the result.
:::

The heats are good to one or two parts in ten thousand, and the result is good to one part in 18. The energy that separates the two sorts of carbon is 1.9 kJ/mol, half a percent of the heat of the fire.

Two remarks. The ± in this paper is not a standard uncertainty. Its authors gave about two of them, and Chapter 7 will speak of that. The rule of squares does not mind, as long as both numbers use the same kind of ±. And the authors themselves printed 0.085 and not 0.106. They knew something about the two numbers that we have not used. Keep this in mind. We come back to the diamond.

## Measure the gap, and not the two things {#sec:prp-measure-the-gap}

What do you do if your result is such a difference? A better balance helps, but it is the expensive way. The clever way is to make the small number the thing that the instrument sees.

- Rayleigh hung a second globe of equal size on the other arm of his balance (@fig:tru-dummy-globe). Then the balance did not carry the two pushes of the air to subtract them later. It never saw them.
- You want to know how much warmer the water in a cup has become. With two thermometers you subtract two readings with two different faults. With one thermometer you subtract two readings with one fault.
- You want to know by how much two rods differ in length. Do not measure both with a ruler. Stand them side by side, and measure the step between their ends (@fig:prp-step-between-rods).

::: figure fig:prp-step-between-rods {fig=f3-06-step-between-rods width=0.85}
Two ways to the same difference. (a) Two rods, each read to half a millimetre with a long ruler: the difference is $2.0 \pm 0.7$ mm. (b) The step between them, read once: $2.0 \pm 0.5$ mm with the same ruler, and $2.00 \pm 0.02$ mm with a calliper, which could never hold the rods. The numbers are made up.
:::

The idea is the same each time. A large number that you subtract later must never get into the reading.

::: check chk:sums-and-differences
1. Three masses have uncertainties of 2, 2 and 1 mg. How large is the uncertainty of their sum?
2. A bottle of sparkling water has a mass of 526 g, and an hour after opening it has 523 g. Each display has $u = 0.3$ g. How well do you know the mass of the gas that left?
3. Somebody says: "I subtract the empty flask, so its uncertainty is subtracted too." What do you answer, with the four boxes?
4. You know two numbers to 1 percent each, and the second is 80 percent of the first. How good is the difference?
:::
