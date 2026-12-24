---
title: Preface
---

On a Monday in March two people measure the same dye in the same instrument. Each of them gets a file with some hundred numbers, and each of them finds 0.47 for the height of one band. They write it into their reports, and both reports are good.

A year later somebody asks, "How did you get this number?" The first one opens a folder. In it lies the file of that Monday, untouched, and beside it a short program and a card with ten lines. She types one line and waits a moment. 0.47. The second one opens a folder too. In it lie `final`, `final2` and `final_new`. One gives 0.47, one gives 0.52 and one gives 0.44. Which of them was in the report? He looks at the screen for a long time.

::: figure fig:f5-two-desks {fig=f5-00-two-desks width=1}
One measurement, and two desks a year later. The people, the files and the three numbers are invented.
:::

He is no worse a chemist than she is. Nobody had told him that the way from an instrument to a number is a part of the experiment. It can be written down, like the volumes and the times. And there is a language for it that leaves nothing open, because a machine has to follow it. That language is a program.

This book teaches you to write such programs, from the first line on. You do not need to have seen one before. It uses the language Go, because Go is free, has few words, and complains early.

## What you can do at the end

- Read a small program aloud, and say what it will print before it runs.
- Test a program, so that you may believe it a little.
- Open a file from an instrument that nobody has explained to you, and see what is missing in it.
- Draw a plot that does not lie, and find the place where another one does.
- Fit a curve, and say when a computer has fitted it well, and still wrongly.
- Measure a peak, make a spectrum, and follow twenty-four reactions at once.
- Ask a list of equilibrium constants what is in a bottle of water.
- Throw dice for thirty molecules in a cell, and know how far you can trust the answer.
- Give a molecule to a program, and count its rings.
- Ask a database politely, and doubt its answer politely too.

There is one habit in each chapter that is worth more than the program. It catches a number that looks right and is not. @sec:f5-wrong-numbers has all thirteen on one page.

## The milestone

At the end of Chapter 13 you take the open data of a paper, 405 readings of an enzyme. You type one line. A figure and two constants come out, in five files, and the program says that each sign in them is the sign that we got (@sec:onc-one-dot). Then you give the folder to a friend and say nothing for a quarter of an hour (@sec:onc-friend). That is the hardest lab of the book.

## What you need

From Volume F1 you need powers and logarithms, a slope, and an area under a curve. From Volume F3 you need the standard deviation and the straight line through points. @sec:f5-are-you-ready has twelve questions, and each one names the page that helps.

You do *not* need a computer to read this book. Every output stands on the page, and nearly every idea can be tried with a pencil, with cards or with saucers. With a computer it is more fun, and @sec:f5-first-hour takes you to your first program. If somebody once told you that programming is not for you, begin with @sec:f5-if-you-are-afraid.

## How this book was made and checked

One author plans and leads this series. AI agents wrote most of the text, the figures and the programs of this volume. Two other AI agents read each chapter, one for its chemistry and its teaching and one for its safety. A machine can write a wrong program and praise it, so we checked it:

- Each program on these pages is a file in the repository, and 123 tests run on them. What a program prints on the page is what it printed for us, with Go 1.26.5 on Linux.
- Many numbers were computed a second time by another program. The notes say which.
- Measured values come from papers and data sets with their names. A number that we made up is called "invented", and a computed curve says so.

**What is not done yet.** No person has read this book as a whole, and no person with training in safety has read its pages. No person has done one of its labs, and each of their pages says so. Nobody who has never written a program has tried its first chapter, and that is the test that would teach us most. We have run nothing on Windows or on a Mac, and the processor of most phones only in an emulator (@sec:onc-other-machine). The book will have mistakes. Please report them at github.com/tamnd/chemistry3-handbook.
