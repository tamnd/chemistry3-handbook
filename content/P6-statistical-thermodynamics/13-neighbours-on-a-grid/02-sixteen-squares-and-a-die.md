---
title: Sixteen squares and a die
---

Now give each square four neighbours. Then a turned square has more to lose, and a long story begins. We start with sixteen squares.

## Four neighbours and no edge {#sec:nei-four-neighbours}

Lay 16 squares in four rows of four. Each has a neighbour above, below, left and right. For a square at the edge we join the edges, as we did with the ice of Chapter 9: the right neighbour of the last square in a row is the first square of the same row. Now all squares are alike. Each has four neighbours, and the grid has $16\times4/2 = 32$ pairs.

::: figure fig:nei-sixteen {fig=p6-13-marks-on-sixteen-squares width=1}
A grid of 16 squares. The four neighbours of one inner square and of one corner square are marked. The corner square has two of its neighbours at the opposite edges.
:::

What does it cost to turn one square? Count its neighbours that agree with it. After the turn they differ from it, and the others agree. Each pair that changes from equal to unequal costs $2\varepsilon_\mathrm{n}$. So there are five cases only.

::: figure fig:nei-cost-of-turn {fig=p6-13-cost-of-one-turn width=1}
The square in the middle is turned. With 4, 3, 2, 1 or 0 neighbours that agree, this costs 8, 4, 0, $-4$ or $-8\,\varepsilon_\mathrm{n}$. A minus sign means that energy is given to the store.
:::

## 65,536 ways {#sec:nei-all-ways}

The grid has $2^{16} = 65{,}536$ ways. A program can go through all of them, write down each energy, and count. No approximation is needed. The two grids of one colour have the lowest energy, $-32\,\varepsilon_\mathrm{n}$. One wrong square costs 8, and there are 16 squares in 2 colours: 32 ways at $-24$. In the middle, at the energy 0, there are 20,524 ways.

::: figure fig:nei-ways-energy {fig=p6-13-ways-against-energy width=1}
The number of ways of the grid of 16 squares for each energy, counted in full. The scale of the ways goes up in powers of ten.
:::

Here the two sides of this volume meet again. The factor is on the side of the few ways with low energy, and the number of ways is on the side of the middle. What you see in a sample is the product.

::: figure fig:nei-product {fig=p6-13-factor-times-ways width=1}
The share of each energy, which is the number of ways times the Boltzmann factor, divided by the sum. At a low temperature the grid of one colour has most of it. At a high temperature the middle wins.
:::

We need one number that says how much a grid agrees. Add all marks, leave out the sign, and divide by the number of squares. This is the mean mark. It is 1 when all squares agree. For a large grid it is about 0 when the colours are mixed.

::: example ex:nei-sixteen (Sixteen squares at three temperatures)
The full count gives, for each square:

| $kT/\varepsilon_\mathrm{n}$ | energy in $\varepsilon_\mathrm{n}$ | mean mark | all 16 agree |
| ---: | ---: | ---: | ---: |
| 2.0 | $-1.755$ | 0.919 | 66 % |
| 2.5 | $-1.379$ | 0.765 | 34 % |
| 3.0 | $-1.017$ | 0.601 | 15 % |

*Look back.* From 2.0 to 3.0 the agreement gets smaller, step by step. Sixteen squares have no sharp change either. And the mean mark never gets to zero in a grid as small as this one: with 16 coins, too, only one throw in five has exactly 8 heads.
:::

## A die is a thermometer {#sec:nei-die}

A grid of 100 squares has $2^{100}$ ways, and no program goes through them. F5 has shown a way out (@sec:rnd-metropolis). Do not count all ways. *Walk* from way to way, by a rule that visits each way as often as its share says.

::: definition def:nei-die (The rule for one square)
Go to a square, and look what its turn would cost. If the turn costs nothing or gives energy away, do it. If it costs $\Delta E$, do it with the chance $\mathrm{e}^{-\Delta E/(kT)}$, and else leave the square as it is. Then go to the next square.
:::

On our grid only two costs are above zero: 4 and 8. That is so few that a die can take the place of the computer.

::: example ex:nei-one-die (Which temperature has a die?)
Do a turn that costs $4\varepsilon_\mathrm{n}$ only if you throw a six. This has the chance 1/6. The rule asks for
$$ \mathrm{e}^{-4\varepsilon_\mathrm{n}/(kT)} = \frac16, \qquad\text{so}\qquad kT = \frac{4\varepsilon_\mathrm{n}}{\ln6} = \qty{2.232}{}\,\varepsilon_\mathrm{n}. $$

*And a cost of 8?* The rule asks for $\mathrm{e}^{-8\varepsilon_\mathrm{n}/(kT)} = \left(\tfrac16\right)^2 = \tfrac1{36}$. That is two sixes in two throws. So one die is right for both.

*Look back.* A die with more sides is a colder thermometer: 8 sides give 1.924. A coin gives 5.771.
:::

::: figure fig:nei-die-thermometer {fig=p6-13-die-as-thermometer width=1}
Left: what the die says for each cost. Right: the temperature that belongs to a coin and to dice with 4, 6, 8, 12 and 20 sides.
:::

Now you can play the grid, with paper and a die, in the lab of this chapter (@lab:nei-sixteen-squares-and-a-die). At the temperature of the die the full count gives an energy of $-1.594\,\varepsilon_\mathrm{n}$ for each square, a mean mark of 0.856, and all sixteen agree in 50.8 % of the time.

::: figure fig:nei-play {fig=p6-13-play-the-grid width=1 interactive=p6-13-play-the-grid}
Sixteen squares played by a program at three temperatures, after 0, 1, 2, 5, 10 and 20 rounds. A round goes once through all squares. In the moving figure you choose the temperature and the round.
:::

How long must you play? The first rounds remember how you laid the squares. Later rounds do not. Then the mean over many rounds comes near the full count, but slowly, because one round looks much like the round before.

::: figure fig:nei-game-count {fig=p6-13-your-game-against-the-count width=1}
The mean mark after 5, 10, 100, 1000 and 10,000 rounds, for ten games of the program at the temperature of the die. The line is the full count.
:::

::: check chk:nei-which-step
@fig:nei-check-step shows a grid with joined edges. Four squares have a letter.

1. What does the turn of each of the four cost?
2. For which of them do you need the die?
:::

::: figure fig:nei-check-step {fig=p6-13-check-which-step width=0.8}
For @chk:nei-which-step. The edges are joined. The letters stand on the four squares that may turn.
:::
