---
title: Paper lab, squares that agree
---

**Not yet tested by a person.** An AI agent made the net and the list with a program and let the program play both games. If you do the lab, tell us your counts and how long it took. We think of forty minutes.

This is a game with the logic of a magnet and no magnet in it. Each square of a net is a small moment, and it has two directions: a cross is up, an empty square is down. A square knows only its near neighbours. Can order come from this?

::: lab lab:dom-squares-that-agree (Squares that agree) {kind=activity materials="paper 1 piece" kit=kitchen}
**Guess first.** At the start 28 of the 60 pairs of neighbours agree. After 60 tries with the cold rule there are ______ pairs. With the hot rule there are ______ pairs.

You need paper, a pencil and an eraser. Draw two nets of 6 by 6 squares and copy the crosses of @fig:dom-lab-squares-that-agree into both.

::: figure fig:dom-lab-squares-that-agree {fig=m3-08-lab-squares-that-agree width=1}
The net at the start, with the numbers of its rows and columns. On the right an example: this square has three neighbours, and two of them are not like it.
:::

**The list.** Each number is one try. The first digit is the row, the second the column, the third is the digit of chance. Read along the lines.

| | | | | | | | | | | |
| --: | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- | :-- |
| 1 to 10 | 631 | 149 | 410 | 321 | 468 | 252 | 518 | 143 | 257 | 657 |
| 11 to 20 | 355 | 422 | 518 | 635 | 648 | 524 | 238 | 351 | 568 | 233 |
| 21 to 30 | 135 | 230 | 436 | 366 | 266 | 120 | 224 | 116 | 329 | 422 |
| 31 to 40 | 457 | 441 | 514 | 610 | 161 | 555 | 257 | 629 | 120 | 236 |
| 41 to 50 | 651 | 635 | 330 | 643 | 150 | 522 | 347 | 113 | 527 | 426 |
| 51 to 60 | 119 | 642 | 648 | 617 | 545 | 420 | 217 | 113 | 619 | 515 |

1. *Look at the square.* It has two, three or four neighbours: above, below, left and right. Count those that are not like it.
2. *More than half are not like it.* The square turns: a cross is rubbed out, or an empty square gets a cross.
3. *Exactly half are not like it.* It turns if the digit of chance is 0, 1, 2, 3 or 4.
4. *Less than half are not like it.* In the *cold game* it stays. In the *hot game* it turns all the same if the digit is 0 to 6.
5. Play all 60 tries in the first net with the cold rule. Then play them in the second net with the hot rule.
6. Count the pairs of neighbours that agree in each net: 30 pairs side by side and 30 pairs one above the other.

| | start | after 60 tries, cold | after 60 tries, hot |
| :-- | :-- | :-- | :-- |
| pairs that agree, of 60 | 28 | | |
| squares with a cross, of 36 | 18 | | |
:::

*A check for the first steps.* In the cold game the first try, 631, changes nothing. The next five tries all turn their square. In the hot game the first try turns its square too.

## Compare {#sec:dom-squares-compare}

The program found 46 pairs in the cold game and 30 in the hot one. If you have 44 or 48, one try went another way, and the lesson is the same.

Look at your cold net. The crosses stand together in broad bands, and the empty squares too. Nobody has told a square about the band. It asked its neighbours and no one else. These bands are the domains of @sec:dom-price-of-a-field in the smallest possible size, and each line between them is a wall. A square inside a band is safe. Only squares at a wall can still turn, so late in the game little happens.

The hot net looks like the net at the start. Neighbours still win more often than they lose, but chance undoes their work at once. This is a magnet above its Curie temperature. It is not that the neighbours have stopped to talk. The kicks are stronger.

One game can be luck. So the program played 20 000 games, each with another start and another list. From about 29 pairs at the start the cold rule led to 46 on average, and nine games of ten ended between about 41 and 51. The hot rule led to 32, between about 26 and 39. In 9975 of 10 000 games the cold net had more pairs than the hot one with the same list.

*What the game does not show.* In a real solid each moment has more neighbours, and there are not 36 of them but more than anybody can count. The chance to turn against the neighbours grows smoothly with the temperature and does not know two rules only. And the field outside, which cuts a real crystal into blocks, is missing here. The bands of the game are only young: with many more tries one colour would win the whole net.

*A next step.* Play the list from its end to its start. The program gets 50 and 31.
