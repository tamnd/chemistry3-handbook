---
title: Near Zero
---

The table of benzoic acid begins at 0 K. The measurements began at 13 K. The first six lines of the table are not measured at all. Is this honest?

## The corner that nobody measured {#sec:low-near-zero}

First look at how much is at stake. At 13 K the table gives 1.40 J/(mol K). At 25 °C it has 167.59. So the part that nobody measured is less than one percent of the whole. If it were wrong by a tenth, the last number would move by 0.14.

And here is the answer to the question of the first page. At 2 K the heat capacity is 0.0155 J/(mol K). At 25 °C it is 146.8. *That is nine thousand times as much.* A crystal at 2 K takes up nearly nothing, so there is nearly nothing to miss.

@fig:low-share has the entropy in slices. The first ten kelvin give 0.4 percent of it. One step of ten kelvin near room temperature gives 5 J/(mol K), eight times as much as all of the first ten together.

::: figure fig:low-share {fig=p3-05-how-small-is-the-rest width=1}
The entropy of benzoic acid at 25 °C, cut into slices of temperature. The first slice is so thin that it needs an arrow.
:::

Small is good, but how do they know that it is small? They need a rule for the shape of the curve.

## A third power {#sec:low-third-power}

@fig:low-cold-end shows the rule. Draw the heat capacity against $T^3$, and the points near zero lie on a straight line. At 4 K the crystal has 0.1242 J/(mol K). Twice the temperature should give eight times as much, 0.994, and the table has 0.992 at 8 K. At 14 K the line gives 5.33 and the table has 4.93. There the rule ends.

::: figure fig:low-cold-end {fig=p3-05-cold-end width=1 interactive=p3-cold-end}
The first 16 kelvin on a scale of $T^3$. The straight line goes through zero and through the value at 4 K. In the moving figure you slide the temperature, and you see where the table leaves the line.
:::

There is something to be careful about. Below 13 K the points of the table are not measured. The three scientists took a formula of Peter Debye and fitted it to their first measured points, at 14 K and a little above. The formula has the third power in it. So @fig:low-cold-end shows what they *assumed*. It does not test the rule for this crystal. The test comes from other substances, which people have measured down to 1 K and below. Copper is one of them, and we come to it in a moment.

Why a third power? @fig:low-cold-atoms has the picture. In a crystal each atom holds on to its neighbours, so no atom can shake for itself. The crystal shakes in waves. A short wave shakes fast, and a fast shaking takes only large packets of energy. In the cold there are no large packets to be had. So only the long waves are left.

::: figure fig:low-cold-atoms {fig=p3-05-cold-atoms width=1}
A row of atoms at two temperatures. In the warm crystal short waves run too, and neighbours shake against each other. In the cold one only long waves are left, and neighbours move together. The size of the motion is drawn much too large.
:::

How many long waves are there? Halve the temperature, and the shortest wave that is still alive is twice as long. A box with room for a wave of length 1 in each of three directions has $2^3 = 8$ times fewer waves of length 2. So eight times fewer waves are left to take up energy. That is the third power, and the 3 is the number of directions in space. In P6 this becomes a proof. Here it is a picture that gives the right number.

With the rule the entropy near zero is easy.

