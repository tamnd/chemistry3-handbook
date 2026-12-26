---
title: A profile spreads
---

Until now all walkers began at one place. In a glass there is some sugar everywhere, much of it below and little above. Draw the concentration against the height and you have a *profile*. What does a profile do when each molecule only throws its coin?

## Who crosses the line? {#sec:stw-who-crosses}

Draw a line across the water. Left of it, within one step, are ten molecules. Right of it, within one step, are four. Now all of them take one step. Half of the ten step to the right and cross the line: five. Half of the four step to the left and cross it: two. So three more have gone from left to right than back (@fig:stw-who-crosses-the-line).

::: figure fig:stw-who-crosses-the-line {fig=t2-01-who-crosses-the-line width=1}
Ten on the left, four on the right, and one step for all. Five go over and two come back. The coin is the same on both sides.
:::

Read this twice, because it is the heart of the volume. No molecule knew where there were fewer of its kind. Nothing pushed on the ten. Each of them had the same chance to go left as to go right. There is a net stream only because *more are there to leave* on the full side.

::: pitfall pit:stw-no-aim (They do not go because there is room)
"The crowded particles want to move to an area with more room." In a test with three groups of students of biology, 31, 44 and 27 percent chose this answer [@fisher2011]. In a sugar solution the sugar molecules hardly ever meet, since there is water all around them. A sugar molecule on the full side cannot tell that it is on the full side. Look at the two boxes in @fig:stw-same-rule-in-both-boxes: the coin is the same.
:::

::: figure fig:stw-same-rule-in-both-boxes {fig=t2-01-same-rule-in-both-boxes width=1}
The crowded box and the thin box. In both, half of the molecules step to the right. The rule for one molecule is the same, and the number of molecules is not.
:::

What happens when both sides are equal? Then five go over and five come back, and nothing seems to happen. But the walkers never stop. In the same test 37, 24 and 23 percent chose that the particles move until they are spread evenly "and then they stop moving" [@fisher2011]. They do not. The two streams have become equal, and that is all.

## Fick's law {#sec:stw-fick}

Now the same count with symbols. First a name for what crosses.

::: definition def:stw-molar-flux (Molar flux) {lean="none: a definition"}
The **molar flux** $J$ is the amount of a substance that crosses a surface, for each square metre and each second. Its unit is mol/(m² s). It is positive when more crosses in the direction of the axis than against it.
:::

::: derivation der:stw-fick (From the coin to the law) {lean="none: a count with one step on each side, and a small step stands for the slope"}
1. Left of the line lies a layer of the thickness $\ell$, right of it another one. They have the concentrations $c_1$ and $c_2$ and the area $A$. So they hold the amounts $c_1A\ell$ and $c_2A\ell$.
2. In the time $t_1$ half of each layer steps over the line. The net amount from left to right is $\tfrac12 (c_1 - c_2)\,A\ell$.
3. Divide by the area and the time:
$$ J = \frac{(c_1 - c_2)\,\ell}{2t_1} . $$
4. The middles of the layers are $\ell$ apart. So the slope of the profile is $(c_2 - c_1)/\ell$, and $c_1 - c_2 = -\ell\times$ slope. Put it in:
$$ J = -\frac{\ell^2}{2t_1} \times \text{slope} . $$
5. In front stands $D$ of @def:stw-diffusion-coefficient. It is the same number as in the clock.
:::

