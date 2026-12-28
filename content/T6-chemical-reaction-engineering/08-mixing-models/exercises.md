---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Unless a problem says otherwise, reactions are of first order, the temperature is constant, and all of the tracer was found. All numbers without a source are invented.

## First steps

::: exercise exr:mdl-n-from-a-spread {level=1 kind=computation}
A curve has a mean of 12 minutes and a spread $\sigma$ of 4 minutes. A reaction with $k = \qty{0.25}{min^{-1}}$ will run in this vessel.

- *(a)* Which number of equal tanks looks like this?
- *(b)* How much reacts?
- *(c)* How much would react in one tank, and how much in an ideal tube, with the same mean?
- *(d)* Which share of the way from the tank to the tube has this vessel made?
:::

::: exercise exr:mdl-five-bags {level=1 kind=data}
A probe gave five shares. All molecules in a group stay for about the same time.

| Time in min | 1 | 2 | 3 | 5 | 8 |
| :-- | --: | --: | --: | --: | --: |
| Share | 0.1 | 0.3 | 0.3 | 0.2 | 0.1 |

- *(a)* Compute the conversion for $k = \qty{0.4}{min^{-1}}$ as in @fig:mdl-sum-in-a-table.
- *(b)* Compute the mean. What would a tube with this mean give?
- *(c)* Which two groups bring most of the A that is left?
- *(d)* You can make one group stay for twice as long. Which one do you choose?
:::

::: exercise exr:mdl-pond-or-pipe {level=1 kind=context}
Which of the models would you try first, a stirred tank, a row of tanks, a tube that smears, or pieces? Give one reason for each.

- *(a)* A round pond of two metres depth on a windy plain.
- *(b)* A pipeline of 40 km with a wild stream.
- *(c)* A basin with nine walls that make the water run to and fro.
- *(d)* An old tank in which the inlet pipe ends half a metre from the outlet, and whose floor nobody has cleaned.
:::

::: exercise exr:mdl-read-peclet {level=1 kind=computation views=true}
Use @fig:mdl-peclet-family.

- *Curve:* where does each of the five curves have its top? What happens to the place of the top when the Péclet number falls?
- *Particles:* draw a tube with twenty coloured molecules that came in together, half a mean time ago. Draw it for $\mathrm{Pe} = 200$ and for $\mathrm{Pe} = 1$.
- *Symbols:* compute $\sigma^2/\bar t^{\,2}$ for 200 and for 20 with @eq:mdl-spread-small, and for 1 with @eq:mdl-spread-closed. What would the short formula say for 1, and why must it be wrong?
:::

## Two ideas at once

::: exercise exr:mdl-one-point-six {level=2 kind=computation}
A stirred vessel has $N = 1.6$.

- *(a)* Compute the conversion for $k\bar t = 1$, 2, 4 and 10.
- *(b)* Do the same for one tank, for two tanks and for a tube.
- *(c)* For which of the four reactions does it matter most whether you know $N$? Compare what is *left*.
- *(d)* A person says: "With 1.6 tanks we are halfway between one tank and two." Is that right for $k\bar t = 10$?
:::

::: figure fig:mdl-problem-which-pieces {fig=t6-08-problem-which-pieces width=1}
The curve of a vessel with two hills.
:::

::: exercise exr:mdl-two-humps {level=2 kind=data}
A pulse comes out in two hills (@fig:mdl-problem-which-pieces). The first holds 0.3 of the tracer at about 2 minutes, the second 0.7 at about 8 minutes. Both are narrow.

- *(a)* Build this curve from ideal pieces. Draw the sketch of a vessel in steel that could do it.
- *(b)* Compute the mean, and the conversion for $k = \qty{0.3}{min^{-1}}$.
- *(c)* What would a tube with this mean give?
- *(d)* Compute $N$ from the spread. What does the row of $N$ tanks look like, and what is wrong with this model though its number is right?
- *(e)* The whole volume is 62 litres, and the flow is 10 L/min. How large are the two parts of the vessel?
:::

