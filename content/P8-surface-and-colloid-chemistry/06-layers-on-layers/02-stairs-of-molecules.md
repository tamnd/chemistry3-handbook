---
title: Stairs of Molecules
---

You have found the knee, and you have seen that it is round. The law of Chapter 5 cannot make such a curve. It ends at one full layer and stays there (@law:sts-langmuir). *Which one sentence of that law must we change, so that the curve goes on?*

## A molecule is a seat too {#sec:bet-seat-too}

Take the board of seats from Chapter 5 once more. The seats are all alike, and a molecule does not feel its neighbours at the side. We keep both. But we strike out the sentence "one seat, one molecule". Now a molecule that sits is itself a seat for the next one. On that one a third can sit, and so on. This is **multilayer adsorption**.

::: figure fig:bet-stairs {fig=p8-06-stairs width=1}
Eight molecules on eight seats, two times. Above, each seat has one. Below, some seats have a small tower and some have nothing. The amount of gas is the same.
:::

Look at the two rows for a moment. A balance that weighs the solid cannot tell them apart. Both hold the amount that would cover each seat once. Yet below three of the eight seats are empty. So we need a word for the *amount*, and it must not say where the molecules are.

::: definition def:bet-monolayer-capacity (Monolayer capacity) {lean="none: a definition"}
The **monolayer capacity** $n_\mathrm{m}$ of a solid is the amount of gas that would cover each of its seats with one molecule. We give it for one gram of the solid, in mmol/g.
:::

The word "would" is there on purpose. In general there is no pressure at which each seat has just one molecule. The first layer is not full when the second one begins.

Now count. Let $s_0$ be the share of the seats that are empty, $s_1$ the share with one molecule, $s_2$ the share with two, and so on. In the lower row $s_0 = 3/8$, $s_1 = 3/8$, $s_2 = 1/8$ and $s_3 = 1/8$. All shares together are 1.

## Two kinds of hold {#sec:bet-two-holds}

At rest, each kind of tower must gain as many as it loses. A molecule that lands on an empty seat makes an $s_1$ out of an $s_0$. A molecule that leaves such a seat does the opposite. When these two are equal, $s_1$ is a fixed number times $p\,s_0$, as in Chapter 5. In the same way $s_2$ is a fixed number times $p\,s_1$ (@fig:bet-balance).

::: figure fig:bet-balance {fig=p8-06-balance-of-each-layer width=1}
Each arrow to the right has an arrow to the left that is just as strong. The first pair has its own number, because the solid holds the molecule there. All later pairs share one number.
:::

How many such numbers are there? If each layer had its own, we would have a long list and no law. Stephen Brunauer, Paul Emmett and Edward Teller made it short with one bold assumption. *The first layer sits on the solid, and all later layers sit on their own kind.* So the first layer has a constant $K_1$. All later layers have one common constant $K_\mathrm{L}$, and it is that of the liquid.

What is the constant of the liquid? Here is a small and lovely step. Think of the liquid itself, with its vapour above it. At the vapour pressure $p_0$ the two are in balance: as many molecules land on the liquid as leave it. So at $p_0$ a layer is just as large as the one below it, and that says $K_\mathrm{L}\,p_0 = 1$. At any other pressure

