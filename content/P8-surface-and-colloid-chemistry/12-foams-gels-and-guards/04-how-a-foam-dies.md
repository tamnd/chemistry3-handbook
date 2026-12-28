---
title: How a Foam Dies
---

A single film can live for minutes. A foam has thousands of them, and none of them stands by itself. They hang together at their edges, and there is where the end begins. *What does a foam die of?*

## Where three films meet {#sec:fom-three-films}

Look closely at the foam in a clear glass. The bubbles at the bottom are balls with much water between them. Higher up the water has run out, and the balls have become boxes with flat walls (@fig:fom-wet-dry).

::: figure fig:fom-wet-dry {fig=p8-12-wet-to-dry-foam width=1}
A foam in a glass, cut from top to bottom. Below, with more than about a third of liquid, the bubbles are balls that do not press on each other. Above, with a few percent, they are boxes. The blue threads between them hold nearly all of the water.
:::

The walls are thin and hold hardly any water. The water sits where the walls meet, in long channels with three sides that curve inwards. Such a channel is called a *border*. In the nineteenth century Joseph Plateau, a physicist in Ghent, found rules for the walls and borders [@wikipediaplateauslaws2026; @wikipediajosephplateau2026].

::: law law:fom-plateau (The rules of Plateau)
In a dry foam at rest

1. exactly *three* films meet in a border, at angles of 120°;
2. exactly *four* borders meet in a corner, at angles of 109.5°.
:::

::: figure fig:fom-plateau {fig=p8-12-rules-of-plateau width=1}
Left, three films and the border in which they meet, seen in space. Middle, the border cut across: three faces that curve inwards. Right, four borders in a corner. They point to the corners of a tetrahedron, as the four bonds of a carbon atom do.
:::

There is no four and no five, in no foam. If four films come together by accident, the border breaks up into two borders of three within a moment, because two short walls and a new one between them have less area than a cross. A foam does not know geometry. It only makes its surface small.

::: example ex:fom-angles (The two angles from a balance)
*Question.* Where do 120° and 109.5° come from?

*Plan.* Each film pulls with the same strength $2\gamma$ on the line in which they meet. Nothing moves, so the pulls add up to zero.

*Work.* Take three arrows of length 1 in a plane, $\vec e_1+\vec e_2+\vec e_3 = 0$. Multiply the sum with $\vec e_1$:
$$ 1 + 2\cos\alpha = 0 , \qquad \cos\alpha = -\tfrac12 , \qquad \alpha = 120° . $$
In a corner four arrows add up to zero, and by the same step
$$ 1 + 3\cos\beta = 0 , \qquad \cos\beta = -\tfrac13 , \qquad \beta = 109.5° . $$

*Check.* We have used that all angles between the arrows are equal. In a plane three equal pulls leave no other choice. In space four equal arrows can also balance in other ways, for example as a flat cross. But a cross has six films with angles of 90° and 180° between the borders, and with these no three films could meet at 120°.

*What it means.* The strength $2\gamma$ has dropped out. The angles are the same in beer, in soap and in the foam of the sea.
:::

## The border drinks {#sec:fom-border-drinks}

