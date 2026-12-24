---
title: When the result is not whole
---

You cannot have two and a third patterns. So each $n_i$ is a whole number, zero or more. This makes the reduction formula one of the few tools in science that tell you themselves when you have used them badly.

::: proposition prop:apt-whole-numbers (A fraction is an error) {lean="none: a count is whole"}
If the reduction formula gives a fraction or a negative number, then there is an error in the list, in the table or in the sum. A sum over all moves that is right can always be divided by $h$.
:::

## Three errors and their fractions {#sec:apt-three-errors}

Three errors are easy to make. Take the twelve arrows of ammonia again, where the right list is 12, 0, 2 and the right answer is 3, 1, 4.

*A class is counted once.* You go through the columns of the table and not through the moves. The three mirrors then count as one.

::: example ex:apt-forgotten-factor (The forgotten 3)
*The sums without the sizes.* $\mathrm{A_1}$: $12 + 0 + 2 = 14$. $\mathrm{A_2}$: $12 + 0 - 2 = 10$. $\mathrm{E}$: $24 + 0 + 0 = 24$.

*Divide by six.* $\tfrac{14}{6} = 2.33$, $\tfrac{10}{6} = 1.67$ and $\tfrac{24}{6} = 4$. Two fractions. The third result is whole and right, because the row $\mathrm{E}$ has a zero for the mirrors and does not notice them.

*Would another division help?* Perhaps by three, because there are three columns? $\tfrac{14}{3}$ and $\tfrac{10}{3}$ are no better, and 8 is wrong. The sizes must go in.
:::

*An atom is forgotten.* In a mirror the nitrogen atom and one hydrogen atom stay. Whoever overlooks the nitrogen atom writes 12, 0, 1. The results are $\tfrac52$, $\tfrac32$ and 4.

*A number has the wrong place or the wrong sign.* Suppose that you give a turn the number 1 in place of 0. Then you find $\tfrac{10}{3}$, $\tfrac43$ and $\tfrac{11}{3}$.

::: figure fig:apt-three-errors {fig=f7-07-three-errors width=1}
One task, three errors, and the results. The green line is the right one.
:::

::: figure fig:apt-line {fig=f7-07-fraction-tells-the-error width=1}
The same results on a line of numbers. Right results sit on the marks for whole numbers. Look at the distance from the nearest mark: halves for an error with the mirrors, thirds for an error with the turns.
:::

## What the fraction tells you {#sec:apt-which-class}

The fraction does more than ring a bell. Suppose that one number of the list is wrong by $\delta$, in a class with $k$ moves. Then each result is wrong by
$$ \frac{k\,\delta\,\chi_i}{h} , $$ {#eq:apt-shift}
where $\chi_i$ is the character of row $i$ for this class. For ammonia this gives a short table. It holds for $\delta = 1$.

| Error in the number for | $\mathrm{A_1}$ is off by | $\mathrm{A_2}$ is off by | $\mathrm{E}$ is off by |
| ------------ | ------------ | ------------ | ------------ |
| $E$ | $\tfrac16$ | $\tfrac16$ | $\tfrac13$ |
| $C_3$ | $\tfrac13$ | $\tfrac13$ | $-\tfrac13$ |
| $\sigma_\mathrm{v}$ | $\tfrac12$ | $-\tfrac12$ | 0 |

Halves in $\mathrm{A_1}$ and $\mathrm{A_2}$ and a whole number in $\mathrm{E}$ point to the mirrors. Thirds point to the turns. Sixths point to the first number, and this one you can count again in a moment: it is the number of directions.

::: figure fig:apt-repair {fig=f7-07-repair-shop width=0.85}
A list for the three hydrogen atoms of ammonia, with three arrows on each. The formula gives thirds. One of the three numbers is wrong.
:::

::: example ex:apt-repair-shop (Find the wrong number)
*The list.* Nine arrows on the three hydrogen atoms, and somebody has written 9, 1, 1. The formula gives $\tfrac{14}{6}$, $\tfrac86$ and $\tfrac{16}{6}$, or $2\tfrac13$, $1\tfrac13$ and $2\tfrac23$.

*Which class?* All three are thirds. $\mathrm{A_1}$ and $\mathrm{A_2}$ lie a third over a whole number, and $\mathrm{E}$ lies a third under one. In the table this is the line $C_3$ with $\delta = 1$.

*Repair it.* The number for the turns should be 0. This is right: a turn by 120° leaves no hydrogen atom in its place. Now the results are 2, 1 and 3, and $2 + 1 + 2\times3 = 9$.
:::

## Whole, and still wrong {#sec:apt-whole-and-wrong}

It would be good to end here, but we must say what the test does *not* do. A fraction proves that there is an error. Whole numbers do not prove that there is none.

::: pitfall pit:apt-whole-and-wrong (Whole numbers can be wrong, too)
In the mirror two atoms stay, and each brings $1 + 1 - 1 = 1$. Somebody counts the signs the wrong way round, $-1 - 1 + 1 = -1$, for both of them. With 12, 0, −2 the formula gives 1, 3 and 4: three whole numbers, and two of them are wrong. An error of 2 in the number for the mirrors moves the results by a whole step, and the test is silent.

So test the list by itself. The first number is the number of directions. For the other numbers go back to the molecule: which atoms stay, and what happens to their arrows?
:::

You may also put the parts together again, as at the end of @ex:apt-ammonia-twelve. This is a good test of your *sums*. It is no test of the list, because a wrong list comes back as the same wrong list.

::: misconception mis:apt-rounding (A fraction is a rounding error)
**The idea:** "2.33 is about 2. The numbers in the laboratory are never whole either."

**What is true:** Nothing here was measured, so there is nothing to round. All members of the sum are whole numbers, and the result is a count. 2.33 is not a bad 2. It is the sign that a step went wrong, and here the right result is 3 (@ex:apt-forgotten-factor and @sec:apt-three-errors).

We know of no study on this slip. It is easy to make for anybody who comes from a laboratory, where whole numbers are rare.
:::

::: figure fig:apt-error-round {fig=f7-07-error-fraction-is-fine width=1}
Two ways to go on after 2.33: round it, or look for the error.
:::

::: figure fig:apt-which-error {fig=f7-07-check-which-error width=0.85}
For the check: the results of three learners who took a set of ammonia apart.
:::

::: check chk:apt-errors
1. In @fig:apt-which-error three learners have worked on the same set. One of them has the right list and the right sums. Who can it be? Which number of the list did each of the two others get wrong?
2. Somebody takes a set of water apart, with four moves, and finds $1\tfrac14$, $2\tfrac14$, $\tfrac34$ and $1\tfrac34$. Can one wrong number do this? How large is the error?
3. Why does an error in the number for the mirrors of ammonia never show in $\mathrm{E}$?
4. Give a wrong list for the nine arrows of @ex:apt-repair-shop that passes the test of the whole numbers.
:::
