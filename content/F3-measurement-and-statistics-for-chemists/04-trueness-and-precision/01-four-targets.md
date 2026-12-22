---
title: Four targets
---

On a table stand four scales, and somebody lends you a standard mass of 100.0 g. You put it on each scale five times. (The numbers are made up, so that the case is clear.)

| Scale | Five readings, in g | Mean | $s$ |
| ---- | ---------------- | --- | --- |
| A | 100.3, 99.7, 100.1, 100.3, 99.6 | 100.0 | 0.3 |
| B | 102.4, 101.8, 102.1, 101.6, 102.1 | 102.0 | 0.3 |
| C | 98.4, 101.5, 100.9, 99.0, 100.2 | 100.0 | 1.3 |
| D | 103.5, 100.9, 100.4, 102.2, 103.0 | 102.0 | 1.3 |

Which scale is the good one? A, without a doubt. But the other three are bad in different ways. C is restless. It says something new each time, and still its mean is right. B is calm and always wrong. D has both faults.

@fig:tru-four-targets draws the same four cases as holes in a target, where the centre is the true value. There are two questions about each target. How close do the holes lie to one another? And how close does their middle lie to the centre? The answers do not depend on each other, so four cases are possible, and all four happen.

::: figure fig:tru-four-targets {fig=f3-04-four-targets width=1}
Close together and close to the centre are two different things. Each target belongs to one of the four scales. Under it are the five readings of the scale on a line from 98 to 104 g, and the dashed line is the true value, 100.0 g.
:::

Chemistry has a word for each question.

::: definition def:tru-precision (Precision) {lean="none: a definition of a word, with nothing to prove"}
The **precision** of a measurement says how close repeated readings of the same thing lie to each other. The number for it is the standard deviation $s$. A small $s$ means a high precision.
:::

