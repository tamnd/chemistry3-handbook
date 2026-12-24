---
title: Arrows of ice
---

Eighteen ways of 256 are good. Can you find them all by hand? And do they turn up as often as they should when you throw the arrows by chance? For both you need no ice.

**Not yet tested by a person.** A program has done the throws and the count.

::: lab lab:lef-arrows-of-ice (Eighteen ways to be ice) {kind=home kit=kitchen materials="paper 1 piece, coin 1 piece"}

You need one sheet of paper, a pencil with an eraser, and one coin.

::: safety {}

- **The coin:** do the lab where no child under six years and no animal is in the room. A small child or a dog puts a coin into the mouth. Use one coin, and put it into your purse when you have finished.
- **The floor:** throw the coin from a hand's width above the table. Pick it up at once when it falls down, so that nobody steps on it.
- **Eyes:** safety glasses are not needed here, because nothing can splash or fly.
- **Throw away:** the sheet goes to the waste paper.
- **Help:** call the emergency number at once when somebody has swallowed a coin, chokes or cannot breathe. Write the number here before you begin: ____________.

:::

*Draw the sheet.* Copy @fig:lef-lab-sheet. Four points stand on a square: 1 and 2 above, 3 and 4 below. Eight lines join them. The lines that leave the sheet come in again at the opposite edge, so each letter stands for *one* line.

| Line | A | B | C | D | E | F | G | H |
| ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
| from | 1 | 2 | 3 | 4 | 1 | 3 | 2 | 4 |
| to | 2 | 1 | 4 | 3 | 3 | 1 | 4 | 2 |

An arrow on A, B, C or D points to the right (R) or to the left (L). An arrow on E, F, G or H points down (D) or up (U).

1. *Guess.* You throw all eight arrows by chance, 100 times. How often will you get a good sheet, with two in and two out at all four points?
2. *Hunt.* Set the arrows with your pencil, so that all four points are good. Write the way down with eight letters, for example RRRR DDDD. Then look for the next one. Give yourself a quarter of an hour.
3. *Test your list.* Is each way in it good? Does one stand there twice? Turn *all* arrows of a good way round: is the new way in your list, too?
4. *Throw.* For each line, A to H, throw the coin. Heads is R or D, and tails is L or U. Look at the four points. As soon as one is bad, the throw is bad, and you can stop looking. Do ten throws.
5. *More throws.* Go on with the printed digits below, each group of eight digits for one throw. An even digit is R or D, an odd digit is L or U. Do two or more rows, or share the rows with a class.
6. *Count.* How many throws were good, and of how many? Compare with $18/256$ and with your guess.

:::

::: figure fig:lef-lab-sheet {fig=p6-09-lab-sheet-of-arrows width=1}
The sheet of the lab. Left: the empty sheet with its eight lines. Right: the way RRRR DDDD as an example. The pale ends show where a line comes in again.
:::

| Row | Five throws of eight arrows |
| ----: | :--------------------------------------------- |
| 1 | 79542205 87915890 62762230 12891614 33614364 |
| 2 | 50306067 20361901 93350128 08197836 16319229 |
| 3 | 00489249 01632980 58991519 57363906 95061337 |
| 4 | 45144180 06867539 16316858 52424002 42192000 |
| 5 | 73649054 27842184 11672869 24997510 48221230 |
| 6 | 32779886 12879481 09968488 81984132 11770709 |
| 7 | 05373599 73099190 66911309 21105978 87015150 |
| 8 | 77926721 53723311 01115107 83513048 30749018 |
| 9 | 60475930 42402560 41057369 57956631 44779977 |
| 10 | 62560512 58033521 57996385 10867358 81704831 |
| 11 | 30501252 18666982 85543569 29292040 47861442 |
| 12 | 87732525 90845092 81725382 63839608 05750567 |
| 13 | 63812915 43782808 53200993 54254601 63770522 |
| 14 | 93896826 06246729 18784459 58030874 13037144 |
| 15 | 43026455 58280231 03047558 11662039 28965358 |
| 16 | 86028547 44686105 36457516 82115670 46164397 |
| 17 | 29034081 99037916 84218842 62347478 58709871 |
| 18 | 16517298 92768719 80479194 82405878 55225557 |
| 19 | 15419440 96714637 46780321 91114074 07221411 |
| 20 | 24543337 98364736 14422099 62771919 66852353 |

Table: One hundred throws, made by a program with the fixed starting number 9. No throw was left out.

## What comes out {#sec:lef-lab-result}

Finish your own hunt before you read on. Here is the full list. The groups are those of @ex:lef-two-by-two.

| Way | A B C D | E F G H |
| ---: | :------------------ | :------------------ |
| 1 | R R R R | D D D D |
| 2 | R R L L | D D D D |
| 3 | L L R R | D D D D |
| 4 | L L L L | D D D D |
| 5 | R R R R | D D U U |
| 6 | R R L L | D D U U |
| 7 | L L R R | D D U U |
| 8 | L L L L | D D U U |
| 9 | L R R L | D U U D |
| 10 | R L L R | U D D U |
| 11 | R R R R | U U D D |
| 12 | R R L L | U U D D |
| 13 | L L R R | U U D D |
| 14 | L L L L | U U D D |
| 15 | R R R R | U U U U |
| 16 | R R L L | U U U U |
| 17 | L L R R | U U U U |
| 18 | L L L L | U U U U |

Table: All 18 good ways, with the arrows of A to D and of E to H. Ways 1 to 4 have no arrow up, and 15 to 18 have no arrow down.

If you have found fewer, look which ones are missing. Most people would begin with rows in which all arrows point the same way. Ways 9 and 10 have none of these rows, and they are easy to miss.

**The throws.** The share of good ways is $18/256 = 7.0$ %. So 100 throws give 7 good ones in the mean, and the wandering is about 2.6 (@law:thr-width). The 100 printed throws have 8 good ones: the last throw of row 3, two in row 4, two in row 9, and one each in rows 15, 18 and 20. With ten throws of your own you will often see none at all, and this is no mistake.

**What the throws teach.** Throwing finds the *share* of the good ways. From the share and the 256 settings you get the number: $0.08\times256 = 20$, and not 18. For four molecules the hunt is better. For a sheet of 100 molecules a good throw would come once in more than $10^{41}$ throws, so throwing is hopeless, and only a clever count helps.
