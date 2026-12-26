---
title: A number for a spot
---

Two friends run the same green on two strips. One of them writes: "The blue went up 36 mm." The other one writes: "The blue went up 61 mm." Do they have two different blues? @fig:tlc-two-notebooks shows their strips.

::: figure fig:tlc-two-notebooks {fig=f2-09-two-notebooks width=0.78}
Two strips with the same colours, taken out at different times.
:::

You cannot say it from the two notes. The second strip may have stayed in the glass for longer, so that everything on it went farther. Something is missing in both notebooks: how far the water went.

## One way over the other {#sec:tlc-way-over-way}

Three lines on a strip matter, and two lengths come from them. Both begin at the start line and not at the end of the paper. @fig:tlc-three-lengths shows where to put the ruler.

::: figure fig:tlc-three-lengths {fig=f2-09-three-lengths width=0.78}
A strip with a ruler. The zero of the ruler is at the start line, and each length goes to the middle of the spot or to the front.
:::

::: definition def:tlc-retention-factor (Retention factor) {lean="none: a definition, with nothing to prove"}
The **retention factor** of a spot is the way of the spot divided by the way of the front, both measured from the start line:
$$ R_\mathrm{f} = \frac{\text{way of the spot}}{\text{way of the front}}. $$ {#eq:tlc-retention-factor}
It is a pure number between 0 and 1.
:::

A substance that never lets go of the paper has $R_\mathrm{f} = 0$. One that is never held has $R_\mathrm{f} = 1$ and runs with the front. The name has a trap in it: a large retention factor means that little was retained.

The friends measure again. The first front stood at 52 mm, the second one at 88 mm. So the blue has $36/52 = 0.69$ on one strip and $61/88 = 0.69$ on the other. It may well be one blue.

::: example ex:tlc-two-spots (Two spots and their digits)
On a strip the front is 52 mm above the start, a yellow spot is at 13 mm and a blue one at 36 mm. What are the two numbers, and how many digits do they deserve?

The division gives
$$ \frac{\qty{13}{mm}}{\qty{52}{mm}} = \qty{0.250}{}, \qquad \frac{\qty{36}{mm}}{\qty{52}{mm}} = \qty{0.692}{}. $$
Now the ruler. Take 0.5 mm as the uncertainty of each length. In a quotient the relative uncertainties count, and for errors that know nothing of each other their squares add (@sec:the-mean-of-many). For the blue spot
$$ \frac{\qty{0.5}{mm}}{\qty{36}{mm}} = \qty{0.0139}{}, \qquad \frac{\qty{0.5}{mm}}{\qty{52}{mm}} = \qty{0.0096}{}, \qquad \sqrt{\qty{0.0139}{}^2 + \qty{0.0096}{}^2} = \qty{0.0169}{}. $$
This is 1.7 percent of 0.692, so the result is $0.692 \pm 0.012$. For the yellow spot the same steps give $0.250 \pm 0.010$.

The third digit is worth nothing. Write 0.25 and 0.69. Two digits are what a ruler can give, and tables print two.
:::

## Where is the middle? {#sec:tlc-where-is-the-middle}

The ruler promises 0.012. It assumes that you know where the spot is. A real spot is a patch without an edge, and it often has a tail. In @fig:tlc-where-is-the-middle three people measure one spot.

::: figure fig:tlc-where-is-the-middle {fig=f2-09-where-is-the-middle width=0.78}
One spot with a tail and three opinions. The front is at 52 mm.
:::

Ann takes the darkest place, at 36 mm. Ben takes the middle between the upper end and the lower end of all the colour, at 32 mm. Cem looks where the tail begins to be pale, and takes 34 mm. Their numbers are 0.69, 0.62 and 0.65. The difference between Ann and Ben is about six times the 0.012 of the ruler.

None of them has read the ruler badly. They measured three different things. The cure is an agreement, made before the measurement and written down: this book takes the middle of the darkest part. The better cure is a small spot with little in it. A tail is often a sign that there was too much substance on the paper.

## The front does not wait {#sec:tlc-front-does-not-wait}

The other length is lost even more easily. The front is only the edge between wet and dry, and it goes on after the strip is out of the glass. A few minutes later the paper is dry, and the edge is gone (@fig:tlc-front-forgotten).

::: figure fig:tlc-front-forgotten {fig=f2-09-front-forgotten width=0.78}
The front is marked at once (a), or it is guessed when the paper is dry (b).
:::

::: example ex:tlc-front-forgotten (A guess that costs a digit)
Somebody hangs the strip up to dry and draws the front from memory, 48 mm above the start. In truth it was at 52 mm. The yellow spot at 13 mm then gets
$$ \frac{\qty{13}{mm}}{\qty{48}{mm}} = \qty{0.27}{} $$
in place of 0.25. For the blue one it is $36/48 = 0.75$ in place of 0.69. All the numbers of this strip are too large by the same factor, $52/48 = 1.083$, that is by 8 percent.

This is a bias, and no repeated reading of the strip will show it. The spots look good, the ruler is good, and the numbers are wrong.
:::

So the pencil lies ready before the strip goes into the glass. The front is marked in the second in which the strip comes out.

## A number with a home {#sec:tlc-number-with-a-home}

Suppose that all this is done well. Is $R_\mathrm{f}$ then a mark of the substance, such as its melting point? Could you look up 0.69 in a table and read off the name?

The authors of 1944 made the test for you without wanting to. They ran the amino acids five times in the same liquid, phenol, on the same kind of paper. One thing was different: each time the chamber or the liquid had got another small addition, for example the vapour of an ammonia solution [@consden1944]. @fig:tlc-five-baths shows four of the 23.

::: figure fig:tlc-five-baths {fig=f2-09-five-baths width=0.85}
Four amino acids, each run five times in phenol on the same kind of paper, with five different small additions. Measured in 1944.
:::

Valine stays between 0.76 and 0.78. Alanine goes from 0.54 to 0.59, and that is already more than a ruler can explain. And lysine jumps from 0.46 to 0.82. The higher value was measured with ammonia in the chamber. That was enough to make another number out of the same substance.

Some of these causes can be named: the paper, the liquid, the air in the glass, the temperature, the amount in the spot. Others nobody has written down. In 2022 a group let robots measure the values of 387 substances on plates, 4944 values in all, because the values in the literature do not fit each other [@xu2022plates].

What saves the method is a trick. Two spots that run side by side on one paper have the same paper, the same liquid, the same air and the same day. Whatever pushes one of them up pushes on the other as well.

::: law law:tlc-same-day (Compare on one plate) {evidence=lab:tlc-colours-walk lean="none: a rule of work that rests on experience"}
Two retention factors can be compared when the spots ran on one plate, side by side, at one time. A value from a book or from another day tells you where to look, and it does not prove what the spot is.
:::

If you want to know whether your blue is the blue E 133, then you do not look for a number in a book. You put a spot of E 133 beside your own.

## Back to the prediction {#sec:tlc-prediction}

The front climbs from 52 mm to 104 mm. In the simplest model the blue molecules are in the water for 0.69 of the time, and this share does not depend on how long the strip hangs. So the spot is at
$$ \frac{36}{52} \times \qty{104}{mm} = \qty{72}{mm}, $$
and 72/104 is the same number as 36/52. If you said "it stays the same because both climb", look again at the reason. The front climbs 52 mm in the second half and the spot only 36 mm. The distance between them doubles. It is the quotient that stays, and only because the paper, the water and the air are the same all the way up.

::: check chk:a-number-for-a-spot
1. The start line is 20 mm above the end of the paper. The front is 85 mm above the end, and a spot is 46 mm above the end. What is $R_\mathrm{f}$?
2. One spot is at 0.69 on a strip with a front of 52 mm. Where would you look for it on a strip with a front of 75 mm?
3. Which is the greater mistake for a spot at $R_\mathrm{f} = 0.25$ and a front at 52 mm: to measure the spot 1 mm too high, or to measure the front 1 mm too high?
4. A book gives 0.62 for a dye on paper with water. You find 0.69. Name two reasons that have nothing to do with a wrong dye. What would you do to decide?
:::

With colours you see each spot, and all the work is in the measuring. The substances in the flask of ten o'clock have no colour, and most of them do not run well on paper with water. For them the same game needs another board.
