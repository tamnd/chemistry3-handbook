---
title: Mend the times
---

This lab needs no glass and no water. You get three files as they came from the laboratory, with all their faults, and at the end there are three clean ones and a page that says what you did. If you have no computer, do the first five steps with the outputs in this chapter and with the picture below. They are the larger part of the work.

## Three files, 76 faults {#sec:fil-data-lab}

The files are in the folder `data/F5/frere-raw/raw` of the repository of this book: `vo201.csv`, `vo401.csv` and `vo604.csv`. An enzyme opened a ring in a dye, the colour changed, and an instrument read the absorbance [@frere2023]. The number in the name has to do with how much dye there was at the start. All the work here is with numbers.

:::: lab lab:fil-mend-the-times (Mend the times) {kind=data data=frere-raw}

**Your work.**

1. **Look.** Answer the six questions of @alg:fil-look-first for each file. Write down the number of lines and where the readings begin and end.
2. **Expect.** The last time of `vo401.csv` is written `1.325.000`. What do you think it was? How many readings should there be, by @eq:fil-lines, if the instrument read each half second? Count them.
3. **Find.** Which times are damaged? Give a rule that finds them and does not find any other. Try your rule on the first line and on the last line with a number.
4. **Think of a trap.** Would your rule also "mend" a time that was right? Look for one in the three files. Then invent a file for which the rule would be wrong.
5. **Mend by hand, in a copy.** Take the last five times of `vo201.csv`. What are they after the repair, and how large are the steps between them, in seconds?
6. **Let a program do it.** Write your own, or read ours in `examples/F5/cmd/03-mend`, line by line. How often did it mend a time in each file?
7. **Prove it.** What does the program check before it writes a table? Take one point out of a good time in a *copy* of a raw file. What should happen when the program meets it?
8. **Compare the ends.** Each file has a line `final`. Put the last reading and the final value of each run side by side.

::::

**The page "what I did not touch".** This is the second half of the answer, and it is the half that most people forget. Make a list with the things that looked strange to you and that you left as they were. For each one write why.

## What you should find {#sec:fil-data-lab-answer}

| | `vo201` | `vo401` | `vo604` |
| --- | --: | --: | --: |
| Lines in the file | 145 | 172 | 155 |
| Readings | 133 | 160 | 143 |
| The last time, as written | `1.100.000` | `1.325.000` | `1.183.333` |
| The last time, in s | 66.0 | 79.5 | 71.0 |
| Damaged times | 13 | 40 | 23 |
| Final value, as written | `0,217` | `0,422` | `0,65` |

Count the damaged times in another way. The instrument reads from 0 on, twice each second, so there are 120 readings before the first minute is over. Those are never damaged. All others are: $133 - 120 = 13$, $160 - 120 = 40$ and $143 - 120 = 23$. It fits in each file.

In question 4 there is no trap in these files, because no time with one point is touched. But think of a file with times in seconds, in which somebody wrote 1.200.000 for one million two hundred thousand. Our rule would make 1.2 of it, and in silence, if there were not the check of the steps. For question 7: with a point lost, `0.991667` becomes `0991667`. A reader takes this for a good number, 991,667. The step before it is then far from half a second, so the program stops with the row and the step, and it writes no table.

Our own page of things that we did not touch has five points. The date `08-12-20` stays, since we do not know its order. The empty name of the operator stays empty. The words "Ordinate" and "Abscissa" stay as they are, though we think that they changed places. The final value keeps its decimal comma, in the head. And we did not take away any reading, not even one that lies a little off its neighbours.

**Look at yourself, too.** How sure were you after step 3 that you had found all of them? Did you count, or did you scroll? If you scrolled, you were lucky that this fault is so easy to see.

**Change one thing.** The final value tells how far the reaction goes in the end. Compute for each file how far the run had come at its last reading: $(A_\text{last} - A_\text{first})/(A_\text{final} - A_\text{first})$. Which run was stopped the earliest? (We get 65, 64 and 51 percent, so it is `vo604`.)