::: exercise exr:mdl-bags-second-order {level=2 kind=computation}
Take the pulse of ten rows, and a second-order reaction with $kc_0 = \qty{0.3}{min^{-1}}$.

- *(a)* Compute the conversion with closed bags.
- *(b)* Compute it for the earliest mixing, with a table as in @sec:mdl-two-limits.
- *(c)* What do you find if you use only the mean?
- *(d)* A buyer wants to know $X$ to 0.02. Is it worth finding out how the vessel mixes?
:::

::: exercise exr:mdl-tank-or-tube-first {level=2 kind=computation views=true}
A tank and a tube of the same volume stand in a row (@fig:mdl-early-or-late). The reaction is of second order, with $kc_0\tau = 2$ in each vessel.

- *Symbols:* compute the conversion for both orders.
- *Particles:* draw ten molecules of A in the first litre behind the inlet, for the tank first and for the tube first. Where does one of them have more neighbours of its own kind?
- *Curve:* draw the concentration of A along the way, for both orders, in one picture.
- *And then:* what changes in the three answers when the reaction is of first order?
:::

::: exercise exr:mdl-cut-tail-hides {level=2 kind=estimation}
Somebody recorded the pulse of ten rows and stopped after five minutes. He does not know what came later. He knows that 15 percent of the tracer is missing. Take $k = \qty{0.6}{min^{-1}}$.

- *(a)* How much A do the first five rows leave, counted on the whole feed?
- *(b)* The missing 15 percent have stayed for more than five minutes. What is the most, and what is the least A that they can bring?
- *(c)* Between which two values does $X$ lie?
- *(d)* He divides his five rows by 0.85, so that they add up to 1. Which $X$ does he find, and why is it worse than the range in *(c)*?
- *(e)* Would you say the same if the missing tracer had been lost at the *start* of the record?
:::

::: exercise exr:mdl-one-tank-and-a-bit {level=2 kind=context}
In a report stands: "We measured 1.60 tanks, so the vessel consists of one tank and a bit. We recommend to remove the bit."

- *(a)* What does $N = 1.60$ say, and what does it not say?
- *(b)* Name two vessels, built from pieces, that could have about this number. One of them is worse than one tank for a fast reaction.
- *(c)* What would you ask about the test before you talk about the vessel?
- *(d)* Write the sentence anew, so that you could sign it.
:::

## An evening each

::: exercise exr:mdl-unequal-tanks {level=3 kind=derivation}
Two stirred tanks in a row have the space times $\tau_1$ and $\tau_2$. They need not be equal.

- *(a)* Show that the spread of the row gives
$$ N = \frac{(\tau_1+\tau_2)^2}{\tau_1^2+\tau_2^2} . $$
- *(b)* Compute $N$ for tanks in the ratio 1:1, 2:1, 4:1 and 9:1. What happens when one of them is tiny?
- *(c)* For $k(\tau_1+\tau_2) = 2$ and a first-order reaction, compute the conversion for the ratios 1:1 and 4:1, exactly and from $N$.
- *(d)* Which cut of a given volume into two stirred parts is best for a first-order reaction? Prove it.
:::

::: exercise exr:mdl-order-does-not-matter {level=3 kind=derivation}
Several vessels stand in a row. A first-order reaction with one $k$ runs in all of them.

- *(a)* A molecule stays for $t_1$ in the first and for $t_2$ in the second vessel, and the two times have nothing to do with each other. Show that the share that is left is the product of the shares of the two.
- *(b)* Why does it follow that the order of the vessels does not matter?
- *(c)* Where in the proof did you use that the reaction is of first order? Show the step that breaks for second order.
- *(d)* The second vessel is warmer, so its $k$ is larger. Does the order of the vessels matter now? And does the curve of the whole row still give the conversion?
:::

::: exercise exr:mdl-half-order {level=3 kind=derivation}
A reaction has the rate $r = k\sqrt c$. It runs in a vessel with the curve of an ideal tank. Write $d$ for $k\tau/\sqrt{c_0}$ and $y$ for $c/c_0$.

