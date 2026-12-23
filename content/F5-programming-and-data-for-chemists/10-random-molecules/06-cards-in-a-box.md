---
title: Thirty cards
---

A molecule is too small to watch, but a card is not. In this lab thirty cards play the thirty copies. The dice are your own hands and a box.

## A cell in a box {#sec:rnd-lab}

**Not yet tested by a person.** We planned this lab on paper and played it with the program. Nobody has played it with cards for us yet.

**The question.** One throw is one half-life. After how many throws is the *last* card gone? The smooth curve falls below one card after 5 throws.

Write down your guess before you begin: ______ throws.

:::: lab lab:rnd-thirty-cards (Until the last card) {kind=activity kit=kitchen adult=true materials="paper 5 pieces"}

The game is for everybody from eight years on. You need stiff paper, a pencil, a box with a lid such as an empty shoe box, and a table with some free space. An adult needs scissors for a few minutes. Ten games take about half an hour. No substance is needed.

::: safety

- **An adult** cuts the thirty squares and puts the scissors away before the game begins.
- **Small child:** no child under six plays, and none is at the table while the cards lie there. Small pieces of stiff paper go into the mouth quickly.
- **Count the cards:** thirty before the first game, and thirty when you put them away. Look under the table for a missing one at once. A card on the floor is also something to slip on.
- **If something goes wrong:** if somebody has a card in the throat and cannot breathe or speak, call the emergency number of your country at once [@poisoncontrolfirstaid2026]. Press a clean cloth on a cut. Write the number here before you start: ______
- **Throw away:** the cards can be kept for the next game, in a closed box. If you do not want them any more, they go to the waste paper.

:::

**Get ready.**

1. The adult cuts thirty squares of the same size from one sheet of stiff paper, about 3 cm wide. A sheet of paper for letters has room for sixty of them.
2. Draw a cross on one side of each card. Leave the other side empty. Press as lightly as you can, so that both sides feel the same.

**Play.**

3. Put all thirty cards into the box, close it, and shake it well. Hold it low over the table and let the cards fall out.
4. A card that shows its cross is gone. Take it out and lay it aside. Count the cards that are left, and write the number into the table.
5. Put the cards that are left back into the box. Shake, throw and count again.
6. Go on until no card is left. Write down how many throws you needed for the last one.
7. Play ten games. If you are two, one throws and one writes, and after five games you change.

| Game | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | Last card at throw |
| -- | - | - | - | - | - | - | - | - | - | - | - | - | ---- |
| 1 | | | | | | | | | | | | | |
| 2 | | | | | | | | | | | | | |
| 3 | | | | | | | | | | | | | |
| 4 | | | | | | | | | | | | | |
| 5 | | | | | | | | | | | | | |
| 6 | | | | | | | | | | | | | |
| 7 | | | | | | | | | | | | | |
| 8 | | | | | | | | | | | | | |
| 9 | | | | | | | | | | | | | |
| 10 | | | | | | | | | | | | | |

::::

::: figure fig:rnd-lab-cards {fig=f5-10-lab-thirty-cards width=1}
The table after the first throw of a game. The cards with a cross are laid aside. The empty ones go back into the box.
:::

**What you should find.** After the first throw most games have between 12 and 18 cards left, and only about one in seven has 15. So far it is @ex:rnd-fifteen with your own hands.

The last card needs more throws than 5. On average it needs 6.3. Single games run from about 3 to 10 throws, and the mean of your ten games will lie between 5 and 7.5 in nearly all cases. We let the program play ten games with the seed 10. The last card went at throw 6, 7, 6, 6, 4, 7, 9, 6, 3 and 8, and the mean is 6.2.

::: figure fig:rnd-lab-histogram {fig=f5-10-lab-class-histogram width=1}
Forty games of the program, as many as a class can play in one lesson. The bars count the games by the throw at which the last card went. The line is the exact chance, for forty games.
:::

Why 6.3 and not 5.76, the number of @ex:rnd-last-one? Because a card can go only when you throw. A molecule goes in the middle of a half-life, at any moment, and a card has to wait for the end of it. That adds about half a throw.

**It did not work?** If much more or much less than half of the cards go in the first throws of all your games, the cards are not fair. They may be bent, or they slide out of the box in a pile without turning. Press them flat under a book and shake longer. If the crosses come too often in every game, turn all cards round and let the empty side be the one that goes. Does the difference change its sign?

**Change one thing.** Draw a cross on both sides of ten cards. Now you have two kinds of molecules in one box. Before you play: how many cards will be left after the first throw, on average, and does the last one go earlier or later than before? (The ten go at the first throw, and the other twenty play on. So ten are left on average, and the last one goes after 5.7 throws.)

## A thousand cells of your own {#sec:rnd-data-lab}

For this lab you need a computer with Go. If you have none, read it with a pencil. All that you need stands in the text.

::: lab lab:rnd-a-thousand-cells (A thousand cells) {kind=activity materials=none}

The programs are in `examples/F5/cmd/10-cells` and `examples/F5/cmd/10-last`. The seed stands in the first lines of each.

1. *The same.* Run both programs as they are. Compare each number with the page. How many digits agree?
2. *Another.* Choose a seed of your own, and write it down before you run anything. The day of the month will do. Run both programs with it. Write down the mean and the spread after one half-life, and the mean time of the last copy.
3. *Judge.* The mean of a thousand cells scatters by the spread divided by $\sqrt{1000}$. Compute this for both means. By how many of these scatters do your two means differ from the exact values 15 and 57.6 minutes?
4. *More copies.* Set `copies` to 60 in the program `10-last`. The program takes the times 14 and 29 of its list. Which two numbers must you change, so that it still looks at the half and at the last? By how much does the last copy move?
5. *Give it away.* Tell a friend your seed and nothing else. Which of your numbers can the friend now find?

:::

**Compare.** In step 1 all digits agree, also on another computer. In step 3 the scatter is $2.74/\sqrt{1000} = 0.09$ copies for the first mean and $18.3/\sqrt{1000} = 0.58$ minutes for the second. With the seed 10 the two means are 1.1 and 0.9 of these scatters away. In 19 of 20 cases you will be within two. If you are at three, run one more seed before you look for a fault. In step 4 the list counts from 0, so the numbers are 29 and 59. The mean time of the last copy goes from 57.6 to 67.5 minutes. Twice as many copies, and only one half-life more! In step 5 the friend can find all of them, if the program is the same.
