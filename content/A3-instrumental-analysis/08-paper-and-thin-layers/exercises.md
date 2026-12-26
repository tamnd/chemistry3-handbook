---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. All problems are for paper and pencil. Data without a source are a model.

## First steps

::: exercise exr:ppr-one-spot {level=1 kind=computation}
**One spot, three numbers.** A spot stands at 33 mm and the front at 55 mm, each good to 1 mm. The run took 12 minutes.

- *(a)* Give $R_\mathrm{f}$ with its error.
- *(b)* For how many minutes was a molecule of this spot on its way, and for how many was it held?
- *(c)* For how long is it held per minute of floating?
:::

::: exercise exr:ppr-cups-by-hand {level=1 kind=computation}
**Three steps by hand.** 256 molecules begin in cup 0. In each step a quarter of every cup goes on by one cup.

- *(a)* How many are in each cup after one, two and three steps?
- *(b)* Compute the mean cup from your numbers after three steps, and compare it with $np$.
- *(c)* What is $R_\mathrm{f}$ of this substance?
:::

::: exercise exr:ppr-film {level=1 kind=context views=true}
**A film of two colours.** You have a film of a strip on which a yellow spot is ahead of a blue one. A friend says "Yellow is faster."

- *(a)* Draw the strip in three views at one moment: what the eye sees, what six yellow and six blue molecules do, and what the symbols say. Take 0.67 and 0.33 for the shares.
- *(b)* In what sense is the friend right, and in what sense is he wrong?
- *(c)* The camera could follow one single molecule. What would you measure to convince him?
:::

::: exercise exr:ppr-late-mark {level=1 kind=computation}
**The mark that came too late.** As in @fig:ppr-late, a front was marked too high, at 64 mm. A known colour on this strip gives 0.75, and on all good strips of the same day it gave 0.80.

- *(a)* Where was the front when the strip left the water?
- *(b)* An unknown spot on the strip gives 0.375. Correct it.
- *(c)* What did you have to assume about the known colour?
:::

## Two ideas at once

::: exercise exr:ppr-three-plates {level=2 kind=context}
**What would you pay for?** The same mixture has run in three liquids. @fig:ppr-three-plates shows the plates.

::: figure fig:ppr-three-plates {fig=a3-08-problem-three-plates width=1}
One mixture on three plates in three liquids, a model.
:::

- *(a)* A friend who sees only plate 1 says "one substance". What does a friend say who sees only plate 3?
- *(b)* Which plate would you pay for, if you may have only one? Why?
- *(c)* You may buy one more plate with a liquid of your choice. What do you want to learn from it?
- *(d)* Is it sure now how many substances there are?
:::

::: exercise exr:ppr-comet {level=2 kind=context}
**Which box?** One spot in @fig:ppr-comet looks like a comet. The other two are round, although they are the same substance.

::: figure fig:ppr-comet {fig=a3-08-problem-spot-with-tail width=1}
Three spots of one substance on one plate, a model. The amounts rise from left to right.
:::

- *(a)* An instrument has five boxes: source, sample, selector, detector and number. In which box did the comet begin?
- *(b)* On the wall are a few good seats and many poor ones. What happens to the first molecules of a large crowd, and what to the rest? Explain the shape from this.
- *(c)* Which end of the comet tells you the $R_\mathrm{f}$ of a small amount?
- *(d)* What would you do to get a round spot, and how would you know that your explanation is wrong?
:::

::: exercise exr:ppr-green-pen {level=2 kind=context}
**If it were not there.** A strip with the ink of a green pen shows one green spot. "So the ink is one dye," says a friend.

- *(a)* What would the strip look like if there were two dyes, a yellow and a blue, with the same share?
- *(b)* Which two experiments on paper strips could prove him wrong? Say what each of them would show.
- *(c)* Both experiments give one green spot again. What may he say now?
- *(d)* Under the lamp of a laboratory a second, dark spot appears below the green one. Why had nobody seen it?
:::

::: exercise exr:ppr-two-people {level=2 kind=data}
**Do we agree?** You and a friend measured the same colour on six strips.

| Strip | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| You | 0.41 | 0.44 | 0.38 | 0.42 | 0.40 | 0.43 |
| Friend | 0.43 | 0.45 | 0.41 | 0.43 | 0.44 | 0.46 |

- *(a)* The rule of @lab:ppr-three-waters asks for an agreement within 0.05. Do the six strips pass?
- *(b)* Compute the six differences, their mean and the standard error of the mean.
- *(c)* What do you find that the rule did not find?
- *(d)* Name two habits with the pencil or the ruler that would make such a difference, and a test for each.
:::

::: exercise exr:ppr-five-spots {level=2 kind=data}
**Two spots of the unknown.** On a plate like that of @fig:ppr-row five standards and two equal spots of the unknown gave these signals, as sums of $K/S$.

