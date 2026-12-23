---
title: The shape of not knowing
---

"Within 4 percent" is a promise about the edges. It tells you nothing about the inside. Where in this range is your syringe? If you had to bet, would you bet on the middle?

You need a typical distance, and it depends on the answer. So draw a picture of what you know, with the height at each place for how likely you find it.

## Flat {#sec:bud-flat}

You know the two edges and nothing else. Then no place is better than another one, and the picture is a flat block. You have met it before. When a display has steps of width $d$, the true value can be anywhere in the step, and @eq:val-step gave $d/\sqrt{12}$ for the typical distance. Nothing in that derivation spoke of a display. It holds for any flat block of the width $d$.

A limit of ±$a$ is a block of the width $2a$. So
$$ u = \frac{2a}{\sqrt{12}} = \frac{a}{\sqrt{3}} = \qty{0.58}{}\,a. $$ {#eq:bud-flat}

For the marks of the syringe that is $4/\sqrt{3} = 2.3$ percent, and for our guess about the scale $2/\sqrt{3} = 1.2$ percent. The temperature takes one step more. Water has 0.99878 g/mL at 17 °C and 0.99754 at 23 °C [@nistfluid2026]. The first is 0.06 percent above the value for 20 °C, and the second 0.07 percent below. So $a$ is 0.06 percent, and $u$ is 0.04 percent.

The guide to uncertainty gives the same rule for all cases in which you know only the limits [@jcgm2008, 4.3.7].

## A triangle {#sec:bud-triangle}

Often you do know a little more. A maker of flasks aims at the line. Most flasks come out close to it, few come near the edge, and those beyond the edge are thrown away. Then the middle is more likely than the edges, and a flat block is too gloomy.

How much smaller is the typical distance? Let us take the simplest shape that has a top in the middle, a triangle. We could compute it with an integral. But there is a way that uses only what you know, and it starts with two dice.

One die is flat: each number from 1 to 6 is equally likely. Now throw two and add them. There is one way to get 2 and one way to get 12. For 7 there are six ways. @fig:bud-two-dice shows all 36, and there is the triangle.

::: figure fig:bud-two-dice {fig=f3-05-two-dice width=0.85}
The 36 ways in which two dice can fall, sorted by their sum. Two flat things, added, make a triangle.
:::

::: derivation der:bud-triangle (The typical distance of a triangle) {lean="none: rests on the rule that the squares of independent errors add"}
1. Take two doubts that do not know of each other. Each is flat, from $-a/2$ to $+a/2$.
2. Their sum lies between $-a$ and $+a$. As with the dice, it is mostly near the middle, and its shape is a triangle with the half width $a$.
3. By @eq:bud-flat the square of each flat one is $\frac{1}{3}\left(\frac{a}{2}\right)^2 = \frac{a^2}{12}$.
4. The two do not know of each other, so their squares add, as in @eq:sca-squares-add: $\frac{a^2}{12} + \frac{a^2}{12} = \frac{a^2}{6}$.
5. The root is the standard uncertainty of the triangle:
$$ u = \frac{a}{\sqrt{6}} = \qty{0.41}{}\,a. $$ {#eq:bud-triangle}
:::

Test it with the dice. One die has the mean square distance $\frac{35}{12} = 2.92$ from its mean 3.5. For two dice you can count all 36 cases, and you find 5.83. That is two times as much, as step 4 says. @fig:bud-flat-and-triangle puts the two shapes side by side, with a third one that we need in a moment.

::: figure fig:bud-flat-and-triangle {fig=f3-05-flat-and-triangle width=0.95}
Three pictures of "within ±a". Flat: all places are equally likely. Triangle: the middle is more likely. Two spikes: it is one edge or the other. The dark piece on the axis is one standard uncertainty.
:::

Which of the two do you take? At stake is 0.58 against 0.41. A guide for chemical laboratories works out a flask whose maker says "100 mL ± 0.1 mL". It takes the triangle, "because in an effective production process, the nominal value is more likely than extremes" [@ellison2012, example A1]. For our syringe we keep the flat shape. We know a limit from a standard and nothing about the factory. There is no proof for either choice. Say which one you took, and your reader can follow.

## Two spikes {#sec:bud-two-spikes}

Now back to the rod of Chapter 4. Its label says 0.0678 percent of magnesium, and that is halfway between the two rounds. One round is right, or the other one, and we did not know which. Then the true value sits 0.0011 percent above the label or 0.0011 below, and nothing speaks for the middle.

This is a third shape: two spikes and a hole between them. Its typical distance needs no computation. If you are off, you are off by $a$, each time. So $u = a = 0.0011$ percent, with no root to make it smaller.

But is the picture right? Perhaps both rounds are wrong, and the truth lies somewhere between them. Then the block is flat, and $u = 0.0011/\sqrt{3} = 0.0006$ percent. The table does not tell. We took the spikes in Chapter 4 because they fit what we know: something changed between the rounds, and before or after the change the work may have been right. @fig:bud-rod-two-spikes has both pictures.

::: figure fig:bud-rod-two-spikes {fig=f3-05-rod-two-spikes width=0.85}
What we know about the shift of the rod, drawn in two ways. (a) One of the two rounds is right. (b) The truth lies anywhere between the two. The dots are the means of the rounds. Data: [@youden1984, Table 6].
:::

You see that a shape is a sentence about what you know. If you cannot say the sentence, you have no reason for the shape. In most cases the choice changes $u$ by less than a factor of two. A line that you left out can change it by ten.

## Two doubts of one flask {#sec:bud-flask}

::: example ex:bud-flask (A flask in a cool room)
A flask of 100 mL has been made for 20 °C, and the maker allows an error of 0.08 mL [@hughes1959]. You fill it up to the line with water in a room between 17 and 23 °C. Which volume would this water have at 20 °C, and how well do you know it?

*The maker.* We know a limit, and the maker aims at the middle. We take the triangle: $0.08/\sqrt{6} = 0.033$ mL.

*The temperature.* Between 17 and 23 °C the volume of the same water changes by 0.12 percent, so $a = 0.062$ mL. All temperatures between are equally likely for us, and the flat shape gives $0.062/\sqrt{3} = 0.036$ mL. The glass grows too, but far less than the water, and we leave it out.

*Together.* The two do not know of each other: $\sqrt{0.033^2 + 0.036^2} = 0.048$ mL. The middle of both ranges is our best value, so the water has $100.00 \pm 0.05$ mL.
:::

The room counts as much as the maker (@fig:bud-flask-between-two-temperatures). A better flask would help little. A thermometer would help more, and it costs less.

::: figure fig:bud-flask-between-two-temperatures {fig=f3-05-flask-between-two-temperatures width=0.85}
The volume that 100 mL of water at 20 °C take at other temperatures. The band is what the maker of the flask allows. In the room of the example (between the thin lines) the water moves by three quarters of the width of the band. Data: [@nistfluid2026].
:::

## Do not pay twice {#sec:bud-pay-twice}

One trap is left. The 20 fills of Chapter 3 were weighed on a scale with steps of 0.1 g. So the steps have already helped to make the 0.097 g. If you now add a line for the steps to each fill, you count the same doubt twice [@jcgm2008, 4.3.10].

In the cup of this chapter the scale is read only two times, at zero and after the last fill. Each reading leaves $0.1/\sqrt{12} = 0.029$ g, and the two together leave $\sqrt{2} \times 0.029 = 0.04$ g, or 0.08 percent. Strictly, a part of this sits in the 0.097 g already. We let it stand, for you will see in a moment that it makes no difference. When two such lines are large, sort it out: what the repeats have seen does not get a second line.

::: check chk:the-shape-of-not-knowing
1. A thermometer is good to ±0.5 °C, and you know nothing else. What is its standard uncertainty?
2. The same thermometer, but you know that nine of ten come within ±0.2 °C. Is the flat shape too large or too small now?
3. Throw three dice and add them. Is the shape still a triangle? @sec:where-the-bell-comes-from may help.
4. A scale switches itself between two settings that differ by 0.4 g, and you do not know which one is on. You report the mean of the two. What is $u$?
:::
