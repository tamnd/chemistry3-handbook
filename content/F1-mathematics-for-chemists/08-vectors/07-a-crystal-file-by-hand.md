---
title: A crystal file, by hand
---

**A lab on paper.** You need this page, a calculator, squared paper and an hour. In @sec:axes-that-lean we gave you the neighbours of one oxygen atom in ice. Now you get only the lines of the file. You make the atoms yourself, and in the end you ask whether the file is right.

## Guess first {#sec:vec-lab-guess}

Each oxygen atom in ice has four nearest neighbours, at 2.76 Å. Write down two guesses.

1. How many oxygen atoms come next, a little farther away? And at which distance?
2. The formula is $\ce{H2O}$, and there are four neighbours. So how many H does an oxygen atom have around it?

::: lab lab:vec-ice (Read a crystal file) {kind=data data=cod-1538173-ice}

**The numbers.** The box has $a = b$ = 4.506 Å, $c$ = 7.346 Å and the angles 90°, 90°, 120° [@goto1990]. The file has three atoms. "Half" means that the place is filled in half of the cases.

| Atom | $x$ | $y$ | $z$ | filled |
| --- | ---: | ---: | ---: | --- |
| O1 | 1/3 | 2/3 | 0.0618 | full |
| H1 | 1/3 | 2/3 | 0.198 | half |
| H2 | 0.437 | 0.874 | 0.028 | half |

The file has 24 *moves*. Each one makes a new place from an old place. You need only these six:

| Move | $x$ becomes | $y$ becomes | $z$ becomes |
| --- | --- | --- | --- |
| A | $x$ | $y$ | $z$ |
| B | $-x$ | $-y$ | $z + 1/2$ |
| C | $-x$ | $-y$ | $-z$ |
| D | $x$ | $y$ | $-z - 1/2$ |
| E | $-y$ | $x - y$ | $z$ |
| F | $-x + y$ | $-x$ | $z$ |

**Your work.**

1. **Four oxygen atoms.** Apply A, B, C and D to O1. When a share is negative or larger than 1, add or take away 1 until it lies between 0 and 1 (@rem:vec-next-box). Which four atoms does the box have?
2. **Another start.** Take the atom that D gave you. Find its four neighbours, with @eq:vec-metric. You must look into the boxes next door. Is the one with the upright bond above it or below it?
3. **The next ones.** Go back to O1. All oxygen atoms with the same $z$ are on one floor. How far is the nearest one on this floor? How many are there at this distance? Then compute the distance from O1 to (2/3, 1/3, 0.5618), and find all others like it.
4. **The hydrogen places.** Apply A, E and F to H2. Compute the distances from O1 to the three places, and from O1 to H1.
5. **Count.** All 24 moves together make 4 places from H1 and 12 places from H2. How many hydrogen atoms are in the box? Does the formula come out?
6. **Test the file.** The authors give the distance from O to H in the summary of their paper. It is 0.82(3) Å along the edge $c$ and 0.85(2) Å in the three other directions. The number in brackets is the uncertainty of the last digit. Compare with your results.

:::

Stop here until your page is full. Step 6 has a surprise, and it is more fun to find it yourself.

## Compare {#sec:vec-lab-compare}

**Four oxygen atoms.** A gives (1/3, 2/3, 0.0618), B gives (2/3, 1/3, 0.5618), C gives (2/3, 1/3, 0.9382) and D gives (1/3, 2/3, 0.4382). One line of the file and four short rules have made the whole box.

**Another start.** The atom from D has O1 straight below it, at 2.765 Å. The three others are at 2.755 Å, a little above it: (2/3, 1/3, 0.5618), (−1/3, 1/3, 0.5618) and (2/3, 4/3, 0.5618). So this tetrahedron stands on its head. All four atoms of the box have the same surroundings, and two of them are upside down.

