---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Ask two things at each box: what is the balance, and what agrees? The text says which numbers are invented.

## First steps

::: exercise exr:eqs-two-balances {level=1 kind=computation}
A feed of 120 mol has 40 percent of A, and $\alpha = 2.5$. In one stage 40 mol of it become vapour.

- *(a)* Write down the balance of all moles and the balance of A.
- *(b)* Compute $x$ and $y$.
- *(c)* Test your result with the ratio in the vapour and the ratio in the liquid.
:::

::: exercise exr:eqs-seven-boxes {level=1 kind=context}
Which of these seven are a stage, and which are not? Give one reason for each.

- *(a)* A liquid mixture is boiled in a pot. The vapour stays over the liquid for a long time and then goes out through one pipe, while the liquid goes out through another.
- *(b)* Tap water runs over a soapy plate for one second.
- *(c)* A teabag hangs in a cup until the tea gets no darker. Then you take it out.
- *(d)* Two streams of water, one salty and one fresh, join and flow on as one.
- *(e)* A funnel with oil and water is shaken for a minute, and then the layers are drawn off one by one.
- *(f)* A sieve holds back the pebbles and lets the water pass.
- *(g)* A soapy shirt is pressed in a tub for ten minutes and then wrung out.
:::

::: exercise exr:eqs-lens-to-square {level=1 kind=data views=true}
These are five temperatures of the lens of benzene and toluene at 1.013 bar.

| $t$ in °C | $x$ | $y$ |
| ---: | ---: | ---: |
| 106.1 | 0.100 | 0.209 |
| 98.5 | 0.300 | 0.511 |
| 92.1 | 0.500 | 0.714 |
| 86.8 | 0.700 | 0.856 |
| 82.2 | 0.900 | 0.959 |

- *Curve:* draw the lens, and beside it the square with its diagonal. Join each pair of points in the lens with its one point in the square.
- *Symbols:* compute $\alpha$ for the first, the third and the last row. In which direction does it change?
- *Particles:* draw ten molecules of the liquid and ten of the vapour for the row with 92.1 °C.
:::

::: exercise exr:eqs-order-the-washes {level=1 kind=computation}
You have two volumes of clean water for each shirt, and one volume stays in the cloth. Compute what stays of the soap, and put the five ways in order.

- *(a)* once with two volumes
- *(b)* two parts of one volume each
- *(c)* three parts of two thirds of a volume each
- *(d)* two tubs in counter-flow
- *(e)* three tubs in counter-flow
:::

## Two ideas at once

::: exercise exr:eqs-on-a-mountain {level=2 kind=data}
On a mountain the air has 0.8 bar. There pure benzene boils at 72.6 °C and pure toluene at 102.5 °C. At 84.3 °C the vapour pressures are 1.151 bar and 0.449 bar.

- *(a)* Show that a mixture of half and half boils at 84.3 °C on the mountain.
- *(b)* Which vapour does it give? Compare it with the vapour at sea level.
- *(c)* What does this say about a column that works at a lower pressure? Name one gain. Which question would you ask before you decide?
:::

::: exercise exr:eqs-alpha-to-the-n {level=2 kind=derivation}
A chain of boilings begins with the mole fraction $x_0$, and each time only a trace becomes vapour.

- *(a)* Show that the number of boilings that lead to $x_n$ is
$$ n = \frac{\ln\left(\dfrac{x_n}{1 - x_n}\cdot\dfrac{1 - x_0}{x_0}\right)}{\ln\alpha} . $$
- *(b)* How many do you need from 5 percent to 95 percent for $\alpha = 2.5$, for 1.3 and for 1.05?
- *(c)* What does the formula say for $\alpha = 1$? And what does this mean?
:::

::: exercise exr:eqs-line-for-four {level=2 kind=computation}
Take $x_\mathrm{D} = 0.95$ and $\alpha = 2.5$ as in @ex:eqs-reflux-line, but now with $R = 4$.

- *(a)* Write down the operating line, and draw it with its two ends.
- *(b)* Compute $x$ on the first three floors.
- *(c)* Compare with $R = 2$. What did you get, and how much more vapour must be boiled for each mole of product?
:::

