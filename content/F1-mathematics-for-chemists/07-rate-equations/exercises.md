---
title: Problems
---

One star is a first step. Two stars need two ideas. Three stars can take an evening, and each of them has a hint in the solutions. Before you calculate, read the equation. Does the curve go up or down, and where does it rest? Write this down first, and your result has something to agree with. All flasks, tanks and nuclei here are sums on paper.

## First steps

::: exercise exr:req-fields {level=1 kind=data views=true}
@fig:req-prob-field has three slope fields, and here are four rules: (1) $0.6 - 0.2\,c$, (2) $0.8 - 0.2\,t$, (3) $-0.25\,c$, (4) $0.2\,c$. Each is the right side of an equation $\mathrm{d}c/\mathrm{d}t = \ldots$, with $c$ in mol/L and $t$ in hours. Which rule belongs to which field? One rule is left over. Draw its short lines at the heights 0, 1, 2 and 4, and one curve that follows them.
:::

::: figure fig:req-prob-field {fig=f1-07-prob-field width=1}
For @exr:req-fields. Three slope fields without their equations.
:::

::: exercise exr:req-test-it {level=1 kind=derivation}
A catalyst gets better with time, and somebody writes $\mathrm{d}c/\mathrm{d}t = -a\,t\,c$. A friend offers the solution $c = c_0\,\mathrm{e}^{-at^2/2}$. Test it: take the slope and put it back. Is the start right? What is the unit of $a$? Does this curve have a half-life that stays the same?
:::

::: exercise exr:req-two-lives {level=1 kind=computation}
A substance in water breaks down by a first-order reaction. After 30 minutes 12 percent of it are gone. Find $k$, the half-life and the mean life. When is 1 percent left?
:::

::: exercise exr:req-which-is-b {level=1 kind=data}
@fig:req-prob-curves has four curves without names. Three of them are A, B and C of one chain A → B → C. The fourth comes from another flask. Which one is it, and how do you see it? Read off the time at which there is most of B, and the amounts of A and B at that time. What is $k_2/k_1$? Now use the half-life of A and find both constants.
:::

::: figure fig:req-prob-curves {fig=f1-07-prob-curves width=1}
For @exr:req-which-is-b. Four amounts, in percent of the start.
:::

::: exercise exr:req-pond {level=1 kind=computation}
A pond holds \qty{2000}{m^3}. A stream brings \qty{100}{m^3} a day, and as much runs out on the other side. The water of the stream has \qty{0.30}{mg/L} of a weedkiller, and in the pond the weedkiller breaks down with $k = 0.10$ per day. At which concentration does the pond come to rest? It starts clean. When is half of this value reached? Then the farmer upstream stops using the weedkiller. How long does it take until the pond has half of its resting value again?
:::

::: exercise exr:req-boxes {level=1 kind=context views=true}
Draw the boxes and arrows, as in @fig:req-chain-boxes, for each of these three sets. Write the rate on each arrow. Which sum stays constant?

(a) $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k_1[\mathrm{A}] - k_2[\mathrm{A}]$, $\quad\mathrm{d}[\mathrm{B}]/\mathrm{d}t = k_1[\mathrm{A}]$, $\quad\mathrm{d}[\mathrm{C}]/\mathrm{d}t = k_2[\mathrm{A}]$.

(b) $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k_1[\mathrm{A}] + k_\mathrm{r}[\mathrm{B}]$, $\quad\mathrm{d}[\mathrm{B}]/\mathrm{d}t = k_1[\mathrm{A}] - k_\mathrm{r}[\mathrm{B}] - k_2[\mathrm{B}]$, $\quad\mathrm{d}[\mathrm{C}]/\mathrm{d}t = k_2[\mathrm{B}]$.

(c) $\mathrm{d}[\mathrm{A}]/\mathrm{d}t = -k_\mathrm{II}[\mathrm{A}]^2$, $\quad\mathrm{d}[\mathrm{B}]/\mathrm{d}t = \tfrac12 k_\mathrm{II}[\mathrm{A}]^2$.
:::

