---
title: Pascal and the Step
---

## One neighbour more {#sec:cpl-one-more}

You have a comb for two neighbours. How do you get the one for three? You do not have to begin again. Take each line that you have, and let the new neighbour work on it. The new one is up or down, so each line splits into two, half a step to the left and half a step to the right.

Do it with 1, 2, 1. The left line gives 1 and 1. The middle one gives 2 and 2, and the right one gives 1 and 1. Where two lines meet at one place, their heights add up. You get 1, 1 + 2, 2 + 1, 1, and that is 1, 3, 3, 1. Four lines, and this is the $\ce{CH2}$ group of 4-ethylphenol with its three neighbours.

So each number in a row is the sum of the two numbers above it. This is the triangle of Pascal (@fig:cpl-pascal), which you met with coins (@sec:cha-triangle). Chemists use its rows so often that each has a name.

::: figure fig:cpl-pascal {fig=a2-08-pascal-rows width=1}
Seven rows, from no neighbour to six. The bars have the heights of the numbers, and the tallest of each row is drawn equally high. On the right are the letter and the name of the comb.
:::

In @fig:cpl-coin-builder you add the neighbours one by one. Watch two things: the number of lines, and what happens to the outer ones.

::: figure fig:cpl-coin-builder {fig=a2-08-coin-builder width=1 interactive=coin-builder}
The comb of a group with 0 to 6 equal neighbours. Each new neighbour splits all lines into two, and lines that meet add up. The page shows four of the seven steps. Computed with a step of 7 Hz at 500 MHz.
:::

