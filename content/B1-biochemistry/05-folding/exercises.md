---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it. In an estimate, a factor of three either way is a good result. Numbers marked as invented are made up for this page. All of this is work on paper.

## First steps

::: exercise exr:fld-what-broke {level=1 kind=context views=true}
Three things happen to three proteins. *A* is whipped to a foam. *B* is kept in strong acid for a day, and afterwards the liquid is full of free amino acids. *C* is opened by urea, and its S-S bridges have become SH.

Draw each protein before and after, in two views: once as a row of letters, and once as a sketch of its shape in space. Which of the three are denaturations? In which of the two views do you see a cut in the chain, and in which one do you see that only the shape was lost?
:::

::: exercise exr:fld-share-of-weak {level=1 kind=computation}
The balance of a protein is −25 kJ/mol at 25 °C.

- *(a)* What share of its chains is open?
- *(b)* Another protein has one open chain in a thousand. How large is its balance?
:::

::: exercise exr:fld-five-bridges {level=1 kind=computation}
A protein has ten cysteines and five bridges. Its bridges are opened, and then they close again in urea.

- *(a)* In how many ways can they pair?
- *(b)* How much of the work of the native protein do you expect?
- *(c)* What share of the chains has the right partner at least for the first cysteine?
:::

::: exercise exr:fld-read-melting {level=1 kind=data}
Somebody warms a protein slowly and measures the open share (computed from invented numbers).

| Temperature, °C | 44 | 46 | 48 | 50 | 54 | 56 | 58 |
| --------------- | --- | --- | --- | --- | --- | --- | --- |
| Open share | 0.06 | 0.11 | 0.20 | 0.34 | 0.66 | 0.79 | 0.88 |

- *(a)* Read $T_\mathrm{m}$ from the table.
- *(b)* What is $\Delta G$ of folding at $T_\mathrm{m}$? What sign has it at 46 °C and at 58 °C?
- *(c)* At 50 °C, how large is it? Use @eq:fld-unfolded-share backwards.
:::

## Two ideas at once

::: exercise exr:fld-hidden-charge {level=2 kind=context}
In a protein with a balance of −28 kJ/mol one leucine becomes an aspartate. @fig:fld-problem-charge shows two places where this can happen: place *a* in the middle of the ball, and place *b* on its outside.

- *(a)* Which change does more harm? Give two reasons.
- *(b)* Suppose that the change at *a* makes the balance weaker by 12 kJ/mol (invented). By what factor does the open share grow at 25 °C?
- *(c)* The harm at *a* gets smaller when the water is made sour. Why?
- *(d)* What if a lysine were near place *a*, with its end inside too?
:::

::: figure fig:fld-problem-charge {fig=b1-05-problem-hidden-charge width=0.95}
For @exr:fld-hidden-charge. Leucine and aspartate have nearly the same size. *Left:* place *a*, inside. *Right:* place *b*, at the border to the water.
:::

::: exercise exr:fld-with-a-partner {level=2 kind=data}
A protein can bind a small molecule, its partner. Its melting curve is measured twice, by itself and with much of the partner in the water (computed from invented numbers, with 400 kJ/mol).

| Temperature, °C | 50 | 54 | 58 | 62 | 66 | 70 |
| -------------------------- | ----- | ----- | ----- | ----- | ----- | ----- |
| Open share, by itself | 0.03 | 0.15 | 0.50 | 0.85 | 0.97 | 0.99 |
| Open share, with the partner | 0.001 | 0.005 | 0.031 | 0.16 | 0.50 | 0.84 |

- *(a)* By how much does the partner move $T_\mathrm{m}$?
- *(b)* The partner binds only to the folded chain. Explain the shift with one sentence about the equilibrium.
- *(c)* How large is $\Delta G$ of folding at 58 °C with the partner? Compute it from the share, and then again with @eq:fld-stability.
- *(d)* A laboratory looks for molecules that bind to a protein. How could it use this table?
:::

::: exercise exr:fld-one-milligram {level=2 kind=estimation}
**How many?** You have 1 mg of a protein of 14,300 g/mol in water at 25 °C. Its balance is −40 kJ/mol.

- *(a)* How many molecules is that?
- *(b)* How many of them are open right now?
- *(c)* All molecules are alike, so each one is open for the same share of the time. For how long is one molecule open in a day?
- *(d)* A friend says: "Then one can say the protein is folded, full stop." What do you answer?
:::

::: exercise exr:fld-charge-in-acid {level=2 kind=computation}
Ribonuclease has 5 aspartates, 5 glutamates, 10 lysines, 4 arginines and 4 histidines, and its chain has two ends.

- *(a)* Estimate its charge at pH 7 and at pH 2. Take histidine as neutral at pH 7 and as plus at pH 2.
- *(b)* Why does the charge at pH 2 help the opening of the ball?
- *(c)* Why does it also keep the opened chains from sticking?
- *(d)* Much kitchen salt is added at pH 2, and the solution is heated. Which of the two, *(b)* or *(c)*, would you worry about first when it cools?
:::

