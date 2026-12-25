---
title: Notes
---

## Words that differ from book to book

::: note {for=teachers}
The words of this chapter are not used in the same way everywhere, and this causes much trouble.

- *Detection limit* is a promise in this chapter: 3.29 times the scatter. In A1 (@def:cal-detection-limit) it is three times the scatter, and a sample at that amount is missed in half of the cases when the line stands at the same height.
- The *method detection limit* of the rules of the United States is a line for a reading, with 1 percent of false alarms [@epamdl2026]. We say so from the words of the rule itself.
- The guide for medicines gives $3.3\,\sigma/S$ for the detection limit and $10\,\sigma/S$ for the limit of quantification, where $\sigma$ is a scatter and $S$ is the slope [@fdaq2r22024]. A textbook that is free to read has the factor 3 and also explains the two kinds of mistakes [@harveylimit2026].

If you teach this chapter, let the class hunt for limits in data sheets and ask of each one: line or promise?
:::

::: note {for=teachers}
Two hills and a line can be played on a table. One person draws numbers from a bag of blanks, and another one from a bag of "a little". The class sees only the number and must call "signal" or "nothing". After thirty calls the bags are opened, and the four fields of @fig:det-four-fields get their counts. Nobody has tried this game yet.
:::

## Our numbers

- **The model instrument** has a blank of 40 counts, a scatter of 2 and a slope of 4 counts for each µg/L. We invented it. Its readings are whole tenths and come from a program with a fixed seed. We looked for a list of twenty blanks in which one lies above the line, because such a list is the usual case, and the text says so.
- **The shares of the bell** and the factors of Student were computed by us with a program that adds up the area under the curves. The values for 99 percent were compared with the table in the rules of the United States [@epamdl2026], and they agree in all printed digits for 7, 10, 50 and 100 repeats.
- **The spread of a scatter** (0.45 to 1.55 for seven blanks) comes from the chi-square curve with six degrees of freedom. It cuts 2.5 percent from each end.
- **The curve of the limit against the light** in @fig:det-light is a model with one formula: the noise is $\sqrt{r^2 + N + (fN)^2}$ for a light of $N$ electrons, with $r = 100$ and $f = 0.001$. One µg/L takes one part in a thousand of the light.
- **The limits of the plasma** are from Method 200.7 of the Environmental Protection Agency of the United States, in the edition of 2001 [@epamethod2001]. The agency itself calls its instrument limits estimated and only a guide. They are three times a scatter. With a line at 1.645 a sample at such a limit is missed in 9 of 100 cases, and not in 5. The files are in `data/A3/method-200-7`.
- **The guide values** for iron, manganese and copper concern colour, taste and stains [@epasecondary2026]. Other countries have other values, and for health there are other pages. This chapter does not judge any water.
- **The lab** is a computation with two invented numbers, and they stand above its table. No person has done the lab.

## What we could not read

The idea of the two heights, one for a reading and one for a promise, is usually traced back to a paper by Lloyd Currie from 1968. We could not open the paper, so we do not quote it, and we do not say who was first.

## One open question

What do you do with a sample that has no blank? The peel of an orange, the air above a field, the leaf of a tree: there is no orange with nothing in it. Laboratories take pure water in its place, or an orange with as little as possible, or they look at the noise beside the peak. Each of these answers a slightly different question. Chapter 12 comes back to it.

## Where it goes

The spectrometer of Chapter 4 gets a limit from the lab of this chapter. In Chapter 12 you find out where the blank gets its iron, and in Chapter 13 a table compares instruments, with the limit as one column of many. How to get a limit from the scatter of a calibration line belongs to A1 (@eq:cal-limit). Traces that matter for health are the subject of E2 and E3, and evidence for a court is that of A10.

## Talk about it

1. A test for a rare illness gives a false alarm for 1 healthy person in 100. It is used on a million people, and ten of them are ill. How many alarms are true? Would you do it?
2. "There is no safe amount, so the limit must be zero." Can a laboratory check a law with this sentence in it?
3. Your report says "not detected". What is the first thing that you ask on the telephone?