::: exercise exr:eqs-four-parts-or-five {level=2 kind=computation}
One shirt, three volumes of water, in parts.

- *(a)* What stays after four parts, and what after five? Is the fifth part worth the work?
- *(b)* Make the parts smaller and smaller. Show with a calculator that the result comes to rest near 5.0 percent. Which known number is it?
- *(c)* Three tubs in counter-flow leave 2.5 percent. How much water would you need in three parts to reach the same?
:::

::: exercise exr:eqs-lost-label {level=2 kind=data}
Somebody has done the chain of @ex:eqs-chain and kept a bottle of each leftover. One label is lost. A measurement gives the mole fraction 0.74 for this bottle.

::: figure fig:eqs-problem-lost-label {fig=t2-08-problem-lost-label width=1}
Each ring is one pot of the chain: its leftover to the right, its vapour upward. The numbers are left out.
:::

- *(a)* Which pot does the bottle come from? Which vapour left this pot?
- *(b)* How many moles are in the bottle?
- *(c)* Into which pot of a new chain would you pour it, and why?
:::

::: exercise exr:eqs-which-alpha {level=2 kind=data}
Somebody measured three pairs for one mixture. The numbers are invented.

| $x$ | 0.120 | 0.500 | 0.970 |
| --- | ---: | ---: | ---: |
| $y$ | 0.290 | 0.752 | 0.989 |

- *(a)* Compute $\alpha$ for each pair.
- *(b)* Each $y$ can be wrong by 0.005. Between which limits does each $\alpha$ lie?
- *(c)* Which value would you use for a column? Is there a sign that $\alpha$ changes with $x$?
:::

## A long way

::: exercise exr:eqs-little-water {level=3 kind=derivation}
Look at the counter-flow when the water is short.

- *(a)* Let $r = 1$, one volume of water for each shirt. What stays after $n$ tubs? Explain the result with the drops.
- *(b)* Let $r$ be less than 1. Show that with more and more tubs the share that stays comes to rest at $1 - r$.
- *(c)* Explain (b) with one sentence about the most that the water can carry away.
:::

::: exercise exr:eqs-equal-parts {level=3 kind=derivation}
You have $r$ volumes of water for one shirt and want to use them in two parts, $a$ and $r - a$.

- *(a)* Write down what stays after both.
- *(b)* Show that the least stays when both parts are equal.
- *(c)* Use (b) to show that the parts must be equal for any number of parts, too.
:::

::: exercise exr:eqs-plate-and-stage {level=3 kind=context}
Three pieces of equipment, with invented numbers. A tower with 20 trays does the work of 14 stages. A tower of 6 m that is filled with rings does the work of 12 stages. A thin tube of 25 m does the work of 90,000 stages.

- *(a)* In which of the three can you point at a stage?
- *(b)* What does one tray do? How long is the piece of the second tower and of the tube that does the work of one stage?
- *(c)* A friend says: "So the tube is thousands of times better than the tower." What does the tower do that the tube cannot?
- *(d)* Write a rule for the use of the words *tray*, *stage* and *plate*.
:::

::: exercise exr:eqs-one-distillation {level=3 kind=context}
**Can it be true?** A label says: "Pure, because it has been distilled once."

- *(a)* For half benzene and half toluene, what is the best that one boiling can do?
- *(b)* How large must $\alpha$ be so that one boiling of half and half gives 99 percent?
- *(c)* Now the liquid is salt water, and the vapour is the product. Is the label right now? Which $\alpha$ does this pair have?
- *(d)* Write a sentence for the label that is true in both cases.
:::

::: exercise exr:eqs-alpha-changes {level=3 kind=data}
**Break it.** Take the table of carbon disulfide and acetone in @lab:eqs-zawidzki.

- *(a)* Compute $\alpha$ from the first row, and use it as if it were a constant. Which $y$ does it foretell for $x = 0.612$? What was measured?
- *(b)* Take $\alpha = 2.52$ from the row with 35 percent. How many boilings from a trace would lead from 35 to 95 percent?
- *(c)* Draw the measured points and make the staircase with a ruler. Where are you after two boilings, and where does it end?
- *(d)* What is wrong with the sum in (b), although each step of it is right?
:::
