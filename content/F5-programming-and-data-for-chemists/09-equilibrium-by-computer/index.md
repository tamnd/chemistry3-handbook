---
title: Equilibrium by Computer
---

::: figure fig:eqc-opening {fig=f5-09-opening-well width=1}
One bottle of water and two columns of numbers. The blue column is the answer of the program of this chapter. The other one is what a small change in the program makes of it after one step. The bottle is invented, and the numbers are computed.
:::

The water in this bottle comes from a well. Rain ran through a field and then through limestone, and it took a little of everything along: calcium, carbonate, phosphate and ammonium. How many kinds of particles are in it? You would perhaps say five or six. Count the names in @fig:eqc-opening. There are 15, and water itself is not even among them.

Nobody can put a spoon into the bottle and take out only the $\ce{HCO3-}$. What we know is what was put in, five totals. And we have a table with ten constants, which other people measured with great care. Fifteen amounts are unknown, and all of them hang together. If one of them changes, the other 14 change too.

A program finds the 15 amounts in 14 steps. Its heart is a loop of twenty lines. The same program with one change finds, in its very first step, an amount of phosphate that is *below zero*. That is less than nothing in a bottle. What is the change?

::: figure fig:eqc-three-views {fig=f5-09-three-views-bottle width=1}
The same water in three views. You see a clear liquid. In it are ions, molecules and pairs of ions. On paper they are words that are made from a few letters.
:::

In this chapter you build this program, first with a pencil. You need no new word of the language Go for it, and you need no computer to follow. What you need is one idea about words and letters, one about totals and one about powers of ten.

## Goals

After this chapter you can:

- write each species in a bottle with a few building stones, as a word is written with letters;
- turn a recipe into totals, also when a total is below zero;
- take a step of the calculation on paper, in powers of ten, so that no amount can become negative;
- read the answer and say in three sentences what is in the bottle;
- find the constant that matters, and say how sure the answer is.

## Are you ready?

1. An acid has the constant $\mathrm{p}K_\mathrm{a} = 4.76$. At which pH is half of it an ion?
2. What is $\lg(2 \times 10^{-3})$, roughly, if $\lg 2 = 0.30$?
3. You look for the place where a curve crosses zero, and you know its slope at your guess. How do you find a better guess?
4. A solution has pH 9. How much $\ce{OH-}$ is in it, in mol/L?

Here are the answers. In question 1 it is pH 4.76 (@def:pro-ka). In question 2 it is $0.30 - 3 = -2.70$. In question 3 you follow the tangent down to zero (@der:num-newton). In question 4 it is $10^{-14}/10^{-9} = 10^{-5}$ mol/L (@def:pro-ph).

## Predict

The program uses ten constants. You double all of them, except the one of water. Every pair and every molecule in the table now holds together twice as strongly. Does the pH of the well water move by a little or by a lot? Write down a number, and a reason. Then turn to @sec:eqc-predict-answer.
