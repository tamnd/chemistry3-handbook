---
title: Chains with a die
---

A metal that makes chains does not plan them. It only decides again and again: one more, or stop. A die can do this, too. So you can make a mixture like the one of a plant at a table, and weigh it by counting squares.

::: lab lab:mtl-chains-with-a-die (How much comes from chance alone?) {kind=activity kit=kitchen materials="dice 1 piece, paper 2 pieces"}

**Not yet tested by a person.** We played it with a small program. The time is a guess: 30 minutes for each rule.

You need a die, two sheets of squared paper and a pencil. If you have no die, use the row of numbers at the end of this box. It was made by a computer.

::: safety

- **A small child in the room:** a die can block the airway of a child. No child under six years and no animal is in the room, and nobody takes the die into the mouth. Count it before you begin and when you stop: one.
- **Throw away:** the paper goes into the waste paper.
- **If something goes wrong:** if a child has swallowed a die or cannot breathe, call the emergency number at once. Write it here before you start: ______
- Everything here is paper. No chemical is needed.

:::

::: figure fig:mtl-lab-dice-chains {fig=t4-12-lab-dice-chains width=1}
The rule of the first round and three chains. With 1 to 5 the chain gets one more square, and with 6 it stops. A chain that stops at the first throw has one square.
:::

**Guess first.** You will make 40 chains. How many squares has the longest one? My guess: ______. Which part of all squares is in chains of 5 to 11 squares? My guess: ______ percent.

**First round.**

1. Draw one square. Throw the die. With 1, 2, 3, 4 or 5 draw one more square beside it, and throw again. With 6 the chain is finished. Write its length beside it.
2. Make 40 chains in this way, one below the other. This takes about 240 throws.
3. Fill in the table. The third column is the weight: the squares of all chains in the row together.

| Length | How many chains | Their squares | Percent of all squares |
| :----- | :-------------- | :------------ | :--------------------- |
| 1 | | | |
| 2 to 4 | | | |
| 5 to 11 | | | |
| 12 or more | | | |

**Second round.** Now the metal is worse. The chain grows only with 1, 2, 3 or 4, and stops with 5 or 6. Make 40 chains again, and a second table.

**The numbers in place of a die.** Read them from left to right, and start again at the beginning for the second round.

66113 21655 42521 52141 15616 32612 44535 22151 11444 14311

22434 55254 31412 56133 35215 32156 31413 16316 24236 64626

23342 35346 32631 21563 11635 54533 61654 54642 24123 26626

41465 35331 41215 34322 41365 14125 21635 41235 26163 33226

65445 22323 66126 46155 33513 23311 41416 41366 62561 26512

:::

## What you should find {#sec:mtl-dice-find}

Cover this part until you have your two tables.

In the first round the chance to grow is $\alpha = 5/6$, in the second it is $4/6$. @eq:mtl-chain-share gives the shares, and the right column shows what our row of numbers gave.

| Length | Formula, 5/6 | Our row | Formula, 4/6 | Our row |
| :----- | --: | --: | --: | --: |
| 1 | 3 % | 3 % | 11 % | 8 % |
| 2 to 4 | 17 % | 17 % | 43 % | 39 % |
| 5 to 11 | 42 % | 37 % | 41 % | 40 % |
| 12 or more | 38 % | 43 % | 5 % | 13 % |

*Count and weight.* Did you see how many chains have only one square? They are 8 of our 40, and they hold 3 percent of the squares. Few long chains hold most of the mass. One of ours had 39 squares, nearly a sixth of everything.

*Your numbers will differ,* and this is right. Forty chains are few. In 90 of 100 games the last row of the first round lies somewhere between 16 and 56 percent. A plant makes more chains in a second than there are grains of sand on a beach, and there the formula is exact.

*The middle hardly moves.* The rule changed, the long chains nearly vanished, the short ones doubled, and the row 5 to 11 stayed near 40 percent. This is what makes petrol so stubborn.

## It did not work? {#sec:mtl-dice-trouble}

- *You have no chains of one square.* Then you threw before you drew the first square, or you did not count a chain that stops at once.
- *Your first round has only about 130 squares.* You stopped with 5, too.
- *Your percent do not add up to 100.* Divide by all squares, not by the 40 chains.

## Change one thing {#sec:mtl-dice-change}

Let the chain remember its length: up to three squares it stops with 5 or 6, and after that only with 6. Does @eq:mtl-chain-share still hold? What would a chemist have to find on the metal to believe in such a rule?
