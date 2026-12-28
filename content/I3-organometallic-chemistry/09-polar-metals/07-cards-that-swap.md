---
title: Cards That Swap
---

**Not yet tested by a person.** We have dealt the cards with a program and not with our hands. If you do the lab, tell us how long it took and where the page was unclear.

## The question {#sec:slk-cards-question}

*How much $\ce{RMgX}$ do you get when nothing but chance decides, and what must be different in ether?*

You need paper and a pencil. No substance is in this lab. We think that it takes about 40 minutes.

::: figure fig:slk-cards {fig=i3-09-cards-that-swap width=1}
The sheet: twenty circles for twenty magnesium atoms, each with two places. Copy it by hand. Beside it the forty squares, twenty with R and twenty with X.
:::

::: lab lab:slk-cards-that-swap (Twenty magnesium atoms) {kind=home kit=kitchen materials="paper 3 piece, pencil 1 piece"}

::: safety {}

- **Small things choke.** The squares of paper are small. Work at a table where no child under six and no animal is, and put nothing into the mouth.
- **Eyes and hands:** safety glasses and gloves are not needed, for nothing is cut, thrown or heated. The paper is torn by hand.
- **Throw away:** the paper goes to the waste paper.
- **Help:** when somebody cannot breathe, call the emergency number at once. Write it here before you begin: ____________.

:::

*First part: chance*

1. Copy the sheet of @fig:slk-cards. Draw twenty circles, each large enough for two squares.
2. Tear a sheet of paper into 40 squares of the same size. Write R on 20 of them and X on the other 20.
3. Write down a guess: how many of the twenty circles will have one R and one X?
4. Turn the squares face down on the table and mix them well.
5. Put two squares into each circle without looking.
6. Turn them round. Count the circles with R and X, with two R, and with two X. The last two numbers must be equal. If they are not, a square is missing.
7. Do steps 4 to 6 five times. Write the numbers in a table, and take the mean of each column.
8. Compute $K$ from the three means: mean of RR times mean of XX, divided by the square of the mean of RX.

*Second part: ether*

9. Leave the last deal on the sheet. Take one circle with two R and one with two X. Swap one square between them. Now both have R and X.
10. Do this again and again. After each swap write down the number of circles with R and X, and $K$.
11. Stop when $K$ is close to the value for methylmagnesium bromide in ether, 0.003. How many circles still have two equal letters?

:::

## Compare {#sec:slk-cards-compare}

Do yours first.

*Chance.* We let a program sum over all ways to deal. The mean is 10.3 circles with R and X, and 4.9 for each of the other two. One single deal can be far from this: in about four of five deals the number is 8, 10 or 12, but 6 or 14 also happen, each in one deal of ten or fewer. With the mean of five deals you will mostly be within 1 of 10.3. From our means $K = 4.87^2/10.26^2 = 0.226$. For a large number of atoms it is 0.25 (@ex:slk-random-mixture). With twenty circles it is a little less, because the first square that you put down is no longer in the heap. If one R lies in the circle, 19 R and 20 X are left for its neighbour.

Your number of circles with R and X is always even. Do you see why? (@exr:slk-even)

*Ether.* Each couple that is still there costs two circles.

| Couples left | Circles with R and X | Share | $K$ |
| ---: | ---: | ---: | ---: |
| 5 | 10 | 50 % | 0.25 |
| 4 | 12 | 60 % | 0.11 |
| 3 | 14 | 70 % | 0.046 |
| 2 | 16 | 80 % | 0.016 |
| 1 | 18 | 90 % | 0.0031 |

Table: What is on the sheet when a certain number of couples is left, one circle with two R and one with two X in each couple.

So one couple is left, and that is ether with a methyl group. Two couples are ether with a phenyl group, where the table of Section 4 has 0.017. And five couples are THF. From chance to ether you made only four swaps. The constant fell to about an eightieth.

*What the cards do not show.* You swapped in one direction only and then stopped. Real groups never stop. They go on changing in both directions, and what stays the same is the number of each kind (@def:far-equilibrium). The cards also know nothing of pairs with halogen bridges, and they do not know *why* magnesium in ether has one of each. They show what the constant means and not where it comes from.

## Change one thing {#sec:slk-cards-change}

Take 12 squares with R and 28 with X, as if somebody had added magnesium halide. Guess first: will there be more circles with R and X than before, or fewer? Then deal five times. Our program says 8.6 in the mean. More halide does not give more of the mixed kind. It gives more circles with two X, and nearly no circle with two R is left: 1.7 in the mean. @exr:slk-unequal does the same with letters.