- *(a)* Show that a batch leaves $y = (1-dt/2\tau)^2$, and nothing after $t = 2\tau/d$.
- *(b)* Find $X$ when all is mixed, for $d = 1$.
- *(c)* Write down the sum over closed bags for $d = 1$ and compute it, by hand with strips or by an integral.
- *(d)* Compare with @fig:mdl-order-decides. Why do the closed bags lose here, and win for second order? Draw the rate against the concentration for both orders, and look at how the curves bend.
- *(e)* In the closed bags some molecules pay for their long stay with nothing. Which ones?
:::

::: exercise exr:mdl-test-3-4 {level=3 kind=data}
Test 3.4 from Sheffield had 584 mL of water, and the meter showed 0.60 L/min [@bangertdata2026]. The 6.5 g of salt went in at the time zero. We chose eighteen of its readings and took the first one in clear water as zero.

| $t$, s | 0 | 4 | 6 | 8 | 10 | 14 | 20 | 30 | 40 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| $c$, g/L | 0 | 0.35 | 4.74 | 7.33 | 7.91 | 7.68 | 6.98 | 5.81 | 4.87 |

| $t$, s | 50 | 60 | 80 | 100 | 130 | 160 | 200 | 250 | 294 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| $c$, g/L | 4.02 | 3.31 | 2.25 | 1.49 | 0.77 | 0.37 | 0.13 | 0.03 | 0.02 |

- *(a)* How much of the salt was found? Compare the mean with the space time.
- *(b)* Compute $N$, and the conversion of a first-order reaction with $k\tau = 2$ from the sum over the ages.
- *(c)* In test 3.1 one wrong meter could explain both gaps. Can it do so here?
- *(d)* Give the conversion as a range, with the largest doubt.
- *(e)* The two tests had the same large stirrer, and it turned at nearly the same speed. What did you expect for $N$ of both, and what do the two records say?
:::

::: exercise exr:mdl-feed-pipe {level=3 kind=derivation views=true}
Between the place where a pulse goes in and the probe there is more than the vessel. A pipe leads in and another one leads out.

- *Symbols:* the times in the pipe and in the vessel have nothing to do with each other. What do you measure as mean and as $\sigma^2$ when the pipe has $\bar t_\mathrm{p}$ and $\sigma_\mathrm{p}$? Write down the $\bar t$ and the $\sigma^2$ of the vessel.
- *Numbers:* a stirred tank has a mean of 10 minutes. The pipes are ideal tubes with 2 minutes in all. Which $N$ does somebody find who forgets the pipes? Which conversion does he predict with $k = \qty{0.2}{min^{-1}}$, if nothing reacts in the pipes, and what is the truth?
- *A pulse that is no needle:* the tracer goes in evenly during the time $T$. Show that this adds $T^2/12$ to $\sigma^2$, and $T/2$ to the mean.
- *Curve:* draw the curve of the tank by itself, and the one that the probe sees.
- *Particles:* in the lab with the sand each cup collects a whole portion, too. Why does this widen the hill once more?
:::

::: exercise exr:mdl-letter-to-a-client {level=3 kind=context}
A dairy wants to clean its used water in a tank that it already has. An expert made a pulse test with salt. His report has one line: "$N = 2.3$, conversion 0.763 for $k\tau = 2$."

- *(a)* Check the number 0.763 with the row of tanks.
- *(b)* Make a list of what the report does not say. Order it by how much it could change the result.
- *(c)* On your question he sends you three more numbers: 71 percent of the salt was found, the mean was 0.80 of the space time, and the test ran at half of the flow that the dairy needs. For each of them say what it does to 0.763: raise it, lower it, or make it uncertain.
- *(d)* The microbes in the tank do not work by first order when the water is dirty. Then their rate hardly depends on the concentration. What does this change in the calculation?
- *(e)* Write a letter of at most 200 words to the dairy. It has the range, the largest doubt, the next measurement, and one sentence on what the dairy can decide today. The reader of the letter knows milk, and no chemistry.
:::
