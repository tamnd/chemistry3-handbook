---
title: Counting and Chance
---

::: figure fig:cha-bacterium {fig=f1-11-bacterium width=1}
A bacterium and a millilitre of water, not to one scale. A rod of 1.5 fL that is 0.9 µm wide has a length of 2.7 µm. In the cell you could count the free hydrogen ions on the page.
:::

The bacterium *Escherichia coli* is a rod with round ends. A cell that has stopped growing has a volume of about 1.5 fL [@volkmer2011, table 1]. One femtolitre is $10^{-15}$ L. In one study most cells brought the pH inside back to a value between 7.0 and 7.5 after a shock of acid [@martinez2012]. Take 7.5. How many free $\ce{H+}$ ions are in the cell?

You need one line for it. At pH 7.5 a litre has $10^{-7.5}$ mol of them, and so

$$ \qty{1.5}{}\times10^{-15}\ \mathrm{L} \times 10^{-\qty{7.5}{}}\ \mathrm{mol/L} \times \const[4]{N_A} = 29. $$

Twenty-nine! "Free" means that no protein and no buffer holds the ion at this moment. The cell is full of proteins, and all its chemistry runs at this pH. But the ions that make the pH would fit on a hand-written list.

Now think of a camera that sees each free ion. (Nobody has one.) You take a picture of the cell, and a moment later another one, and so on. Between two pictures some ions are caught by a protein, and others are set free. What do you count? Take a vote before you go on.

1. Always 29. The pH is 7.5, and this fixes the number.
2. Most often something between 20 and 40.
3. Anything from none to some hundreds. It is chance, and nobody can say more.
4. The question has no meaning. A pH is a property of a solution, and not a count of ions.

In a glass of water nobody asks this. A millilitre at pH 7 has $6\times10^{13}$ free ions, and a pH meter shows the same value all day. But the ions in the glass are caught and set free by the same chance as those in the cell. Somewhere on the way from 29 to $6\times10^{13}$ chance turns into a number that you can trust to many digits.

That is the subject of this chapter. "It is chance" often sounds like the end of a conversation, as in the third vote. For a chemist it is the start of one. A count that is left to chance follows laws, and the larger the count, the more they tell you. Temperature, pressure and pH are sharp because of them.

The only tool that you need is counting. We begin with the ways to build one molecule.

## Goals

After this chapter you can:

- count in how many ways a result can come about, with a tree and with a formula;
- say how high the lines of a mass spectrum are when you know the shares of the isotopes;
- say how far a count strays from its mean, for 29 ions and for a mole;
- show why the molecules of a warm body share their energy as $\mathrm{e}^{-E/k_\mathrm{B}T}$;
- say when a bell curve is right, and when it is not.

## Are you ready?

1. You throw a die twice. What is the chance of two sixes?
2. About half of all bromine atoms have the mass number 79, and the others have 81. Which mass numbers can a molecule $\ce{Br2}$ have?
3. What is the square root of 10,000, and of $10^{24}$?
4. Write $\ln 2 + \ln 3 + \ln 4$ as one logarithm.
5. How many ions are in 1 L, when their concentration is $10^{-7}$ mol/L?

The answers are 1/36; 158, 160 and 162; 100 and $10^{12}$; $\ln 24$; $6.0\times10^{16}$. If the second one was new to you, look at @sec:atoms-of-one-element first. The logarithms are in @sec:which-power.

## Predict

You throw 100 coins and count the heads. You do this ten times. In how many of the ten throws do you see *exactly* 50 heads? Write down a number from 0 to 10, and keep the paper. @sec:mean-and-spread comes back to it.
