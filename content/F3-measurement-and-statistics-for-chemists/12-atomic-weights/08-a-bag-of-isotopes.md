---
title: A bag of isotopes
---

**Not yet tested by a person.** We planned this lab on paper. Nobody has done it yet, and the numbers that we print here are simulated.

## The question

Ten coins lie in a closed paper bag. Some are of a light kind and some of a heavy kind. Can you say how many are heavy, without a look, from one number on a kitchen scale?

This is what a chemist does who reads the shares of two isotopes from an atomic weight. The coins are the atoms, and the mean mass of a coin in the bag is its atomic weight. With atoms nobody can open the bag and count. Here you can.

Write down your guess: my answer will be wrong by ______ coins, because ______.

::: lab lab:awt-bag-of-isotopes (A bag of isotopes) {kind=home kit=kitchen materials="coin 20 pieces, paper-bag 3 pieces"}

You need two people, a kitchen scale with a step of 1 g, and about 30 minutes.

::: safety

Read this first. The coins and the battery of the scale are the dangers here, and small children are in danger more than you.

- **The coins:** a coin can stick in the throat of a small child. So do the lab where no child under six years is in the room, and nobody puts a coin into the mouth. Count the coins before and after the lab. All 20 must be there again, because a small child finds the one on the floor.
- **The scale:** use one that runs on a battery. Small scales often have a button battery, and one that sticks in the throat of a child does severe damage within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab the scale goes where no small child can reach it.
- **The bags:** take paper, and no plastic bag, because a small child can pull a plastic bag over the head.
- **Hands:** many people have touched the coins. Do not eat at the table, and wash your hands at the end.
- **Eyes:** safety glasses are not needed here, because nothing can splash or fly.
- **Throw away:** the coins go back into the purse, and the bags go to the waste paper.
- **If something goes wrong:** when somebody chokes or has swallowed a coin or a battery, call the emergency number of your country at once. Do not make the person vomit. Write it here before you start: ______

:::

**On the table.** Ten coins of a light kind and ten of a heavy kind, for example the smallest and the largest coin of a purse whose masses differ by at least 1 g. Three small paper bags with the letters A, B and C.

**The isotopes.** Lay ten coins of the light kind on the scale and write down the display. Then do it with ten of the heavy kind. A tenth of each display is the mass of one coin, $m_1$ and $m_2$. @fig:awt-lab-two-coins shows our simulated run.

::: figure fig:awt-lab-two-coins {fig=f3-12-lab-two-coins width=1}
Three displays are all that you get. The numbers are simulated for a light coin of 2.30 g and a heavy one of 3.92 g.
:::

**The bags.**

1. The first person lays an empty bag on the scale and sets the display to zero.
2. This person counts 10 coins into the bag, some of each kind, and writes the number of heavy ones on a slip of paper that nobody else sees. The bag is closed.
3. The second person weighs the bag, divides by 10, and computes the number of heavy coins with @eq:awt-share. Say it aloud, with an uncertainty.
4. Now open the bag and count. Put all the coins back into two heaps.
5. Do the same with bags B and C, with other numbers. Take turns.

:::

## What you see, what the crowd does, what the symbols say

**You see:** one display, 29 g, and nothing of what is in the bag.

**The crowd:** ten coins, and each of them pulls the mean to its side. Change one light coin for a heavy one, and the mean moves by a tenth of the way from $m_1$ to $m_2$.

**The symbols:** let $N_\text{h}$ be the number of heavy coins. The share is $x = N_\text{h}/10$, so @eq:awt-share says
$$ N_\text{h} = 10\,\frac{\overline{m} - m_1}{m_2 - m_1}. $$ {#eq:awt-lab-count}

## The analysis

How good can the answer be? The scale rounds to 1 g, so each display has the uncertainty $1/\sqrt{12} = 0.29$ g. There are ten coins on the pan each time, so $m_1$, $m_2$ and $\overline{m}$ all have a tenth of this, 0.029 g.

In @eq:awt-lab-count the light mass counts with the part $1 - x$, and the heavy one with the part $x$, for these are their votes in the mean. The three displays were rounded separately, so the parts add as squares:
$$ u(N_\text{h}) = \frac{10}{m_2 - m_1}\sqrt{u(\overline{m})^2 + (1-x)^2\,u(m_1)^2 + x^2\,u(m_2)^2}. $$ {#eq:awt-lab-uncertainty}
With our coins this is 0.2 coins, for each of the three bags. So the nearest whole number is nearly always right. With two kinds that are only a little more than 1 g apart, you will be one coin off in about one bag of nine.

@fig:awt-lab-share-from-mean is a drawing of @eq:awt-lab-count, and you can use it in place of a calculator. Make one for your own coins.

::: figure fig:awt-lab-share-from-mean {fig=f3-12-lab-share-from-mean width=0.85}
From the mean mass to the number of heavy coins, for the simulated coins. The short bars at the dots show one standard uncertainty.
:::

| | Simulated A | Simulated B | Simulated C | Your A | Your B | Your C |
| ------------ | --- | --- | --- | --- | --- | --- |
| Display, g | 29 | 34 | 25 | | | |
| Mean mass, g | 2.9 | 3.4 | 2.5 | | | |
| Heavy coins, computed | 3.8 | 6.9 | 1.3 | | | |
| Heavy coins, counted | 4 | 7 | 1 | | | |

1. **The atomic weight.** Suppose your three bags are all the material on Earth that has this "element". What would the table print for it, one value with a ± or an interval? Write down the entry.
2. **The next bag.** A fourth bag comes from somewhere else. What does your entry promise about it?
3. **The advantage over atoms.** You knew that $N_\text{h}$ is a whole number, and this helped you. A chemist with $10^{20}$ atoms does not have this help. What does he have in its place?

## It did not work?

These are the causes that we expect, because nobody has sent us a result yet.

- **The answer is off by one in each bag, always to the same side.** One of the two coin masses is off. Weigh the ten of each kind again.
- **The answer is off by many.** The bag was not set to zero, or there are not 10 coins in it.
- **It falls between two whole numbers.** The two kinds are too close in mass, or the coins of one kind are not alike. Some countries have changed the metal of a coin and kept its face. Sort by the year on the coin, and weigh again.
- **The display shows nothing for a few coins.** Many scales do not notice a load of one or two grams. Lay all ten on the pan at the same time.

## Change one thing

- Take two kinds whose masses differ by only half a gram. Foretell $u(N_\text{h})$ with @eq:awt-lab-uncertainty before you weigh. Why do chemists find it hard to get shares from an atomic weight when the isotopes are near neighbours?
- Put three kinds of coins into the bag. Can one weighing still tell you the shares? How many answers fit?
- On paper: a bag holds 1000 coins, and the two kinds are still weighed ten at a time. Which of the three terms in @eq:awt-lab-uncertainty becomes smaller, and which do not? Is a larger bag worth the work?
