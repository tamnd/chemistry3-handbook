---
title: What a state says
---

You have one electron in level 2 of a box, and you look where it is. What will you see? One dot. It has a place, as sharp as your instrument is good. Look again with a new box that was prepared in the same way, and you get another dot at another place.

The function gave you no warning. It is the same function in both boxes. So what is it good for?

## One dot and many dots {#sec:ope-one-dot}

@fig:ope-one-dot-many-dots shows one dot, a hundred dots and ten thousand dots from the same function. The single dot tells you next to nothing. With a hundred you begin to see two groups. With ten thousand you have the square of the function.

::: figure fig:ope-one-dot-many-dots {fig=q1-03-one-dot-many-dots width=0.95}
Level 2 of a box, looked at once, a hundred times and ten thousand times. Each dot is a new box. The curve is $\psi^2$. The dots were drawn by a program, and their height in the strip has no meaning.
:::

That is the first thing to hold on to. A function speaks about *many* tries. It gives the chance of each result, and it is silent about the next one. In Chapter 2 the area under $\psi^2$ between two places was the chance for this piece (@def:box-normalized). All that the function knows about places is in such areas.

::: figure fig:ope-throw-the-electron {fig=q1-03-throw-the-electron width=0.9 interactive=throw-the-electron}
Sixty dots, sorted into twenty strips, beside what the function says. On the web page you throw more electrons and see how slowly the bars come to the curve.
:::

How slowly do the bars come to the curve? If you expect 100 dots in a strip, you find 100 give or take 10. That is the rule of the square root, and it holds for coins and for electrons (@sec:cha-one-place in F1). For a picture that is ten times better you need a hundred times as many electrons.

::: figure fig:ope-three-views-one-electron {fig=q1-03-three-views-one-electron width=0.95}
Three views of one electron behind two slits: what you see, one dot on a screen; what we compute with, a wave with stripes in its square; and the sign, an area that is a chance.
:::

## An average from ten strips {#sec:ope-average-strips}

Many results call for an average. Let us take it for level 2, in the most simple way. Cut the box into ten strips of equal width. @eq:box-chance gives the chance of each strip.

| Strip | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Its middle, $x/L$ | 0.05 | 0.15 | 0.25 | 0.35 | 0.45 | 0.55 | 0.65 | 0.75 | 0.85 | 0.95 |
| Chance, % | 2.4 | 12.9 | 19.4 | 12.9 | 2.4 | 2.4 | 12.9 | 19.4 | 12.9 | 2.4 |

Think of 1000 electrons. About 24 of them are in the first strip, 129 in the second, and so on. To find the mean you add up 24 times 0.05, 129 times 0.15 and all the others, and you divide by 1000. So you multiply each place by its chance and add. Here the sum is 0.500. You could have known it without a calculator, because the table is the same from the left and from the right.