| Amount | 1 | 2 | 3 | 4 | 5 | unknown | unknown |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Signal | 0.22 | 0.39 | 0.61 | 0.78 | 1.00 | 0.68 | 0.72 |

- *(a)* Find the line, by eye or by computing.
- *(b)* How much is in one spot of the unknown?
- *(c)* The points miss the line by about 0.016. Give a sensible error.
- *(d)* A colleague used the darkness $1 - R$ and one standard with the amount 5. In which direction is her answer wrong?
:::

::: exercise exr:ppr-sweet {level=2 kind=context views=true}
**The brown of a sweet.** The shell of a brown sweet has been washed off with a little water, and a drop of this water runs on a strip. Three colours appear.

- *(a)* Draw the run in three views: the strip, the particles, and the symbols with the shares of your three colours.
- *(b)* The packet names three food colours. Which other strips do you need before you may say that the three spots are these three?
- *(c)* A fourth food colour could be in the shell and still be missing on your strip. Give two ways in which this can happen.
- *(d)* A person who does not tolerate one of these colours asks whether your strip shows that the sweet is all right. What do you answer?
:::

## Harder ones

::: exercise exr:ppr-hill-of-its-own-way {level=3 kind=derivation}
**The width against the way.** A substance with the share $p$ has made $n$ steps.

- *(a)* The chance to be in cup $k$ after $n$ steps is $P_n(k)$. Write $P_{n+1}(k)$ with the values of the step before, and say in words what your line means.
- *(b)* Multiply your line by $k$ and add up over all $k$. Show in this way that the mean grows by $p$ in each step.
- *(c)* Show that the width divided by the way is $\sigma/(np) = \sqrt{(1-p)/(np)}$.
- *(d)* For which $p$ is $\sigma$ largest, and for which is the ratio of (c) smallest? Why are these two not the same?
:::

::: exercise exr:ppr-price-of-a-difference {level=3 kind=derivation}
**What does a small difference cost?** Let the held time per minute of floating be $K = (1-p)/p$.

- *(a)* Show that for two shares that lie close together the clean gap of @ex:ppr-how-many-steps needs $n \approx 16\,p(1-p)/(\Delta p)^2$ steps.
- *(b)* Show that a small change of $K$ changes the share by $\Delta p = -p(1-p)\,\Delta(\ln K)$.
- *(c)* Put the two together. What is the best $p$, and how many steps are needed there for two substances with $K_2/K_1 = \alpha$?
- *(d)* Compute the number for $\alpha = 1.5$, 1.2 and 1.1. Compare the first one with @ex:ppr-how-many-steps.
:::

::: exercise exr:ppr-how-often {level=3 kind=estimation}
**How often does a molecule sit down?** A spot stands at 24 mm, and the front is at 60 mm. The spot is 6 mm wide, and the drop was 3 mm wide at the start. Take a width as four times the scatter $\sigma$.

- *(a)* The squares of the scatters add. Which part of the width was made on the way?
- *(b)* How many equal steps would give this scatter, and how long is one step?
- *(c)* About how many times does a molecule sit down on one centimetre of its way?
- *(d)* Is your answer to (c) rather too large or too small for a real molecule?
:::

::: exercise exr:ppr-lid {level=3 kind=data}
**With and without a lid.** Six strips of one colour ran as in @fig:ppr-lid, three in cups with a lid and three in open ones. The front was at 60 mm each time.

| Cup | Strip 1 | Strip 2 | Strip 3 |
| --- | --- | --- | --- |
| with a lid | 0.41 | 0.39 | 0.42 |
| open | 0.47 | 0.50 | 0.49 |

- *(a)* Is the difference of the two means real? Give it with its standard error.
- *(b)* Explain the sign of the difference.
- *(c)* The colour floats for the share 0.407 of its time, in both cups. Which length of water has passed over it in the open cup? How much of that water never became a part of the front?
- *(d)* Which measurement would show that evaporation is the reason, and nothing else about the lid?
:::

::: exercise exr:ppr-slow-front {level=3 kind=derivation}
**Why the front gets tired.** Paper sucks with a constant pressure at the front. The friction grows with the length of wet paper behind it, so the speed is $\mathrm{d}L/\mathrm{d}t = D/(2L)$ with a constant $D$.

- *(a)* Show that $L^2 = Dt$.
- *(b)* The front needs 15 minutes for 60 mm. Find $D$. How long does it need for 120 mm?
- *(c)* Compare the time for the first centimetre with the time for the sixth.
- *(d)* An open strip loses the share $e$ of its water per second, along its whole length. Then $\mathrm{d}L/\mathrm{d}t = D/(2L) - eL/2$. At which height does the front stop if $e = 5.0 \times 10^{-4}$ per second?
:::
