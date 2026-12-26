---
title: One Line of Data
---

**Not yet tested by a person.** The sums below come from a program. Nobody has done this lab with paper and pencil for us yet.

## The question {#sec:tac-data-lab}

You get one line of numbers from a table, and you say who built the chain. Then you build a chain yourself, with a coin, and put it to the same test. You need paper, a pencil, a coin and three quarters of an hour.

The two lines are from Tables 1 and 2 of the paper of 2023 [@barranco2023]. Both plastics are made at one kind of metal site, L with one catalyst and H with another. The shares are the areas of lines in a magnetic resonance spectrum.

::: figure fig:tac-lab-table {fig=m1-11-datalab-table width=1}
The table to fill in. The shares are measured and given in percent. The empty columns are for you.
:::

::: lab lab:tac-who-decides (Who decides?) {kind=data data=polypropylene-hands}

There is no substance here, only numbers, paper and a coin.

1. *Look.* Add up $mm$, $mr$ and $rr$ for each sample. Do you get 100? What does this tell you about the last digit?
2. *Guess.* Before you compute: will the two samples have the same judge?
3. *Test.* Compute $2\,rr/mr$ and $4\,mm\,rr/mr^2$ for both.
4. *Find the site.* Compute $\sigma$ from $mm$ with @eq:tac-sigma.
5. *Foretell.* Compute $mmmm$ from $\sigma$ with @eq:tac-pentad and compare it with the measured share.
6. *Shake it.* Change $rr$ of sample L by half a point, up and down. How far does the first test move?
7. *Build your own.* Throw a coin 21 times and draw a comb: heads up, tails down. Write the 20 letters below it, and count the 19 pieces of three.
8. *Test your chain* in the same way. Are both tests 1? Should they be?
9. *Judge.* Write one sentence on L, one on H and one on your own chain. Then read on.

:::

## What we found {#sec:tac-one-line}

Do your own work first.

| | L | H |
| --- | ---: | ---: |
| sum of the three shares | 99.9 | 99.3 |
| $2\,rr/mr$ | 1.04 | 0.93 |
| $4\,mm\,rr/mr^2$ | 21 | 25 |
| $\sigma$ | 0.955 | 0.964 |
| $mmmm$, foretold | 79.3 | 83.1 |
| $mmmm$, measured | 78.6 | 82.7 |

*The site decides in both.* The first test is near 1 and the second one is far away.

*How sure is it?* If $rr$ of sample L is 3.9 or 4.9 and not 4.4, the first test gives 0.92 or 1.15. The second one gives 19 or 24. So the exact value of the first test says little, and the gap between the two says all. The shares of H do not even add up to 100, so half a point is a fair guess for the error.

*The coin.* Our program threw 21 units and got 4 times $mm$, 9 times $mr$ and 6 times $rr$. The tests give 1.33 and 1.19. Is this 1? With 19 pieces nobody can say. Then the program built a chain of 2002 units and got 549, 959 and 492. Now the tests give 1.03 and 1.17. Even with 2000 pieces a test can miss by a sixth. A spectrum does better, because it counts the pieces of all chains in the tube at once. Its errors come from the reading of the areas and not from chance.

And your prediction? Of the pieces of five in a chain by the coin, one in sixteen has all groups on one side. In the plastic of the box it is about eight in ten.
