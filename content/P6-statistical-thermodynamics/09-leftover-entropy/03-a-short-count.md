---
title: A short count
---

We want $W$, the number of ways for a crystal of $N$ molecules that keep both rules. In 1935 Linus Pauling published a count that fits on a postcard [@pauling1935]. P2 gave it in five lines (@der:why-residual). Here you take it apart.

## Sixteen and six {#sec:lef-sixteen}

Begin with the first rule. Each hydrogen atom has two places on its line, near one end or near the other. Look at one oxygen atom. Each of its four lines has its hydrogen atom near or far. That makes $2^4 = 16$ settings.

::: example ex:lef-six-of-sixteen (Six good settings of sixteen)
Sort the 16 settings by the number of hydrogen atoms that are near.

| Near | 0 | 1 | 2 | 3 | 4 |
| ------------------ | ---: | ---: | ---: | ---: | ---: |
| Settings | 1 | 4 | 6 | 4 | 1 |
| Kind of particle | $\ce{O^2-}$ | $\ce{OH-}$ | $\ce{H2O}$ | $\ce{H3O+}$ | $\ce{H4O^2+}$ |

Only the middle column keeps the second rule. Its share is $6/16 = 3/8$.

*Look back.* These are the numbers of heads when you throw four coins. A quarter of the throws gives one head, a quarter gives three, and three of eight give two.
:::

::: figure fig:lef-sixteen {fig=p6-09-sixteen-and-six width=1}
All 16 settings of the four lines round one oxygen atom. The six in frames have two hydrogen atoms near.
:::

## Four choices, and three of eight survive {#sec:lef-three-of-eight}

::: law law:lef-pauling (Pauling's count) {lean="none: an estimate, which takes the molecules as if they did not know of each other"}
A crystal of $N$ water molecules, each with four neighbours, has about
$$ W \approx 2^{2N}\left(\frac{6}{16}\right)^N = \left(\frac{3}{2}\right)^N $$ {#eq:lef-pauling}
ways that keep the two rules. For one mole the leftover entropy is
$$ S_0 = R\ln\tfrac32 = \qty{3.37}{J/(K mol)}. $$
:::

::: figure fig:lef-step-by-step {fig=p6-09-short-count-step-by-step width=1}
The short count in three steps. Two lines belong to each molecule, and each line has two places: four settings for each molecule. Of these, six of sixteen pass at each oxygen atom.
:::

Follow the steps in @fig:lef-step-by-step. A molecule has four lines, but it shares each of them with a neighbour. So a crystal of $N$ molecules has $2N$ lines, and by the first rule alone it has $2^{2N}$ settings, *four for each molecule*. Now comes the second rule. At one oxygen atom three of eight settings are good. If the atoms did not know of each other, the share of good settings in the whole crystal would be $3/8$ to the power $N$. And $4\times\tfrac38 = \tfrac32$.

The ways of a crystal *multiply*. One and a half ways for each molecule sounds little. For a snow crystal of $10^{18}$ molecules, which weighs 0.03 mg, it means a number with $1.8\times10^{17}$ digits.

::: figure fig:lef-gap-meets-count {fig=p6-09-gap-meets-count width=1}
The leftover entropy from three sides, in J/(K mol): the gap of our two accounts, the measurement of 1974 with its doubt, and counts with $w$ ways for each molecule. The number of 1974 is from [@feistel2006].
:::

@fig:lef-gap-meets-count puts the count beside the gap. Is this a test? Yes. The gap came from heaters, gauges and light. The count came from four lines and a pencil, and it knows no temperature. The two have nothing in common but the crystal.

## Where the count cheats {#sec:lef-cheat}

The word "if" stood in the argument: *if the atoms did not know of each other*. They do know. Watch it on a small piece.

::: example ex:lef-row (Two molecules, and then a third one between them)
*A row that grows.* The first molecule has 6 ways. The next one shares one line with it, and this line is already set. If its hydrogen atom is near, the new molecule needs one more on three free lines, which is 3 ways. If it is far, it needs two on three lines, which is 3 again. So each new molecule brings a factor of 3, whatever the others did. Here the count needs no "if".

*A ring that closes.* Now put in a molecule with *two* lines that are already set by its neighbours. It has two free lines.

| The two set lines | Free lines need | Ways |
| ------------------------------- | -------------- | ---: |
| both near | none near | 1 |
| one near, one far | one near | 2 |
| both far | both near | 1 |

If the four cases come equally often, the mean is $(1+2+2+1)/4 = \tfrac32$. This is Pauling's number.

*Look back.* In a ring the four cases do *not* come equally often. The two neighbours are joined to each other by the rest of the ring, and each knows a little of what the other one did.
:::

::: figure fig:lef-cheats {fig=p6-09-where-the-count-cheats width=1}
A new molecule meets lines that are already set. Left: one set line, and always three ways. Right: two set lines, and one or two ways. Only here the count takes a mean.
:::

So the fault of the short count sits in the *rings*. On a net without rings it would be exact. In ice the smallest ring has six molecules, and the news gets weaker from molecule to molecule on its way round. That is why the count is so good for ice. On a flat square net the rings have only four molecules, and there you should expect a larger fault.

How large? We cannot say from here. An estimate does not tell how wrong it is. For this one must count without an "if".

::: check chk:lef-three-lines
Take a flat net with *three* lines at each point (@fig:lef-check-three). On each line sits one mark, near one of its ends. A point is good when one or two marks are near it.

1. How many settings do three lines have, and how many of them are good?
2. How many lines are there for each point?
3. What does the short count give for each point?
:::

::: figure fig:lef-check-three {fig=p6-09-check-count-with-three-lines width=0.8}
For @chk:lef-three-lines. A piece of a net with three lines at each point.
:::
