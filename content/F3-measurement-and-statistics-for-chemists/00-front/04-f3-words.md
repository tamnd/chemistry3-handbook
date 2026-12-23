---
title: Words that sound alike
---

A chemist says "error", a spreadsheet says "standard error", a certificate says "uncertainty", and a friend says "so you made a mistake". Do they speak of the same thing? They do not, and a wrong word here costs a factor of two or more in a number. This page puts the words side by side. You can read it now and forget most of it. Come back when a word looks at you strangely.

## Three words for "not exact"

- **Error:** a distance with a sign, the result minus the true value. Nobody can write it down, unless the true value is known from somewhere else.
- **Uncertainty:** a width without a sign. It says how far off the true value may be, as far as we know.
- **Mistake:** something that went wrong and could have been avoided, such as a 7 read as a 1.

A result can have a large uncertainty and by luck a tiny error. The other way round is possible too, and it is the dangerous case (@sec:val-three-words).

## Three words for "good"

- **Precision:** the readings lie close to each other.
- **Trueness:** their mean lies close to the true value.
- **Accuracy:** one single result lies close to the true value. It needs both of the others.

Many books and most shops say "accuracy" for each of the three. We follow the international dictionary of measurement [@jcgm2012]. The number for a poor precision is a standard deviation, and the number for a poor trueness is a bias (@sec:four-targets).

Precision needs one more word, because it depends on what stays the same. In one hour, with one person and one scale, it is the *repeatability*. In other houses, with other people, it is the *reproducibility*, and that number is nearly always larger (@sec:the-same-again-or-another).

## One sign for four things

The sign ± can mean the scatter of the readings, the standard uncertainty of a mean, a wider range that somebody chose, or the limit of a maker. @sec:rep-one-sign takes them apart. In this volume it means one standard uncertainty, if no words beside it say something else. In other places look for the words first. When there are none, you do not know what the number means, and it is no shame to ask.

## Other names for the same number

| You read | In this volume it is | Where |
| :--------------------------- | :------------------------------- | :----------- |
| standard error, standard error of the mean, SEM | the standard uncertainty of a mean, $u(\bar{x}) = s/\sqrt{N}$ | @sec:the-mean-of-many |
| SD, "mean ± SD" | the standard deviation $s$ of single readings | @sec:a-typical-distance |
| standard error of the slope | the standard uncertainty of a slope | @sec:how-sure-is-the-slope |
| 95% CI | a range with $t_{95}$ | @sec:how-sure-with-few-readings |
| expanded uncertainty $U$, with $k = 2$ | twice the standard uncertainty | @sec:four-meanings-of-plus-minus |
| readability, division, resolution of a scale | the step $d$ of the display | @sec:reading-a-scale |
| tolerance, "± 0.10 mL" on a flask | a limit $a$, with a flat shape or a triangle | @sec:the-shape-of-not-knowing |
| relative standard deviation, RSD, CV | $s/\bar{x}$ in percent | @sec:two-numbers-for-a-method |
| systematic error | a bias, or an error that is the same in each reading | @sec:four-targets |
| random error | the part of an error that changes from reading to reading | @sec:four-targets |
| error bar | ask the caption: it can be any of the four | @sec:tables-and-graphs |

## What the spreadsheet calls it

The names are those of LibreOffice Calc and of Excel in English. The readings stand in the cells A1 to A10.

| You want | You write | Take care |
| :------------------------------ | :----------------------------- | :--------------------------------- |
| the mean | `=AVERAGE(A1:A10)` | an empty cell does not count, and a zero does |
| the standard deviation of readings | `=STDEV.S(A1:A10)` | `STDEV.P` divides by $N$, which is not for readings |
| the standard uncertainty of the mean | `=STDEV.S(A1:A10)/SQRT(10)` | the 10 is the number of readings |
| the median | `=MEDIAN(A1:A10)` | |
| $t_{95}$ for 9 free distances | `=T.INV.2T(0.05, 9)` | `T.INV` with one side gives another number |
| the chance $P$ of a gap $t$ | `=T.DIST.2T(2.5, 9)` | $t$ without its sign |
| slope and constant | `=SLOPE(B1:B10, A1:A10)` and `INTERCEPT` | $y$ stands first, then $x$ |
| their uncertainties | `=LINEST(B1:B10, A1:A10, TRUE, TRUE)` | the second row of the block |

In many countries a semicolon stands between the entries, and a comma in the numbers.

## Letters that have another job elsewhere

There are fewer letters than ideas. If you have Volumes P1 and P2 on your shelf, these are the ones to watch:

| Letter | Here | In P1 or P2 |
| :--- | :------------------------------------- | :------------------------------------ |
| $k$ | the factor that widens a range | a rate constant |
| $U$ | an expanded uncertainty | the internal energy |
| $\nu$ | the number of free distances | a frequency |
| $t$ | a gap divided by its uncertainty | the time |
| $z$ | a distance from the mean, or a score | a charge number |
| $G$ | the distance of the farthest reading | the Gibbs energy |
| $\chi^2$ | a sum of squared distances | $\chi$ is the electronegativity |
| $d$ | the step of a scale | a distance between two nuclei |

One pair is the same everywhere in this series. The small $n$ is an amount of substance in moles, and the capital $N$ is a count, here of readings or points.
