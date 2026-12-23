---
title: Where the picture stops
---

A good way to learn a model is to push it until it breaks. The model of this chapter has hard balls, one meeting of two, and a threshold. Each of these can be wrong, and there is a gas reaction for each case.

## Caught from far away {#sec:hit-pull}

Laboratories measure traces of solvents in the air of rooms with an instrument that uses ions. A molecule of water with one proton more, $\ce{H3O+}$, meets a molecule of acetone and gives it a proton. The instrument needs the rate constant, and Tunga Salthammer and his group computed it for many substances [@salthammer2023]. For acetone they have $3.2$ to $3.6 \times 10^{-9}\ \mathrm{cm^3}$ per molecule and second, for the 80 °C of the instrument. The theory behind these numbers is good to 10 to 25 percent.

Now compute with balls. The partners are heavier than nitrogen and a bit larger, so take 0.60 nm². At 353 K the relative speed is 722 m/s. All meetings together give $4.3 \times 10^{-10}$. That is with no threshold and no steric factor, and it is still *too slow by a factor of eight*. The speed limit of @sec:hit-constant is broken.

::: figure fig:hit-above-one {fig=p4-07-factor-above-one width=1}
A ball has to be hit. An ion pulls. The molecule of acetone has a minus side and a plus side. It turns toward the charge, and its way bends. The disc from which it is caught has eight times the area of the two bodies.
:::

What went wrong? Balls do nothing until they touch. But a charge pulls on a polar molecule from far away. The partner that would have missed is caught, and the target is much larger than the bodies: 4.8 nm² in place of 0.60. So $P = 8$, and this is no share of anything. It tells you that $\sigma$ was the wrong area.

## Partners that stay, and three that meet {#sec:hit-stay}

Two balls touch and part. How long does it take? The time to cross one diameter is $0.37\ \mathrm{nm}/671\ \mathrm{m/s}$, about 0.55 picoseconds. In a room each molecule spends only 0.4 percent of its time in touch with another one. The rest is flight.

Real partners can stay longer. If they attract each other, they may turn around each other many times, like two dancers who hold hands, until enough energy happens to sit in the right place. During this time the energy of the meeting gets spread over all the springs of the pair. For such a pair the line of centres at the first touch does not decide anything.

::: figure fig:hit-stay {fig=p4-07-partners-that-stay width=1}
Two ways to meet, as distance against time. Hard balls come and go in half a picosecond. Partners that attract each other can stay for many turns, and then they fall apart, forward or backward.
:::

And what about three? In the air the reaction $\ce{2NO + O2 -> 2NO2}$ has the rate $k[\ce{NO}]^2[\ce{O2}]$, and "three molecules meet" is a tempting picture (P2, Chapter 6). Count it. While two balls touch, for 0.55 ps, a third one can come. This gives at most $4.6 \times 10^{-32}\ \mathrm{cm^6}$ per second for a constant of order three. Measured is $2.0 \times 10^{-38}$ [@atkinson2004, page 1573], two million times smaller. So meetings of three are not too rare for this reaction. There are far more than enough. The count does not exclude the picture. The next graph does.

## Slower when warmer {#sec:hit-slower}

::: figure fig:hit-slower {fig=p4-07-slower-when-warmer width=0.85}
The constant of $\ce{2NO + O2}$ from 270 to 600 K, against the model with the lowest possible threshold, zero. The model can only go up. The measured constant falls to a third.
:::

In this model the constant grows with the temperature, always. Even without a threshold there is the $\sqrt T$ of the speed. But $\ce{2NO + O2}$ gets *slower* when you warm it, by a factor of three between 270 and 600 K. No choice of $\sigma$, $E_0$ and $P$ can make a ball do that.

The way out is a pair. If two molecules hold together for a while and the third one comes to the *pair*, then what counts is how many pairs there are. Warm gas has fewer of them, because the pairs fall apart. Chapter 6 has the balance that you need for this, and Chapter 5 shows such a slope below zero.

## What balls do not know {#sec:hit-limits}

::: figure fig:hit-balls {fig=p4-07-what-balls-do-not-know width=1}
What a hard ball leaves out: a shape, springs inside, a pull from far away, and the way back.
:::

Put the list together, and put beside each point what repairs it.

| The model says | Truth | Who repairs it |
| --- | --- | --- |
| A molecule is a ball | It has sides, and it must turn | Chapter 8 counts the ways to stand in the pass |
| Nothing inside can move | Springs take up energy and give it back | Chapter 9 shakes a molecule until it breaks |
| Nothing happens before the touch | Charges and poles pull | P14 follows single meetings |
| $P$ and $\sigma$ are chosen after the fact | A theory should predict them | Chapter 8, with an entropy |
| It speaks of one direction | The constants of both ways are tied by the balance | Chapter 8 |

The last line is the most serious one. In P2 you saw that $k_\text{forward}/k_\text{back}$ is the constant of the balance, and P3 ties this to energy *and* entropy. Balls have no entropy to give. If you choose one $P$ for the way there and one for the way back, nothing in the model tells you that the two belong together.

So is the model bad? Ask what you want from it. It gives you the speed limit from a size and a mass, and this limit is good to a factor of two. It gives the exponential, with a reason. And it gives $P$, a measured sign that says how unlike a ball a molecule is. For three lines of algebra that is a rich harvest.

::: check chk:where-the-picture-stops
1. A neutral gas pair has $P = 0.01$, and an ion with a polar molecule has $P = 8$. Which of the two can you read as a share, and why not the other?
2. A reaction of two gases gets slower when it is warmed. Which sentence is safe: "the threshold is negative", or "it is not one simple meeting"?
3. How many times longer than 0.55 ps must a pair stay together, so that at $\const[4]{p_std}$ it meets a third molecule in this time in most cases?
4. In @fig:hit-check-stops each case breaks one assumption of the model. Match them.
:::

::: figure fig:hit-check-stops {fig=p4-07-check-picture-stops width=1}
For the check question 4. Four cases on the left, and four assumptions on the right.
:::
