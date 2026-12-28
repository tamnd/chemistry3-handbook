---
title: The same tank on two days
---

Somebody keeps a book beside the tank. On Monday it says *301 K, all quiet*. On Tuesday it says *419 K, all quiet*. How can both days be quiet?

## What the tank is {#sec:hys-the-tank}

We need one tank with numbers. They are round, and we invented them. The tank stays with us for the whole chapter.

- The feed comes in with $T_0 = \qty{300}{K}$. That is a warm day, 27 °C.
- The space time is $\tau = \qty{100}{s}$. The liquid in the tank is replaced about once in 100 seconds.
- The reaction from A to B is of first order. At 350 K its constant is $k = \qty{0.010}{s^{-1}}$, and the barrier is $E_\mathrm{a} = \qty{80}{kJ/mol}$.
- If all of A reacts, the mixture gets 120 K warmer. This is $\Delta T_\mathrm{ad}$.
- No heat goes through the wall.

The stirrer is fast. So the whole tank has one temperature $T$ and one conversion $X$, and the stream that leaves has the same two.

Two things must fit together. The *clock* says how much of A reacts while it is in the tank, by @eq:tnk-tank-first. The *heat* says how warm the tank gets from this, by @eq:wrm-adiabatic-line:
$$ X = \frac{k\tau}{1 + k\tau}, \qquad T = T_0 + X\,\Delta T_\mathrm{ad} . $$ {#eq:hys-both}

In the first equation $k$ depends on $T$. So each equation needs the answer of the other one. The reaction needs warmth to run, and the warmth comes from the reaction.

## Monday and Tuesday {#sec:hys-monday-and-tuesday}

::: example ex:hys-two-days (Do both days fit?)
*The question.* On Monday the tank has 301.4 K, and on Tuesday 418.7 K. Do these numbers fit to both equations?

*Monday.* At 301.4 K the constant is tiny, $k = 0.000119$ for each second. So $k\tau = 0.0119$ and $X = 0.0119/1.0119 = 0.0118$. This share gives $0.0118\times120 = 1.4$ K. The tank has $300 + 1.4 = 301.4$ K. It fits.

*Tuesday.* At 418.7 K the constant is 0.910 for each second. So $k\tau = 91$ and $X = 91/92 = 0.989$. This gives $0.989\times120 = 118.7$ K, and the tank has 418.7 K. It fits, too.

*Look back.* On both days the same two equations hold. Nobody made a mistake, and none of the days is an exception.
:::

Between the two days $k$ grows by a factor of more than 7,000. That is the whole trick. On Monday the reaction is too slow to warm the tank, so it stays slow. On Tuesday it is fast enough to keep the tank hot, so it stays fast.

::: figure fig:hys-match-and-wood {fig=t6-05-match-and-wood width=1}
The same air, the same wood. The match on the left has never been lit, and it can lie like this for years. The others have been lit once.
:::

You know this from a box of matches. A match lies in air for years and does nothing (@fig:hys-match-and-wood). Another match burns in the same air, and it goes on until its wood is used up. The air does not say which of the two you will find. The past of the match does. (A match is no steady tank, because nobody feeds it with new wood. We come to a better picture in @sec:hys-a-candle.)

## What "steady" says {#sec:hys-what-steady-says}

*Steady* means that nothing in the vessel changes with time (@def:mbl-steady-state). As much heat leaves as is made, and as much A is used up as comes in. The word says nothing about *how many* such states there are. We hear "the steady state" so often that we expect one.

::: definition def:hys-steady-state-multiplicity (Steady-state multiplicity) {lean="none: a definition"}
A vessel has **steady-state multiplicity** when it has more than one steady state for the same feed, the same flow and the same surroundings.
:::

The feed and the pump do not decide between these states. So something else must: the *history*. Which tank you find on Wednesday depends on what it was on Tuesday. That is new. In the first three chapters, feed and vessel told you the outlet. Here you must ask one more question: *how did it get there?*

A person who does not know this looks for a broken pump. The settings are written down correctly, and yes, yesterday the same settings gave 99 percent.

::: check chk:hys-two-days
1. Somebody reads 360 K in our tank with a feed of 300 K. From @eq:hys-both, is this a steady state? (At 360 K the clock gives $X = 0.68$.)
2. The tank stands cold. You make the stirrer faster. Does it become hot?
3. A tank has no reaction in it at all. How many steady states can it have?
:::
