---
title: The cards of a town
---

**Not yet tested by a person.** The answers were computed with a program that tried all towns. If you do this lab, tell us how long it took and where you got lost.

You found out in the last lab how to use one stream well. Now you are the office that plans a whole town. You need paper, a pencil and scissors.

::: lab lab:twn-cards-of-a-town (Build a town, then close a door) {kind=activity materials=none}

**Before you start.** This game is for people of six years and more. A child cuts beside an adult. Count the cards before and after the game, so that none stays on the floor for somebody smaller.

**Guess first.** Is the town that wastes the least also the town that stands most firmly, when one of its firms closes? Write down yes or no.

**Make the cards.** Cut twelve cards and write one line of the table on each. All numbers are invented, and a unit is only a unit.

| Card | It gives | It takes |
| --- | --- | --- |
| acid plant | 6 steam, 4 warm water | |
| ammonia plant | 5 ammonia, 6 carbon dioxide | |
| power station | 8 steam, 6 warm water, 2 gypsum | |
| urea works | | 3 ammonia, 4 carbon dioxide, 3 steam |
| nitric acid works | 2 steam | 2 ammonia |
| drinks works | | 1 carbon dioxide, 1 steam |
| paper mill | 2 warm water | 5 steam, 3 straw |
| board works | | 2 gypsum, 2 steam |
| greenhouses | | 3 warm water, 1 carbon dioxide |
| houses | | 5 warm water |
| fish farm | 1 sludge | 2 warm water |
| farm | 3 straw | 1 sludge |

**First round.** Choose six cards. Add up for each thing what the town gives and what it takes. If it gives more than it takes, the rest is *thrown away*. If it takes more, the rest is *bought* from outside. Each unit of either kind is one bad point. @fig:twn-lab-cards has an example with three cards. Change cards until you have as few points as you can. You have ten minutes.

**Second round.** Write down what your town buys. Then close one firm and take its card away. The town may buy as much as before from outside, and no more, because the contracts are made for a year. A firm that does not get all that it needs stops as well, and what it gave is gone too. If something is enough only for some, choose so that as many as possible go on. Count the firms that stop. Put all cards back and close the next firm, until each of the six was closed once.

**Third round.** Build a town in which *no* closing stops anybody else. How many points does it have?
:::

::: figure fig:twn-lab-cards {fig=t4-13-lab-cards-of-a-town width=1}
Three of the twelve cards, and how a town of these three is counted.
:::

## What you should find {#sec:twn-cards-found}

Cover this part until you have your two towns.

*First round.* There are 924 ways to choose six cards of twelve. The middle one has 19 points, and the worst one has 39. If you came below 6, you did well. The best is 2 points, and two towns reach it:

- acid plant, paper mill, drinks works, houses, fish farm, farm. It throws nothing away and buys 1 carbon dioxide and 1 warm water.
- power station, paper mill, board works, houses, fish farm, farm. It buys nothing and throws 1 steam and 1 warm water away.

*Second round.* Now close the plant with the steam in one of these towns. All five others stop. The best town falls like a row of dominoes.

*All towns.* The program closed each firm of each town. This table has the best score among all towns in which one closing stops at most so many others:

| One closing stops at most | Best score |
| --- | --- |
| 5 others | 2 |
| 4 others | 3 |
| 3 others | 6 |
| 2 others | 7 |
| 1 other | 15 |
| nobody | 23 |

So the answer to the guess is no. In this game the last points of thrift are paid for with firmness. A town that nobody can topple has 23 points, for example acid plant, power station, drinks works, paper mill, greenhouses and fish farm. It has two givers of steam, and it throws 18 units away in a quiet year. This is the reserve of @sec:twn-ropes, in points.

Look at the step from 2 to 1 as well. There the price doubles. A planner would stop somewhere in the middle, and where is not a question of chemistry.

## It did not work? {#sec:twn-cards-trouble}

- *You never come below ten points.* Begin with one giver of steam and give it takers until the steam is used up. Then do the same with the warm water. The straw closes the circle: fish farm, farm, paper mill, fish farm.
- *Nobody stops when you close the steam plant.* You let the town buy more steam than before. The contracts are for a year.
- *All stop when you close the drinks works.* A taker is no giver. Nobody needs it, and only its steam is left over.

## Change one thing {#sec:twn-cards-change}

Take all twelve cards. The town then has 7 points, and all of them are thrown away. Which closing hurts most, and how many others stop? And who, of all twelve, could close without anybody noticing?
