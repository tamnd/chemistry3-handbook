---
title: Why Each Step Is Weaker
---

2.795, 2.24, 1.73, 1.19, 0.75, 0.03. It goes down and down. Is the sixth place at the nickel a bad place? Do the ammonia molecules push one another away? Before you look for a force, count.

## Seats and guests {#sec:stb-seats}

A round table has six chairs, all alike. The first guest may sit where he likes: six ways to come in. The last guest finds one chair: one way.

Going away is the other way round. When one guest is there, only this one can leave. When six sit there, any of the six can.

::: figure fig:stb-seats {fig=i2-10-seats-and-guests width=1}
Six equal chairs. For the first guest there are six ways to come and one to go. For the sixth there is one way to come, and there are six to go. Nobody has to dislike the last chair.
:::

An equilibrium is a balance of coming and going. So the first step is favoured by $6/1$ and the last by $1/6$, and that is a factor of 36 between places that are exactly the same.

::: derivation der:stb-seats-and-guests (The fall that comes from counting) {lean="none: a count of ways, with the ratio as its result"}
A metal has $N$ equal places. Each place holds a ligand equally well, whatever stands on the others.

*Coming.* An ion with $n - 1$ ligands has $N - n + 1$ free places. The rate of coming is proportional to this number.

*Going.* An ion with $n$ ligands has $n$ that can leave. The rate of going is proportional to $n$.

*Balance.* In equilibrium both are equal, so

$$K_n = k\,\frac{N - n + 1}{n}$$

where $k$ is the constant of one single place, the same for all.

*Two steps after each other.* $k$ falls out:

$$\frac{K_{n+1}}{K_n} = \frac{(N-n)\,n}{(n+1)(N-n+1)}$$

For six places this is $\dfrac{(6-n)\,n}{(n+1)(7-n)}$.

*What was assumed.* All places are alike, and a ligand does not feel its neighbours. The formula says what happens if there is *no* chemistry between the ligands.
:::

::: example ex:stb-drop-by-counting (How much of the fall is counting?)
*The question.* How large is each fall by the formula, and how large was it measured?

*By counting.* From step 1 to step 2: $(5 \times 1)/(2 \times 6) = 0.417$, and $\log 0.417 = -0.38$. The five falls are 0.38, 0.27, 0.25, 0.27 and 0.38.

*Measured.* $2.795 - 2.24 = 0.555$, then 0.51, 0.54, 0.44 and 0.72 [@bjerrum1945].

*Together.* Counting gives 1.56 powers of ten from the first to the last. The table has 2.77. So 56 percent of the fall is counting.

*Test another way.* From the first step to the last the formula gives $6/1 : 1/6 = 36$, and $\log 36 = 1.56$.
:::

::: figure fig:stb-drop {fig=i2-10-drop-by-counting width=1}
The five falls of nickel with ammonia. The dark part of each bar is what counting gives. The light part on top is left for chemistry.
:::

What is in the rest? It is 0.17 to 0.34 powers of ten for each step, one or two kJ/mol. That is little. It says that a nickel ion with five ammonia pulls the sixth a bit less than the bare one pulled the first. Each donor has pushed some electrons towards the metal, and a metal with more electrons round it asks for fewer. This is the usual reading, and it is a sensible one. The table does not show it. The table shows a rest.

Jannik Bjerrum made this same comparison in 1931, for copper with *four* places: counted 0.43, 0.35 and 0.43, found 0.64, 0.63 and 0.74 [@bjerrum1931]. The rest is of the same size there.

## A game with chips {#sec:stb-game}

If you do not trust a formula about guests, play it. In @sec:stb-chips-question you find a game with a sheet of paper, two dice and some paper chips. Six metals have six fields each. The dice say which field gets a chip or loses one, and nobody makes a difference between the fields or between the metals.

::: figure fig:stb-lay-the-chips {fig=i2-10-lay-the-chips width=1}
Six metals with six fields each, in the middle of a game. The two dice show 4 and 2, so the field 2 of metal 4 changes: it was empty, and now it gets a chip.
:::

After a while about half of the 36 fields are taken. So each metal should have three? Look at a computed run.

::: figure fig:stb-chips-result {fig=i2-10-chips-result width=1}
A computed game, repeated 1000 times with a computer's dice. The bars show how many of 100 metals carry 0 to 6 chips. The dots are the count of ways. Only 31 of 100 have exactly three.
:::

Nobody pushed, nobody was choosy, and still more than two thirds of the metals do not have the mean number. Chance by itself spreads them out. Keep this picture for the next section, because it is half of the answer to the question at the start of the chapter.

::: check chk:stb-four-seats
Copper(II) holds four ammonia molecules firmly. Take four equal places (@fig:stb-check-seats).

1. How many ways to come and to go are there for each of the four steps?
2. Compute the falls of $\log K$ by counting.
3. The four numbers for copper are 4.31, 3.67, 3.04 and 2.30. Is counting the whole story here?
4. The *fifth* is $-0.46$. Which one of the assumptions of @der:stb-seats-and-guests breaks here?
:::

::: figure fig:stb-check-seats {fig=i2-10-check-how-many-seats width=1}
For @chk:stb-four-seats. Four chairs, to be filled one by one.
:::

## A metal that breaks the pattern {#sec:stb-zinc}

Now zinc(II) with ammonia, from the same table [@bjerrum1945]:

| $n$ | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| $\log K_n$ | 2.37 | 2.44 | 2.50 | 2.15 |

It goes *up*. The third ammonia is held better than the first. No count of equal places can do that, because by mere counting each step must be weaker than the one before.

So something changes on the way, and the formula has told us so by failing. That is the best use of a simple formula: *it does not have to be right, it has to show where to look.* What could it be? Zinc in water has six water molecules. In solutions with much ammonia Bjerrum counts four ammonia round it, in a tetrahedron. Somewhere between the two the ion must go from six neighbours to four, and then more than one water molecule goes free for one ammonia that comes. You know from @sec:hsb-cold-bond what free water does for a constant.

This is a guess. It explains why the numbers go up. At which step the shape changes, four constants cannot tell. @exr:stb-zinc-climbs asks you for an experiment that could.