::: derivation der:low-cube-law-third (The entropy is a third of the heat capacity) {lean="none: an integral of a power; the rule for the heat capacity is physics"}
Near zero let $C_p = aT^3$ with a number $a$ that belongs to the crystal. Then $C_p/T = aT^2$, and by @eq:low-area
$$ S(T) - S(0) = \int_0^T a t^2\,\mathrm{d}t = \frac{aT^3}{3} = \frac{C_p(T)}{3}. $$ {#eq:low-third}

*Look at it.* The factor $1/T$ was dangerous near zero. Now it is harmless, because $C_p$ goes to zero much faster than $T$. You also see it without an integral. @fig:low-one-third has the curve $aT^2$ in a box, and the area under such a curve is one third of the box. The box has the width $T$ and the height $C_p/T$, so its area is $C_p$.
:::

::: figure fig:low-one-third {fig=p3-05-one-third width=0.8}
The curve of $C_p/T$ near zero, in a box. The box has the area $C_p$, and one third of it lies under the curve.
:::

::: example ex:low-start (The first four kelvin)
At 4 K benzoic acid has $C_p = 0.1242$ J/(mol K). A third of it is
$$ S(\qty{4}{K}) - S(\qty{0}{K}) = \tfrac{1}{3} \times \qty{0.1242}{J/(mol K)} = \qty{0.0414}{J/(mol K)}. $$
The table has 0.0414. *One division, and the part from zero to 4 K is done.* At 10 K a third of 1.923 is 0.641, and the table has 0.645. There the rule begins to bend.
:::

So a scientist who can go down to 13 K does not need to go further. She measures one good value of $C_p$, takes about a third of it, and starts her sum there.

## Metals are different {#sec:low-metals}

A metal has a second store of heat. Its free electrons take up energy too, and their share falls only with the first power of $T$:
$$ C_p = \gamma T + aT^3. $$ {#eq:low-metal}

At room temperature you do not notice the electrons. Near zero they win, because $T$ falls more slowly than $T^3$. @fig:low-metal shows it for copper. Divide by $T$ and draw against $T^2$, and you get a straight line. It does not go through zero. Where it cuts the left side you read $\gamma$.

::: figure fig:low-metal {fig=p3-05-metal-has-a-line width=1}
Copper between 1 K and 6 K. The dashed line is what the lattice would give without its electrons. The dots are values of the table of [@nsrds1968].
:::

From the values at 1 K and 2 K you find $\gamma = 0.70$ mJ/(mol K²) and $a = 0.047$ mJ/(mol K⁴). At 3.8 K the two parts are equal. Below it copper is a crystal whose heat sits mostly in its electrons. If you use the rule of one third for a metal, you get too little. @exr:low-metal has the right rule.

## The third law {#sec:low-third-law}

Now the last corner. The sum starts at 0 K. What do we write there?

$C_p$ goes to zero, so the area goes to zero. But @eq:low-area gives only differences. A crystal could still have some entropy at 0 K that no heater shows. To answer this you must leave the heater and count. You know $S = k_\mathrm{B}\ln W$. At 0 K a crystal has the lowest energy that it can have. If it is perfect, each atom sits in its place, and there is one way to do that. $W = 1$, and $\ln 1 = 0$.

This is the **third law of thermodynamics**, and it is a short sentence.

::: law law:low-third-law (The third law of thermodynamics) {lean="none: a law of nature"}
The entropy of a perfect crystal goes to zero when $T$ goes to 0 K.
:::

So we write zero, and the sum becomes the entropy itself. This is why a table can give $S$ and not only $\Delta S$. No substance gets a zero that somebody chose, as the elements do in the table of heats. All of them have the same start, and nature chose it.

You met this law in P2 (@law:why-third-law). Here we have to look at it more closely, for it says three things.

It says *zero for all*. Two perfect crystals have the same entropy at 0 K, so a change from one into the other has $\Delta S = 0$ there. This can be tested, and the next section does it.

It says *perfect*. A crystal with a choice left in it does not have $W = 1$. @sec:low-ice-rest begins with one of them.

And it says *goes to*. Does anybody get there?

## You never arrive {#sec:low-never}

How do you cool something when nothing colder is left to hold it against? In 1924 William Giauque showed how a magnet can do it, and in 1933 he did it with a salt of gadolinium [@giauque1949]. Its atoms are small magnets.

@fig:low-steps has the idea. Without a field the small magnets point in all directions. In a strong field they line up, so the salt has less entropy at the same temperature. That gives two curves. First you switch the field on, and the heat goes away into liquid helium. This is the step down. Then you cut off the salt from everything and switch the field off. No heat goes in or out, so the entropy stays, and the salt gets colder. This is the step to the left.

::: figure fig:low-steps {fig=p3-05-never-at-zero width=1}
Steps toward zero, for a model salt whose small magnets have two directions. Each pair of steps halves the temperature. Both curves end in the same point, so the stairs never get there.
:::

Both curves end at the same point, for that is the third law. So the steps get smaller and smaller. In @fig:low-steps each pair of steps halves the temperature: 1, one half, one quarter, one eighth. You can go on as long as you like, and you never have zero. *Nobody has cooled anything to 0 K, and by this law nobody will.* Two professors in Leiden came to 0.004 K in this way [@giauque1949].

If the curves ended in two different points, one last step would lead straight to zero. So the law and the stairs without an end are two sides of one thing.

::: check chk:low-continue
1. @fig:low-check-curve has the first measured points of a crystal and four ways to go on to zero. Which one is right for a crystal without free electrons?
2. A crystal has $C_p = 0.60$ J/(mol K) at 6 K. How large are $C_p$ at 3 K and $S$ at 6 K?
3. Somebody says: "They did not measure below 13 K, so the whole table is a guess." What do you answer? Use a number.
4. Why does the third law say "perfect crystal" and not "substance"?
5. The table says 167.59 J/(mol K), and the authors give 0.1 J/(mol K) as the error. Which of the five digits do they know, and which are only printed?
:::

::: figure fig:low-check-curve {fig=p3-05-check-continue-the-curve width=1}
For @chk:low-continue. The points are measured. Which line goes on in the right way?
:::