::: exercise exr:req-ninety {level=1 kind=computation}
Two reactions have the same start and the same first half-life of 10 minutes. One is of first order and the other of second order. When are 90 percent gone, and when 99 percent? What happens to each of the two half-lives if you start with half the concentration?
:::

::: exercise exr:req-say-it {level=1 kind=context}
Say $k_2[\mathrm{B}] = k_1[\mathrm{A}]$ in words, without a letter and without the word "constant". For the chain A → B → C, when is it exactly true, and when nearly? Does it say that there is as much B as A? The line $k_\mathrm{r}[\mathrm{B}] = k_\mathrm{f}[\mathrm{A}]$ for A ⇌ B looks the same. What is different in the flask?
:::

## Two ideas at once

::: exercise exr:req-best-stop {level=2 kind=computation}
In A → B → C the half-lives are 2.0 h for A and 5.0 h for B, and B is the product that a chemist wants. When should the reaction be stopped, and how much B is there then, in percent of the start? The chemist is one hour late. Is this a disaster? What would be the best time and the best amount if the two half-lives changed places?
:::

::: exercise exr:req-tea {level=2 kind=context}
A cup of tea has 85 °C, the room has 20 °C, and $k$ is 0.030 per minute. Find the temperature after 20 minutes. When has the tea 60 °C? A friend says: "The temperature halves every 23 minutes, because $\ln 2/0.030 = 23$. So after 23 minutes it is 42.5 °C." What does halve every 23 minutes?
:::

::: exercise exr:req-milk {level=2 kind=estimation}
You want to drink the tea of @exr:req-tea in ten minutes, with milk, and as hot as possible. Does the milk go in now or in ten minutes? Guess first. Then calculate, with 200 mL of tea and 40 mL of milk of 5 °C from the refrigerator. Take milk and tea to need the same heat per millilitre and degree, and use $k = 0.030$ per minute in both cases. @fig:req-prob-tea shows the two ways. How does the answer change if the milk has the temperature of the room? And what if the fuller cup cools with a smaller $k$?
:::

::: figure fig:req-prob-tea {fig=f1-07-prob-tea width=1}
For @exr:req-milk. The same tea and the same milk, in two orders.
:::

::: exercise exr:req-wrong-separation {level=2 kind=derivation}
Something is made at the steady rate $r_0$ and used up in first order, $\mathrm{d}c/\mathrm{d}t = r_0 - k\,c$. A friend solves it in three lines:
$$ \frac{\mathrm{d}c}{c} = (r_0 - k)\,\mathrm{d}t, \qquad \ln\frac{c}{c_0} = (r_0 - k)\,t, \qquad c = c_0\,\mathrm{e}^{(r_0 - k)t}. $$
Find two signs in the last line that something is wrong, without looking at the steps. Then find the step with the mistake, and give the right solution for $c_0 = 0$.
:::

::: exercise exr:req-early-c {level=2 kind=derivation}
At the start of A → B → C the curve of C is flat. How does it begin? For a short time you may take $[\mathrm{A}]$ as constant and forget the loss of B. Show that then $[\mathrm{C}] = \tfrac12 k_1k_2[\mathrm{A}]_0\,t^2$. Compare it with the 64 molecules of @ex:req-chain after 1 and after 4 minutes. What power of the time do you expect for the last substance of A → B → C → D?
:::

::: exercise exr:req-lead {level=2 kind=data}
Lead-210 turns into bismuth-210, this into polonium-210, and this into lead-206, which is stable. The half-lives are 22.23 years, 5.012 days and 138.38 days [@lnhb]. At the start there is pure lead-210. (a) After what time has the bismuth 99 percent of the activity that it gets in the long run? (b) Leave out the bismuth step and calculate the activity of the polonium after 30 days and after 365 days, in percent of the lead at the start. (c) With all three steps the result is 10.8 and 81.7 percent. Where is the short way good, and where is it not? (d) Which activity is larger after five years, that of the lead or that of the polonium?
:::

::: exercise exr:req-two-tanks {level=2 kind=derivation}
Two stirred tanks stand in a row, as in @fig:req-prob-tank. Each holds 100 L, and clean water flows through both at 5.0 L/min. Nothing reacts. At the start there are 20 g of a dye in the first tank. Write the rule for the dye in each tank. Which chain is this? When is the water that leaves the second tank darkest, and what is its concentration then? Now let the second tank hold only 50 L. When is it darkest, and how dark? Does it matter which of the two tanks comes first?
:::

