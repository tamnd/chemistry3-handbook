---
title: Squares That Age
---

**Not yet tested by a person.** We have worked through the lab with a computer and not with our hands. If you do it, tell us how long it took and where the page was unclear.

## The question {#sec:wcl-squares-question}

*Four minerals start on a level line. What does the line do when chance decides which atom decays?*

In this lab a small circle on paper is an atom of the mother. A printed list of digits decides which of them decays. You need two sheets of paper, a pencil and a ruler, and squared paper for the graph if you have some. We think that it takes about an hour.

::: lab lab:wcl-squares-that-age (Four minerals on two sheets of paper) {kind=home kit=kitchen materials="paper 2 piece"}

::: safety {}

- **Small things choke.** Nothing is cut or torn here, so there are no small pieces. If a corner comes off or the pencil breaks, put the piece away at once. Keep it from children under six and from animals.
- **Count.** Two sheets and one pencil at the beginning, two sheets and one pencil at the end. Leave no sheet on the floor, for paper on a smooth floor is slippery.
- **Eyes and hands:** safety glasses and gloves are not needed, for nothing is cut, thrown or heated. An edge of paper can cut a finger, so do not pull a sheet fast through your hand. Lay the pencil down when you get up.
- **Throw away:** all of it goes to the waste paper.
- **Help:** when somebody cannot breathe, call the emergency number at once. Write it here before you begin: ____________.

:::

1. *Four minerals.* Draw a line across the middle of each sheet, so that you have four fields, A, B, C and D. Draw small circles in rows of ten: 10 in A, 20 in B, 40 in C and 80 in D. These are the mothers.
2. *Quiet atoms and first daughters.* Write into each field "10 quiet, 10 daughters". The quiet atoms never change. The daughters were there at the start.
3. *The start.* For each field compute $x$ = mothers divided by 10, and $y$ = daughters divided by 10. Draw the four points: $x$ from 0 to 8, $y$ from 0 to 7. They lie on a level line at $y = 1$.
4. *Foretell.* After one round, which point will have climbed most? Where will the line meet the upright axis?
5. *Your digits.* Choose a row of the table below, any row. Another reader takes another one. Begin at its left end and read to the right, row after row. After row 20 go on with row 1.
6. *One round.* Go through all circles that are not crossed out, in the order A, B, C, D, and read one digit for each. When the digit is 1, cross the circle out: this mother has become a daughter. When it is 2, 3 or 4, leave the circle as it is.
7. *Count.* For each field count the mothers that are left and all crosses. Compute $x$ = mothers divided by 10, and $y$ = (10 + crosses) divided by 10. Draw the four new points and lay a ruler on them.
8. *Two more rounds.* Repeat steps 6 and 7 twice. Go on reading the digits where you stopped. Each round is a new line on the same graph.
9. *Read.* For each round write down the slope of your line and the height at which it meets the upright axis.

:::

| row | digits | row | digits |
|--:|:--|--:|:--|
| 1 | 1212 3211 4413 2422 3244 | 11 | 1322 4222 2414 3132 4221 |
| 2 | 3224 4422 4444 3222 1324 | 12 | 3321 1134 4231 4114 2333 |
| 3 | 4341 1142 4124 1134 1243 | 13 | 1142 3332 1423 1312 3122 |
| 4 | 4424 4234 1424 2134 4112 | 14 | 3443 4234 1332 3341 4433 |
| 5 | 2314 2333 1214 4234 3343 | 15 | 4234 4232 3224 2342 1122 |
| 6 | 1221 1331 4421 2212 3431 | 16 | 3322 2223 1241 4142 3233 |
| 7 | 2344 3311 1321 1134 2121 | 17 | 4132 3211 2141 3224 3131 |
| 8 | 1233 1411 2433 3213 1124 | 18 | 1341 2441 3131 4242 1344 |
| 9 | 3343 4244 3421 1124 3331 | 19 | 3243 4133 1231 4311 1241 |
| 10 | 1321 1421 1113 3444 2341 | 20 | 3414 3123 2344 4124 2324 |

Table: Four hundred digits, a hundred each of 1, 2, 3 and 4, shuffled by a program. Three rounds need fewer than 360 of them.

| Round | A: $x$, $y$ | B: $x$, $y$ | C: $x$, $y$ | D: $x$, $y$ | slope | start |
|:--|:--|:--|:--|:--|:--|:--|
| 0 | 1.0, 1.0 | 2.0, 1.0 | 4.0, 1.0 | 8.0, 1.0 | 0 | 1.0 |
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |

Table: For your numbers.

## Compare {#sec:wcl-squares-compare}

Do your own first.

In each round one mother in four decays, on average. If chance kept exactly to this, the lines would be these:

| Round | mothers left in A, B, C, D | slope | start |
|:--|:--|--:|--:|
| 1 | 7.5, 15, 30, 60 | 0.33 | 1.0 |
| 2 | 5.6, 11.3, 22.5, 45 | 0.78 | 1.0 |
| 3 | 4.2, 8.4, 16.9, 33.8 | 1.37 | 1.0 |

Table: The lines without chance. The slope is $(1/0.75)^n - 1$ after $n$ rounds.

*Your line jumps.* That is no mistake of yours. With so few atoms chance is loud. We let a computer start in each of the 20 rows:

| Round | smallest slope | mean slope | largest slope | mean start |
|:--|--:|--:|--:|--:|
| 1 | 0.15 | 0.33 | 0.54 | 1.0 |
| 2 | 0.37 | 0.76 | 1.07 | 1.1 |
| 3 | 0.89 | 1.35 | 1.96 | 1.1 |

Table: Twenty readers in a computer. The starts of single readers lie mostly within 0.5 of the mean.

So two things should show in your graph, and two should not surprise you. The line gets steeper in each round, and it stays near 1 at the left end. But the four points do not lie exactly on a line, and your slope can be wrong by half of its size, in the first round even by more.

*How do real clocks do better?* They have more atoms. One millionth of a gram of strontium holds almost $7 \times 10^{15}$ of them. The jumps of chance grow only like the root of the number (@law:prp-squares). So with a hundred times as many atoms the jumps are ten times smaller, compared with the whole.

*What is the half-life here?* One quarter goes in each round. Half is gone after 2.4 rounds.

## Change one thing {#sec:wcl-squares-change}

Draw all four points again, but this time add the crosses and mothers of two readers together, field by field. Is the line smoother? Then try it the other way: draw the line only from A and B, the two small fields. How well can you read a slope from them?
