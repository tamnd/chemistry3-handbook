---
title: Split a feed
---

In a plant nobody waits for a piston. A pipe brings the mixture in, day and night, through a valve into a tank where the pressure is lower. A part of it boils at once. The vapour goes off at the top, the liquid at the bottom, and a pump and a compressor keep things steady. How much goes up, and how much goes down?

::: definition def:fls-flash (Flash separation) {lean="none: it names a box of a plant"}
A feed comes into a tank with a fixed temperature and pressure. It splits into a vapour and a liquid that are in balance with each other, and the two leave by two ways. This is a **flash separation**, and the tank is a *flash drum*, or a *flash* for short.
:::

The word has nothing to do with fire. A liquid that comes to a lower pressure begins to boil "in a flash", at once.

## One tank, three streams {#sec:fls-one-tank-three-streams}

::: figure fig:fls-tank-with-streams {fig=t1-07-tank-with-streams width=1}
Our round numbers: 100 mol/s of half propane and half butane go into a tank at 20 °C and 4.2 bar. The numbers in the table are the end of this section. Cover the last two columns now.
:::

Draw the line round the tank. Stream 1 is the feed, stream 2 the vapour, stream 3 the liquid. Nothing reacts, and nothing inside changes. So each substance has a balance, and with $\beta = \dot n_2/\dot n_1$ for the share that is vapour, it reads for one mole of feed
$$ z_\mathrm{J} = \beta\,y_\mathrm{J} + (1 - \beta)\,x_\mathrm{J} . $$ {#eq:fls-balance}

What is unknown? The two shares in the vapour, the two shares in the liquid, and $\beta$. That makes five locks (@fig:fls-locks-of-the-split). Count the keys: two balances. That is not enough. The shares in each stream add up to 1. That makes two more, but one of the four is then no news, because the two balances add up to the sum of all. So three keys of this kind for five locks.

::: figure fig:fls-locks-of-the-split {fig=t1-07-locks-of-the-split width=1}
Five locks. The balances and the sums open three of them. The last two keys are the ratios $K$: they come from a table of measurements, and no balance can replace them.
:::

The missing keys are the two ratios, $y_\mathrm{J} = K_\mathrm{J}\,x_\mathrm{J}$. Now it is five for five. This is the point of the whole chapter. *A balance cannot split a feed without help.* It needs to know what liquid and vapour agree on, and only an experiment can tell.

## One equation for one share {#sec:fls-one-equation}

Put $y_\mathrm{J} = K_\mathrm{J}\,x_\mathrm{J}$ into the balance:
$$ z_\mathrm{J} = x_\mathrm{J}\,\bigl(\beta K_\mathrm{J} + 1 - \beta\bigr), \qquad\text{so}\qquad x_\mathrm{J} = \frac{z_\mathrm{J}}{1 + \beta\,(K_\mathrm{J} - 1)}, \quad y_\mathrm{J} = \frac{K_\mathrm{J}\,z_\mathrm{J}}{1 + \beta\,(K_\mathrm{J} - 1)} . $$ {#eq:fls-x-and-y}

If you knew $\beta$, you would know everything. And when is $\beta$ right? When the shares in the liquid add up to 1, and those in the vapour too. Then the difference of the two sums is zero, and this gives one line for all substances together. Two engineers of an oil company wrote it down in 1952, for one of the first computers in their business [@rachford1952].

::: theorem thm:fls-split (The equation of the split) {lean="none: the derivation stands on this page, and the two parts about the number of answers are two exercises with full solutions"}
A feed with the shares $z_\mathrm{J}$ splits in a tank into vapour and liquid with the ratios $K_\mathrm{J} > 0$. The share $\beta$ of the feed that becomes vapour satisfies
$$ \sum_\mathrm{J} \frac{z_\mathrm{J}\,(K_\mathrm{J} - 1)}{1 + \beta\,(K_\mathrm{J} - 1)} = 0 . $$ {#eq:fls-split}
Let at least one substance with $z_\mathrm{J} > 0$ have $K_\mathrm{J} \neq 1$. Then there is at most one answer from 0 to 1. There is one exactly when the left side is not below zero at $\beta = 0$ and not above zero at $\beta = 1$.
:::

Look at the two ends, because they are old friends. At $\beta = 0$ the left side is $\sum z_\mathrm{J} K_\mathrm{J} - 1$. It is zero at the first bubble. At $\beta = 1$ it is $1 - \sum z_\mathrm{J}/K_\mathrm{J}$, and it is zero at the last drop. So the condition says in signs what the lens says in a picture: the feed must lie between the two lines. Outside of it there is no split, and the feed stays in one layer.

## Too much, too little {#sec:fls-guess}

For two substances you could solve @eq:fls-split with a pencil. A feed in a plant has ten substances, or fifty. Then nobody can solve it for $\beta$. What do you do with an equation that cannot be solved? You guess.

::: figure fig:fls-split-curve {fig=t1-07-split-curve width=1 interactive=fls-guess-the-split}
The left side of the equation for the feed of @fig:fls-tank-with-streams. It falls all the way. Where it crosses zero is the answer. Slide your guess, and the curve says "too little vapour" or "too much".
:::

The left side falls from left to right, without any hill or valley. That is worth a lot, because each guess then tells you where to go. *Above zero: too little vapour, go up. Below zero: too much, go down.* You can never be sent the wrong way.

::: example ex:fls-split (The tank at 4.2 bar)
*The question.* The feed of @fig:fls-tank-with-streams, 20 °C and 4.2 bar. How much is vapour, and what is in the two streams?

*The ratios,* from @eq:fls-k-line: $K = 8.36/4.2 = 1.990$ for propane and $K = 2.08/4.2 = 0.495$ for butane.

*First guess,* $\beta = 0.50$. The left side is
$$ \frac{\qty{0.50}{} \times \qty{0.990}{}}{1 + \qty{0.50}{} \times \qty{0.990}{}} + \frac{\qty{0.50}{} \times (-\qty{0.505}{})}{1 - \qty{0.50}{} \times \qty{0.505}{}} = \qty{0.3312}{} - \qty{0.3376}{} = -\qty{0.0064}{} . $$
Too much vapour, but only a little.

*Next guesses.* At 0.40 it is $+0.0385$. So the answer lies between, and much nearer to 0.50. The line between the two guesses crosses zero at 0.486. There the left side is zero to three digits. So 48.6 percent of the feed is vapour.

*The streams,* from @eq:fls-x-and-y: the liquid has $x = 0.50/(1 + 0.486 \times 0.990) = 0.34$ of propane, and the vapour $1.990 \times 0.338 = 0.67$.

*The check.* Propane comes in with 50 mol/s. The vapour takes $48.58 \times 0.672 = 32.6$ mol/s, and the liquid $51.42 \times 0.338 = 17.4$. That is 50.0.

*Look back.* It is the point of @fig:fls-read-the-lens again. For two substances the lens and the equation say the same. The lens is quicker, and the equation works for fifty.
:::

And if you do not want to guess with your own hand? Take the middle between a guess that is too small and one that is too large, and look on which side the answer lies. Each step halves the gap. After ten steps you know $\beta$ to a thousandth. Chapter 11 has better tricks, for a whole plant.

::: figure fig:fls-check-too-much {fig=t1-07-check-too-much width=1}
For questions 2 and 3. Another feed, another curve. Three guesses are marked.
:::

::: check chk:fls-split
1. In a mixture of three substances all three $K$ are above 1. What does this say about the tank?
2. Which of the three guesses in @fig:fls-check-too-much gives too much vapour? In which direction do you go from guess A?
3. About where is the answer?
4. A tank at 20 °C and 4.2 bar gets twice the feed, with the same mixture. What happens to $\beta$, and what happens to the stream of vapour?
:::
