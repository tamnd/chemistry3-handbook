---
title: The list without names
---

**A lab on paper.** You need the table below, a sheet of squared paper and a calculator. A program made our results at the end, and no person has done the lab yet.

## The question

In @sec:the-mountains the peaks had names and colours, and somebody had put them in order for you. Suppose that nobody had. You get a list of numbers, one row for each element, and no word such as *shell*, *s* or *p*. How much of the building can you find in the list?

Write down a guess first. Each new element has one proton more. Will every column of the list grow from top to bottom, without one step back?

::: lab lab:per-core-levels (Eighteen rows of numbers) {kind=data data=core-levels}

**The list.** Each number is the depth of a group of electrons in eV, the deepest first. A star means that the element was measured in its natural form, for most of them a solid [@williams2000]. All others are for single atoms, from their light [@kramida2024]. Where two peaks lie close together, the list has the depth of the higher peak.

| $Z$ | First | Second | Third | Fourth | Fifth |
| --- | --- | --- | --- | --- | --- |
| 1 | 13.6 | | | | |
| 2 | 24.6 | | | | |
| 3 | 64.4 | 5.39 | | | |
| 4 | 123.6 | 9.32 | | | |
| 5 | 200.7 | 12.9 | 8.30 | | |
| 6 | 284.2* | 16.6 | 11.3 | | |
| 7 | 409.9* | 20.3 | 14.5 | | |
| 8 | 543.1* | 28.5 | 13.6 | | |
| 9 | 696.7* | 37.9 | 17.4 | | |
| 10 | 870.2* | 48.5 | 21.6 | | |
| 11 | 1070.8* | 71.0 | 38.0 | 5.14 | |
| 12 | 1303.0* | 88.7* | 57.6 | 7.65 | |
| 13 | 1559.6* | 117.8* | 72.6* | 10.6 | 5.99 |
| 14 | 1839* | 149.7* | 99.4* | 13.5 | 8.15 |
| 15 | 2145.5* | 189* | 135* | 16.2 | 10.5 |
| 16 | 2472* | 230.9* | 162.5* | 20.2 | 10.4 |
| 17 | 2822.4* | 270* | 200* | 24.5 | 13.0 |
| 18 | 3205.9* | 326.3* | 248.4* | 29.2 | 15.8 |

**Your work.**

1. **Where a group begins.** Mark each row that has one number more than the row above it. Each new element brings one electron. How many electrons did each group take in before the next one began? For the last group you may use one fact more: in element 19 a sixth number appears, 4.34 eV.
2. **Where nothing is.** In the rows 10 to 18, divide each number by the next one in the same row. Where is a wide gap in each row, and where a narrow one? Draw a line through the table at each wide gap. How many electrons stand between two lines when all groups there are full?
3. **Steps back.** Go down the last number of each row. It mostly grows, and it falls six times. Four of these falls you have marked in step 1. Which two are left, and what do they have in common?
4. **A straight line.** Take the square root of the first number for $Z = 10$ to 18, with two digits after the point, and draw it over $Z$. How large is a step? Lay a ruler through the last points and read the value for $Z = 19$.
5. **A crack in the list.** Do step 4 for the rows 3 to 9 too. One step does not fit its neighbours. Between which elements is it? The stars tell you why.
6. **An old friend.** When an electron of the third group falls into a hole in the first, the atom sends out an X-ray. Compute the energy of this X-ray for argon from the list. Then compute it from @eq:nuc-moseley with $Z = 18$, $\nu_1 = \qty{2.459e15}{Hz}$ and $\sigma = 0.963$. One hertz is $4.1357\times10^{-15}$ eV. How far are the two from each other?
7. **The next row.** Write down what you expect in row 19: how many numbers, where the wide gaps are, and the first number. Only then read the end of this page.

:::

## Compare

Finish your own work first.

- **Step 1.** New numbers appear at 3, 5, 11 and 13, and then at 19. The groups took in 2, 2, 6, 2 and 6 electrons.
- **Step 2.** In argon the quotients are 9.8, 1.3, 8.5 and 1.9. In all nine rows the wide gaps have a quotient of 6.8 or more, and the narrow ones less than 2.3. So the lines run after the first group and after the third. There are 2 electrons above the first line, and then $2 + 6 = 8$. After the second line there are 8 in argon. You have found the shells, and you did not need a name for them.
- **Step 3.** The falls at 8 and 16 are left. Both are the fourth element of a group of six, the first one in which two electrons share a room (@sec:per-one-each). So the third and the fifth column do step back, and the other three do not.
- **Step 4.** The root goes from 29.5 for neon to 56.6 for argon, and a step is 3.2 to 3.5. The two last points give 60.1 for element 19, and that is 3610 eV.
<!-- chb:allow W006 the depth of a level is an energy in eV -->
- **Step 5.** From boron to carbon the root grows by 2.7, and the steps beside it are 3.0 and 3.4. In @fig:per-a-crack-in-the-list this step falls out of the line. In the rows 3 to 5 the first number is for a single atom, and from carbon on it is for the natural form. Carbon is a solid. The next four are gases, and neon is again a single atom, so no step after carbon is as odd as this one. In a solid a deep electron costs some 10 eV less. In a small number that is much, and in 3206 eV you would not see it. Part of the difference is only a matter of where you count from, and @fig:per-where-is-zero shows it for lithium. No law of nature has a crack here. Two kinds of measurement meet.
- **Step 6.** The list gives $3205.9 - 248.4 = 2957.5$ eV and Moseley's law 2952 eV. They differ by 0.2 percent. One number comes from the depths of two levels, and the other from the X-rays of other elements in 1914. Argon was not in Moseley's table.
- **Step 7.** The booklet has for potassium 3608.4, 378.6, 294.6, 34.8 and 18.3 eV, all for the metal [@williams2000]. The sixth number, 4.34 eV, belongs to the single atom. The wide gaps are after the first, the third and the fifth. The last quotient is only 4.2, but it mixes two kinds of samples: 18.3 is for the metal, and 4.34 is for the single atom. The first number was foretold within two parts in a thousand.

::: figure fig:per-a-crack-in-the-list {fig=p1-07-a-crack-in-the-list width=1}
How much the root of the first number grows from one element to the next. Each dot stands between its two elements. The scale begins at 2.4, so the crack looks larger than it is.
:::

::: figure fig:per-where-is-zero {fig=p1-07-where-is-zero width=0.85}
The depth of 1s in lithium, for a single atom from the free electron [@kramida2024] and for the metal from the Fermi level [@williams2000]. Not to scale.
:::

What does the list *not* tell? It has no letters. That a group of six is three rooms with two electrons each, and not two rooms with three, is not written in it. The falls at 8 and 16 give a hint, for they come after three electrons. A hint is no proof, and for more you need another experiment or the theory of Chapter 6. And the list ends at 18. The groups of ten and of fourteen begin later in the table.
