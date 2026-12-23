---
title: Preface
---

A white tablet lies on the table. What is it? The pharmacist says *aspirin*. A chemist with a balance and some patience says $\ce{C9H8O4}$. Another chemist says nothing, takes a pencil and draws a ring with two arms. A program prints `CC(=O)Oc1ccccc1C(=O)O`. All four are right, and no answer looks like another. How can anybody be sure that they speak of the same tablet?

People are sure of it every day, and lives hang on it. A nurse reads a word on a bottle, a firm orders a ton of something by number, and a student in Hanoi repeats what somebody in Oslo wrote in a paper. A name is a tool, and it is also a promise between people: when I write this, you will take the same bottle. This volume is about how chemists learned to keep that promise, and how you can keep it too. @fig:f4-four-ways shows the four answers side by side.

::: figure fig:f4-four-ways {fig=f4-00-four-ways width=1.0}
One substance in four ways. Each arrow is something to learn: to read the drawing out of the name, to count the formula from the line, and so on. An arrow that starts at the formula needs a hint, because one formula can belong to several substances.
:::

There are four ways to say it, and each one is good at something. You can shout a short name across a room. A formula tells you what to weigh. A drawing shows who is bound to whom. A line of text goes through a telephone, and a computer can read it. At the end of this book you walk along all the arrows of the picture, for sixty substances.

This needs no talent for languages and little learning by heart. A few dozen words and a handful of rules do most of the work, and the book uses each of them so often that they stay. The rest you look up. Chemists do the same.

## What you can do at the end

- Take a name from a label and find out which substance it is, with an open record as your witness.
- Write the formula of a salt from its name and the name from its formula, with a Roman numeral where it needs one.
- Read the name of a metal complex, and say what is inside the bracket and what is outside.
- Draw a molecule as a skeleton, with wedges, along a bond, as a chair and as a cross, and say what each drawing hides.
- Say of each arrow on a page what it claims.
- Name an organic molecule with up to about twenty atoms besides hydrogen, and draw one from its name, with *R*, *S*, *E* and *Z*.
- Write and read a line of SMILES, and use an InChIKey and a CAS number without trusting them too far.
- Say who gave a substance its name, and what they wanted with it.

## The milestone

In the last chapter you get sixty substances, from baking soda to caffeine and cisplatin. For each one you see one of the four, the name, the formula, the drawing or the line, and you write the other three (@lab:wor-sixty). Fifty right rows are the goal. The judge is a key of 27 signs that a program makes from your line. It has no opinion about you, and it is never tired.

## What you need

- **Volume P1, General Chemistry: The Structure of Matter,** or a good school course. This volume uses its atoms and ions, its mole, its shared and lone pairs, and the shape of methane. You need no organic chemistry. Chapter 5 starts it from one carbon atom.
- **No calculus.** You add, you divide and you count. Counting is harder than it sounds.
- **Paper, a pencil and a rubber.** You will draw more in this book than in any other volume of the series.
- **A box of clay and some toothpicks** for four of the labs. @sec:f4-kit has the list, and the safety page that goes with it.
- A computer or a phone helps, to look up records (@sec:f4-records). No chapter needs you to program.

Not sure if you are ready? @sec:f4-are-you-ready has twelve short questions, and each one names the place to read again.

## How this book was made and checked

You should know who made what you read. One author plans and leads this book. AI agents wrote most of the text, the figures and the programs, and other agents read each chapter and repaired it. Machines make mistakes with great calm, so nothing here rests on their word:

- A program draws each molecule from its record, and it counts the hidden hydrogens in two ways. They must agree.
- The names, the lines and the keys of the sixty substances were compared with an open database. One program made each key again from the line. Another one drew a structure from each name, and in 53 of the 60 cases its key was the same. The other seven are two solids, laughing gas and the four complexes, which it cannot read or draws in another way.
- A program counts the atoms and the charges on both sides of each marked equation.
- The data and the history come from papers and tables with their names. The files are in the repository of the book.
- Another AI agent, which does only this, read the sentences on safety and on first aid once more. No person with training in safety has read them yet.

Some things are not done yet, and you should know them too. No person has read this volume from its first page to its last. No person has done its home labs: each one says "Not yet tested by a person". The milestone was not yet tried by ten readers, so the goal of fifty is our guess. If you do one of the labs, you may be the first. Your results are worth more than ours, so send them.

The book will have errors. Please report each one as an issue at github.com/tamnd/chemistry3-handbook. The list of changes names every correction.

## Why some pages have a Lean box

Lean is a program that checks each step of a proof. A few pages of this volume have a box that says what Lean checked. A chemistry book has it for three reasons.

1. Derivations in chemistry often hide what they assume. When Bobbin and co-workers wrote two well-known theories of gases on surfaces in Lean, the program brought hidden assumptions to light [@bobbin2024].
2. Some of chemistry is mathematics. To find the formula of a salt from two charges is to find the smallest pair of whole numbers, and to ask how many isomers there are is to count.
3. This book was written with the help of machines. A checked statement is one thing that you do not need to take on trust.

Lean checked no chemistry, and it checked no name. A rule for names is an agreement between people, and nobody can prove an agreement. You can skip all of these boxes, and the text loses nothing.