$$ K_\mathrm{L}\,p = \frac{p}{p_0} = x. $$ {#eq:bet-liquid-hold}

The relative pressure $x$ is not only a handy scale. *It is the number that says how much of each layer stands on the layer below.* At $x = 0.5$ half of all molecules in the second layer carry one in the third. At $x = 1$ each layer is as large as the one before, and there is no end: the vapour turns into liquid.

For the first layer we need one number more. Write $K_1 = C\,K_\mathrm{L}$. The number $C$ says how many times better the solid holds a molecule than a molecule does. Then

$$ s_1 = C\,x\,s_0, \qquad s_2 = x\,s_1, \qquad s_3 = x\,s_2, \qquad \dots $$ {#eq:bet-balances}

## The sum of the row {#sec:bet-sum-of-the-row}

We want the amount $n$. The quick way is to count the molecules floor by floor. Let $\theta_1$ be the share of the seats that have *at least one* molecule. The second floor is $x$ times as large, because each step in @eq:bet-balances has the factor $x$. The third floor is $x^2$ times as large (@fig:bet-wall).

::: figure fig:bet-wall {fig=p8-06-sum-of-the-row width=1}
The floors of the towers, one above the other, drawn for $x = 0.5$. Lay them in one row, and they have a length with an end, though there are endlessly many of them.
:::

::: derivation thm:bet-equation (The BET equation) {lean="none: a geometric row, summed for x between 0 and 1"}
*All floors.* The floors make a geometric row, and for $x < 1$ it has a finite sum:
$$ \frac{n}{n_\mathrm{m}} = \theta_1\,(1 + x + x^2 + \dots) = \frac{\theta_1}{1-x}. $$ {#eq:bet-floors}

*The first floor.* It has all towers of one, two, three and more molecules:
$$ \theta_1 = s_1 + s_2 + s_3 + \dots = C x s_0\,(1 + x + x^2 + \dots) = \frac{C x\,s_0}{1-x}. $$

*The empty seats.* All that is not covered is empty, $s_0 = 1 - \theta_1$. Put this in and solve:
$$ s_0 = \frac{1-x}{1-x+Cx}, \qquad \theta_1 = \frac{C x}{1-x+Cx}. $$ {#eq:bet-empty}

*Together.* This is the **BET isotherm**, named after the three:
$$ n = \frac{n_\mathrm{m}\,C\,x}{(1-x)\,(1-x+Cx)}. $$ {#eq:bet-equation}
:::

Read it from the outside to the inside. The term $1-x+Cx$ belongs to the first floor, and it is Langmuir's law in a new coat. Divide the top and the bottom of $\theta_1$ by $1-x$, and you get $Cy/(1+Cy)$ with $y = x/(1-x)$. The other term, $1/(1-x)$, is all that stands on top. So *BET is Langmuir times the towers.*

::: example ex:bet-towers (Who sits on the silica?)
*Question.* For the silica of the last section a fit gives $n_\mathrm{m} = 2.22$ mmol/g and $C = 20.8$. (The next section shows how.) How much gas does the equation expect at $x = 0.20$, and how many seats are still empty there?

*Plan.* First $\theta_1$ from @eq:bet-empty, then the sum from @eq:bet-floors.

*Work.* $Cx = 4.16$, so $\theta_1 = 4.16/(0.80 + 4.16) = 0.839$. The amount is $n = 2.22 \times 0.839/0.80 = 2.33$ mmol/g.

*Check.* A measured point lies at $x = 0.198$ and has 2.32 mmol/g.

*What it means.* The solid holds *more* than one full layer, 1.05 times $n_\mathrm{m}$. Still 16 percent of its seats are empty. The rest of the gas stands on the second floor and above.
:::

## What *C* tells you {#sec:bet-what-c-tells}

When does the solid hold just the amount $n_\mathrm{m}$? Set $n = n_\mathrm{m}$ in @eq:bet-floors. Then $\theta_1 = 1-x$, so the empty share is $s_0 = x$. Put this into @eq:bet-empty and solve for $x$:

$$ x_\mathrm{m} = \frac{1}{1+\sqrt{C}}. $$ {#eq:bet-knee}

This is a pretty result. *At the knee the gauge for the relative pressure also shows the share of the empty seats.* With $C = 100$ both are 9 percent. With $C = 20.8$ both are 18 percent.

::: figure fig:bet-what-c {fig=p8-06-what-c-does interactive=what-c-does width=1}
The same solid with five floors of different strength. All five curves use the same $n_\mathrm{m}$. A dot marks the place where the amount of one full layer is held. Computed from @eq:bet-equation.
:::

Follow the curves in @fig:bet-what-c from below. With $C = 1$ the solid is no better than a molecule. The gas does not care where it lands, and the curve has no knee at all. A knee comes when $C$ is larger than 2. With $C = 500$ the first layer is nearly full at 4 percent of the vapour pressure. Then there is a long, calm stretch, and only then do the towers grow. So **a large *C* makes a sharp knee, and a sharp knee is a good place to count.**

What makes $C$ large? A deep valley. If the first layer and the liquid differ in nothing but their heat, then roughly

$$ C \approx \mathrm{e}^{(q_1 - q_\mathrm{L})/(RT)}, $$ {#eq:bet-c-heat}

where $q_1$ is the heat of the first layer and $q_\mathrm{L}$ is the heat that the gas gives when it becomes a liquid. For nitrogen $q_\mathrm{L}$ is 5.58 kJ/mol at its boiling point, 77.3 K [@rossini1952]. With $C = 20.8$ the difference is $RT \ln C = 0.643 \times 3.03 = 1.95$ kJ/mol (@fig:bet-strong-floor). *So little is enough.* In the cold of 77 K, two kJ/mol are three times $RT$, and the floor wins by a factor of twenty.

::: figure fig:bet-strong-floor {fig=p8-06-strong-floor-weak-stairs width=1}
One strong step, and then many equal weak ones. The first value comes from the $C$ of a fit and holds only roughly. The second is the measured heat of nitrogen [@rossini1952].
:::

This is the price of the bare surface, seen from the other side. A solid with naked seats pays less when it takes a cover. The first layer pays best, and so it comes first.

One thing $C$ cannot do. It cannot be negative, because $C$ is a quotient of two constants that are both positive. Keep this sentence. In @sec:bet-negative-c a computer will hand you a negative $C$ with a friendly face.

## Where the stairs break {#sec:bet-stairs-break}

Is the equation true? Let us ask the silica. We fit the two numbers between $x = 0.05$ and 0.30 and draw the curve all the way.

::: figure fig:bet-equation-and-silica {fig=p8-06-equation-and-silica width=1}
Nitrogen on silica at 77 K, points from the open data of pyGAPS [@pygaps2026]. In the stripe the curve and the points are one. At $x = 0.48$ the equation wants 4.1 mmol/g and the solid holds 3.7. At $x = 0.81$ it wants 11.5, and the solid holds 6.6.
:::

Up to 0.35 the curve is excellent. Beyond that the equation builds towers that the real solid does not have. Think of what we threw away. In our picture a lonely tower of five molecules stands there and feels nothing at its sides. In a real liquid a molecule has neighbours all around it, and they hold it. A tower with no neighbours falls down.

At the other end there are small faults too. Below $x = 0.05$ the points lie *above* the curve. Not all seats of a real solid are alike, and the best ones take their molecules first (@sec:sts-strong-first).

So the equation has a middle part where it is good, and two ends where it is not. This is why the word *window* is so important in the next two sections.

::: check chk:bet-stairs
1. Eight seats have towers of 2, 0, 0, 1, 4, 0, 1 and 0 molecules. What is $n/n_\mathrm{m}$? How many seats are empty?
2. Why is the constant for the second layer the same as for the seventh? Is this an observation or an assumption?
3. A gas has $C = 100$ on one solid and $C = 9$ on another. At which $x$ does each solid hold one full layer? How many seats are empty then?
4. At $x = 0.5$ you take away all towers except those with at least two molecules. Which share of the covered seats is left?
5. A friend says: "$C$ is large, so the solid has a large area." What do you answer?
:::
