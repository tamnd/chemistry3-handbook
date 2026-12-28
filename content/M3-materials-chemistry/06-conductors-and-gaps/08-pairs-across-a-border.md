---
title: Pairs across a border
---

**Not yet tested by a person.** The numbers under "Compare" come from a program that played the game.

**A lab on paper.** You need a sheet with squares, a pencil and ten minutes for each game.

## The question {#sec:jnc-pairs-question}

Electrons and electron holes cross the border of a junction and vanish in pairs. What stops them? And is the empty zone thinner or thicker when there are more foreign atoms? A guess first: with four times as many foreign atoms the zone is ______ times as wide.

::: lab lab:jnc-cards-across-a-border (Pairs across a border) {kind=activity}

::: figure fig:jnc-lab-pairs {fig=m3-06-lab-pairs width=1}
The two boards at the start. Each column is one layer of the crystal. In the first game a layer has one foreign atom, in the second it has four.
:::

**The board.** Draw a thick upright line in the middle of the sheet. This is the border. To the left of it mark ten columns, and to the right ten more. A column is a layer of the crystal.

- *Game one, few foreign atoms.* Write one minus sign in each column on the left. It is the free electron of one donor. Write one small ring in each column on the right. It is the electron hole of one acceptor.
- *Game two, many foreign atoms.* Write four minus signs in each of five columns on the left, and four rings in each of five on the right.

**One try.** The electron and the electron hole that are nearest to the border want to meet. Their chance is in this table. It gets smaller, because each pair that is gone leaves one charge more on both sides, and the step grows.

| Pair number | Chance in game one / % | Chance in game two / % |
| ---: | ---: | ---: |
| 1 | 92 | 98 |
| 2 | 72 | 92 |
| 3 | 47 | 83 |
| 4 | 26 | 72 |
| 5 | 12 | 59 |
| 6 | 5 | 47 |
| 7 | 2 | 36 |
| 8 | 0 | 26 |
| 9 | | 18 |
| 10 | | 12 |
| 11 | | 8 |
| 12 | | 5 |
| 13 | | 3 |
| 14 | | 2 |
| 15 | | 1 |

1. Read the next number from the list below. If it is *smaller* than the chance, the pair is gone. Cross out the minus sign and the ring. Write a plus where the electron was and a minus in a square where the electron hole was.
2. If it is not smaller, nothing happens. The next try is for the same pair.
3. The game ends when ten tries in a row have failed.

**The list.** Read it from left to right. Begin at the start for each game.

79 32 94 45 88 94 83 67 03 59

99 31 83 06 20 14 47 60 31 48

69 13 73 31 01 93 27 52 35 23

98 49 20 97 09 17 79 79 56 16

**Your work.**

1. Play both games, and count the pairs that are gone.
2. How many layers are empty on each side? In game two divide the pairs by four.
3. Add up all charges on the sheet, the ions and the carriers that are left. What do you find?
4. Compare the two widths with your guess.
:::

## Compare {#sec:jnc-pairs-compare}

With the printed list, game one ends after 24 tries with 5 pairs gone. Game two ends after 35 tries with 10 pairs gone. So the zone is 5 layers wide on each side in game one, and $10/4 = 2.5$ layers in game two. *More* pairs are gone, and the zone is *thinner*.

Four times as many foreign atoms, half the width. This is the root in @eq:jnc-width. A program played each game 20,000 times with other numbers. On average the zone had 5.0 layers in game one and 2.5 in game two. Your own list may give one or two pairs more or less.

The sum of all charges is zero, at the start, at the end and at each moment. Each pair takes one plus and one minus away from the carriers and leaves one of each on the ions. Only the *place* of the charges has changed.

**Where the chances come from.** The ions make a field, and the field grows with the number $k$ of pairs that are gone. The way through the zone grows with $k$ as well, by $k/N$ layers when a layer has $N$ foreign atoms. The step is field times way, so it goes as $k^2/N$. The chance to climb it is $\mathrm{e}^{-k^2/12N}$. The 12 is chosen, so that the game ends before your patience does.

**What this lab leaves out.** In the crystal the small stream goes back down the step all the time, and the balance is between two streams. Here the crossing simply gets rarer. The layers of the game are not layers of atoms: in silicon with $10^{17}$ foreign atoms the zone is 270 cells wide. And real carriers leave a soft edge and no straight line.
