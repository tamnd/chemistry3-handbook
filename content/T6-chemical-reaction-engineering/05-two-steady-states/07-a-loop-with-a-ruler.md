---
title: Two labs with a ruler and a table
---

**Not yet tested by a person.** The answers of both labs were computed. If you do one of them, tell us how far your pencil was from the numbers.

In the first lab you walk along the whole loop with a ruler. In the second one you are the clock of a tank.

::: lab lab:hys-line-on-film (Up with the feed and down again) {kind=activity materials=none}

You need squared paper, a ruler and a pencil. The tank is the one of the chapter, with a rise of 120 K.

**The S.** Draw the temperature to the right, from 260 to 440 K, and the heat upwards, from 0 to 120 K. Make it as large as the sheet. Put in the points of the table of @sec:hys-heat-made, and join them with a smooth curve.

**The line.** The heat removed starts at the bottom at $T_0$ and reaches the top, 120 K, at $T_0 + 120$. So you do not draw it. You lay the edge of the ruler along these two points (@fig:hys-lab-film-over-s).

**Guess first.** The tank starts cold. At which feed will it jump up? I say ______ K. Then the feed gets colder again. At which feed will the tank fall back? I say ______ K.

**The way up.** Begin with $T_0 = 265$ K. Read the crossing at which the tank stands, and write it down. Move the ruler to the right by 5 K, and read again. The tank stays on *its* crossing as long as this crossing exists. When it is gone, go to the next one. Stop at $T_0 = 320$ K.

**The way down.** Now move the ruler back in steps of 5 K. Again the tank stays on its crossing as long as it can. Stop at 265 K.

**The loop.** Take a second sheet. Draw the feed to the right and the temperature of the tank upwards. Put in both rows of numbers, and put an arrow on each of the two roads.
:::

::: figure fig:hys-lab-film-over-s {fig=t6-05-lab-film-over-s width=1}
The ruler of the first lab at a feed of 300 K. A strip of clear film with a line on it does the same.
:::

## What the ruler should say {#sec:hys-ruler-find}

Cover this part until you have both roads. The rows give the temperature of the tank on the way up and on the way down, in kelvin.

<!-- chb:allow H003 one table: the temperature of the tank on the two roads -->
| feed in K | 265 | 270 | 275 | 280 | 285 | 290 | 295 | 300 | 305 | 310 | 315 | 320 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| up | 265 | 270 | 275 | 280 | 285 | 290 | 296 | 301 | 308 | 316 | 434 | 440 |
| down | 265 | 270 | 387 | 395 | 402 | 408 | 413 | 419 | 424 | 429 | 434 | 440 |

A pencil is off by 3 or 4 K, and near the edges by 10. That is good work.

*It did not jump?* Then your ruler followed the middle crossing. Look at the arrows of @fig:hys-push-to-the-right: nothing holds the tank there.

*Both roads are the same?* Then you looked for "the" crossing at each step, and forgot where the tank had been. That is the whole subject of this chapter.

**One step more.** Lay the ruler so that it *touches* the S at the bottom bend. It starts at 312 K. Then let it touch at the top bend. It starts at 272 K. You have found both edges without a sum.

::: lab lab:hys-a-start-in-steps (Five starts, thirty steps) {kind=activity materials=none}

You need squared paper and a pencil. A calculator helps.

**The rule.** One step is 20 seconds. In each step two things happen to the tank.

1. *Read the share.* Look up which share $p$ of its A reacts at the temperature that the tank has now.
2. *The feed.* A fifth of the tank is replaced by feed with 300 K and $X = 0$. The new temperature is $0.8\,T + 60$, and the new conversion is $0.8\,X$.
3. *The reaction.* The share $p$ of the A that is there reacts. So $X$ grows by $p\,(1 - X)$, and $T$ grows by 120 K times the same number.