::: law law:stw-fick (Fick's law) {lean="none: a law of nature with limits; the text derives it from the walk"}
**Fick's law** is a rule for a mixture that stands still. The flux of a dissolved substance is proportional to the slope of its concentration, and it goes from much to little:
$$ J = -D\,\frac{\mathrm{d}c}{\mathrm{d}x} . $$ {#eq:stw-fick}
It holds for one substance that is thin in the mixture, at one temperature. Chapter 4 has the form for a mixture that flows because of its own diffusion.
:::

The minus sign belongs to the words "from much to little". Where the curve falls to the right, its slope is negative, and the flux goes to the right.

::: figure fig:stw-slope-and-flux {fig=t2-01-slope-and-flux width=1}
One profile, three places. The steeper the curve, the longer the arrow of the flux. At the top of the hill the slope is zero, and as many go left as right.
:::

The height of the curve does not count in @eq:stw-fick. Only its slope does. At the top of a hill the concentration is largest, and the flux there is zero (@fig:stw-slope-and-flux).

::: example ex:stw-steady-tube (How much sugar goes up a tube)
A tube is 8.0 cm long. Its lower end is kept at 2.0 mol/L of sugar and its upper end in running water at zero. After a long wait the profile is a straight line. How large is the flux? The slope is the difference divided by the length:
$$ J = \qty{5.2e-10}{m^2/s}\times\frac{\qty{2000}{mol/m^3}}{\qty{0.080}{m}} = \qty{1.3e-5}{mol/(m^2 s)} . $$
With an opening of 40 cm² this is 1.5 g of sugar in a day.

*Look back.* A teaspoon of sugar needs some days, although the bottom is as sweet as syrup. Our $D$ is the one of thin sugar water. In thick syrup the molecules are slower, so the true number is smaller.
:::

::: figure fig:stw-history-graham-fick {fig=t2-01-history-graham-fick width=1}
Two people and two vessels. Graham measured how fast gases and salts spread. Fick found the law behind such numbers, with salt that climbs a tube.
:::

The law has a story. Thomas Graham measured from 1828 on how gases mix. He saw that they do not lie in layers by their weight, and that they mix through small openings by a rule. In liquids he found the same, thousands of times slower. Adolf Fick was 26 years old and worked as an anatomist in Zürich. In 1855 he took the law of heat of Fourier and read it with salt in place of heat. Then he tested it: tubes stood between a store of salt and pure water, and he looked for a straight profile. We tell this after a history by Philibert, who read the old papers [@philibert2005]. We did not open Fick's paper.

## What stays in a slice {#sec:stw-slice}

A profile changes with the time. How? Cut a thin slice out of the water. Its thickness is $\Delta x$. On the left a flux goes in, on the right a flux goes out. What does not go out stays inside (@fig:stw-slice-balance).

::: figure fig:stw-slice-balance {fig=t2-01-slice-balance width=1}
The thin slice of this volume, here with molecules. In, out, and what stays. You will meet the same drawing with heat and with a moving layer.
:::

For one square metre the slice has the volume $\Delta x$ in cubic metres. So its concentration rises in a second by
$$ \frac{\Delta c}{\Delta t} = \frac{J_\mathrm{in} - J_\mathrm{out}}{\Delta x} . $$ {#eq:stw-slice}

Three cases are worth a drawing of your own.

- *The profile is a straight line.* The slope is the same on both sides of the slice, so the same flux goes in and out. Nothing stays. The profile stays as it is, although molecules stream through all the time. This is a [[steady-state|steady state]].
- *The profile bends like a hill.* On the left of the top it goes up, on the right it goes down. So molecules leave to both sides, and the hill sinks.
- *The profile bends like a valley.* Molecules come in from both sides, and the valley fills.

So a profile gets smoother and never rougher. Corners go first, then small bumps, and the broad shape goes last.

> **With calculus in two variables.** Put @eq:stw-fick into @eq:stw-slice and let the slice become thin. Then $\partial c/\partial t = D\,\partial^2 c/\partial x^2$. In words: the concentration grows where the curve bends upwards. No later result of this chapter needs this line.

## Spread by hand {#sec:stw-by-hand}

You can work out the next profile from the last one with whole numbers. Take ten boxes in a row, with 64 molecules in each of the first five and none in the others. In one step each box gives a quarter of its molecules to the left neighbour and a quarter to the right. Half of them stay. What would go through the wall stays, too. So the new number of a box is
$$ \text{new} = \frac{\text{left} + 2\times\text{own} + \text{right}}{4} . $$

| Step | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 0 | 64 | 64 | 64 | 64 | 64 | 0 | 0 | 0 | 0 | 0 |
| 1 | 64 | 64 | 64 | 64 | 48 | 16 | 0 | 0 | 0 | 0 |
| 2 | 64 | 64 | 64 | 60 | 44 | 20 | 4 | 0 | 0 | 0 |
| 3 | 64 | 64 | 63 | 57 | 42 | 22 | 7 | 1 | 0 | 0 |

Cover the last line and work it out from the one above. For box 5 it is $(60 + 2\times44 + 20)/4 = 42$. Then add up any line: it has 320. Nobody got lost, and nobody was made.

::: figure fig:stw-spread-by-hand {fig=t2-01-spread-by-hand width=1 interactive=stw-spread-by-hand}
The ten boxes after 0, 3, 12 and 48 steps. The sharp edge melts into a slope, and the slope gets flatter. On screen a slider goes from step to step.
:::

How long is one step of this table in seconds? In one step a quarter goes one box to the left, a quarter goes to the right, and half stays. So the mean square of the way is half a box squared. Set this equal to $2Dt$. For boxes of 1 cm and sugar one step is
$$ t = \frac{(\qty{0.010}{m})^2}{4\times\qty{5.2e-10}{m^2/s}} = \qty{4.8e4}{s} , $$
or 13 hours. You have just solved an equation with a pencil that has a bad name in many books.

## The closed cup {#sec:stw-closed-cup}

Back to the tea. At the start all the sugar is in a thin layer at the bottom, and the cup is closed by its bottom and its surface. The same rule for the boxes, with thinner boxes and many more steps, gives the curves of @fig:stw-profile-in-four-times.

::: figure fig:stw-profile-in-four-times {fig=t2-01-profile-in-four-times width=1}
Sugar in a cup of 8 cm that stands still. The number 1 on the lower axis is the concentration at the end, when all is even. Computed.
:::

After 7 days the top has 3 % of its final sweetness. After 20 days it has half. After 43 days it has 90 %, and after 71 days, the time of the clock, it has 98.5 %. So the right answer of the prediction was *three weeks*.

Why is half of it so early? After 20 days the typical distance $\sqrt{2Dt}$ is 4.2 cm, half the depth of the cup. The top is only two typical distances away, and what arrives there is turned back by the surface and counts twice.

At the end a profile in a closed vessel always looks the same. One smooth arch is left, and it fades by the same factor in each equal time.

::: example ex:stw-cup (The last arch fades)
The theory of the closed cup gives for the last arch the time in which it falls to 37 %:
$$ \frac{(\qty{0.080}{m})^2}{\pi^2\times\qty{5.2e-10}{m^2/s}} = \qty{1.25e6}{s} , $$
which is 14 days. With a depth of 2 cm the same formula has a sixteenth of it, 0.9 days.

*Look back.* We took this formula from the theory and did not derive it. But you can test it with the boxes: once only one arch is left, each step takes the same share from it.
:::

Two times now stand side by side, 71 days and 14 days. They do not disagree. The clock tells when a crowd has spread over a length in the mean. The other time tells how fast the last unevenness fades. Both grow with the *square* of the depth, and this is the part to remember.

::: figure fig:stw-check-where-is-the-flux {fig=t2-01-check-where-is-the-flux width=1}
For the check questions. A profile with a hill, a valley and a straight part.
:::

::: check chk:a-profile-spreads
1. At which of the places P, Q, R and S in @fig:stw-check-where-is-the-flux is the flux zero? Where is it largest, and in which direction does it go?
2. At which places does the concentration rise, at which does it fall, and where does it stay?
3. Six boxes have 0, 0, 64, 0, 0, 0. What do they have after one step, and after two?
4. A friend says: "After a year the sugar is even, so then the molecules rest." What do you answer?
:::
