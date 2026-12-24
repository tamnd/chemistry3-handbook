---
title: Random Molecules
---

::: figure fig:rnd-opening {fig=f5-10-opening-twenty-cells width=1}
Twenty cells, one in each row. Each had 30 copies of a molecule, and one half-life has gone by. A filled dot is a copy that is left. The number behind the row counts them. Computed with the program of @sec:rnd-many-cells.
:::

A cell writes a short message on a molecule, reads it a few times and lets it fall apart. Then it writes the next one. Of such a message there are often only a few copies. In the bacterium *E. coli* a team counted the messages of 137 genes. The averages lay between one copy in twenty cells and five copies in each cell [@taniguchi2010].

Take a cell that is a little richer. It has 30 copies of a message, the cell has just stopped writing it, and its half-life is 10 minutes. This cell is invented, but its numbers are not strange. In yeast the message of one gene was found with 4 or 5 finished copies in a cell and a half-life of about 13 minutes [@trcek2018].

You wait ten minutes and count. The law of decay says that half of the copies are gone, so 15 are left. Now look at @fig:rnd-opening. It has twenty such cells. The first has 15. The second has 16, the third 10, the fourth 19. How often is it 15, as the law says? In three rows of twenty.

Is the law wrong, then? No. But it does not say what you may have read in it.

::: figure fig:rnd-three-views {fig=f5-10-three-views-thirty width=1}
A cell in three views. A person sees a cell. In it are 30 copies, and each of them is whole or gone. The curve of the law runs smoothly, and the count comes down on stairs.
:::

A computer can play this game as often as you like. For that it needs chance, and a computer is the last machine where you would look for chance: it does what the program says, every time the same. In this chapter you see how a rule of one line makes numbers that look like luck. With these numbers you follow 30 molecules in two ways, you learn how far you may trust an answer that rests on luck, and at the end a molecule finds the law of Boltzmann by stumbling up and down between two levels. Each step is done first with a pencil. You need no computer to follow it, because every output stands on the page.

## Goals

After this chapter you can:

- make a row of numbers from a rule, and say what is chance in them and what is not;
- follow 30 copies of a molecule in short steps, and also from one event to the next;
- say how far a count may lie from the smooth law before you should wonder;
- give an answer from random trials together with its scatter, and say how many trials a better answer needs;
- let a random walk find how two levels are shared, without a formula for the shares.

## Are you ready?

1. A substance has a half-life of 10 minutes. How much of it is left after 30 minutes?
2. The rate constant of a first-order decay is $k = \qty{0.0693}{min^{-1}}$. What is its half-life?
3. You throw 30 coins. How many heads do you expect, and about how far from it will you usually be?
4. What is the rest when you divide 38 by 16?

Here are the answers. In question 1 it is one eighth, because three half-lives have gone by (@def:fas-half-life). In question 2 it is $\ln 2/k = \qty{10.0}{min}$ (@der:fas-first-order). In question 3 you expect 15, and the spread is $\sqrt{30 \times 0.5 \times 0.5} = 2.7$ (@der:cha-spread). In question 4 it is 6, because $38 = 2 \times 16 + 6$. If the third answer is new to you, that is fine. You will find it again with thirty molecules in place of coins.

## Predict

Somebody throws a coin 30 times and writes down heads and tails. How likely is it that at least five equal sides follow one another somewhere in the row? Choose one: about 5 percent, about 20 percent, about 60 percent. Write your guess down. You will meet the answer in @sec:rnd-three-rows.
