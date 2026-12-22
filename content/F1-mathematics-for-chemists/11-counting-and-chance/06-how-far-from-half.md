---
title: How far from half?
---

**Not yet tested by a person.** We planned this lab on paper and with a small program. Nobody has thrown these coins for the book yet, so every throw that we print here is simulated.

## The question {#sec:cha-lab-question}

@ex:cha-coins says that twenty coins show ten heads, give or take 2.24. This is a claim about *your* coins, on your table. You can test it before dinner. And when you join your throws, does the share of heads come closer to half?

Write your prediction before you start. Of 25 throws, ______ will show exactly ten heads, and the most uneven throw will have ______ heads.

::: lab lab:cha-coins (Twenty-five throws) {kind=home kit=kitchen materials="coin 20 pieces"}

You need 20 coins of one kind, a plastic cup that holds them, a folded towel, squared paper and a pencil. The lab takes about 45 minutes. You can do it without help.

::: safety {}

- **A coin can stick in the throat of a small child.** So do the lab where no child under six years is in the room, and nobody puts a coin into the mouth. If somebody has swallowed a coin, call the emergency number of your country at once. Write the number here before you start: ______
- **The cup:** use plastic and not glass, because the coins can break a glass.
- **Hands:** many people have touched the coins. Wash your hands at the end, and do not eat at the table.
- **Eyes:** safety glasses are not needed here, because nothing can splash or fly.
- **Throw away:** nothing goes into the bin or the sink. Count the coins at the end. All 20 must be there again, because a small child finds the one on the floor. Then they go back to the purse.

:::

@fig:cha-lab-sheet shows your sheet as it may look after ten throws.

::: figure fig:cha-lab-sheet {fig=f1-11-lab-sheet width=1}
The sheet after ten throws, simulated. Right: the coins of one throw. Its eleven heads give a cross above the 11.
:::

1. Draw a line with the numbers from 3 to 17 under it. One box of the paper is one throw.
2. Shake the coins in the cup, and tip them out on the towel. If two coins lie on top of each other, count both as they lie.
3. Count the heads. Write the number into a list, and make a cross in the first free box above it.
4. Do this 25 times. Each throw counts, also one that looks wrong to you.
5. Compute the mean of the 25 numbers and their standard deviation $s$ (@def:sca-standard-deviation).
6. Add up each five throws that follow each other in your list. This gives five throws of 100 coins. In the end add up all 25, and you have one throw of 500 coins.

| | Foretold | Simulated | Yours |
| ------------------------------ | ---------- | ---------- | ---------- |
| Throws with exactly 10 heads | 4.4 | 3 | |
| Throws with 8 to 12 heads | 18 | 18 | |
| Mean of the heads | 10 | 9.8 | |
| Spread of the heads | 2.24 | 2.3 | |
| Heads in five throws of 100 coins | 50 ± 5 | 47, 54, 50, 54, 41 | |
| Heads in one throw of 500 coins | 250 ± 11 | 246 | |
| Share of heads at the end | 50 ± 2.2 % | 49.2 % | |

:::

You have done this before? If your sheet from @lab:ato-random-walk is still there, it holds 20 throws of 20 coins. The place after the last coin is twice the heads minus 20. So half of the place plus 10 gives you the heads.

## Compare {#sec:cha-lab-compare}

Your numbers are not ours. How much may they differ? The mean of 25 throws strays by $2.24/\sqrt{25} = 0.45$. For the other numbers we let a program do the lab 3,000 times. In two labs out of three these things were true, each taken by itself:

- the mean was from 9.6 to 10.4;
- the spread was from 1.9 to 2.5;
- from 16 to 21 of the throws had 8 to 12 heads;
- from 3 to 6 throws had exactly ten.

@fig:cha-lab-results has our simulated lab, and @fig:cha-lab-many has four hundred of them.

::: figure fig:cha-lab-results {fig=f1-11-lab-results width=1}
One lab, simulated with the seed 1. (a) Bars: the expected number of throws. Dots: the throws of this lab. (b) The share of heads when the throws are joined one after the other. The band reaches one $\sigma$ to each side of half.
:::

Look at the dots on the left. The bar at 10 is the highest, but this lab has more throws with 9 heads and with 11. With 25 throws no picture is smooth. The mean and the spread are much safer than the shape.

::: figure fig:cha-lab-many {fig=f1-11-lab-many width=1}
Four hundred labs, simulated. Each dot is one lab. The cross is the exact result, and the red dot is the lab of the table. Two thirds of the means, and two thirds of the spreads, lie within the edges of the shaded box.
:::

In a class each group finds its own dot in @fig:cha-lab-many. Draw all of them on the board. Then join the throws of all groups on one sheet, and see how the hill gets smoother.

**What you see, what is behind it, what the symbols say.** You see crosses that pile up around ten. Behind them are $2^{20}$, about a million, ways for the coins to fall, and 184,756 of them have ten heads. The symbols put this into two numbers, $Np$ and $\sqrt{Np(1-p)}$. Put bromine atoms in the place of the coins, and nothing changes but $p$.

## It did not work? {#sec:cha-lab-trouble}

These are the causes that we expect.

- **The spread is far below 1.9.** Were the coins well shaken? If you slide them out gently, some keep the side that they had, and the throws are no longer independent.
- **The mean is above 11 or below 9.** This happens by chance in about 2 labs of 100. Do it again. If it comes back on the same side, look at how you tip the cup.
- **There is a throw with 3 heads.** This is rare, one throw in about 900. Keep it. A rule that crosses out what is rare makes each spread too small.

## Change one thing {#sec:cha-lab-change}

- Use ten coins. Foretell the spread first. The number strays less, and the share strays more.
- Before the next lab ask a friend to *invent* 25 throws of 20 coins. Compute the mean and the spread of the invented list. Which of the two gives the friend away?
- Look at the list and not at the hill. How long is the longest run of throws with ten heads or more? Most people think that such a run must be short.
