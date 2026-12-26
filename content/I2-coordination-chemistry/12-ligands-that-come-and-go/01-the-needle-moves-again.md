---
title: The Needle Moves Again
---

One needle, one glass and a clock. Can we get a rate constant out of six numbers that are more than a hundred years old?

## What happens in the glass {#sec:exg-in-the-glass}

::: figure fig:exg-three-views {fig=i2-12-three-views-of-an-exchange width=1}
The same event in three views. In the glass the colour changes. Among the particles one bromide goes and one water takes its place. The equation counts both.
:::

The ion $\ce{[CoBr2(NH3)4]+}$ has six neighbours, four ammonia and two bromides. In water it loses the bromides one after the other:

$$\ce{[CoBr2(NH3)4]+ + H2O -> [CoBr(NH3)4(H2O)]^2+ + Br-}$$

$$\ce{[CoBr(NH3)4(H2O)]^2+ + H2O -> [Co(NH3)4(H2O)2]^3+ + Br-}$$

::: figure fig:exg-one-then-two {fig=i2-12-one-bromide-then-two width=1}
The way from green to rose, with the charge of the large ion and the number of ions for each cobalt. The drawing shows who is a neighbour of the cobalt. It does not say where each neighbour sits. That needs a measurement which the paper of 1893 does not have.
:::

At each step the solution gains one ion, and the charge of the large one grows by one. More ions and larger charges carry more current, so the needle climbs. It has no idea which step it sees. It counts all of them together.

::: definition def:exg-aquation (Aquation) {lean="none: a definition, with nothing to prove"}
**Aquation** is the change in which a molecule of water takes the place of another ligand on a metal ion.
:::

::: definition def:exg-ligand-exchange (Ligand exchange) {lean="none: a definition, with nothing to prove"}
**Ligand exchange** is the change in which one ligand leaves a metal ion and another takes its place. The new one may be of another kind, or of the same kind. In the second case the complex afterwards is the same as before.
:::

Aquation is one case of ligand exchange. The second half of the second definition may seem odd. An exchange of water for water changes nothing at all. Keep it in mind. It is the cleanest case of the whole chapter.

## Half of the way {#sec:exg-half-way}

::: figure fig:exg-needle {fig=i2-12-needle-with-time width=1}
The six readings of 1893, in 500 litres, and the resting place at 379.6. The dashed line is the half of the way from the first reading.
:::

::: example ex:exg-needle (A half-life from the needle)
*The question.* The first reading is 190.6, the last 379.6. When is half of the way done?

*The half.* $(190.6 + 379.6)/2 = 285.1$. The reading after 5 minutes is 288.0. So the half of the way is reached a little before 5 minutes, at about 4.8.

*A constant.* If this is a change of first order, $k = 0.693/4.8 = 0.144$ per minute, or $2.4 \times 10^{-3}$ s⁻¹.

*Try to break it.* One constant must fit *all* readings, not only the first two. The part of the way that is still to go is $(379.6 - \mu)/189.0$, and its logarithm must fall by the same amount in each minute.

| Time in min | µ | Part still to go | $k$ from the start, per min | $k$ since the last reading, per min |
| --- | --- | --- | --- | --- |
| 5 | 288.0 | 0.485 | 0.145 | 0.145 |
| 10 | 325.5 | 0.286 | 0.125 | 0.105 |
| 15 | 340.7 | 0.206 | 0.105 | 0.066 |
| 20 | 347.8 | 0.168 | 0.089 | 0.040 |
| 40 | 363.5 | 0.085 | 0.062 | 0.034 |

*The answer.* The half-life of the first half is about 5 minutes. A half-life of the whole change does not exist. With one constant the last column would show the same number five times. It falls to a quarter.
:::

<!-- chb:allow N007 computed here from the readings of the paper -->

Draw it on paper with powers, and the eye sees it at once.

::: figure fig:exg-half-way {fig=i2-12-half-way-in-five-minutes width=1}
The part of the way that is still to go, on a scale of powers. One step of first order would be the straight dashed line. The points leave it after the first five minutes.
:::

What bends the line? The equation says that two bromides leave, and each has its own constant. When the first is fast and the second slow, the needle runs at first and creeps later. We let a program try two steps with two constants, and salts of Chapter 1 gave the value for the ion on the way. The first five readings are hit within 7 units. But the one after forty minutes should be about 375, and the paper has 363.5. So even two steps are not the whole story, or the readings are not as good as we think. Two remarks of the paper matter here. The salt dissolves rather slowly, so the first number is no true start. And the readings are few.

Six numbers are too few to choose between the stories, and we leave it there. What we can say is the size. The bromides on this cobalt need *minutes*. Not a millionth of a second, and not a year.

::: check chk:exg-half-life
@fig:exg-check-half-life shows the part that is left with time, for three reactions K, L and M.

1. Which of them can be of first order with one constant?
2. How long is its half-life, and how large is its $k$?
3. For the other two say in one sentence each how you see that one constant is not enough.
:::

::: figure fig:exg-check-half-life {fig=i2-12-check-half-life width=1}
For @chk:exg-half-life. The curves are made up.
:::

## The ion that waited for Werner {#sec:exg-waited}

Think for a moment about what would have happened if these changes had taken a thousandth of a second. A green salt would have been rose before it was dissolved. Each salt with the same parts would have given the same solution, whatever it had looked like in the bottle. There would have been no row of needles, no two forms of one formula, and no argument between two men, because there would have been nothing to argue about.

Werner's theory was built on cobalt(III), chromium(III) and platinum. That is no accident, and it is no sign that other metals have no complexes. These are the ones that *wait*, so that a chemist with a bottle, a filter and a clock on the wall can look at them.

**Look back.** The number 190.6 is a fact about a moment. The number 379.6 is a fact about the end. How the one becomes the other is a third fact, and no table of constants contains it.
