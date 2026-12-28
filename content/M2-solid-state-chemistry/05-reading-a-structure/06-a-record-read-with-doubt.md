---
title: A Record, Read With Doubt
---

## What stands in a record {#sec:pdr-what-stands}

You have read a structure from its lines. Most of the time somebody else did it before you, and you open a file. Such files are made for machines, but a person can read them.

::: definition def:pdr-crystallographic-record (Record of a crystal structure) {lean="none: a definition, with nothing to prove"}
A **record of a crystal structure** is a file that gives the cell, the symmetry, the kind and the place of each atom, and the paper that all of it comes from.
:::

It is a record in the sense of @def:dbs-record: one entry with a value, a condition, a source and a number. The Crystallography Open Database has collected them since 2003, and everybody may read it [@grazulis2012]. Its record 9003308 is salt [@cod9003308]. Teachers use this collection to teach without any instrument [@grazulis2015], and so do we.

::: figure fig:pdr-a-record-with-notes {fig=m2-05-a-record-with-notes width=1}
Six lines of the record of salt, and a question for each. Two of the answers are "not given" [@cod9003308].
:::

From these lines you can compute everything in this chapter: the distances, the angles, the strengths and the density. The group $Fm\bar{3}m$ says that the lattice is face-centred and that the places $0\,0\,0$ and $\tfrac12\,\tfrac12\,\tfrac12$ are repeated until there are four ions of each kind.

## Three questions {#sec:pdr-three-questions}

A record is what somebody *claims*. It has gone through a person, an instrument and a program. Three questions find most of what you should know.

**1. Which of the numbers were free?** In salt the ions sit at the corner and in the middle of the box, and the symmetry leaves them no choice. Nobody measured these zeros and halves. In quartz it is different: the place of the oxygen has three numbers, 0.4146, 0.2678 and 0.7854, and each of them had to be found [@cod9013321]. A number that was free has an error. A number that symmetry fixes has none, but the choice of the symmetry can be wrong.

**2. How large is the error, and at which temperature?** An uncertainty stands in brackets behind a number and counts in its last digit: 5.6401(2) means between 5.6399 and 5.6403, or a little outside. Our record of salt has no brackets. Then you do not know how many digits hold. And a crystal grows when it gets warm, so an edge without a temperature is half a number.

**3. How well does the structure explain the measurement?** You have computed strengths and compared them with a table. The usual measure for this is the $R$ value.

## One number for the fit {#sec:pdr-r-value}

Take the square root of each measured strength, because it goes like the size of $F$. Do the same with the computed ones. Add up all differences without their signs, and divide by the sum of the measured ones:
$$ R = \frac{\sum \bigl\lvert\, F_\text{measured} - F_\text{computed} \bigr\rvert}{\sum F_\text{measured}}. $$ {#eq:pdr-r-value}

Here all $F$ are taken as positive. A small $R$ means that the picture and the measurement agree.

::: example ex:pdr-r-value (Two pictures of salt)
Take the five lines of salt below 60°, with the square roots of the strengths. The full computation is from @sec:pdr-against-measurement. A second computation takes sodium and chlorine as *equal* atoms, so its odd lines are zero.

| Line | measured | with $\ce{Na+}$ and $\ce{Cl-}$ | with equal atoms |
| --- | --: | --: | --: |
| 111 | 3.6 | 2.9 | 0 |
| 200 | 10.0 | 10.0 | 10.0 |
| 220 | 7.4 | 8.1 | 8.1 |
| 311 | 1.4 | 1.4 | 0 |
| 222 | 3.9 | 4.6 | 4.6 |

The measured column adds up to 26.3. The differences of the first computation add up to 2.1, so $R = 0.08$. Those of the second add up to 6.4, so $R = 0.24$.

The second picture is wrong, and it still explains the three strongest of five lines. An $R$ of 24 % is not "76 % right".
:::

A careful structure from one crystal uses thousands of lines and has an $R$ of a few percent. We give this as the experience of the field and have no source with a limit. A small $R$ is needed, and it is not enough: a wrong light atom hardly changes it, for the reason in @sec:pdr-cannot-say.

## The year and the method {#sec:pdr-year-and-method}

::: figure fig:pdr-one-cell-three-years {fig=m2-05-one-cell-three-years width=1}
The edge of the cell of salt as fourteen measurements from 1923 to 2004 gave it. All values but the last stand in one table of 1953 [@swanson1953]. The last one is from a record of 2004 [@cod9003308].
:::

Is salt growing? No. The first value is 1.3 pm too small, a quarter of a percent. After 1936 the values agree to about 0.1 pm. What changed was the instruments, the wavelength that people believed, and the lines that they used.

The list for potassium chloride has a trap of another kind. Most values lie near 629.3 pm. Two of them, from 1942 and 1944, are 630.7 and 630.5 pm. They were not measured with X-rays. They were computed back from the density [@swanson1953a]. That is a good method too, but its errors are different. Without a look at the method you would call it a change of the crystal.

There is one more question for solids that are not simple. *Is each place full?* A record can say that a place is filled in 95 % of the cells. This is no mistake. The cell of a record is a mean over all cells of the crystal, and real crystals have empty places. Chapters 9 and 10 are about them.

::: check chk:a-record-read-with-doubt
Two records of one solid give the edges 5.431 Å and 5.4310(2) Å. Which one tells you more, and what exactly does it tell you more? Which question must you ask before you compare them?
:::