::: theorem thm:cpl-n-plus-one (The comb of equal neighbours) {lean="none: a count of heads and tails, proved below in words"}
A group has $n$ neighbours, and all of them couple to it with the same step. Its own shift is far from theirs. Then its signal has
$$ n + 1 $$ {#eq:cpl-lines}
lines with equal gaps. The heights are in the ratio of the numbers
$$ \binom nk = \frac{n!}{k!\,(n-k)!}, \qquad k = 0, 1, \dots, n . $$ {#eq:cpl-heights}
:::

::: derivation der:cpl-n-plus-one (Why the comb is a row of Pascal)
1. *One molecule.* Let $k$ of its $n$ neighbours be up and $n - k$ be down. Each one that is up moves the frequency by $+J/2$, and each one that is down by $-J/2$. So the shift from the middle is
$$ k\,\frac J2 - (n-k)\,\frac J2 = \left(k - \frac n2\right)J . $$
2. *The places.* Only the number $k$ counts, and not *which* neighbours are up. It runs from 0 to $n$. So there are $n + 1$ places, and from one to the next it is one step $J$.
3. *The heights.* Up and down are equally likely for each neighbour, and the neighbours do not ask each other. So all $2^n$ cases are equally common. The number of cases with $k$ neighbours up is the number of ways to choose $k$ out of $n$, and that is $\binom nk$.
:::

Read the conditions again, because the sentence "$n+1$ always holds" is the second great error of this chapter. The neighbours must all have the *same step*. If they do not, you need a tree (@sec:cpl-tree). And their shift must be *far* from ours. If it is not, the comb leans, and in the end it falls apart (@sec:cpl-roof).

## The step has a name {#sec:cpl-step}

::: definition def:cpl-coupling-constant (Coupling constant) {lean="none: a name for a measured number"}
The **coupling constant** $J$ between two nuclei is the step, in hertz, by which one of them splits the signal of the other. It is the same number seen from both sides, and it does not depend on the magnet.
:::

Why the same number from both sides? The coupling is one energy that belongs to the *pair*. The pair has slightly more of it when both spins point the same way, and slightly less when they do not. Whichever of the two you turn over, you pay the same difference. So the $\ce{CH2}$ group shows the $\ce{CH3}$ group its step, and the $\ce{CH3}$ group answers with the same one.

And why hertz and not ppm? A shift is a *share* of the field, so it grows with the magnet, and ppm takes the growth out. The step comes from the neighbour, and the neighbour does not get stronger. So the step has the same number of hertz on each instrument. In ppm it shrinks when the magnet grows (@fig:cpl-hertz-stay).

::: figure fig:cpl-hertz-stay {fig=a2-08-hertz-stay width=1}
One quartet and one triplet on two instruments. In ppm the combs are wide at 60 MHz and narrow at 500 MHz. Under each comb is its step in hertz, and it has not changed. Computed from the shifts of record 681 with a step of 7.5 Hz.
:::

This gives you a test. Two lines are near each other, and you do not know if they are a doublet or two signals of two groups. Measure on a second magnet. If the gap stays the same in hertz, it is a comb. If it stays the same in ppm, it is two signals.

::: example ex:cpl-ethyl (The ethyl group of 4-ethylphenol)
*The lines, at 500 MHz.* The $\ce{CH3}$ group: 1.083, 1.067 and 1.052 ppm. The $\ce{CH2}$ group: 2.421, 2.406, 2.391 and 2.376 ppm [@bmrb2026].

*From ppm to hertz.* One ppm is 500 Hz. The gaps of the $\ce{CH3}$ group are $0.016 \times 500 = 8.0$ Hz and $0.015 \times 500 = 7.5$ Hz. Those of the $\ce{CH2}$ group are 7.5 Hz, three times.

*Is 8.0 another step than 7.5?* No. Look at the list. It has three decimals, and the last one stands for $0.001 \times 500 = 0.5$ Hz. Each place is rounded by up to 0.25 Hz, so a gap between two of them can be wrong by up to 0.5 Hz. A list like this moves in steps of 0.5 Hz, and it cannot tell 7.5 from 8.0.

*A better way.* Take the first and the last line of the comb and divide by the number of gaps. For the triplet that is $(1.083 - 1.052) \times 500/2 = 7.75$ Hz, now with an error of at most 0.25 Hz. For the quartet it is $(2.421 - 2.376) \times 500/3 = 7.5$ Hz. The two agree within the rounding.

*What we write.* 2.40 (q, 7.5 Hz, 2H) and 1.07 (t, 7.5 Hz, 3H). *What we say.* This fits an ethyl group, $\ce{CH3-CH2-}$, whose $\ce{CH2}$ has no other hydrogen next door.
:::

::: figure fig:cpl-ethyl-measured {fig=a2-08-ethyl-measured width=1}
The two combs of the example with their gaps in hertz. Beside each comb is the row of Pascal. Measured: record 681 of the BMRB, by Francisca Jofre, Mark Anderson, John Markley and Ravi Rapolu, 500 MHz, in benzene with heavy hydrogen [@bmrb2026]; we cut out two ranges.
:::

Look closely at the heights in @fig:cpl-ethyl-measured. The inner lines of the quartet are 0.97 and 1, and the outer ones 0.33 and 0.35. The rule says one third. Good.

## Find the partner {#sec:cpl-partners}

Now you can use the dividers of the opening on a whole spectrum. Each comb has a step. Two combs with *no* step in common are no partners, and you may strike this pair out. Two combs with the *same* step may be partners (@fig:cpl-same-step).

::: figure fig:cpl-same-step {fig=a2-08-same-step-two-sides width=1}
Partners have the same step. Two pairs talk, one with 7.1 Hz and one with 6.2 Hz. The single line talks to nobody. Invented for this page.
:::

Why only "may"? Because the step of most $\ce{CH3-CH2}$ groups lies near 7 Hz. A molecule with two ethyl groups shows two pairs with nearly the same step, and the dividers cannot tell who belongs to whom. A second clue helps: the numbers have to fit both ways. If A is a quartet with two hydrogens, its partner has *three* hydrogens, and it must be a triplet, because A has *two*. So each side foretells the other one.

::: law law:cpl-two-way (The test of two partners) {evidence=lab:cpl-measure-j lean="none: a rule for reading a measurement"}
Two signals can be partners only if both show the same step, within the error of the list. The number of lines of each one must fit the number of hydrogens of the other one.
:::

There is a third clue, and it is easy to miss. The combs of two partners lean a little towards each other. Of two lines that should have the same height, the one on the side of the partner is a little higher. @sec:cpl-roof gives the reason.

::: check chk:cpl-partners
@fig:cpl-check-partners has five signals, A to E, with their steps and areas.

1. Who talks to whom?
2. Which signal has no neighbour?
3. Can you say from the combs, without the shifts, how the two pieces are joined to each other?
:::

::: figure fig:cpl-check-partners {fig=a2-08-check-partners width=1}
For the check. Five signals of one molecule at 500 MHz. Invented for this page.
:::

## Seven lines, and you see three {#sec:cpl-septet}

What did you predict for propan-2-ol? The hydrogen on the middle carbon has two $\ce{CH3}$ groups next door. That is six neighbours, and all six are equal. So $n = 6$, and there are *seven* lines: a septet.

::: example ex:cpl-septet (How high are the outer lines?)
*The row for six.* 1 : 6 : 15 : 20 : 15 : 6 : 1. The sum is $2^6 = 64$.

*The shares.* Each outer line has $1/64 = 1.6\,\%$ of the area, and the middle one has $20/64 = 31\,\%$. Beside the middle line an outer one is $1/20 = 5\,\%$ high.

*What does it mean on the screen?* The signal belongs to a single hydrogen, and seven lines share its area. An outer line gets less than two hundredths of it. A little noise is enough to hide them. Then you count five.
:::

This is no invented danger. The substance carvacrol has the same piece in its molecule, one hydrogen between two $\ce{CH3}$ groups. In the list of record 1154 of the BMRB its signal has *three* lines: 2.830, 2.816 and 2.803 ppm. "A triplet", you say, "so two neighbours." The measured curve of the same record tells another story (@fig:cpl-septet-hidden). All seven lines are there. The program that made the list took only the tallest ones.

::: figure fig:cpl-septet-hidden {fig=a2-08-septet-hidden width=1}
Above, the three lines of the list. Below, the measured curve of the same record, and under it the row of Pascal for six neighbours. Measured: record 1154 of the BMRB, by Nesterova, Clos, Stancic, Anderson and Markley, 500 MHz, in CDCl₃ [@bmrb2026]; we cut out one range.
:::

How could you have known without the curve? By the partner. The two $\ce{CH3}$ groups give a doublet at 1.21 ppm with six hydrogens and a step of 6.9 Hz. Six hydrogens with this step must split their partner into seven. And by the heights: a triplet has 1 to 2 to 1, and the three lines of the list have 0.75 to 1 to 0.79. When the inner lines of a comb are nearly equally high, look for more lines outside.
