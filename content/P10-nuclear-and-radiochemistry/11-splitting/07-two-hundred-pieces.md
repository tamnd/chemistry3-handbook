---
title: Two Hundred Pieces
---

You have seen the two humps as a finished curve. Now draw them yourself, from the numbers, and count whether all pieces are there.

**Not yet tested by a person.** A program made the sums below from the table of the data service.

::: lab lab:spt-humps (Two hundred pieces) {kind=data data=P10/split-yields materials=none}

*The question.* Do the yields add up to two pieces for each split, and which elements are missing?

*Before you start.* Of 200 pieces, ______ will lie between the mass numbers 85 and 104. The most frequent group of five mass numbers begins at ______.

Atoms for 100 splits of uranium-235 by slow neutrons, five mass numbers taken together [@iaealivechart2026]:

| Mass numbers | Atoms | Mass numbers | Atoms |
| :--- | ---: | :--- | ---: |
| 75 to 79 | 0.08 | 120 to 124 | 0.09 |
| 80 to 84 | 2.21 | 125 to 129 | 1.24 |
| 85 to 89 | 14.09 | 130 to 134 | 23.31 |
| 90 to 94 | 30.52 | 135 to 139 | 32.35 |
| 95 to 99 | 30.72 | 140 to 144 | 29.46 |
| 100 to 104 | 20.68 | 145 to 149 | 11.89 |
| 105 to 109 | 1.58 | 150 to 154 | 1.54 |
| 110 to 114 | 0.09 | 155 to 159 | 0.05 |
| 115 to 119 | 0.07 | | |

*What you do.*

1. Draw the 17 numbers as bars. Leave a gap of nothing between them.
2. Add up the left column, then the right one. Add both.
3. Find the middle of each hump: multiply each number by the middle of its group (77, 82, 87 and so on), add, and divide by the sum of the hump.
4. Now the elements. The file `elements.csv` has the atoms of each element at the moment of birth. Without a computer use the table in @sec:spt-partners. Add the numbers of the ten elements there.
5. Mark the elements of the file in a Periodic Table: dark above 10, light from 1 to 10, and a dot below that.

*Questions.*

- *(a)* What are your sums, and what should they be?
- *(b)* Where are the middles of the two humps? What do they give together, and what is missing to 236?
- *(c)* How many of the 200 pieces belong to the ten elements of the table?
- *(d)* Which elements between bromine (35) and cerium (58) are nearly missing?
- *(e)* In 1938 people looked near uranium. Which piece with an atomic number above 65 could they have found?

*What we found with a program.* *(a)* 100.04 on the left and 99.93 on the right, 199.97 together. The rest are a few pieces outside the table and the rounding. *(b)* 94.9 and 138.6. Together 233.5, so 2.5 are missing. These are the free neutrons, "two or three" in each split. With whole groups the sum is a little rough. *(c)* 153, three quarters of all. *(d)* Those from technetium (43) to indium (49): ruthenium, rhodium, palladium, silver and cadmium have less than 0.05 each at birth. Technetium and indium have 0.3 to 0.4. *(e)* None. Everybody had looked where nothing lay.

*What it does not show.* The numbers are means with doubts of their own, mostly some percent, and for the rare pieces much more. And the elements at birth are not those that a chemist finds a day later. By then many pieces have climbed one, two or three places. Ruthenium, for example, is then no longer rare (@sec:spt-walk).
:::
