---
title: A Thief or a Pair, with Dice
---

Two games on paper, and both leave the same amount of light. At the end you hold two sheets, and only one kind of number on them tells you which game was played. It is the clock.

**No person has done this lab yet.** A program played it with the list of digits below, and the numbers for comparison are from that game and from the formulas.

::: lab lab:qch-dice-collision-or-pair (The same light twice) {kind=home kit=kitchen adult=true materials="paper 2 pieces, dice 1 piece"}

You need one ordinary die, two sheets with 120 squares as in @fig:jab-dice-sheet, and a pencil. If you have no die, or if a small child is about, use the list of digits instead. We guess that both runs take less than an hour.

::: safety {ghs=none}

No chemical, no heat, no lamp and no sharp tool is used, so there is no pictogram. The danger is a small part.

- **Small children and animals:** a die that is swallowed can stick in the throat. No child under six and no animal is in the room, not even to look on. The die does not go into a mouth.
- **The die:** one ordinary die with six sides, 12 mm or more from face to face, whole and without a battery or a magnet.
- **How to throw:** shake the die in your closed hands and let it drop from a hand's height on a cloth or a folded towel. Nobody throws it at anybody, so you need no safety glasses.
- **Count:** one die before you start, one die after each run, one die in its box at the end. If it falls on the floor, pick it up at once.
- **Adult:** a reader under 14 plays with an adult beside.
- **Afterwards:** wash your hands with soap.
- **Throw away:** nothing. The die goes back into its box, and the sheets go to the waste paper.
- **If something goes wrong:** if somebody has swallowed the die, or perhaps has, or chokes or breathes badly, call the emergency number of your country at once. Do not wait for a sign, and do not make the person vomit [@poisoncontrolfirstaid2026]. Write the number here before you start: ______

:::

**The dye without a partner.** Each square is one excited molecule. You throw for it until it leaves: 1 gives light (L), 2 is heat (H), 3 changes the spin (T). With 4, 5 or 6 it is still excited, and you throw again for the same molecule. You know this game from @lab:jab-fates-with-dice: about 40 of 120 give light, after 2 throws in the mean.

**Your forecast.** In run C the partner is a thief. In run D the partner sits in pairs. Light in C ______, in D ______. Throws for one molecule in C ______, in D ______.

**Run C, a thief.** All 120 molecules can shine. But now 4 is a way out too: a neighbour came by and took the energy. Write N. Only 5 and 6 mean "throw again". Write the number of throws small into the corner of each square. At the end count L, H, T and N, and add up all the throws.

**Run D, pairs in the dark.** Before you begin, cross out each fourth square on the second sheet, 30 in all. These molecules sit in a pair, and you do not throw for them at all. For the other 90 play the old game with 1, 2 and 3. Now 4 means "throw again", for no partner comes by. Count L, H and T, and add up the throws.

**If you use the list,** read the digits from left to right, line by line, as if they were your throws. Run C begins at line 1, and run D at line 7.

| Line | Digits |
| ---: | :------------------------------------------- |
| 1 | 2646221534 6454245465 1656422256 1115536216 |
| 2 | 3621622134 3412556225 6221132634 4135341333 |
| 3 | 6354145431 2626511154 4352342314 6222314531 |
| 4 | 5442446212 5161663456 2354135666 1445363323 |
| 5 | 1323344333 4123511564 2456266245 4331254355 |
| 6 | 1461254225 4155512366 6432164334 3653311453 |
| 7 | 6365224622 5425364521 1324213536 1326653564 |
| 8 | 5151453463 2656166565 3161623244 4662644143 |
| 9 | 4623635254 2242451556 5611511221 1263312245 |
| 10 | 5132223623 1542546153 6616262455 4511333253 |
| 11 | 1264554623 6461314566 5456215335 6166514644 |
| 12 | 4342543512 5616256614 2465616552 6346231225 |

:::

## What came out? {#sec:qch-dice-what-came-out}

| | Run C, expected | Run C, with the list | Run D, expected | Run D, with the list |
| --- | --- | --- | --- | --- |
| light, L | 30 | 27 | 30 | 28 |
| heat, H | 30 | 30 | 30 | 34 |
| spin, T | 30 | 32 | 30 | 28 |
| neighbour, N | 30 | 31 | 30 crossed out | 30 crossed out |
| all throws | 180 | 171 | 180 | 189 |
| molecules that were thrown for | 120 | 120 | 90 | 90 |
| throws for one of them | 1.5 | 1.43 | 2.0 | 2.10 |

Chance makes the counts scatter. Two games of three give between 25 and 35 lights in each run. The throws lie between 170 and 190 in run C, and between 167 and 193 in run D.

Look at the first line. A quarter of the light is gone in both games, and nobody can tell them apart. Look at the last line. In run C each molecule has less time. In run D nothing has changed for a molecule that still plays: it needs 2 throws, just as without a partner. *The light counts who has shone. The clock tells how they lived.*

Two more things are worth a thought. In run C the share of heat has gone down just as the share of light has. The thief took from all. And the list was not the first one that our program made. The first three gave one count each that lay more than one scatter from the expected number, and we wanted a first run without a surprise. Your own game has no such friend, so a surprise is nothing bad.

::: check chk:qch-dice
1. Compute the mean number of throws in runs C and D from the rate constants.
2. In run D you did not throw for 30 molecules. A friend wants the mean number of throws for *all* 120 squares and gets $189/120 = 1.6$. Which mistake is this, if the number shall be a lifetime?
3. How would you play a dye that has both a thief and pairs? What do you expect for the light, with 30 squares crossed out and 4 as a way out?
:::
