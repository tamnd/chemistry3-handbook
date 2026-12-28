---
title: Problems
---

A unit of polypropylene, C~3~H~6~, has 42.08 g/mol. The pieces of three are $mm$, $mr$ and $rr$, and $mr$ always counts $rm$ too. Shares are given as parts of 1 or in percent. Our tests are $2\,rr/mr$ for the site and $4\,mm\,rr/mr^2$ for the end of the chain.

## First steps

::: exercise exr:tac-name-the-pattern {level=1 kind=context views=true}
::: figure fig:tac-problem-four {fig=m1-11-problem-four-chains width=1}
Four chains of eleven units, seen from the edge.
:::

1. Name the pattern of A, B, C and D.
2. Draw chain D as a flat zigzag with wedges and dashes.
3. Somebody sits on the other side of the table and looks at chain B. What does this person draw?
4. Is this the same chain?
:::

::: exercise exr:tac-letters-of-a-chain {level=1 kind=data}
Take the chains of @fig:tac-problem-four again.

1. Write the ten letters below each chain.
2. Count $mm$, $mr$ and $rr$ in B and in D. How many pieces of three has a chain of eleven units?
3. Read B from the other end. Do the three counts change?
:::

::: exercise exr:tac-five-in-a-row {level=1 kind=computation}
1. A coin builds a chain. What is the chance that five neighbours have the pattern $rrrr$?
2. And $mmrr$ or $rrmm$?
3. How many units in a row must stand on one side before you may say: "By a coin this happens less than once in a thousand"?
4. A site takes the right side 9 times in 10. Which share of the pieces of five is $mmmm$? Guess first.
:::

::: exercise exr:tac-which-monomers {level=1 kind=context}
Each unit of a chain has a CH~2~ group and next to it a carbon atom with two groups X and Y. Which of these six can have a tacticity?

| | X | Y |
| --- | --- | --- |
| 1 | H | H |
| 2 | H | CH~3~ |
| 3 | CH~3~ | CH~3~ |
| 4 | H | Cl |
| 5 | Cl | Cl |
| 6 | CH~3~ | COOCH~3~ |

Say for each one in a few words why. (Two of these plastics you met in Chapters 1 and 9.)
:::

## With pencil and ruler

::: exercise exr:tac-three-areas {level=2 kind=data views=true}
::: figure fig:tac-problem-spectrum {fig=m1-11-problem-read-a-spectrum width=1}
The methyl lines of a polypropylene that we made up. The numbers are the areas, in any unit.
:::

1. Turn the three areas into shares.
2. Who decides?
3. Find $\sigma$, and foretell $mmmm$.
4. How many units in 1000 stand on the wrong side?
5. Would you make a box for hot soup from it?
:::

::: exercise exr:tac-errors-in-a-chain {level=2 kind=data}
**Judge.** One of these two chains was made by a site and the other one by the end of the chain.

::: figure fig:tac-problem-errors {fig=m1-11-problem-errors-in-a-chain width=1}
Two chains of ten units with errors.
:::

1. Which is which? Say it from the picture.
2. Write the letters, count the pieces of three, and make both tests for both chains.
3. What do the tests say? Whom do you believe, the picture or the tests?
:::

::: exercise exr:tac-melting-and-errors {level=2 kind=data}
Five samples from two papers [@xu2019; @wang2023], with the share of $mmmm$ in percent and the melting point in °C:

| sample | catalyst | $mmmm$ | melts at |
| --- | --- | ---: | ---: |
| iPP-1 | one kind of site | 98.98 | 152.0 |
| iPP-2 | one kind of site | 97.10 | 163.0 |
| iPP-3 | solid | 93.64 | 162.7 |
| PP-1 | solid | 87.3 | 165.0 |
| PP-2 | solid | 93.0 | 166.8 |

1. Order them by their errors. Order them by their melting points. Compare.
2. Suppose the site decides. For small errors $mmmm$ is about $1 - 5(1-\sigma)$. How many wrong units in 1000 has iPP-1? And PP-1?
3. Somebody says: "So errors do not matter for the melting." What do you answer? Use @fig:tac-melting.
4. Which two measurements would you ask for next?
:::

::: exercise exr:tac-one-place-by-lot {level=2 kind=derivation}
Look at @fig:tac-two-places. The chain swings from side to side, so the units come from the left place and from the right place in turn.

