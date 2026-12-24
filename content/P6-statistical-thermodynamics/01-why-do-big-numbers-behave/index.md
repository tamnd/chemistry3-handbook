---
title: Why Do Big Numbers Behave?
---

A friend offers you a bet. You throw ten coins, and she pays you when exactly five of them show heads. Then she offers a second bet with a thousand coins. This time you win when the heads are anywhere from 450 to 550. Which bet do you take? And would you put your bicycle on it?

@fig:thr-opening shows what to expect. In place of coins there are small squares of paper with a dot on one side. A square lands with the dot up or with the dot down. Look at the three throws of ten first. They have little in common. Now look at the three throws of a thousand. You could exchange them, and nobody would notice.

::: figure fig:thr-opening {fig=p6-01-opening-ten-and-a-thousand width=1}
Ten squares fall three times, and a thousand squares fall three times. Blue squares show their dot. The throws were made by a program with random numbers and not by hand.
:::

No square knows about the others. Nobody tells the thousand to divide fairly. Each of them falls as it falls, and still the crowd does nearly the same thing each time. Where does the order come from, when every part acts by chance?

This is a question of chemistry. A pressure gauge on a gas bottle stands still. Yet the gas is a crowd of molecules that hit the wall one by one, without any plan. In P3 the pressure, the entropy and the temperature were quantities of the whole sample, and you never had to say what a molecule does. In Q1 you met single molecules with their levels of energy. This volume builds the bridge between the two, and it has only one tool: we count.

::: figure fig:thr-three-views {fig=p6-01-three-views width=1}
One thing seen in three ways. Left: the needle of a gauge stands still. Middle: molecules cross from one half of the vessel to the other all the time. Right: the number of ways for each split, here for 100 molecules.
:::

@fig:thr-three-views has the whole chapter in it. What you see is a needle at rest. What the molecules do is a restless traffic. The bars on the right connect the two, and by the end of the chapter you can draw them for any number of molecules.

## Goals

After this chapter you can:

- tell a way from a distribution, and count the ways of a small case with a pencil;
- say how wide the result of a throw is before you throw, for 10 things or for 10²²;
- write the logarithm of a huge number of ways, and say why the largest distribution is enough;
- get the entropy of a gas that expands, and its pressure, from a count;
- say what the one assumption of this volume claims, and what it does not claim.

## Are you ready?

1. In how many orders can you write three heads and two tails?
2. What is $\ln(6\times10)$ when you know that $\ln 6 = 1.79$ and $\ln 10 = 2.30$?
3. How large is the spread of the number of heads in 100 throws?
4. A sample can be arranged in $W$ ways that are all equally likely. What is its entropy?

The answers: 10 orders (@eq:cha-ways). For question 2 add the two logarithms, and you have 4.09. The spread in question 3 is $\tfrac12\sqrt{100} = 5$ (@eq:cha-spread). In question 4 it is $S = k\ln W$, where $k$ is the constant of Boltzmann (@eq:why-boltzmann in P2). If question 1 was hard, read @sec:cha-triangle first. If question 4 was hard, read @sec:why-log-of-ways.

## Predict

Two dice fall. Is a sum of 7 as likely as a sum of 2, or twice as likely, or six times? Write down your number. The first section has the answer. Then write down a second guess: which of the two bets is the better one, and by how much?
