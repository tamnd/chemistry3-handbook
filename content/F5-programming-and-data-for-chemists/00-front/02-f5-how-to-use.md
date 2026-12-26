---
title: How to use this book
---

Read this book slowly, with a pencil, and guess before you turn the page. A program does what is written and not what was meant. You will see the difference best when you have said aloud what you expect.

## Three ways through {#sec:f5-three-ways}

The thirteen chapters stand in four parts. *First programs* is for everybody. *Numbers from curves* goes from a plot to a fit, a peak and a spectrum. *Models in time and at rest* computes what no instrument shows. *Molecules as data* ends with a folder that you can give away. @fig:f5-chapter-graph shows which chapter needs which.

::: figure fig:f5-chapter-graph {fig=f5-00-chapter-graph width=1}
The thirteen chapters. A line on the left joins a chapter to the one before it that you should have read. The columns on the right are three ways through the book.
:::

- **The whole book:** Chapters 1 to 13, in this order. After Chapter 3 you may choose, because four roads begin there and do not need each other.
- **I have an instrument:** Chapters 1 to 6 and 13. This way is for you if files wait on your desk. It leaves out Chapter 7. Take that one too when your instrument makes a spectrum from a record in time or in length.
- **I want to compute:** Chapters 1, 2, 3, 5, 8, 9, 10 and 13. This way is for you if you like models more than files. Chapter 13 borrows its plot from Chapter 4, and the summary of that chapter is enough.

## With a computer, and without one {#sec:f5-without-a-computer}

You can read the whole book without a computer, in a bus or in bed. This is what to do with each part.

1. **A listing.** Put a finger on the first line and be the machine. Write the boxes on paper, and cross out a value when a new one comes in. Two rounds of a loop are enough.
2. **An output.** Cover it with your hand, write down what you expect, and then look. If you were wrong, you have found the best line of the page.
3. **A command.** A line that begins with `$` is what a person types, and the sign `$` itself is not typed. What stands below it is the answer of the program.
4. **A data lab.** Each one prints what you should find, and you can work with these numbers. Four games with paper, cards and saucers need no computer at all (Chapters 1, 7, 10 and 11).

With a computer you do the same, and then you type. Type it with your own fingers and do not copy it. Your slips of the finger are the lesson. We printed every message that they can bring, as far as we met them.

## How a chapter goes

1. **The opening.** A thing or a table, and a question about it. Then a short test, "Are you ready?", and a prediction for you to write down. One of the sections comes back to it.
2. **The sections.** Each one has one new idea, first by hand and then in Go. The questions at the end let you check yourself. Their answers are at the end of the chapter.
3. **The labs.** Three of them need a cup, a dish or ten glasses of water, and the others need paper or files. @sec:f5-kit has the rules.
4. **The wrong ideas.** Each of them feels right. The page says what speaks against it.
5. **The summary,** the **problems** and the **notes:** who found it, where our numbers come from, and what comes next.

A **definition** says what a word means. A **law** says what experiments show, and a **theorem** says what follows from the assumptions. An **example** does one task from the start to the end. **Where it often goes wrong** marks a step where many people slip. **Safety** stands in each home lab, and it is the one box that you never skip. A word in bold is new at that place, and @sec:f5-words has all of them.

## Problems

The stars tell you how long the way is. ★ needs one idea of the chapter, and ★★ joins two or adds data. ★★★ may take an evening. The solutions have an appendix of their own. If your last digit differs from ours, that may be rounding on the way.

Three kinds of problem belong to this volume.

- **Read the program.** You get a few lines and no computer. What do they print? In @exr:tst-read-test it is a test that says less than its name, and in @exr:fou-read-program a sum that you know under another name. Do not type them before you have an answer.
- **Which test would see it?** The program is wrong, and you know where. The question is which test turns red, and which one stays green. @exr:plt-inverse is of this kind. A good answer names an input and says what comes out.
- **What was lost?** A number went from one place to another and arrived poorer: a unit, a digit, a sign, the reason for a choice. @exr:tst-two-witnesses and @exr:hlo-parser-backwards ask for it. A good answer says also if anybody could still find it.

## The programs of the book

They stand in the folder `examples/F5` of the repository, and the data in `data`. The little programs that you start are in `examples/F5/cmd`, and the first two digits of a name are the chapter, with 00 for your first hour. The larger ones are used again: the parser of Chapter 1 weighs the molecules of Chapter 11, and the fit of Chapter 5 finds the constants in Chapter 13. They use only what comes with Go. So after the first hour you need no network, and Chapter 12 brings its own server along.

If you must work in Python, do not put the book away. @sec:f5-python shows what is the same and what bites.

## Numbers and signs

- The sign $\pm$ gives one *standard* uncertainty, as in Volume F3, when the page says nothing else.
- In the figures grey is what came from the instrument, blue is what a person or a program chose, and orange with a cross is what gets lost. A test that passes is green and one that fails is red, and a word always stands beside the colour.
- A measured value is a dot, and a computed one is a line, where the caption says nothing else. Where numbers are invented, the caption has this word.
- Go writes a point and no comma in a number, and `1e-5` for $10^{-5}$. The book writes 10,000 with a comma in the text. In a program that comma is a fault.