1. Say in your own words why a half turn gives isotactic chains and a mirror gives syndiotactic ones.
2. Now build a third catalyst. The left place has a wall and never makes an error. The right place has no wall and takes each face by lot. Draw a chain of twelve units.
3. Find $mm$, $mr$ and $rr$ for a long chain. (Look at a piece with its middle from the right place, and then at one with its middle from the left place.)
4. Make both tests. What do you learn?
:::

::: exercise exr:tac-chains-per-metal {level=2 kind=computation}
**Count the chains.** The numbers here are made up. At the end there are 2000 kg of polypropylene for each mole of metal. The mean molar mass (number) is 100 kg/mol.

1. How many moles of chains are there for one mole of metal?
2. What does this tell you about a metal atom?
3. How many units has one metal atom put in?
4. Suppose only half of the metal atoms work. What changes?
5. In a living polymerization with one chain for each metal atom, what would the molar mass be?
:::

## An evening's work

::: exercise exr:tac-prove-the-coin {level=3 kind=derivation}
Each unit takes the side of the unit before it with the share $P$.

1. Show @eq:tac-end, and show that the test of the end gives 1 for each $P$ between 0 and 1.
2. What does the test of the *site* give for such a chain? For which $P$ is it 1?
3. How long is the mean run of units on one side?
4. A sample has $mm = 0.870$. What would $rr$ be if the end decided? Compare with @ex:tac-test.
:::

::: exercise exr:tac-prove-the-site {level=3 kind=derivation}
Write $x$ for $\sigma(1-\sigma)$.

1. What is the largest value of $x$, and for which $\sigma$?
2. Show that the test of the *end* gives $(1 - 3x)/x$ for a chain whose site decides.
3. Show that this is never below 1. When is it 1?
4. Show that $mmmm = 1 - 5x + 5x^2$. (Start with $\sigma^5 + (1-\sigma)^5$ and use $\sigma + (1 - \sigma) = 1$ again and again.)
5. A site has the rule "in turn" and errs with the share $1 - \sigma$. Which of the three shares change places? What is the test now?
:::

::: exercise exr:tac-two-sites {level=3 kind=data}
A solid catalyst has two kinds of sites. Both are made up.

1. One kind makes chains with a mean molar mass (number) of 20,000 g/mol, the other one with 200,000 g/mol. Each by itself has the dispersity 2. Each makes half of the mass. Find the dispersity of the mixture.
2. Another catalyst: nine tenths of the units come from sites with $\sigma = 0.99$ and one tenth from sites that throw a coin. Find $mm$, $mr$ and $rr$ of the mixture.
3. Make the test of the site. Does it see the mixture?
4. Take $\sigma$ from $mm$ and foretell $mmmm$. What does the mixture have in truth?
5. Use the formula for $mmmm$ of the problem before this one to show: a mixture always has *more* $mmmm$ than foretold.
:::

::: exercise exr:tac-which-copolymer {level=3 kind=context}
You are to choose a plastic for a water pipe. It should be tougher than a polypropylene cap and may melt a little lower. You may put in units of ethene, one for each twenty units of propene.

1. Four plans: the ethene units by lot along each chain; all of them in one block at the end; in a separate chain of polyethylene that is mixed in; no ethene, but more errors in the pattern. What does each one do to the crystals?
2. Which one would you try first?
3. Natta names a limit for units by lot, above which the plastic is no longer crystalline. What do you think happens there? Look at the brown squares in @fig:tac-check-crystal.
4. Which question about your pipe can none of these thoughts answer?
:::

::: exercise exr:tac-patterns-and-atoms {level=3 kind=estimation}
The Earth has a mass of about $6 \times 10^{24}$ kg, and one kilogram of rock and iron has about 40 mol of atoms.

1. How many atoms has the Earth, roughly?
2. How long must a chain be so that it has more patterns than the Earth has atoms?
3. You want one molecule of each pattern of a chain with 100 units. How heavy is the heap?
4. A chain has 1000 units. Are there two equal chains in a kilogram of atactic polypropylene? And in a kilogram with 45 errors in 1000?
:::

::: exercise exr:tac-two-lectures {level=3 kind=context}
In December 1963 Ziegler and Natta gave their Nobel lectures in Stockholm. Both are free to read [@zieglerlecture1963; @nattalecture1963].

1. Look in both for the winter of 1953 and 1954. Who tried propene, and with what result?
2. How does each of them call the catalyst?
3. What does each of them count as his own work, and what as the work of the other?
4. Which persons are named who did not get the prize?
5. Write five lines for a newspaper: who found polypropylene? Each line must have a source.
:::
