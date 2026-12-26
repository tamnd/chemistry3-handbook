---
title: The Blood of Two Groups
---

This is a lab on paper. In 2007 Geary Olsen and his colleagues printed a table with 26 rows. Each row is one person, with a number and no name. All of them had worked in one of two factories that made such substances, and all were retired. The table has the PFOS in their blood at the beginning, about five years later, and the half-life that follows [@olsen2007]. In 2018 Ying Li and her colleagues measured the same thing with 106 persons from Ronneby [@li2018]. Do the two studies agree? And how long does the town have to wait?

::: lab lab:pop-ronneby (Two studies and one town) {kind=data data=pfas-half-lives}

You need the table, a calculator, squared paper and an hour. The table has the PFOS of the 26 persons, sorted by the first value. The other two substances are in the file `data/E2/pfas-half-lives/extract/persons.csv`.

| Person | First (ng/mL) | Last (ng/mL) | Half-life (years) | Person | First (ng/mL) | Last (ng/mL) | Half-life (years) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 145 | 70 | 4.4 | 14 | 632 | 213 | 3.4 |
| 2 | 156 | 37 | 2.4 | 15 | 691 | 391 | 6.7 |
| 3 | 218 | 82 | 3.9 | 16 | 766 | 383 | 5.1 |
| 4 | 258 | 74 | 3.0 | 17 | 846 | 430 | 6.7 |
| 5 | 259 | 148 | 6.3 | 18 | 924 | 293 | 2.5 |
| 6 | 323 | 129 | 3.5 | 19 | 929 | 802 | 21.7 |
| 7 | 443 | 242 | 4.9 | 20 | 1033 | 500 | 4.1 |
| 8 | 477 | 187 | 3.9 | 21 | 1079 | 500 | 4.8 |
| 9 | 545 | 424 | 7.6 | 22 | 1090 | 478 | 4.3 |
| 10 | 551 | 207 | 3.8 | 23 | 1190 | 539 | 4.7 |
| 11 | 572 | 296 | 5.4 | 24 | 1420 | 1003 | 8.5 |
| 12 | 617 | 226 | 3.2 | 25 | 1500 | 839 | 6.8 |
| 13 | 620 | 249 | 3.7 | 26 | 3490 | 1740 | 5.4 |

For Ronneby you need three numbers: at the first test the median was 345 ng/mL of PFOS, the mean half-life is 3.4 years [3.1 to 3.7], and in a town nearby with other water the median was 4.21 ng/mL.

1. **Predict.** Will the 26 half-lives be nearly alike, or will some be twice as long as others? Write it down before you look at the column.
2. **A line of dots.** Draw a line from 0 to 25 years. Put a dot on it for each of the 26 half-lives. What do you see at the right end?
3. **Two middles.** Compute the mean and the median of the 26. Then leave out person 19 and do it again. Which of the two moves more?
4. **Look at person 19.** The value fell from 929 to 802. The paper gives an error of 3126 days for a half-life of 7919 days. In five years, how much of a half-life did this person show?
5. **Do they agree?** Put the mean of Ronneby with its range on your line. How many of the 26 lie above 3.7 years? In Ronneby the middle nine tenths of the persons were between 2.2 and 6.2 years. How many of the 26 are in there?
6. **What is left.** Compute the PFOS in the blood in Ronneby after 2, 5, 10 and 20 years, once with 3.4 years and once with 5.4. Draw both curves.
7. **How long must the town wait?** After how many years is the median down at the level of the town nearby, with each of the two half-lives?

:::

## What we found

These are our own results. Do yours first.

- *The dots.* Most of them lie between 2 and 9 years. One lies far away from all others, at 21.7.
- *The two middles.* The mean is 5.4 years and the median is 4.6. Without person 19 the mean falls to 4.8, and the median only to 4.4. The mean listens to a single far value, and the median hardly does.
- *Person 19.* A fall to 86 percent is a fifth of a half-life. Nobody has seen the rest. With an error of 3126 days in 7919, this person may just as well have a half-life of 13 years, or one of 30.
- *The two studies.* Of the 26, 19 are above 3.7 years. But just as many lie between 2.2 and 6.2, where the people of Ronneby lie too. So the persons are much alike, and the two *means* differ.
- *What is left.*

| Years | 0 | 2 | 5 | 10 | 20 |
| --- | ---: | ---: | ---: | ---: | ---: |
| with 3.4 years (ng/mL) | 345 | 229 | 124 | 45 | 5.8 |
| with 5.4 years (ng/mL) | 345 | 267 | 182 | 96 | 26 |

- *The town.* From 345 to 4.21 ng/mL it takes $\log 82/\log 2 = 6.4$ half-lives. That is 22 years with the one half-life, and 34 with the other.

**What the data rule out.** "After five or six years the body is clean, for that is the half-life in the newspaper." No row of the table is clean after five years. And also: "The half-life of PFOS in people is 5.4 years." It is a mean with a range, and one of 26 persons moved it by more than half a year.

**What they do not tell.** *Why* the two means differ. The workers were older, nearly all were men, and they had more in the blood. They may also have taken in a little more during the five years, from food or from their homes, and then the fall looks slower than it is. In Ronneby the study began half a year after the tap was clean, and later work there saw a faster fall in the first year [@li2022]. Each of these could make a part of the difference. The table cannot say which one it is. It also says nothing about harm. The numbers tell how long something is there, and not what it does.

*And you?* Do not go from this page to a blood test. If you live near a place where such a foam was used and you have a question, the public health office is the one to ask.