Ten strips are coarse. Take a hundred, or a thousand. The chance of a thin strip is its height $\psi^2$ times its width $\mathrm{d}x$, and the sum becomes an area:
$$ \langle x\rangle = \int x\,\psi^2\,\mathrm{d}x. $$ {#eq:ope-mean-place}

The pointed brackets mean "average of". This number is called the **expectation value** of the place. F1 had the same formula for the mean height of a curve (@def:are-mean). Only the weight is new: each place counts as much as its chance.

::: figure fig:ope-average-is-a-balance {fig=q1-03-average-is-a-balance width=0.9}
The average as a balance. Cut the cloud out of cardboard and put a finger under it. It stays level only when the finger is at $\langle x\rangle$.
:::

## The average of nowhere {#sec:ope-average-of-nowhere}

::: example ex:ope-average-of-two (The average of level 2, and who is there)
The box has the length 1 nm. For level 2 the average place is 0.500 nm, by the table above.

How often is an electron found near it, from 0.45 to 0.55 nm? With @eq:box-chance and $j = 2$ the two sines are those of 396° and 324°, which are $0.5878$ and $-0.5878$:
$$ P = \qty{0.1}{} - \frac{2 \times \qty{0.5878}{}}{4\pi} = \qty{0.0065}{}. $$
For $j = 1$ they are the sines of 198° and 162°, which are $-0.3090$ and $0.3090$:
$$ P = \qty{0.1}{} + \frac{2 \times \qty{0.3090}{}}{2\pi} = \qty{0.198}{}. $$
:::

So of your 1000 electrons in level 2 you find six or seven near the average. In level 1 you find 198 there, with the same average. If you predicted "0.5" and then "many", you are in good company. The word *expectation value* invites it. But it is the value that you should *not* expect from a single try (@fig:ope-average-of-nowhere). The families of a village may have 1.7 children on average, and no family has 1.7 children.

::: figure fig:ope-average-of-nowhere {fig=q1-03-average-of-nowhere width=0.9}
Levels 1 and 2 have the same average place, the middle of the box. In level 2 the average lies at the node. The narrow band is one tenth of the box.
:::

The average is not the most probable place, either. Level 2 has two most probable places, at one quarter and at three quarters. For a lopsided cloud all of them lie apart. You will meet such a cloud in Chapter 5, where the electron of hydrogen is most often at one distance and on average at another.

## How wide is a cloud? {#sec:ope-spread}

Two clouds can have the same average, and one of them is narrow and the other one wide (@fig:ope-spread-as-a-width). We need a second number. F1 took the distance of each result from the mean, squared it, took the mean of the squares and then the root. This is the spread, and we do the same here.

::: figure fig:ope-spread-as-a-width {fig=q1-03-spread-as-a-width width=0.9}
Two clouds with one average and different spreads. The bar goes one spread to each side of the average.
:::

Back to the ten strips. The strips lie 0.45, 0.35, 0.25, 0.15 and 0.05 from the middle. The squares, each times its chance, add up to 0.0715, and the root is 0.267. So the spread is 27 % of the box.

::: definition def:ope-spread (Spread of a place) {lean="none: a mean of squares, and its root"}
The *spread* of the place in a state is $\Delta x$, with
$$ (\Delta x)^2 = \int (x - \langle x\rangle)^2\,\psi^2\,\mathrm{d}x = \langle x^2\rangle - \langle x\rangle^2. $$ {#eq:ope-spread}
:::

The second form is the quicker one: the mean of the squares minus the square of the mean. For the box the area gives
$$ \Delta x = L\sqrt{\frac{1}{12} - \frac{1}{2\pi^2j^2}}. $$ {#eq:ope-spread-of-box}

::: example ex:ope-spread-of-the-box (The spread of three levels)
For a box of 1 nm and level 1
$$ \Delta x = \sqrt{\frac{1}{12} - \frac{1}{2\pi^2}} = \qty{0.181}{}, $$
in nanometres. For level 2 the second term is four times smaller, and the spread is 0.266 nm. The ten strips had 0.267. For level 3 it is 0.279 nm.

A ball that rolls to and fro has only the first term, $1/\sqrt{12} = 0.289$ nm. The levels come nearer to it as $j$ grows.
:::

The spread is a number about the *state*. It is not an error bar of your instrument. A better microscope gives a sharper dot each time, and the dots lie as far apart as before.

## What was there before the dot? {#sec:ope-before-the-dot}

Now the question that you have had for some pages. When you find the electron at 0.31 nm, was it there a moment before?

For a coin under a cup the answer is yes. It lies on one side, and only you do not know which. It is tempting to think so of the electron, too: it has its place all the time, and $\psi$ is our poor knowledge. What speaks against this simple picture? The two slits. If each electron went through one slit as a ball does, closing the other slit could only take dots away. In truth there are places on the screen that get *more* dots when one slit is closed, because the two parts of the wave no longer cancel there. A coin does not care about a side that it does not show.

So the function is not a list of what we do not know about a ball. What it is instead is a question on which physicists still disagree. The usual way of speaking says: before the look the electron has no place, and the look makes one. There is another theory, begun by Louis de Broglie and worked out by David Bohm. In it each electron has a sharp place at all times. It goes through one slit, and the wave that guides it goes through both [@goldstein2025]. This theory gives the same dots, so our screen cannot tell the two apart.

This book uses the usual way of speaking. When you read "the electron has no sharp place", translate it for yourself into what both sides sign: *there is no state for which the dots all fall on one place and stay there*. All numbers of this volume rest on this.

::: check chk:ope-average
1. @fig:ope-check-average shows a lopsided cloud with three marks. Which mark is the most probable place, and which is the average?
2. The strips 1 to 5 of the table above add up to 50 %. Why must they, without any calculation?
3. An electron in level 1 of a box of 4 nm: what are its average place and its spread?
4. A friend measured one electron at 0.23 nm and says: "So this box was not in level 1. The average of level 1 is 0.5." What do you answer?
:::

::: figure fig:ope-check-average {fig=q1-03-check-average width=0.75}
For the first question. A cloud with a long tail on the right, and three marks A, B and C.
:::
