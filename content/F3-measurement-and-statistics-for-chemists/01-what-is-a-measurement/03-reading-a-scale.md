---
title: Reading a scale
---

Do you remember the coin that you put on a kitchen scale forty times? Let it be a new coin of one euro. In a study of 2000 such coins the mean was 7.52 g [@shkedy2006], and we take one that has exactly this mass. The scale shows whole grams. It says 8 g. You take the coin off and put it on again, and it says 8 g once more. After forty times there are forty equal numbers in your list (@fig:val-coin-forty-times).

::: figure fig:val-coin-forty-times {fig=f3-01-coin-forty-times width=0.85}
Forty equal displays of one coin, and what they leave open. All masses in the coloured piece of the line give the display 8 g.
:::

Forty witnesses agree, and all of them are wrong by 0.48 g. They agree because they all do the same thing. The scale looks for the nearest whole number and drops the rest. Ask it a thousand times, and it drops the same rest a thousand times.

## What a display hides {#sec:val-what-a-display-hides}

How much can a scale drop? @fig:val-scale-through-a-lens looks at the line of masses through a lens. A coin of 7.52 g and a coin of 8.48 g differ by almost a gram, and both are shown as 8 g. A coin of 7.48 g and one of 7.52 g are nearly the same, and the scale shows 7 g and 8 g.

::: figure fig:val-scale-through-a-lens {fig=f3-01-scale-through-a-lens width=1 interactive=scale-through-a-lens}
Three masses on a scale that shows whole grams. The display jumps halfway between two marks and stands still everywhere else.
:::

::: definition def:val-resolution (Resolution) {lean="none: a definition of a word, with nothing to prove"}
The **resolution** of a display is the smallest difference between two displays that you can tell apart [@jcgm2012, 4.15]. When a scale rounds to steps of the size $d$, its resolution is $d$.
:::

Read a display from the other side, then. "8 g" does not name a point. It names all masses from 7.5 to 8.5 g, half a step on each side. A display $R$ of a scale that rounds stands for the range from $R - d/2$ to $R + d/2$.

## One number for the hidden part {#sec:val-one-number-for-the-step}

A range from 7.5 to 8.5 g is honest but clumsy. We would like one number that says how far the display is typically from the mass. The largest distance is half a step, and that is too gloomy, because it happens only at the edge. The smallest is zero, and that is too hopeful. What lies between?

We know nothing about the place of the mass within the step. So we treat all places alike, and take a mean over them. It cannot be the mean of the distances with their signs, because plus and minus cancel. We square the distances first, take the mean, and go back with a root at the end. Chapter 3 does the same with the scatter of readings. @fig:val-ten-digits shows the first two steps.

::: figure fig:val-ten-digits {fig=f3-01-ten-digits width=0.85}
The step from 7.5 to 8.5 g, cut into ten pieces. Each bar is the distance of a piece from the display, and the number over it is the square of this distance.
:::