The wall is flat, so the pressure in its water is the pressure of the gas. The border is curved, and its faces bend towards the water. By Laplace (@thm:crv-laplace) the pressure in it is lower. A border is curved in one direction only, so there is one radius and no factor 2:
$$ p_\text{border} = p_\text{gas} - \frac{\gamma}{r} . $$ {#eq:fom-border}

::: example ex:fom-border (How hard does a border pull?)
*Question.* The faces of a border have the radius 0.5 mm, and the tension is 0.030 N/m. How much lower is the pressure in the border than in the wall beside it?

*Work.* $\gamma/r = 0.030/0.0005 = \qty{60}{Pa}$, the weight of 6 mm of water.

*Check.* With a radius of 0.05 mm it is 600 Pa. The border pulls harder, the more of its water it has lost.

*What it means.* No weight is needed for this. Water goes from each wall into its border also in a foam in space. The wall gets thin until its disjoining pressure is as large as the pull of the border (@def:fom-disjoining-pressure).
:::

::: figure fig:fom-border-drinks {fig=p8-12-border-drinks width=1}
Two walls and the border between them, in numbers. Water goes from the flat wall, where the pressure is that of the gas, into the border, where it is 60 Pa lower.
:::

## Three ways {#sec:fom-three-ways}

**It drains.** All borders together are a net of pipes, and it is open at the bottom.

::: definition def:fom-drainage (Drainage of a foam) {lean="none: a definition"}
**Foam drainage** is the flow of liquid out of a foam. The water goes from the walls into the borders and through the borders downwards.
:::

Take a border as a round pipe with the radius $r$, in which the water sticks to the wall. Its weight pushes and its friction holds back, and the mean speed is
$$ v = \frac{\rho g r^2}{8\eta} . $$ {#eq:fom-border-speed}

With $r = \qty{0.1}{mm}$ this gives 12 mm/s, and with 0.02 mm half a millimetre in a second. This is only an estimate. A border has three corners, it leans, and a wall of soap is no solid wall. But two things in it hold. The speed goes with the *square* of the width, so fine foams drain slowly. And it slows itself down: water leaves, the pipes get narrow, and what is left goes slower and slower.

It also has an end. The border pulls water up as a thin tube does. At a height $H$ above the liquid the balance is $\gamma/r = \rho g H$. At 1 cm this is a radius of 0.3 mm, at 10 cm 0.03 mm. *A foam that has drained is not empty. It is driest at the top.*

**It coarsens.** The gas goes from the bubbles with high pressure through the walls into those with low pressure. You know it from Chapter 2.

::: definition def:fom-coarsening (Coarsening of a foam) {lean="none: a definition"}
**Foam coarsening** is Ostwald ripening (@def:crv-ripening) with bubbles. The gas dissolves in the wall of a small bubble, crosses it and comes out in a larger one. No wall breaks.
:::

It is not size that counts first, but walls. In a flat foam, one layer of bubbles between two plates, all angles are 120°. A bubble with six straight walls fits with that. One with four must bend its walls outwards, so its pressure is higher, and it shrinks. One with eight bends them inwards and grows. *Six is the border between losing and winning* (@exr:fom-six-sides).

How fast it goes hangs on the gas. Carbon dioxide dissolves in water some fifty times better than nitrogen [@wikipediahenryslaw2026], so it goes through a wall much faster. Beer with nitrogen has a firm head with small bubbles [@wikipediabeerhead2026].

**It breaks.** A wall tears, and two bubbles are one. The films of Section 12.3 can last. What tears them is mostly something from outside. The top layer dries in the air. A speck of dust or a drop of fat pushes into the wall. Each break shakes its neighbours, so breaks come in crowds.

::: figure fig:fom-three-ways {fig=p8-12-three-ways-to-die width=1}
Three ways in which a foam gets old. *Drains:* the same bubbles, less water. *Coarsens:* fewer bubbles, and each wall is whole. *Breaks:* a wall is gone, and the foam sinks at the top.
:::

| | What moves | What you see | What slows it |
| :-- | :---------- | :----------- | :---------- |
| Drains | water, down | liquid at the bottom, dry boxes above | thick liquid, small bubbles |
| Coarsens | gas, through the walls | large bubbles, the height stays | a gas that dissolves badly |
| Breaks | nothing, a wall is gone | the top sinks | soap in store, no fat, moist air |

Table: The three ways, and how you tell them apart.

They help each other. Drainage makes thin walls, and gas goes faster through thin walls. Coarsening makes wide borders, and wide borders drain faster. Both make the foam large and dry, and large dry walls break.

## Which one rules here? {#sec:fom-which-rules}

*Beer.* The bubbles are large and the liquid is thin, so it drains in the first minute or two. The gas is carbon dioxide, so it coarsens at the same time. The protein from the malt holds the walls [@wikipediabeerhead2026]. The head goes down from the top, and where the glass has a trace of fat it is gone much sooner. One drop of oil that touches both faces of a wall has no soap at its rim that could hold it.

*Shaving foam.* It stands for an hour in the hand. The bubbles are tiny, so the pipes are narrow, and there is little gas in each. For such a foam @eq:fom-border-speed gives almost no flow. What is left is coarsening, and slowly the foam gets larger bubbles without a drop of water below it. We have found no open table with the sizes of its bubbles, so this is an argument and no measurement.

*Foam that stays.* Bread, beaten egg white from the oven and the foam in a mattress have found the only sure way. Their walls have become solid (@sec:yol-egg-foam).

In @lab:fom-life-of-a-foam you watch the first way with a pen and the second with a coin.

::: figure fig:fom-check-beer {fig=p8-12-check-beer width=1}
Three glasses for the questions below. Each had the same foam at the start.
:::

::: check chk:fom-beer (Check yourself)
1. Which of the three ways rules in each glass of @fig:fom-check-beer? Say what you look at.
2. The water of a foam is made twice as thick. Which of the three ways does this change at once?
3. Somebody draws a foam with four walls that meet in one line. What is wrong, and what would happen?
4. An astronaut makes a foam. Which of the three ways is missing?
:::