**The next ones.** On the floor of O1 the nearest oxygen atom is one edge away, at 4.506 Å. There are six of them, because $x^2 + y^2 - xy = 1$ for the steps (1, 0), (0, 1), (1, 1) and their negatives. For (2/3, 1/3, 0.5618) the differences are 1/3, −1/3 and 1/2, and
$$ d^2 = \frac{\qty{4.506}{}^2}{3} + \frac{\qty{7.346}{}^2}{4} = \qty{6.768}{} + \qty{13.491}{} = \qty{20.259}{}, \qquad d = \qty{4.501}{Å}. $$
There are three such atoms above and three below. Twelve in all, at 4.50 to 4.51 Å, and the thirteenth is at 4.58 Å.

Why twelve? Each of the four neighbours has three more neighbours of its own, and $4 \times 3 = 12$. @fig:vec-second-ring shows them. And the distance has to be near 4.50 Å: two steps of 2.755 Å at the angle of a tetrahedron end there, by the law of cosines.

::: figure fig:vec-second-ring {fig=f1-08-second-ring width=0.9 interactive=ice-walk}
One oxygen atom of ice, its four neighbours, and the twelve neighbours of these. All lines are 2.76 Å long.
:::

**The hydrogen places.** From H2 you get (0.437, 0.874, 0.028), (0.126, 0.563, 0.028) and (0.437, 0.563, 0.028). All three are 0.846 Å from O1. H1 is straight above, and the difference of $z$ gives $0.1362 \times 7.346 = \qty{1.001}{Å}$. So an oxygen atom has *four* places for hydrogen around it, one toward each neighbour.

**Count.** The box has 4 + 12 = 16 places, and each is half full. That makes 8 hydrogen atoms for 4 oxygen atoms. The formula comes out. @fig:vec-half-hydrogens shows what "half" means. On each line between two oxygen atoms there are two places, and one hydrogen atom. It sits near one end or near the other. Around each oxygen atom two of the four places are filled, and this is a molecule of water. The authors used this model, and they call it the half-hydrogen model. Which two it is changes from box to box, and the X-rays see the mean of all boxes.

::: figure fig:vec-half-hydrogens {fig=f1-08-half-hydrogens width=1}
(a) What the file says: four places around one oxygen atom, each half full. (b) One molecule in one box: two of the places are filled, and the two other neighbours give their hydrogen.
:::

## A line that does not fit {#sec:vec-lab-misfit}

Now step 6. For the three slanting directions the file gives 0.846 Å, and the paper says 0.85(2) Å. Good. For the upright direction the file gives 1.001 Å, and the paper says 0.82(3) Å. The difference is six times the uncertainty (@fig:vec-two-distances).

::: figure fig:vec-two-distances {fig=f1-08-two-distances width=0.85}
The two distances from O to H, from the file and from the summary of the paper. The bars show the uncertainty that the authors give.
:::

Did you make a mistake? Check it once more: the two shares are 0.0618 and 0.198, and the edge is 7.346 Å. There is not much that can go wrong. To get 0.82 Å, H1 would need $z = 0.0618 + 0.82/7.346 = 0.173$, and the file has 0.198.

So the file and the summary do not agree. Which one is right? We do not know. We have read the file and the summary, and not the whole paper. Perhaps a digit was copied wrongly. Perhaps the file has the place from another calculation. For the oxygen atoms it makes no difference, and all our distances between them stand.

But look at what you did. You had a file from a serious collection and a paper from a serious journal, and with one subtraction you found a place where they do not fit. You can do this test with every file that you load, and it takes a minute.

And why is even 0.85 Å shorter than the bond? A free molecule of water has 0.958 Å (@ex:vec-water). X-rays are scattered by electrons. The one electron of a hydrogen atom is drawn into the bond, toward the oxygen, so the X-rays see it too close. With neutrons, which see the nucleus, the distance comes out longer. The authors say this in their summary.

## If you want more {#sec:vec-lab-more}

Look at move E as a table. The unit step (1, 0) goes to (0, 1), and (0, 1) goes to (−1, −1). Draw the leaning axes and the two arrows. By which angle has the floor turned? Then test the moves B, C and D with the triple product of their columns. Which of them could you do with a model in your hand, and which ones need a mirror? (E is a turn by 120°, and with leaning axes its table has only 0, 1 and −1 in it. B is a turn by 180° and a step up. C and D have the triple product −1.)
