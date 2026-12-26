---
title: One Command
---

::: figure fig:onc-opening {fig=f5-13-opening-hundred-strangers width=1}
A hundred tries to run a program that somebody else gave away. The filled squares ran to the end. Programs that ran out of time are not counted. Data: Trisovic and others 2022 [@trisovic2022].
:::

A paper is five years old. Its authors did what good people do: they gave away their data, and their programs too. A stranger downloads the folder, opens it, and types the command. In how many cases out of a hundred does the program run to the end?

Somebody has tried it. A group took more than 9000 programs from a public archive of a university. All of them came with research, and all were written in one language, R. A computer started each of them and waited. Some needed more time than was allowed, and we leave these out. Of the others about 25 in a hundred ran to the end. Then the group let another program clean the files a little and tried again, and now it was 40 [@trisovic2022]. The rest stopped with an error. They looked for a folder that stood on another person's desk. They called for a helper program that was not there, or had changed since. The authors had not lied. On their own computer everything had worked.

What would you say if one of these folders were yours?

Most people think that a result is safe when the figure is safe. The figure is in the paper, the number is in the abstract, and what else could one need? But a figure is the last station of a long way. Somebody measured, somebody typed, left out a reading, chose a start for a fit, and drew. If the way is gone, nobody can ask it a question any more, and that includes you in three years. @fig:onc-three-views shows the three things that belong together.

::: figure fig:onc-three-views {fig=f5-13-three-views-result width=1}
One result in three views: a glass cell in the light, an enzyme that opens a dye, and the folder that holds the way from the light to the number.
:::

This chapter is the last one of the volume, and it is a piece of work and not a new method. You have all the tools already. You read files, test, plot, fit and draw from a bag. Now you put them in a row behind one command. The command deletes all results, makes them again from the readings of a real paper, and tells you if one letter is different. After that you give the folder to a friend, sit down beside her, and say nothing.

## Goals

After this chapter you can:

- give a folder a shape that explains itself, and say which files may be deleted;
- keep a history of your work, and find the step in which a number changed;
- say with a checksum if two files are the same;
- write one command that makes all results again and compares them;
- give your work away so that a stranger can use it, and may.

## Are you ready?

1. A program gives the right answer on your computer. What have you shown, and what not?
2. A file came from an instrument, and one time in it is damaged. May you mend it in the file?
3. A program drew runs from a bag, 300 times. Why does it give the same ± each time that you start it?
4. A fit gives $V = \qty{0.551}{\micro mol/(L.s)}$. How much is this in a minute?

Here are the answers. In question 1 you have shown that it runs for this input here, and no more (@law:tst-green-is-weak). In question 2 you may not: the raw file stays, and a program writes a mended copy (@law:fil-raw-stays). In question 3 the die of @sec:cur-a-die begins with a fixed seed, so it gives the same row of numbers. In question 4 it is $0.551 \times 60 = 33.1$ µmol/L in a minute.

## Predict

A file has about 6500 characters. You change one of them, a single digit in one reading. A checksum is a row of 64 signs that a program computes from the whole file. How many of the 64 signs will be different after your change: one, about ten, about thirty, or nearly all? Write down your guess with one reason. @sec:onc-one-character has the answer.
