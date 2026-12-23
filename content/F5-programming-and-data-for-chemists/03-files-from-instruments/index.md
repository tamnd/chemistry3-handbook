---
title: Files from Instruments
---

::: figure fig:fil-opening {fig=f5-03-opening-two-points width=1}
Seven lines of a real file. In front of each semicolon stands a time in minutes, and behind it a reading of the instrument. Data: Frère, Verlaine and Matagne 2023 [@frere2023].
:::

A laboratory in Liège measured how fast an enzyme works. Two readings came each second, for a bit more than a minute. The scientists put the files on the internet, so that everybody can compute again what they computed. That is good science, and we are grateful for it. Then you open one of the files and find this line:

```text
1.091.667;0.1593
```

What time is that? One minute? A thousand minutes? And how can one number have two decimal points?

Nobody typed it so. The instrument did not measure it so either. Somewhere on the way from the lamp to the internet a program changed the time, and it told nobody. In this file 13 of 133 times look like that. A careful person sees them, stops and asks. A careless program sees them too. It may leave them out and draw a curve that ends too early, or it may take a point away in the wrong place and put one reading at an hour that never was.

::: figure fig:fil-three-views {fig=f5-03-three-views-file width=1}
The same measurement in three views. The dye in the cell changes its colour when a ring in its molecule opens. The instrument counts light. What reaches you is a text with semicolons.
:::

In this chapter you learn to read such files. First you look with your own eyes, and only then with a program. You read tables, and you read a spectrum that was packed so tightly that it no longer looks like numbers. You ask what the file does *not* say. And at the end you mend the 13 times in such a way that everybody can see what you did.

As in Chapter 1 you need no computer. Every output is on the page.

## Goals

After this chapter you can:

- look at a new file for five minutes and find most of its faults before a program runs;
- say how a reader turns lines into columns, and why it should stop when it does not understand something;
- open a packed line of a spectrum by hand, sign after sign;
- list what is missing beside the numbers, and write the card that belongs to them;
- mend a file without touching it.

## Are you ready?

1. A display shows 48.2 g. Which of these belong to the raw data: 48.2 g, the number of the balance, the mass without the dish?
2. In Go, what are the two things that `formula.Parse` gives back, and which one do you look at first?
3. What does `number, found := atoms["O"]` tell you that `number := atoms["O"]` does not?
4. How long is 0.008333 min, in seconds?

Here are the answers. In question 1 the first two belong to the raw data. The third is already worked out (@def:nbk-raw-data). In question 2 it gives a map with the atoms and an error, and you look at the error first (@sec:hlo-error-value). In question 3 `found` says whether the name is in the map at all, since a name that is not there gives 0 as well. In question 4 it is $0.008333 \times 60 = \qty{0.5}{s}$.

## Predict

The same spectrum is saved in two ways. One file has the plain numbers, with a blank between them. The other one is packed and has less than half of the characters. Now one character gets lost in each file. Which of the two is easier to mend, and in which one will you *notice* the loss? Write down both answers. Compare them with @sec:fil-one-lost.
