---
title: First bubble, last drop
---

Pure water boils at one temperature under one pressure. It has a point. A mixture has no point. It has a *stretch*: the first bubble comes at one pressure and the last drop goes at another, and in between both layers live together.

Imagine a tank with a movable lid, a piston. In it is a gas, half propane and half butane, and the walls keep it at 20 °C. The piston comes down slowly. This is an experiment for the head and for a plant with trained people. Nobody presses such gases together at home.

::: figure fig:fls-five-pictures-of-one-squeeze {fig=t1-07-five-pictures-of-one-squeeze width=1}
One tank at five pressures, with the same 24 molecules in all. Red is propane, grey is butane. Count propane in the liquid of the third tank and in its vapour.
:::

## Five moments {#sec:fls-five-moments}

- *At 2.5 bar* everything is gas. The gauge climbs as the piston comes down.
- *At 3.33 bar* the first drop appears on the wall. It is not half and half. It has 80 percent butane, because butane is the one that likes the liquid.
- *At 4.2 bar* there is a layer of liquid, and the vapour has got richer in propane, since so much butane has left it.
- *At 5.22 bar* the last bubble hangs under the lid. It has 80 percent propane, and the liquid is now half and half.
- *Above that* everything is liquid, and the gauge jumps up, because a liquid hardly gives way.

In a pure substance all of this would happen at *one* pressure. Here it takes from 3.33 to 5.22 bar. And in each moment between, *both* layers have a mixture of their own, and both mixtures change.

::: definition def:fls-bubble-point (Bubble point and dew point of a mixture) {lean="none: a definition, with nothing to prove"}
Take a mixture at a fixed temperature. The pressure at which its liquid makes the first bubble is the **bubble point** of the mixture. The pressure at which its vapour makes the first drop is its **dew point**. At a fixed pressure, both words stand for a temperature in the same way.
:::

You know the dew point from moist air (Chapter 6). It is the same idea: the first drop. In air only the water could become a drop. Here both substances take part, and the drop has a mixture.

## Two pressures from two sums {#sec:fls-two-sums}

*The first bubble.* Almost everything is still liquid. So the liquid has the mixture of the feed, and you can put $z$ in the place of $x$ in the straight line:
$$ p_\mathrm{bubble} = z_\mathrm{A}\,p_\mathrm{A}^* + z_\mathrm{B}\,p_\mathrm{B}^* . $$ {#eq:fls-bubble}

*The last drop.* Now almost everything is vapour, so $y = z$. In the drop is $x_\mathrm{J} = z_\mathrm{J}\,p/p_\mathrm{J}^*$. You do not know the pressure yet. But you know that the shares of the drop add up to 1:
$$ \frac{z_\mathrm{A}\,p}{p_\mathrm{A}^*} + \frac{z_\mathrm{B}\,p}{p_\mathrm{B}^*} = 1, \qquad\text{so}\qquad \frac{1}{p_\mathrm{dew}} = \frac{z_\mathrm{A}}{p_\mathrm{A}^*} + \frac{z_\mathrm{B}}{p_\mathrm{B}^*} . $$ {#eq:fls-dew}

::: example ex:fls-lens (Half propane, half butane, 20 °C)
*First bubble:* $p = 0.50 \times 8.36 + 0.50 \times 2.08 = \qty{5.22}{bar}$. In the bubble is $0.50 \times 8.36/5.22 = 0.80$ of propane.

*Last drop:* $1/p = 0.50/8.36 + 0.50/2.08 = 0.300$, so $p = \qty{3.33}{bar}$. In the drop is $0.50 \times 3.33/8.36 = 0.20$ of propane.

*Look back.* The bubble has 80 percent propane, and the drop has 80 percent butane. This mirror is an accident of the half and half. The dew point is not the middle of the two pure pressures. It is lower, because a small amount of butane is enough to make a drop.
:::

## The lens {#sec:fls-lens}

Do this for every mixture from pure butane to pure propane, and draw both pressures over the share of propane. You get two lines that meet at the two ends. The upper one is straight, the lower one sags. The area between them looks like a lens, and it has the same name.

::: figure fig:fls-lens-of-pressure {fig=t1-07-lens-of-pressure width=1 interactive=fls-squeeze-the-mixture}
The lens for propane and butane at 20 °C. Above it everything is liquid, below it everything is vapour, and inside there are two layers. Slide the pressure up and watch the drops come. In print: the way of the five moments goes straight up at the share 0.50.
:::

Read the lens from below. The way of @sec:fls-five-moments goes straight up, because the piston does not change what is in the tank. It enters the lens at the lower line: first drop. It leaves the lens at the upper line: last bubble.

> **Pressure up means liquid.** In this drawing the liquid is on *top*. Do not mix it up with the tank, where the liquid is at the bottom. The drawing has no top and bottom of a tank. It has a pressure that grows upward.

## One point, two ends, two arms {#sec:fls-two-arms}

Now the best part. Put a point into the lens: a tank with $z = 0.50$ at 4.2 bar. Its two layers have the same pressure. So go straight to the left and straight to the right until you hit the lines.

::: figure fig:fls-read-the-lens {fig=t1-07-read-the-lens width=1}
The point is the whole tank. The left end of the line is its liquid, the right end its vapour. The arm on the left is a little shorter than the arm on the right, so there is a little less vapour than liquid.
:::

On the upper line you read the liquid, $x = 0.34$. On the lower line you read the vapour, $y = 0.67$. The feed is between them. It must be, because it is a mixture of the two.

And how much is there of each? Think of a plank with the feed as its support. If there were only vapour, the point would sit at the vapour end. If there were only liquid, it would sit at the liquid end. The point has gone from the liquid end the way $z - x$, out of the whole way $y - x$. So the share of vapour is
$$ \beta = \frac{z - x}{y - x} . $$ {#eq:fls-arms}

Here this is $(0.500 - 0.338)/(0.672 - 0.338) = 0.49$. Almost half of the molecules are vapour. This is nothing new. It is the balance of Chapter 3 for one substance, and @sec:fls-one-tank-three-streams makes it again with streams. Which arm belongs to what? *The arm on the other side counts.* The vapour has the arm that ends at the liquid. When you are not sure, move the point in your head toward the vapour end, and ask which arm grows.

::: figure fig:fls-check-lens {fig=t1-07-check-lens width=1}
For the questions. Three points in one lens, and three tanks.
:::

::: check chk:fls-lens
1. Which tank in @fig:fls-check-lens belongs to which point?
2. A liquid with 30 percent propane stands at 20 °C under 7 bar. The pressure falls slowly. At which pressure does the first bubble come?
3. Point 2 in @fig:fls-check-lens moves straight down, and stays in the lens. Does the *liquid* get richer in propane or poorer? And the vapour?
4. A tank has a point inside the lens. Somebody says: "The liquid has 34 percent and the vapour 67, so in the whole tank there are 50.5 percent." What is wrong?
:::
