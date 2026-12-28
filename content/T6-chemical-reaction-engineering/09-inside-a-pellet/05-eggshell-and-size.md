---
title: Eggshells and small beads
---

A buyer of catalyst pays for all of it and gets work from the skin. Two ways out come to mind at once. Make the bead smaller, so that it is all skin. Or leave out what is not skin.

## How small is small enough? {#sec:pel-small-enough}

::: figure fig:pel-size-slide {fig=t6-09-size-slide width=1 interactive=pel-size-slide}
The share of our bead that works, against its width. Left of the mark at 0.06 mm, more than 95 percent of it work. On screen you can change the size and the speed.
:::

Read @fig:pel-size-slide from the right to the left. At first each halving pays nearly twice. From 0.2 mm on it pays less and less, and below 0.06 mm there is nothing left to win. So there is no best size with the most work. There is a size below which *smaller is of no use*.

Where is it? Ask for 95 percent. In the formula of the sphere this needs $\varphi = 0.30$. Then $L$ is 0.30 reaches, and the width is six times that, 1.8 reaches. For our bead this is 57 µm.

> **A rule to keep.** A bead works nearly as a whole if it is *not wider than two reaches*.

With two reaches it is 94 percent. The reach is $\sqrt{D_\mathrm{eff}/k}$, so the rule needs only two numbers of the catalyst and none of the plant.

::: example ex:pel-size-for-the-enzyme (Beads for the dye)
*The question.* How wide may the beads with the enzyme be, if 95 percent of them are to work?

*The sum.* The reach was 0.44 mm. The width is $1.8\times0.44 = \qty{0.79}{mm}$.

*Look back.* A quarter of the width that they had. The gain is $0.95/0.598 = 1.6$ times the work for the same enzyme. Beads of 0.4 mm would add at most another 5 percent, and they would be harder to fish out of the water.
:::

## Why not a powder? {#sec:pel-why-not-powder}

Grind the catalyst to dust, and everything works. In a glass in the laboratory people do this. In a plant somebody has to push the fluid through the bed.

::: figure fig:pel-size-against-pressure {fig=t6-09-size-against-pressure width=1}
Large beads leave wide gaps, and most of each bead sleeps. Small beads are awake, and the fluid hardly gets through between them.
:::

You know it from coffee. Water runs through a coarse powder by itself. For a fine one a machine has to press. In a bed as tall as a house the pressing costs more than the sleeping catalyst (@fig:pel-size-against-pressure). In a stirred vessel nobody must push, but at the end the powder has to come out of the product, and dust goes through many filters. So the size of a bead is a treaty between two sides: small for the pores, large for the flow. Chapter 11 has the price of the flow.

## Other bodies {#sec:pel-other-bodies}

If the *width* must stay large for the flow, you can still make $L$ small. $L$ is volume over surface. So give the body more surface, or take away the volume that sleeps.

::: figure fig:pel-forms-of-catalyst {fig=t6-09-forms-of-catalyst width=1}
Four bodies, all 4 mm wide: a full bead, a ring, a wheel with seven holes, and a bead with catalyst only in a shell. Under each stands its $L$.
:::

*The ring* (@fig:pel-forms-of-catalyst) has a second door in its middle. $L$ falls from 0.67 to 0.40 mm. With our stuff and a large modulus, a gram of rings does 1.7 times the work of a gram of beads.

*The wheel* has seven holes and $L = \qty{0.26}{mm}$. That is a bead of 1.6 mm by its work and one of 4 mm by its width. It has thin walls, so it breaks more easily, and it leaves more empty room in the vessel.

*The shell* keeps the bead full and round. Only its outer 0.2 mm holds the metal, and the inside is cheap stone that carries it. It is called an *eggshell* catalyst. When the metal is platinum, this is the first thing one thinks of.

## The eggshell {#sec:pel-eggshell}

::: figure fig:pel-eggshell {fig=t6-09-eggshell width=1}
Our bead with metal only in the outer 0.2 mm, and the rate below its surface. After 32 µm the rate has fallen to about a third. The metal goes on for six reaches.
:::

::: example ex:pel-eggshell (How much metal can be left out?)
*The question.* Our bead of 4 mm gets metal only in the outer 0.2 mm, with the same amount in each cubic millimetre there as before. How much metal is saved, and how much work is lost?

*The metal.* The empty inside has a radius of 1.8 mm. Its share of the volume is $(1.8/2.0)^3 = 0.729$. So 73 percent of the metal is saved.

*The work.* The shell is $200/31.6 = 6.3$ reaches thick. Treat it as a slab with one open side. Its other side is a wall behind which nothing is used up, just as the middle of a slab is. Compared with an endlessly deep one, it does $\tanh 6.3$, more than 0.9999 of the work.

*Look back.* A quarter of the metal does all the work. One could go further. Half of this thickness, 0.1 mm, still does $\tanh 3.16 = 0.996$ of it.
:::

You can also take the metal that you have saved and put it into the shell as well. Then the shell has 3.7 times as much in each cubic millimetre. If the metal is still as good when it sits so close, $k$ is 3.7 times larger. The work becomes $\sqrt{3.7} = 1.9$ times larger, and not 3.7 times, because the reach has become shorter.

Sometimes the opposite is right. If the stream brings a poison that sticks to the first metal it meets, the skin dies first. Then it is good to hide the metal deeper, like the yolk of an egg. Chapter 13 tells how that goes.

::: check chk:pel-eggshell-and-size
1. A better catalyst for our bead has $k = \qty{4}{s^{-1}}$. How wide may a bead be now, by the rule of two reaches?
2. Someone has beads with $\varphi = 0.2$ and pays for a mill to make them half as wide. What does he win?
3. A wheel and a full bead do the same work for each gram at a large modulus. The wheel has $L = \qty{0.26}{mm}$. How wide is the bead? Check it against the text.
4. Would you make an eggshell for a slow reaction with $\varphi = 0.1$? Why, or why not?
:::