::: figure fig:req-prob-tank {fig=f1-07-prob-tank width=1}
For @exr:req-two-tanks. The dye is in the first tank, and clean water comes in.
:::

::: exercise exr:req-second-wash {level=2 kind=context}
The column of @sec:req-generator is washed at eight in the morning. The hospital wants a second wash on the same day, and the next one is at eight on the following morning. In the moving version of @fig:req-generator-curve you can choose the hour. When do the two washes together give the most, and how much is it compared with one wash a day? Why is it less than twice as much? A wash at five in the afternoon fits the working day better. How much do you lose?
:::

## An evening each

::: exercise exr:req-exposure {level=3 kind=data}
In @sec:req-decide one suspect was left: the rod stood in the gas for ten minutes, and our formula lets the whole deposit come at one moment. Do it properly. Let the gas put A on the rod at a steady rate during the time $\theta$. Let $t$ be the time after the rod has come out.

*(a)* Add up the contributions of all moments and show that the activity is proportional to $g_1\,\mathrm{e}^{-k_1t} - g_2\,\mathrm{e}^{-k_2t}$, with $g = (1 - \mathrm{e}^{-k\theta})/k$ for each constant. (b) Show that for small $k\theta$ this is the old curve with $t + \theta/2$ in the place of $t$. (c) Take the half-lives of today, 637.8 and 60.54 min. Calculate the six shares for a clock that starts when the rod goes in, and for one that starts when it comes out. Find the misfit with the readings of @ex:req-misfit in both cases. Is the suspect guilty?
:::

::: exercise exr:req-way-back {level=3 kind=derivation}
Let B go back to A as well: A → B with $k_1$, B → A with $k_\mathrm{r}$, and B → C with $k_2$. At the start there is only A.

*(a)* Write the rules for A and B. (b) Try $[\mathrm{A}] = a\,\mathrm{e}^{-\lambda t}$ and $[\mathrm{B}] = b\,\mathrm{e}^{-\lambda t}$ with the same $\lambda$ in both. Which quadratic equation must $\lambda$ obey? (c) Solve it for $k_1 = 2$, $k_2 = 3$ and $k_\mathrm{r} = 2$ per hour, and find the curve of B. When is its top? Test it with gain and loss. (d) Use the waiting times of @sec:req-bottleneck to show that the mean time to C is
$$ \frac{1}{k_1} + \frac{1}{k_2} + \frac{k_\mathrm{r}}{k_1k_2}. $$
*(e)* Exchange $k_1$ and $k_2$. Does C notice?
:::

::: exercise exr:req-drug {level=3 kind=context}
A tablet gives its substance to the blood with the constant $k_\mathrm{a}$, and the body removes it with $k_\mathrm{e}$. In this model the tablet is A, the blood is B, and what is removed is C. The numbers here are made up. (a) A quick tablet has $k_\mathrm{a} = 1.5$ and $k_\mathrm{e} = 0.10$ per hour. When is there most in the blood, and what share of the tablet is it? (b) A slow tablet with the same substance has $k_\mathrm{a} = 0.05$ per hour. Answer the same questions. (c) Late on, both curves fall as an exponential. With which half-life in each case? Somebody reads "the half-life in the body" from the late part of the second curve. What does he get, and what is it? (d) A new substance has late readings that halve every 14 hours. Which measurement would tell whether this is the tablet or the body?
:::

::: exercise exr:req-fifty-or-hundred {level=3 kind=estimation}
Two mechanisms say that the second step of a chain is 50 times or 100 times as fast as the first. You know $k_1$ and want to decide between the two. How exact must your readings be, in percent of the start, (a) if you can only measure C, and (b) if you can measure B? At which time do you measure in each case? (c) Which would you buy, an instrument that reads C to 0.5 percent of the start or one that reads B to 0.2 percent of the start? (d) What is left of your answer to (a) if $k_1$ is not known and has to come from the same curve?
:::