::: derivation der:val-step (The doubt that a step leaves) {lean="none: the sum is elementary, and the rest is a choice of a model"}
1. Cut the step from 7.5 to 8.5 g into ten equal pieces, as in @fig:val-ten-digits. Their middles are 7.55, 7.65 and so on up to 8.45 g. All ten are equally likely.
2. Their distances from 8 g are 0.05, 0.15, 0.25, 0.35 and 0.45 g, each of them two times.
3. The five squares have the sum 0.4125 g². Taken two times and divided by ten, this gives a mean square of 0.0825 g².
4. The root is 0.287 g.
5. Ten pieces are a rough cut. Take $K$ pieces in place of ten. Piece number $j$ has its middle at the distance $\left(j - \frac{K+1}{2}\right)\frac{d}{K}$ from the display. With the sum of the first squares, $1^2 + 2^2 + \dots + K^2 = \frac{1}{6}K(K+1)(2K+1)$, the mean square becomes
$$ \left[\frac{(K+1)(2K+1)}{6} - \frac{(K+1)^2}{4}\right]\frac{d^2}{K^2} = \frac{K^2-1}{12}\cdot\frac{d^2}{K^2} = \frac{d^2}{12}\left(1 - \frac{1}{K^2}\right). $$
6. For $K = 10$ and $d = \qty{1}{g}$ this is 0.0825 g² again. The finer the cut, the smaller is $1/K^2$. What stays in the end is $d^2/12$, and its root is
$$ u = \frac{d}{\sqrt{12}} = \qty{0.29}{}\,d. $$ {#eq:val-step}
:::

So a scale with steps of 1 g leaves a doubt of 0.29 g, and we write $\qty{8.00}{g} \pm \qty{0.29}{g}$. This sort of number has a name.

::: definition def:val-standard-uncertainty (Standard uncertainty) {lean="none: a definition of a word, with nothing to prove"}
The **standard uncertainty** $u$ of a result is the typical distance between the result and the true value, as far as we can know it. Typical means the root of the mean square. In this book the number after the sign ± is one standard uncertainty.
:::

Typical is not largest. @fig:val-rectangle shows the step as a flat block, since each place in it is equally likely. The piece from $R - u$ to $R + u$ is 58 percent of the block. In 42 of 100 cases the mass is further away than $u$, and our coin with its 0.48 g is one of them. But it is never further away than half a step.

::: figure fig:val-rectangle {fig=f3-01-rectangle width=0.8}
The places where the mass can be, when the display is 8 g. One standard uncertainty on each side covers 58 percent of them.
:::

## The ruler of B. G. {#sec:val-step-of-the-ruler}

How much of 0.0775 mm can we believe, if we look only at the marks of the ruler?

::: example ex:val-step (The step of a ruler, for one sheet)
The marks are 1 mm apart. If B. G. had only noted the nearest mark, the doubt about the stack would be
$$ u = \frac{\qty{1}{mm}}{\sqrt{12}} = \qty{0.29}{mm}, \qquad \text{and for one of 160 sheets} \qquad \frac{\qty{0.29}{mm}}{160} = \qty{0.0018}{mm}. $$
She did better. She wrote 12.4 mm, so she guessed the tenths between two marks. If the guess is always the right tenth, the step is 0.1 mm, and the doubt is ten times smaller, \qty{0.00018}{mm} for one sheet.
:::

With such a doubt her four results should agree to about 0.0002 mm. They do not. The largest and the smallest differ by 0.0025 mm, which is fourteen times as much (@fig:val-step-or-scatter). Perhaps she did not guess the tenths so well. Youden thinks that this is the more important reason [@youden1984, page 28]. Surely she did not press each stack equally hard, and she opened the book at another place each time. Whatever it was, the marks of the ruler are not her main problem.

::: figure fig:val-step-or-scatter {fig=f3-01-step-or-scatter width=0.85}
The four results of B. G. and two doubts from the ruler, both drawn to scale. The step of 0.1 mm is much too small to explain why the results differ. Data: [@youden1984, Table 1].
:::

This gives a rule that you can use at once. Measure the same thing a few times and look at the readings.

- They are all equal, or they jump between two neighbours. Then the step hides the rest, and $d/\sqrt{12}$ belongs in your result.
- They spread over many steps. Then something else is stronger than the step. The scatter tells you how strong, and Chapter 3 shows how to turn it into a number.

A new scale with finer steps helps only in the first case.

## Two traps {#sec:val-two-traps}

Not every display rounds. Ask a boy who is two weeks short of twelve how old he is, and he says eleven. Ages cut off, and so do most clocks. A clock that shows 14:07 shows it from 14:07:00 until the last moment before 14:08. The time is never earlier than the display, and typically it is half a minute later. So for a display that cuts off, the middle of the range is $R + d/2$. The doubt about this middle is again $d/\sqrt{12}$.

The other trap is your own eye. In a glass cylinder the marks are on the front of the glass, and the lowest point of the curved surface is in the middle, behind them. If your eye is too high, your line of sight goes down through the front of the glass, and it meets the marks above the surface (@fig:val-eye-above). You read too much.

::: figure fig:val-eye-above {fig=f3-01-eye-above width=0.8}
One surface and two heights of the eye. The upper eye looks down by 20° and reads a mark that is higher by 0.45 cm. The glass bends the line a little, and the drawing leaves this out.
:::

::: example ex:val-eye (Looking down into a cylinder)
A cylinder is 2.5 cm wide inside, so the middle is 1.25 cm behind the front. You look down by 20°. The line of sight is higher at the front by
$$ \qty{1.25}{cm} \times \tan 20^\circ = \qty{0.45}{cm}. $$
The cross-section is $\pi \times (\qty{1.25}{cm})^2 = \qty{4.9}{cm^2}$. So you read $\qty{0.45}{cm} \times \qty{4.9}{cm^2} = \qty{2.2}{mL}$ too much. With one mark for each millilitre, the step leaves a doubt of only 0.29 mL.
:::

The eye did not make the reading uncertain in the way that a step does. It moved the reading, always upwards. If you read forty times from the same chair, you get the same 2.2 mL too much forty times. We met this with the coin already: forty equal readings are no proof.

::: check chk:reading-a-scale
1. A thermometer shows steps of 0.5 °C, and it rounds. What is the standard uncertainty that the step leaves?
2. A scale with steps of 1 g shows 250 g for a bag of flour. Between which two masses does the bag lie? Write the result with its standard uncertainty.
3. A stopwatch cuts off at whole seconds and shows 42 s. What is your best value for the time, and how uncertain is it?
4. You weigh a letter ten times on a scale with steps of 0.1 g. In grams, you get 18.3, 18.9, 18.5, 18.1, 18.8, 18.4, 18.6, 18.2, 18.7 and 18.5. Would a scale with steps of 0.01 g help you?
:::

The step is now a number. But look at the first mark of a ruler that has been in a school bag for years. The corner is worn, and nobody knows where the zero is. What does that do to your readings?