::: exercise exr:fld-two-each {level=2 kind=computation}
A chain has 50 residues, and each one has only two shapes. It tries $10^{13}$ shapes in a second.

- *(a)* How long does it take to try them all?
- *(b)* Now take 100 residues. Guess first: twice as long, a thousand times as long, or more?
- *(c)* A real protein with 100 residues folds in a few thousandths of a second. How many shapes can it have tried at most?
- *(d)* What share of all its shapes is that?
:::

::: exercise exr:fld-sulfur-to-oxygen {level=2 kind=context views=true}
**Change one atom.** In ribonuclease the sulfur atom of cysteine 72 is replaced by an oxygen atom. The residue is now a serine. Look at the change in two views.

- *(a)* *The bond.* What has become of the bridge 65-72? What is left on residue 65?
- *(b)* *The whole chain.* What changes in the folded state, and what in the open one? Which way does the balance move?
- *(c)* Use the table of @lab:fld-ribonuclease. What melting temperature do you expect, roughly?
- *(d)* Klink and co-workers replaced *both* cysteines of a pair and not only one. Which trouble did they avoid?
:::

## Longer questions

::: exercise exr:fld-one-second {level=3 kind=estimation}
Suppose for a moment that a chain does try all shapes, with three for each residue and $10^{13}$ tries in a second.

- *(a)* How many residues can a chain have, if it must be ready in one second?
- *(b)* How many, if it has the whole age of the universe, $1.4 \times 10^{10}$ years?
- *(c)* Compare the two answers. What does this say about hoping for a faster search?
- *(d)* Ribonuclease has 124 residues. Now let the chain keep each right choice, as the lock with the clicks does. How many tries does it need at most, and how long do they take? Why is the true time longer?
:::

::: exercise exr:fld-slope-at-middle {level=3 kind=derivation}
The melting curve is $f(T) = 1/(1 + e^{-\Delta G/RT})$ with @eq:fld-stability. Write $\Delta H_\mathrm{u} = -\Delta H$ for the heat that unfolding takes up.

- *(a)* Show that $-\Delta G/RT = \dfrac{\Delta H_\mathrm{u}}{R}\left(\dfrac{1}{T} - \dfrac{1}{T_\mathrm{m}}\right)$.
- *(b)* Derive that the slope at $T_\mathrm{m}$ is $\dfrac{\Delta H_\mathrm{u}}{4RT_\mathrm{m}^2}$.
- *(c)* Compute it for ribonuclease, with 476 kJ/mol and 335 K. By how many percent does the open share grow in one degree there?
- *(d)* Somebody measures a curve that rises by only 3 percent for each degree at 335 K. What $\Delta H_\mathrm{u}$ follows? Give two ways in which a protein could produce such a flat curve.
:::

::: exercise exr:fld-two-degrees {level=3 kind=estimation}
A person has a fever, and the body is at 39 °C in place of 37 °C.

- *(a)* Compute the open share of ribonuclease at both temperatures with @eq:fld-stability (476 kJ/mol, 335 K).
- *(b)* Do the same for a weak protein with 300 kJ/mol and $T_\mathrm{m} = 45$ °C (invented).
- *(c)* By what factor does each share grow? Which of the two proteins would a cell notice first?
- *(d)* So is a person with a fever "cooked a little"? Answer with your numbers.
:::

::: exercise exr:fld-low-score {level=3 kind=context}
A program foretells the structure of a protein with 260 residues. Its scores (invented) are: residues 1 to 110, above 90; residues 111 to 150, near 35; residues 151 to 260, above 85. In the picture the two good parts touch each other, and the middle part lies around them like a scarf.

- *(a)* What do you take from the picture, and what not?
- *(b)* Give two different reasons for the low score of the middle part.
- *(c)* The program is sure of each half. Does it follow that the two halves touch in the protein as in the picture?
- *(d)* What would you ask next, and which experiment could answer it? Use what you know from this chapter and from Chapter 4.
:::

::: exercise exr:fld-cold-side {level=3 kind=data}
@fig:fld-problem-cold shows $\Delta G$ of folding of one protein against the temperature (computed from invented numbers).

- *(a)* Read the two temperatures at which half of the chains are open. Where is the protein firmest, and how large is its balance there?
- *(b)* @eq:fld-stability gives a straight line. Which assumption makes it straight, and what must be true for this curve to bend?
- *(c)* What sign has $\Delta H$ of folding on the cold side? Use the rule from the first ready question.
- *(d)* What happens to the oily surface in the cold? What does the curve tell you about it?
- *(e)* Many laboratories keep their proteins in a fridge at 4 °C. Is the cold a good place for this protein, and what else speaks for the cold?
:::

::: figure fig:fld-problem-cold {fig=b1-05-problem-cold width=0.97}
For @exr:fld-cold-side. The balance of a protein that opens in the heat and in the cold. Below the line at zero the folded shape is better.
:::