::: definition def:tru-trueness (Trueness and bias) {lean="none: a definition of a word, with nothing to prove"}
The **trueness** of a way of measuring says how close the mean of a great many readings lies to the true value. The distance that remains is the **bias**:
$$ b = \text{mean of a great many readings} - \text{true value}. $$ {#eq:tru-bias}
The bias has a sign. It is positive when the readings are too high.
:::

Scale B has a bias of $+2.0$ g and scale C has none, or at least none that five readings can show. Why does the definition ask for a great many readings? The mean of only five scatters too. For scale C it scatters by $1.3/\sqrt{5} = 0.6$ g, so C could have a bias of half a gram, and this table would not tell.

In everyday English, "precise" and "accurate" mean nearly the same. In a laboratory report they do not. The international dictionary of measurement [@jcgm2012, 2.13 to 2.15] uses [accuracy]{.idx} for the agreement of one result with the true value. An accurate result needs both, a small scatter and a small bias. If a seller calls a scale "precise to 0.01 g", the word says that the scale repeats itself. It does not say that the scale is right.

## The chemist sees no rings {#sec:tru-no-rings}

The targets have one thing that a real measurement hardly ever has. They show the centre. You can see that the holes of B are off, because somebody printed the rings. In real work you do not know the true value. If you did, why would you measure?

So take the rings away. @fig:tru-targets-without-the-middle has the same holes on white paper, in a mixed order. That is all that a chemist gets to see. Which sheet belongs to which scale?

::: figure fig:tru-targets-without-the-middle {fig=f3-04-targets-without-the-middle width=1 interactive=targets-without-the-middle}
The holes of the four scales once more, without the rings and in a mixed order. The sheets are cut out anew, so their edges say nothing about the centre.
:::

Sheets 2 and 4 come from the calm scales, and 1 and 3 from the restless ones. So far it is easy, and you can even give a number for it, for $s$ needs only the readings. But which of the calm sheets is A? You cannot know. (It is sheet 4, and sheet 1 is C.) Look at the five readings of B for as long as you like, and you find no hint of the 2 g. If B is the only scale in the house, its owner is sure of it, and each new reading makes the owner surer.

So ten equal readings say only one thing: the scale repeats itself.

Look at the rod in this way. The two rounds are two groups of holes on one sheet of white paper. The paper has no rings, so we cannot say which group is nearer to the centre. But we do see that the groups are apart by much more than their scatter allows, and both were aimed at the same 50 spots. They cannot both be right. At least one round has a bias, and maybe both have.

Here is the first useful idea of the chapter. One group of readings never shows its bias. A second group, made under other conditions, may show that there is one. @sec:how-to-find-a-bias is about choosing the second group well.

## Three views of a bias {#sec:tru-three-views}

@fig:tru-three-views-bias has a coin of 7.5 g under a card on the pan. The scale was at zero before the coin came, so each display is 7.5 g too high. An apple of 150.0 g gives readings round 157.5 g.

::: figure fig:tru-three-views-bias {fig=f3-04-three-views-bias width=1}
A bias in three views. What you see: an apple on a scale, with a coin that nobody has told you about. What the crowd does: all readings move together. Each dot is a reading and not a particle. What the symbols say: the mean of many readings is the true value plus $b$.
:::

The crowd has moved as a whole, and it has kept its width. For the mean and the scatter of many readings we can write
$$ \bar{x} \approx x_\mathrm{true} + b, \qquad s \text{ does not contain } b. $$ {#eq:tru-mean-and-bias}
We met this in @sec:sca-shared-push as the push that all readings share. It has a name now.

## Calm and wrong, or restless and right? {#sec:tru-calm-or-restless}

You may keep one of two clocks. One runs evenly, but it is always ten minutes late. The other is right on the average. It is sometimes five minutes fast and sometimes five minutes slow, and it changes from hour to hour. Which one do you take? @fig:tru-two-clocks has a day of each.

::: figure fig:tru-two-clocks {fig=f3-04-two-clocks width=0.85}
The error of two clocks at twelve moments of a day. The late clock is wrong by the same ten minutes each time. The jumping clock is wrong by a new amount each time. The errors are made up.
:::

If you know about the ten minutes, take the first clock. Add ten, and it is right to the minute. With the second clock you cannot do this, because you do not know what to add. A bias that you know does little harm. If you do not know about it, the same clock makes you miss every train.

What if there is a bias, you know its size roughly, but not its sign, so that you cannot subtract it? Then bias and scatter both make the result uncertain, and we want one number for the two.

::: derivation der:tru-two-parts (How far is a reading from the truth?)
A reading is wrong by $e = b + r$. Here $b$ is the bias, the same each time, and $r$ is the part that scatters, with the mean 0 and the standard deviation $\sigma$.

1. Square the error: $e^2 = b^2 + 2\,b\,r + r^2$.
2. Take the mean over many readings. The first term is $b^2$ each time, so its mean is $b^2$.
3. In the middle term, $2b$ is a fixed number, and the mean of $r$ is zero. So the mean of the middle term is zero.
4. The mean of $r^2$ is $\sigma^2$. That is what the standard deviation means.

So the mean of $e^2$ is $b^2 + \sigma^2$, and its root is the typical error of one reading. For the mean of $N$ readings the scatter shrinks to $\sigma/\sqrt{N}$ by @law:sca-mean-of-many, and the bias stays:
$$ \text{typical error of the mean} = \sqrt{b^2 + \frac{\sigma^2}{N}}. $$ {#eq:tru-typical-error}
:::

::: lean der:tru-two-parts
**A computer checked this.** Lean checked @eq:tru-typical-error for any number of readings. It took a bias that is the same for each reading, and readings of which no two depend on each other. How large the bias of your method is, no proof can tell you.
:::

::: example ex:tru-which-method (A quick method and a rough one)
Two methods find the acid in vinegar, in g per 100 mL. Method P scatters by 0.1 and has a bias of 0.3. Method Q scatters by 0.4 and has no bias. Which one is better?

For a single analysis,
$$ \text{P: } \sqrt{(\qty{0.3}{g})^2 + (\qty{0.1}{g})^2} = \qty{0.32}{g}, \qquad \text{Q: } \qty{0.40}{g}. $$
P is better, though it has the bias. For the mean of four analyses, Q scatters by \qty{0.20}{g}, and
$$ \text{P: } \sqrt{(\qty{0.3}{g})^2 + \frac{(\qty{0.1}{g})^2}{4}} = \qty{0.30}{g}. $$
Now Q is better, and with each further analysis its lead grows, as @fig:tru-floor-of-the-bias shows.
:::

::: figure fig:tru-floor-of-the-bias {fig=f3-04-floor-of-the-bias width=0.8}
The typical error of the mean for the two methods of @ex:tru-which-method. Repeating helps Q. It does next to nothing for P, whose error rests on its bias of 0.3 g per 100 mL. Both axes are logarithmic.
:::

So the question "which method is better" has no answer until you say how often you want to measure. For a quick look, a small scatter counts most. When you can repeat the work many times, the bias decides. Then it pays to put the time into the search for the bias and not into more readings.

::: check chk:four-targets
1. A thermometer stands in a mixture of ice and water, which is at 0.0 °C. It shows 0.6, 0.6, 0.5, 0.6 and 0.7 °C. What can you say about its precision and its trueness?
2. The same thermometer, five times in a warm bath: 36.9, 36.9, 36.8, 36.9 and 37.0 °C. What do these five numbers tell you about its trueness?
3. Two laboratories analyse the same milk. Both report a small $s$, and their means are far apart. How many of them have a bias?
4. In @eq:tru-typical-error, $b = 0.05$ mL and $\sigma = 0.05$ mL. How many readings bring the typical error down to 0.052 mL? What would be a better use of your time?
:::
