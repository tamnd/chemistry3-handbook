---
title: Notes
---

## History

::: note {for=history}
Git began in a hurry. The people who write Linux together had used another program for their history, and in April 2005 its free licence came to an end. Linus Torvalds began to write a new one on 3 April. He told the others about it on 6 April, and a day later it kept its own history [@wikipediagit2026].

The rule SHA-256 belongs to a family that was made by the National Security Agency of the USA and published in 2001 [@wikipediasha2026]. The first published standard with it came a year later. It was made for signatures and secrets. That it also keeps the tables of chemists in order is a small extra use of a good tool.

Several groups have written down how scientists can keep their computations in order. Geir Kjetil Sandve and others gave ten rules in 2013. The first of them is: for every result, keep track of how it was produced [@sandve2013]. Greg Wilson and others wrote what is good enough for everybody, also for people without a course in computing [@wilson2017]. Morgan Taschuk and Greg Wilson wrote about the difference between a program that works for me and one that works for others [@taschuk2017].
:::

## For teachers

::: note {for=teachers}
You can teach most of this chapter without a computer. Let the class order a real drawer first: a box with twenty sheets, some of them copies, some with "new" on them. Give the groups ten minutes, and then ask each group for the final version. Then do @sec:onc-made with the same box.

The halving of @sec:onc-find-the-day works well with a row of ten closed envelopes. In each is a card, "good" or "bad", and all the cards after the first bad one are bad. The class may open one at a time and bets on the number of looks.

@lab:onc-a-stranger-types-it is not yet tested by a person. Say it before you begin, and again at the end: the folder is tested, not the friend. A learner who reads slowly is the best tester that a folder can have. Choose the pairs so that nobody is laughed at.

For a short course take @sec:onc-made, @sec:onc-find-the-day, @sec:onc-one-character, @sec:onc-one-dot and @sec:onc-hand-over, and leave out all listings.
:::

## Where the numbers come from

- *Outputs.* All outputs are from runs of the programs in `examples/F5/cmd`, with Go 1.26.5 on a server with Linux and a processor of the kind amd64. The constants of the enzyme were computed a second time with a program in Python that shares no code with them. That program also wrote the table `rates.csv`, and the file is the same letter by letter.
- *The dots of plot C.* We took the five places from the picture in the web page of the paper with a small program that finds the middle of each dot. Their error is about 0.003 on the horizontal axis. We did not ask the authors about it.
- *The 25 of a hundred.* We take the counts in the text of the study: 952 programs ran and 2878 stopped with an error, so 25 percent, and after the cleaning 1472 and 2223, so 40 percent. Programs that ran out of time are left out in both. The short text at the top of the paper has 74 and 56 percent for those that failed, which are other counts of the same work [@trisovic2022].
- *The 17 percent.* The study gives odds and not chances. We read its summary and not the whole paper [@vines2014].
- *The disks.* The 1.57 percent hold for 298,954 disks of one company in 2024 [@backblaze2025]. They say nothing about the disk of a laptop.
- *The checksums of the texts.* They were computed with Go, and a second time with Python.
- *Invented.* The folder in the drawer, the history with ten steps and its people, the friend with the new computer, the folders and pairs of files in the checks, the paper with four gaps.
- *A computed fault.* The turnover of 838 in @sec:onc-find-the-day comes from the real readings with a fault that we made on purpose.

## What this volume left out

Go can do many things at the same time. The words to look for are *goroutine* and *channel*. It can also say that a function takes anything that can do this or that, which is called an *interface*, and one function can be written for many types, with *type parameters*. We used none of it, because no problem in this volume needed it. When one of your programs is too slow, first look if it does something twice. When it is still too slow, the tour on the web page of Go is a good place to start. Large projects also keep the whole computer in a file, with its system and all versions, so that a stranger starts it like a program. Look for the word *container*.

## Where it goes

This is the end of the volume, and it is a beginning for others. Reference data with their uncertainty are in F3. Plans that are written down before the work begins, and reports, belong to F13. In X8 people study what happens when many results are measured again. In Q2 you compute molecules, and there somebody else must be able to repeat a computation that took a week. Take your folder with you.

## Talk about it

1. A paper with open data is easier to criticise than one without. Is this fair to its authors?
2. A student finds a slip in the label of a famous figure. How does one write such a letter?
3. Who should pay for an archive that keeps files for fifty years?
