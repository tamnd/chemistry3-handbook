---
title: A ring that grows
---

Six atoms were no trouble. Ten need a pocket calculator. For a hundred you want a trick, and there is one that needs a compass and a ruler only.

## A circle for every ring {#sec:rtb-circle}

Look at the rule once more. The height of a level above $\alpha$ is $2\beta$ times a cosine, and a cosine is the height of a point that walks around a circle. So draw a circle with the radius $2|\beta|$ and its centre at the height $\alpha$. Put a polygon with $N$ corners into it, *standing on one corner*. The heights of the corners are the levels (@fig:rtb-circle). You met the trick in Q1 (@fig:huc-turn-the-polygon). There the polygons were molecules, and here they do not stop growing.

::: figure fig:rtb-circle {fig=m2-07-circle-gives-levels width=1}
Ten corners give ten levels. Two corners at the same height give a pair.
:::

::: example ex:rtb-ring-of-ten (The levels of a ring of ten)
The corners stand 36° apart. From the bottom corner the angles are 0°, 36°, 72°, 108°, 144° and 180°, and twice the cosine gives
$$ 2\text{, }\quad \qty{1.618}{}\text{, }\quad \qty{0.618}{}\text{, }\quad -\qty{0.618}{}\text{, }\quad -\qty{1.618}{}\text{, }\quad -2 $$
times $\beta$, above or below $\alpha$. The first and the last come once and the other four twice. This makes $1 + 2\cdot 4 + 1 = 10$ levels.

*Check.* Their sum must be zero. For each positive number the same negative one is there.
:::

Now let the polygon grow. With 20 corners it is hard to tell from the circle, and with 100 you see a circle and nothing else. What do the heights do? They stay between the lowest and the highest point of the circle, for a corner cannot leave it. And they do not spread evenly. At the bottom and at the top the circle runs nearly level, so there many corners have nearly the same height. At the sides it runs straight up, and the corners stand far apart in height. Keep this in mind. It comes back in @sec:rtb-on-its-side with a name.

## The lines that no level crosses {#sec:rtb-fixed-lines}

A real wire does not bite its own tail. It has two ends. Does this matter?

::: figure fig:rtb-ring-or-chain {fig=m2-07-ring-or-open-chain width=1}
Twenty atoms as a ring and as an open chain. The single levels stand at other places, but the two limits are the same.
:::

The rule for the open chain is also in Q1 (@eq:huc-chain): $E_j = \alpha + 2\beta\cos\frac{j\pi}{N+1}$. The atoms at the ends have only one neighbour, so the chain never gets all the way to $\alpha + 2\beta$. For twenty atoms the lowest level is at $\alpha + 1.978\,\beta$. The pairs of the ring are gone, because in a chain with ends a wave runs to the end and comes back, and left and right are one and the same.

So the chain has no pairs and does not touch the limits, and the ring has pairs and touches them. With twenty atoms you can see the difference, and with ten million nobody can. *From here on we take the ring when it is easier to count, and the chain when it is easier to draw.*

::: figure fig:rtb-become {fig=m2-07-levels-become-a-band width=1 interactive=levels-become-a-band}
Open chains with 2 to 40 atoms. The dark levels hold electrons, if each atom brings one. In the moving picture you add the atoms one by one, and it counts the levels.
:::

Take out your prediction. A chain with ten atoms reaches from $\alpha + 1.919\,\beta$ to $\alpha - 1.919\,\beta$, and the distance is $3.84\,|\beta|$. A chain with a hundred atoms has $4.00\,|\beta|$. So the answer is "a little larger", and with each further atom the "little" gets smaller. The chain is ten times longer, and the ladder is 4 percent taller. All the new levels had to go *between* the old limits.

Is this only a story about two letters? In 2017 a group in Delft built such chains [@girovsky2017]. They did it with a needle, on a sheet of copper that has a cover of chlorine atoms, one atom thick. Where one chlorine atom is missing there is a place for an electron. The needle sets such places in a row, one by one, and then measures the lowest level of the row. One place has its level about 3.4 eV above the zero of the experiment. (An electronvolt, eV, is a handy unit for a single electron. One eV for each particle is 96.485 kJ for a mole of them.) In rows with the closest spacing the level sinks as the row grows, and from eight places on it stays at 3.10 eV. With twice the distance to the next place it stays at 3.35 eV, and three places are enough. The level sinks, and then it stops, as in @fig:rtb-become. You will use these numbers in the problems.

::: check chk:rtb-longer-chain
::: figure fig:rtb-check-longer {fig=m2-07-check-longer-chain width=1}
Three chains with the same $\alpha$.
:::

1. Which two of the three have the same link between neighbours?
2. Which of these two is longer?
3. Column c has as many levels as column a. What is different in the chain?
4. The chain of column a gets 800 atoms in place of 8. By how much does the distance between its ends grow, about 6 percent, about twice, or about a hundred times?
:::

## When is it long enough? {#sec:rtb-settles}

One more question. What does an atom gain when it joins the ring? Let each atom bring one electron, fill the levels from below, add up, and divide by the number of atoms.

::: example ex:rtb-energy-settles (The gain of one atom)
*Two atoms.* Both electrons sit at $\alpha + \beta$. The gain is $2\beta$ for two atoms, so $1.000\,\beta$ for each.

*Six atoms.* Two electrons at $\alpha + 2\beta$ and four at $\alpha + \beta$ make $8\beta$. This is $1.333\,\beta$ for each atom.

*Ten atoms.* $2 \cdot 2 + 4 \cdot 1.618 + 4 \cdot 0.618 = 12.94$, so $1.294\,\beta$ for each atom.

*No end.* The corners fill the lower half of the circle evenly. The mean of the cosine over this half is $2/\pi$, so each electron gains $2\beta \cdot 2/\pi$. This is $\frac{4}{\pi}\beta = 1.273\,\beta$.

*Back.* The endless chain is worse than the ring of six and better than two atoms. Benzene is a lucky number, and an endless chain has no luck. It gets the mean.
:::

::: figure fig:rtb-settles {fig=m2-07-energy-for-each-atom width=1}
The gain of each atom in rings with an even number of atoms, with one electron from each atom.
:::

@fig:rtb-settles has two rows of points. Rings with 6, 10, 14 atoms come from above, and rings with 4, 8, 12 atoms from below. It is Hückel's rule from Q1, and here you can watch it die out. The ring of 14 is within one percent of the endless chain, and so is the ring of 20. From then on the last atom does not notice whether the chain has twenty atoms or 10²⁰.

This is good news for you. *The properties of a large piece of matter settle after some tens of atoms.* You never have to do the sum for a whole grain.
