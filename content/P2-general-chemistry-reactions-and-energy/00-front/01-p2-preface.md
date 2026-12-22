---
title: Preface
---

If you hold this book on paper, you hold fuel in a room full of oxygen. Paper burns. Once it is lit, it needs no help: it turns into carbon dioxide, water and a little ash, and it warms the room. Nothing in the laws of chemistry forbids it to do so at 20 °C, in your hands, on this page. Whole libraries stand in air like that. Why are there libraries?

The answer needs three questions, and most of this volume keeps them apart (@fig:p2-three-questions). *Will it go?* Yes, paper and oxygen can turn into carbon dioxide and water by themselves. *How far?* All the way. *How fast?* At room temperature, so slowly that you can read the page, and your grandchildren can read it too. A match changes nothing in the first two answers. It changes the third.

::: figure fig:p2-three-questions {fig=p2-00-three-questions width=1.0}
Three questions about one reaction. (a) A sign says if the reaction can go by itself. (b) A number, $K$, says how far it goes before it stops: here are three reactions that end with a little product, with half and with nearly all. (c) A rate, $r$, says how fast. The two curves in (c) go to the same height, and only one of them is there before you leave.
:::

People mix the three up, and they do it at school, in newspapers and in laboratories. One says that much heat makes a reaction fast. Another says that a reaction that has stopped has used up all it had. Both are wrong, and both have a page in this book with the experiment that shows it.

Before the three questions comes an older one: *how much?* So the volume starts with counting. Then come the three questions, each with its own chapters. After that you use the answers four times: on acids, on stones that dissolve, on batteries and rust, and on one glass of sea water.

## What you can do at the end

- Write a balanced equation, find it with a calculation when guessing fails, and say what it does *not* promise.
- Measure a concentration, the heat of a reaction, a pH, a rate and the voltage of a cell with things from a kit, and say how sure you are of each number.
- Answer "will it go?", "how far?" and "how fast?" for one reaction, and never use one answer for another question.
- Find the order and the activation energy of a reaction from data, your own and published ones, and say which mechanisms the data rule out.
- Calculate the mixture at equilibrium for gases, weak acids, buffers, solids that hardly dissolve and electric cells, by hand and with a short program.
- Take one glass of sea water and say what more carbon dioxide does to it, with numbers that agree with a record of 35 years.

## The milestone

In Chapter 6 you mix two clear liquids at your kitchen table: vitamin C, iodine from the pharmacy, hydrogen peroxide and starch. Nothing happens. You wait. Then, in about a second, the whole glass turns dark blue. From a few such waits you find the law behind them. Then you choose a mixture that you never made, you write down its time, and only after that do you pour (@lab:fas-clock). To know a time before you see it is what this volume is for.

## What you need

- **Volume P1, General Chemistry: The Structure of Matter.** This volume uses its mole, its bonds, its molecules with a plus and a minus side, and its gas.
- **Calculus from the volume N1 of Mathematics 3.0**, before this volume or at the same time: the derivative, the integral, the logarithm and the first differential equations. No volume of physics is needed.
- **A kitchen, a phone, a few things from the pharmacy and a small scale.** @sec:p2-kit has the list, and the safety page that goes with it.
- A computer with the language Go, if you want to run the programs. The text prints every result, so you can also read without one.

Not sure if you are ready? @sec:p2-are-you-ready has fifteen short questions, and each one names the place to read again.

## How this book was made and checked

You should know who made what you read. One author plans and leads this book. AI agents wrote most of the text, the figures and the programs, and other agents read each chapter and repaired it. Machines make mistakes with great calm, so nothing here rests on their word:

- A program counts the atoms and the charges on both sides of each marked equation, and it compares the energies of the text with a published table.
- A program draws each figure from the same formula or the same data that the text uses.
- The data come from papers and tables with their names. The files are in the repository of the book, with the script that made them.
- Another AI agent, which does only this, read the sentences on safety and on first aid once more. No person with training in safety has read them yet.

Some things are not done yet, and you should know them too. No person has read this volume from its first page to its last. No person has done its thirteen home labs: each one says "Not yet tested by a person", and each reading that it prints has the word "simulated". No person has yet reviewed the list of the amounts and strengths that the labs may use. If you do one of the labs, you may be the first. Your readings are worth more than ours, so send them.

The book will have errors. Please report each one as an issue at github.com/tamnd/chemistry3-handbook. The list of changes names every correction.

## Why some pages have a Lean box

Lean is a program that checks each step of a proof. Some sections have a box that says what Lean checked. A chemistry book has it for three reasons.

1. Derivations in chemistry often hide what they assume. When Bobbin and co-workers wrote two well-known theories of gases on surfaces in Lean, the program brought hidden assumptions to light [@bobbin2024].
2. Some of chemistry is mathematics. To balance an equation is to solve linear equations.
3. This book was written with the help of machines. A checked statement is one thing that you do not need to take on trust.

Lean checked no chemistry. It checked that a formula follows from its assumptions. If the assumptions fit your glass is a question for the glass. You can skip all of these boxes, and the text loses nothing.
