---
title: A Hundred Atoms on Paper
---

You have read that a hundred atoms fade on a curve that none of them knows. Now make one happen under your own pencil. It takes some paper and a little patience.

**No person has done this lab yet.** A program played it with the digits below, and the numbers for comparison are from this game and from the formula.

::: lab lab:clk-a-hundred-atoms (A hundred atoms on paper) {kind=home kit=kitchen adult=true materials="paper 2 pieces, dice 5 pieces"}

You need a sheet with a hundred numbered circles, a pencil and up to five dice. The list of digits does the same work as the dice. We guess that ten rounds take less than an hour.

::: safety {ghs=none}

No radioactive material, no chemical, no heat and no sharp tool is used, so there is no pictogram. The danger is a small part.

- **Small children and animals:** a die that is swallowed can stick in the throat. No child under six and no animal is in the room, not even to look on. A die does not go into a mouth. If you live with somebody who puts things into the mouth, use the printed digits.
- **The dice:** at most five ordinary dice with six sides, each 12 mm or more from face to face, whole and without a battery or a magnet. No beans, beads, sweets or coins take their place.
- **How to throw:** shake the dice in your closed hands and let them drop from a hand's height on a cloth or a folded towel. Nobody throws them at anybody, so you need no safety glasses.
- **Count:** write down how many dice you take out of the box, and count them again when they go back. A die that falls on the floor is picked up at once.
- **Adult:** a reader under 14 plays with an adult beside.
- **Afterwards:** wash your hands with soap.
- **Throw away:** nothing. The dice go back into their box, and the sheets go to the waste paper.
- **If something goes wrong:** if somebody has swallowed a die, or perhaps has, or chokes or breathes badly, call the emergency number of your country at once. Do not wait for a sign, and do not make the person vomit [@poisoncontrolfirstaid2026]. Write the number here before you start: ______

:::

::: figure fig:clk-sheet-of-atoms {fig=p10-03-sheet-of-atoms width=1}
The sheet of the lab: a hundred circles, and a line for what is left after each round. Draw it, or copy the page.
:::

**Your forecast.** After four rounds ______ circles will be open, and after ten rounds ______. The last circle will be crossed out in round ______.

**One round.** Each circle that is still open gets *one* throw.

1. Begin at the open circle with the smallest number. Throw the dice and lay them in a row, as they fell, from left to right.
2. The first die is for the first open circle, the second one for the next, and so on.
3. A 1 means that this atom has decayed. Cross out its circle. All other numbers mean "still there".
4. Go on until each open circle has had its throw. Count the open ones, and write the number into the line.

**Ten rounds.** Then draw the number of open circles against the round, as dots, and a smooth line through $100\times(5/6)^n$.

**If you use the list,** read the digits from left to right, line by line, as if they were your throws. A round goes on where the last one stopped. Ten rounds used 521 digits in our game.

| Line | Digits |
| ---: | :------------------------------------------- |
| 1 | 4532644544 1631454513 3556661626 5513265512 |
| 2 | 4315264134 2344223426 2256532142 6346325544 |
| 3 | 1216425352 1444663664 5525166541 1362245464 |
| 4 | 5651245636 4442315353 1131411522 4513514333 |
| 5 | 1614353242 6431524141 5332311246 3262662312 |
| 6 | 2213541215 1431124225 2634463224 5561216456 |
| 7 | 4612363231 6221221543 4426535335 3443661543 |
| 8 | 1565133464 4414655444 6414351526 4254562431 |
| 9 | 3235436661 3545115423 3321546561 4414632566 |
| 10 | 3343134564 1636153235 6463162223 2211333542 |
| 11 | 2432545555 1545461625 2224653455 4466221513 |
| 12 | 3214521631 5316543315 1445455451 3614523323 |
| 13 | 4612433424 3111455562 4121146135 1214332642 |
| 14 | 6155163451 2211533134 3231255325 6343246631 |

:::

## What came out? {#sec:clk-what-came-out}

| Round | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :----------------------- | ----: | ----: | ----: | ----: | ----: | ----: | ----: | ----: | ----: | ----: | ----: |
| $100\times(5/6)^n$ | 100 | 83 | 69 | 58 | 48 | 40 | 33 | 28 | 23 | 19 | 16 |
| With the list | 100 | 88 | 69 | 56 | 50 | 43 | 37 | 32 | 25 | 21 | 15 |
| Ten games, the smallest | 100 | 79 | 66 | 51 | 44 | 37 | 29 | 22 | 19 | 15 | 10 |
| Ten games, the largest | 100 | 88 | 76 | 64 | 58 | 49 | 47 | 37 | 31 | 26 | 23 |
| Ten games, the mean | 100 | 83.0 | 69.6 | 58.0 | 49.7 | 41.0 | 34.7 | 29.6 | 25.0 | 20.3 | 17.1 |

: The formula, the game with the printed digits, and ten more games of a program with a fixed seed. The files are in `data/P10/chain-model`.

Your own game will not hit the line of the formula, and it need not. A single game scatters by about five circles in the middle rounds, so two games of three lie between 44 and 53 after round 4. A game that hits all eleven numbers would be suspicious. The mean of ten games is much nearer, and it scatters about three times less, since the root of ten is 3.2.

Look at your sheet as well. Are the crosses in a corner, or in a row? Chance makes lumps and gaps, and an eye likes to see a plan in them. There is none.

Then try to catch the age. Take the circles that lived through nine rounds, and see how many of them went in the tenth. In our game it was 6 of 21, where a sixth would be 3.5. One such count says little. If you put the last rounds of many games together, you come to a sixth again. *The old ones are in no more danger than the young ones.*

::: check chk:clk-hundred
1. A friend throws one die for each circle until a 1 comes, and only then goes to the next circle. In the end he writes down how many throws each circle has had. Can he draw the same curve?
2. After round 6 your sheet has 41 open circles, and the formula says 33. Is something wrong with the dice?
3. What would you change in the rules to get a nuclide with a longer half-life?
:::
