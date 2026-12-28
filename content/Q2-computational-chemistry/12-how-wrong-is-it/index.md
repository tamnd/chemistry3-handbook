---
title: How Wrong Is It?
---

::: figure fig:err-opening {fig=q2-12-opening-one-line-of-a-table width=1}
One line of a table that programs are tested with, before and after the repair, and the note that stands beside it. The energies are in kcal/mol, as in the file.
:::

There is a table with the measured energies of 643 small molecules on their way from the gas into water [@mobley2014]. A negative number means that the molecule likes to be in the water. All over the world people run their programs on these molecules and look how far the results are from the table. The table is the judge.

For years one line had the number −3.76 kcal/mol. The molecule would like water. Then somebody opened the old paper behind the line. It has a short name in it, HFP. In the table that was read as hexafluoropropan-2-ol. But in the paper it stands for hexafluoropropene, and that one does not like water at all. The new number is above zero.

Now think of all the programs that had been tested before the repair. A good one said "this molecule stays out of the water", and it got a bad mark. Perhaps its author went home and searched for the mistake in his own program. **If your calculation and the table do not agree, who is wrong? And if they agree, how do you know that the next one will be right as well?**

::: figure fig:err-three-views {fig=q2-12-three-views-one-error width=1}
An error in three views. You see a gas over water. A molecule crosses the surface, and that has an energy. And in the graph there is a point that does not lie on the line.
:::

@fig:err-three-views shows what this chapter is about. All chapters before it made numbers. This one asks how far you can trust them. You need no computer for it. A pencil, a list of errors and some patience are enough.

## Goals

After this chapter you can:

- say what must be equal on both sides before you compare two numbers;
- write the error of a method as a mean, a spread and a worst case, with the number of molecules beside it;
- say which part of an error goes away in a difference, and build a reaction on paper in which most of it does;
- give an interval for a molecule that nobody has tested, and say what this interval assumes;
- find a line in a table that cannot be right, and say when to doubt the measurement.

## Are you ready?

1. A balance shows 0.3 g too much each time. Is that a lack of trueness or a lack of precision, and does the mean of 100 weighings help?
2. Two readings have separate errors with the standard uncertainties 3 and 4. What is the uncertainty of their difference?
3. You have 18 results in a bag. How do you find the uncertainty of their mean by drawing, without any formula?
4. A Gibbs energy is wrong by 5.7 kJ/mol at 298 K. By what factor is the equilibrium constant wrong?

The answers are these. Trueness, and no mean helps, because the error is the same each time (@def:tru-trueness). It is 5, since the squares add (@law:prp-squares). Draw 18 results, put each one back after you drew it, take the mean, and do this many times; the scatter of the means is the uncertainty (@def:cur-bootstrap). By a factor of ten (@eq:far-gibbs-constant). If the first two are new to you, read Chapters 4 and 6 of F3 before you go on.

## Predict

A method was tested on a list of 74 molecules. Its mean error is 1.3 kJ/mol. How far off can it be for one molecule of the *same* list?

- A: about 1.3 kJ/mol;
- B: at most 2.6 kJ/mol;
- C: more than 6 kJ/mol.

Write down your letter and one reason. @sec:err-four-numbers has the answer.