<!-- chb:allow H003 one series: the share that reacts in one step -->
| $T$ in K | 300 | 310 | 320 | 330 | 340 | 350 | 360 | 370 | 380 | 390 | 400 | 420 | 440 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| $p$ | 0.00 | 0.01 | 0.02 | 0.04 | 0.08 | 0.17 | 0.30 | 0.47 | 0.64 | 0.77 | 0.86 | 0.95 | 0.98 |

**Guess first.** Here are five starts. Which of them end cold?

| start | $T$ in K | $X$ |
| :-- | --: | --: |
| P | 330 | 0 |
| Q | 340 | 0 |
| R | 350 | 0.80 |
| S | 345 | 0.30 |
| U | 400 | 1.00 |

**By hand.** Do four steps for the start Q. Read $p$ between two columns when you need it.

**With the table.** Now go to the table "Five roads" below. A computer has done thirty steps for all five. Draw the map, with $T$ from 300 to 440 K to the right and $X$ from 0 to 1 upwards. Draw the five roads into it, each with its own mark. Put in the slanted line from (300, 0) to (420, 1).

**Your own start.** Choose a start with $X = 0$ and a temperature between 330 and 345 K. Follow it for as many steps as you need to see where it goes.
:::

## Five roads {#sec:hys-steps-find}

The four steps for Q give 342 K and 0.08, then 344 and 0.15, then 347 and 0.22, then 351 and 0.29. If your last one lies between 348 and 354 K, your reading was good.

<!-- chb:allow H003 one table: five roads of the model, step by step -->
| step | P | | Q | | R | | S | | U | |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| 0 | 330 | 0.00 | 340 | 0.00 | 350 | 0.80 | 345 | 0.30 | 400 | 1.00 |
| 1 | 328 | 0.04 | 342 | 0.08 | 347 | 0.70 | 347 | 0.33 | 401 | 0.97 |
| 2 | 326 | 0.06 | 344 | 0.15 | 345 | 0.62 | 349 | 0.36 | 404 | 0.97 |
| 3 | 324 | 0.07 | 347 | 0.22 | 343 | 0.56 | 353 | 0.40 | 407 | 0.97 |
| 4 | 322 | 0.08 | 351 | 0.29 | 342 | 0.50 | 359 | 0.46 | 409 | 0.98 |
| 5 | 319 | 0.08 | 357 | 0.36 | 340 | 0.46 | 368 | 0.55 | 411 | 0.98 |
| 6 | 317 | 0.08 | 367 | 0.47 | 338 | 0.42 | 385 | 0.69 | 413 | 0.98 |
| 8 | 313 | 0.07 | 409 | 0.85 | 334 | 0.35 | 418 | 0.97 | 415 | 0.99 |
| 10 | 310 | 0.05 | 423 | 0.99 | 329 | 0.28 | 420 | 0.99 | 416 | 0.99 |
| 15 | 305 | 0.03 | 420 | 0.99 | 316 | 0.14 | 419 | 0.99 | 418 | 0.99 |
| 20 | 303 | 0.02 | 419 | 0.99 | 308 | 0.07 | 419 | 0.99 | 418 | 0.99 |
| 30 | 302 | 0.01 | 419 | 0.99 | 302 | 0.02 | 419 | 0.99 | 419 | 0.99 |

::: figure fig:hys-lab-table-of-steps {fig=t6-05-lab-table-of-steps width=1}
Three of the five roads as the table gives them. The rings are the starts, and each square is one step.
:::

P and R end cold, and Q, S and U end hot. The surprise is R. It is warmer than Q at the start, and yet it goes out. It holds little A, and the A that comes in comes cold (@fig:hys-lab-table-of-steps).

*Your own start.* Up to 337 K it ends cold, from 338 K on it ends hot. If yours was close to the border, it stayed near the middle state for many steps before it chose a side.

## Change the pump {#sec:hys-labs-change}

Take the first lab again, but the flow is twice as fast. The S moves to the right, and its new points are 4, 10, 22, 40, 62, 83, 98, 107 and 113 K at 320, 330, 340 and so on up to 400 K. Between which feeds does this tank have two states that last? The computer says from 282 to 320 K.
