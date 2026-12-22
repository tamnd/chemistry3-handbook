---
title: Problems
---

One star is a first step, two stars need two ideas, and three stars can take an evening. Work with a pencil first. If you have a program or a web page that draws a molecule from a line, let it check you afterwards, and not before.

## First steps

::: exercise exr:smi-draw {level=1 kind=data views=true}
Draw the skeletal formula for each of the ten lines in @fig:smi-problem-lines. Which one is in milk that has turned sour, and which one is a ring without small letters?
:::

::: figure fig:smi-problem-lines {fig=f4-12-problem-ten-lines width=1}
For @exr:smi-draw. Ten lines and ten empty places.
:::

::: exercise exr:smi-write {level=1 kind=data views=true}
Write a line for each of the six molecules in @fig:smi-problem-drawings. Before you look at the solution, turn the page over and draw each molecule back from your own line.
:::

::: figure fig:smi-problem-drawings {fig=f4-12-problem-six-drawings width=1}
For @exr:smi-write. Look for a double bond with two sides in (e), and for a bridge across the ring in (f).
:::

::: exercise exr:smi-formula {level=1 kind=computation}
Give the molecular formula, with all hydrogens: (a) `OO`, (b) `O=C=O`, (c) `C=CC=C`, (d) `CSC`, (e) `N`, (f) `[Ca+2].[O-]C(=O)[O-]`.
:::

::: exercise exr:smi-cuts {level=1 kind=computation}
How many ring numbers does a line need for (a) ibuprofen, 15 atoms and 15 bonds, (b) sugar, 23 atoms and 24 bonds, (c) a cube with a carbon at each corner? Hydrogens are not counted. Why does the answer not depend on where you begin?
:::

::: exercise exr:smi-digit {level=1 kind=computation}
The last digit was torn off three labels: urea 57-13-?, vitamin C 50-81-?, vanillin 121-33-?. Calculate it.
:::

::: exercise exr:smi-keys {level=1 kind=data}
@fig:smi-problem-keys has six pairs of keys. For each pair, say what you can tell from the letters: the same drawing, another hand or side, another number of $\ce{H+}$, or another molecule. In which pair did one source leave something open?
:::

::: figure fig:smi-problem-keys {fig=f4-12-problem-keys width=1}
For @exr:smi-keys. The parts of each key stand under each other.
:::

## Two ideas at once

::: exercise exr:smi-same {level=2 kind=computation}
The twelve lines in @fig:smi-problem-same all have the formula $\ce{C4H10O}$. How many different molecules are they? Put the lines in groups.
:::

::: figure fig:smi-problem-same {fig=f4-12-problem-same-molecule-lines width=1}
For @exr:smi-same. Twelve lines, and fewer molecules.
:::

::: exercise exr:smi-mend {level=2 kind=data}
Each line in @fig:smi-problem-broken has one mistake. Above it stands what the writer meant. Mend the lines. Two of them get past a program without complaint. Which two, and which molecules do they mean as they stand?
:::

::: figure fig:smi-problem-broken {fig=f4-12-problem-broken-lines width=1}
For @exr:smi-mend. Five lines with one mistake each.
:::

::: exercise exr:smi-inchi {level=2 kind=derivation}
Build the InChI of propan-2-ol by hand. The program gives the numbers 1 and 2 to the end carbons, 3 to the middle carbon and 4 to the oxygen. Write the formula, the bonds and the hydrogens. In the layer of the hydrogens the atoms with one H come first.
:::

::: exercise exr:smi-read-inchi {level=2 kind=computation}
Draw these three: (a) `InChI=1S/C4H10/c1-4(2)3/h4H,1-3H3`, (b) `InChI=1S/CH4N2O/c2-1(3)4/h(H4,2,3,4)`, (c) `InChI=1S/C7H8O/c8-6-7-4-2-1-3-5-7/h1-5,8H,6H2`. Where is the double bond of (b), and how do you know?
:::

::: exercise exr:smi-hand {level=2 kind=data views=true}
Draw each of these with a wedge, and give *R* or *S* by the rules of Chapter 11: (a) `OC(=O)[C@H](O)C`, (b) `N[C@@H](CO)C(=O)O`, (c) `N[C@@H](CS)C(=O)O`, (d) `OC[C@@H](O)C`.

The lines (b) and (c) have the same signs at the same places. Do they have the same letter?
:::

::: exercise exr:smi-powder {level=2 kind=context}
Two shops sell a red pigment. Both give the CAS number 1309-37-1. One gives the key JEIPFZHSYJVQDO-UHFFFAOYSA-N, the other gives LIKBJVNGSGBSGK-UHFFFAOYSA-N. A colleague says that one shop sells the wrong powder. What do you answer, and what do you ask the shops?
:::

::: exercise exr:smi-sheet {level=2 kind=data}
@fig:smi-problem-sheet shows a part of an invented data sheet for a window cleaner. Test the three CAS numbers by their last digit. Then look up the ones that pass on the pages of PubChem. What is wrong with the sheet? You need no bottle for this, only the numbers.
:::

::: figure fig:smi-problem-sheet {fig=f4-12-problem-data-sheet width=1}
For @exr:smi-sheet. The product and the firm do not exist.
:::

## Three stars

::: exercise exr:smi-count {level=3 kind=derivation}
Count the lines without needless signs for propane, for butane and for 2-methylpropane, as in @ex:smi-ethanol. Then show that a chain of $n$ carbons, with $n$ at least 2 and no branch, has $n - 1$ of them.
:::

::: exercise exr:smi-jump {level=3 kind=derivation}
Sometimes a hand exchanges two digits that are not neighbours but have one digit between them, such as 58-08-2 written as 08-58-2. Show which of these exchanges the check digit misses. Then find one in the number of aspirin, 50-78-2, or show that there is none. Leave the check digit in its place.
:::

::: exercise exr:smi-short-key {level=3 kind=estimation}
Somebody finds the InChIKey too long and keeps only the first ten letters. Estimate how many pairs among the 119 million compounds of PubChem would then agree by accident. Take all 26 letters as equally probable at each place. Is ten enough?
:::

::: exercise exr:smi-time {level=3 kind=estimation}
A simple program finds the best numbering of a molecule by trying all of them, one million in each second. How long does it need for ethanol, for aspirin with 13 atoms, for caffeine with 14, and for a molecule with 20? What does the result say about how the InChI program must work?
:::

::: exercise exr:smi-limits {level=3 kind=context}
A list of atoms and bonds is enough for aspirin. Try to give *one* such list to each of the five things below. What goes wrong, and what would you write on the label instead? They are (a) vinegar, (b) the plastic polyethene, (c) table salt, (d) steel, (e) glucose in water.
:::
