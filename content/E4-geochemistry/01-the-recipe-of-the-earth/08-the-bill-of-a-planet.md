---
title: The Bill of a Planet
---

**Not yet tested by a person.** This is a lab on paper for one to four people. You need eight slips of paper, a pencil and about half an hour. The time is a guess.

A planet far away has a bill and a surface. A probe has analysed its rocks. From its star we know the recipe of the building material. But nobody knows how large its core is. Can the elements themselves tell you?

::: lab lab:wtc-bill-of-a-planet (The bill of a planet) {kind=activity materials=none}

*The question.* Three sizes are proposed for the core: 20, 30 and 40 percent of the mass. Which of them can be true?

*Before you start.* A guess: the element that decides is ______.

| Card | In 1000 kg of the planet | In 100 kg of its rocks |
| :--- | ---: | ---: |
| iron | 311 kg | 8 kg |
| nickel | 15 kg | 0 kg |
| sulfur | 30 kg | 0 kg |
| magnesium | 154 kg | 22 kg |
| silicon | 147 kg | 21 kg |
| aluminium | 14 kg | 2 kg |
| calcium | 21 kg | 3 kg |
| oxygen | 308 kg | 44 kg |

: Eight cards. The planet is invented, and we chose whole numbers so that you can compute without a machine. All other elements are left out.

*What you do.*

1. Write each line on a slip of paper. Leave room for three results.
2. Check both columns. They must add up to 1000 kg and to 100 kg.
3. *First size, 20 percent.* The core has 200 kg, so the rocks have 800 kg. Multiply each number of the rocks by 8. Take the result from the whole planet. What is left belongs to the core. Write it on the card.
4. Lay every card aside that has a result below zero.
5. Add up the eight results. They must give 200 kg. (This is a test of your work and not of the planet.)
6. Divide the iron by 200 kg. Is the share possible?
7. Do the same for 30 percent, with 300 and 700 kg, and for 40 percent, with 400 and 600 kg.

*Questions.*

- *(a)* Which size is impossible, and how many cards say so?
- *(b)* Which two sizes break no rule of arithmetic?
- *(c)* Look at the card of magnesium for these two. Magnesium holds on to its oxygen and does not go into a metal. Which size do you choose now?
- *(d)* Could you have found the size with magnesium and no other card? Write the equation.
- *(e)* Somebody has only the card of iron. What can this person say?

*What we found with a program.*

| What is in the core | 20 percent | 30 percent | 40 percent |
| :--- | ---: | ---: | ---: |
| iron | 247 kg | 255 kg | 263 kg |
| nickel | 15 kg | 15 kg | 15 kg |
| sulfur | 30 kg | 30 kg | 30 kg |
| magnesium | −22 kg | 0 kg | 22 kg |
| silicon | −21 kg | 0 kg | 21 kg |
| aluminium | −2 kg | 0 kg | 2 kg |
| calcium | −3 kg | 0 kg | 3 kg |
| oxygen | −44 kg | 0 kg | 44 kg |
| *sum* | 200 kg | 300 kg | 400 kg |
| *share of iron* | 123.5 % | 85 % | 66 % |

: The results for the three sizes.

*(a)* 20 percent. Six cards say so: five have less than nothing in the core, and the iron would need 123.5 percent. Did you see that the sum is still 200 kg? A sum that is right does not make a planet possible.

*(b)* 30 and 40 percent.

*(c)* 30 percent. With 40 percent there would be 22 kg of magnesium in the metal, and calcium and aluminium too.

*(d)* Yes. All magnesium is in the rocks. So the share $y$ of the rocks follows from $220\,y = 154$, and $y = 0.70$. The core has the rest, 30 percent. This is a strong trick: *an element that stays outside measures the outside*.

*(e)* Only that the core has more than about 25 percent of the mass. Below that the iron would need more than 100 percent.

*What it does not show.* A real planet has no whole numbers. The recipe of its star has an error, and a probe sees only the surface. And a little silicon and oxygen can go into a real core when it is hot and deep (@sec:wtc-light-part). Then the zeros of the middle column become small numbers, and the trick of *(d)* works only with elements such as magnesium, aluminium and calcium.
:::

**Change one thing.** Make a planet for a friend. Choose the core and the rocks first, compute the whole, and hand over only the two columns. Can your friend find your core?
