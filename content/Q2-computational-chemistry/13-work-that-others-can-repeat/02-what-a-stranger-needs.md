---
title: What a stranger needs
---

The authors of the exam could ask each other. Your reader cannot ask you. In this section you look at a paragraph with his eyes and find what is not there.

## Nine holes in nine sentences {#sec:aga-nine-holes}

Every paper with a calculation has a paragraph on methods. Here is one. We invented it, but you will meet its sisters.

> The shapes of the molecule were optimized. We used a hybrid functional with a good basis. Dispersion was included. All shapes are true minima. The solvent was described by a continuum. Gibbs energies are given at room temperature. The starting shapes came from a random search. The calculations were done with a standard program. All settings had their usual values.

It reads well, and nobody has lied. Now sit down and try to run it. After the first sentence you are stuck.

::: figure fig:aga-holes {fig=q2-13-paragraph-with-holes width=1}
The same paragraph with a mark at each place where you must guess.
:::

Go through the marks one by one. For each one, ask what would change if you guessed wrong.

| Mark | What the paragraph does not say | What it can move |
| ---: | --- | --- |
| 1 | from which start, and when did the search stop | the walk ends in another valley (@law:min-near) |
| 2 | which hybrid functional, and which basis | everything, by many kJ/mol |
| 3 | which correction for dispersion | the order of folded and open shapes |
| 4 | how it was tested, and with which waves | a pass can hide among the minima (@def:min-minimum) |
| 5 | which model of the solvent, and which radii | the energy of an ion |
| 6 | 293 or 298 K, and 1 bar or 1 mol/L | 8.0 kJ/mol for each molecule that the reaction loses |
| 7 | how many starts, and the seed | the best shape may not have been found |
| 8 | which program, and which version | see @sec:aga-two-versions |
| 9 | the grid, and all that is "usual" | what is usual changes from version to version |

Line 6 is a good one to remember, because it needs no computer. From 1 bar to 1 mol/L a molecule at 298 K gains $RT\ln 24.79 = 8.0$ kJ/mol. That is a factor of 25 in a constant, and it hangs on a phrase that nobody missed.

The mark that hurts most is the last one. "Usual values" sounds like a full answer. But a value that you did not set was set by somebody else, in the version of that year. You do not see it in your input, because it is not there.

::: misconception mis:aga-paragraph-enough (The methods paragraph is enough)
"I named the functional, the basis and the program, so everybody can repeat it." It sounds right, because a chemist who reads it nods. She fills the holes from her own habits and does not notice it. The trouble starts when her habits are others than yours. In the paragraph above nine places are open. Even with only two choices for each, that makes $2^9 = 512$ different calculations under one text. A test with a real stranger is in @lab:aga-swap-the-folders. We expect this idea from everybody who has written such a paragraph. We found no study that counted the holes in real ones.
:::

The people behind the exam have written down what a user should always give. It is the functional, the exact library of the potentials with its version, and all numerical settings, such as the grid and the size of the basis. Without them, they say, a simulation cannot be repeated [@bosoni2023]. For molecules the list is the same, with the basis set in place of the potentials.

## The paragraph and the folder {#sec:aga-paragraph-folder}

You could now write a longer paragraph. With nine more sentences it would be complete, and nobody would read it. A paragraph is made for people who want to know what you did. For people who want to do it, there is a better thing: the files.

::: figure fig:aga-paragraph-folder {fig=q2-13-paragraph-and-folder width=1}
The same small study twice. The paragraph tells a reader what was done. The folder lets a stranger do it.
:::

An input file has no holes. It cannot have any, because the program would have stopped. Whatever you did not set is still open in it, but the raw output often prints that too: the version in the first lines, the number of grid points, the temperature. So keep the input *and* the output, and most of the nine marks are gone before you have written a word.

Do we need the paragraph at all, then? Yes. The folder does not say *why*. Why this functional, why 298 K, why did you stop after 50 starts? A stranger who has only files can repeat your work without understanding it. Write both, and let the paragraph give the name of the folder.

## Two kinds of arrows {#sec:aga-two-arrows}

Chapter 13 of F5 drew the way of a number from the notebook to the page. Computed chemistry has the same way, but one of its arrows is special.

::: figure fig:aga-way {fig=q2-13-which-way-to-the-number width=1}
From the input to a sentence in the report. The first arrow can take days. All others take seconds, if a program does them.
:::

The first arrow goes from the input to the *raw output*, the text that the program writes. It can take a night or a week. The other arrows go from there to the table, the figure and the sentence. They take a second each, if a program does the work. If a person does it, with a spreadsheet, a mouse and a pencil, they take an evening. And no stranger can follow them.

::: law law:aga-raw-first (Raw output stays as it is) {lean="none: a rule for work and not a statement of mathematics"}
Nobody edits a raw output, not even to take out an empty line. Every table and every figure is made from the raw output by a program, and that program lies in the same folder.
:::

You may object. In F5 you learned that a file made by a program can go (@law:onc-made-files). The raw output is made by a program, so why not delete it? By the letter you may. But it cost days, and on another machine its last digits will be others (@sec:aga-last-digits). Treat it like a reading in a notebook: it happened once. The *tables* are the files that you can throw away without fear.

One case needs a second look. You find an error in your own input, after a week of computing. Do you repair the raw output with a small factor? No. Keep the wrong output, call it wrong in the first page, and run again. If you cannot run again, put the factor into the program that makes the table. There everybody can see it.

## The list {#sec:aga-stranger-list}

Here is what a stranger needs from a study with computed molecules. Copy it for your study of alanine.

::: figure fig:aga-list {fig=q2-13-list-for-a-stranger width=1}
What to keep, what a stranger does with it, and where it stands in the folder. The first column is the list. If a line is missing, you have a hole.
:::

Three of the lines are special for this trade, and people forget them most easily, we think.

- *The structures.* Give the coordinates of each shape as numbers in a file. A picture of a molecule cannot be computed.
- *The seed.* A random search without its seed is a story about luck (@sec:cur-a-die).
- *What failed.* Seven of fifty starts did not end? Say so, and keep their outputs. The next person will meet the same seven.

You do not have to keep everything. The large files with all functions and densities can go, if the input and the structure stay. Ten rules by other people on this subject are short and open to everybody [@sandve2013]. Their first rule is the whole matter in one line: for each result, keep track of how it was made.

::: check chk:aga-holes
1. The text in @fig:aga-find-holes is about a crystal. Find the places where you must guess.
2. A paper gives the functional, the basis, the program with its version, the grid and all coordinates. It does not say how the starting shapes were found. Which number can you still get again, and which claim can you not test?
3. You delete a table by mistake. You have the raw output and the program. What did you lose? And what if you delete the raw output and keep the table?
4. Why does an input file have fewer holes than a paragraph? Which holes can it still have?
:::

::: figure fig:aga-find-holes {fig=q2-13-check-find-nine-holes width=1}
For the check: another paragraph. It is invented, too.
:::
