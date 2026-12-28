---
title: Nine Esters and One Line
---

**A lab on paper.** You need a pencil, a ruler, a calculator and squared paper, or a spreadsheet. The numbers were typed twice from one book of 1977, and the two copies were compared. No person has tested this page yet.

## The question

Somebody has measured nine rate constants and written no word about the mechanism. What can you say about the pass of this reaction, and how sure are you? You have read the answer in Section 7.2. Here you make it yourself, and you find out which of the nine points carries it.

:::: lab lab:ham-nine-esters (From nine clocks to a sentence about the pass) {kind=data data=ethyl-benzoates}

All the work here is with numbers. Do not prepare any of these mixtures.

*The numbers* [@roberts1977]. The acids: in water at 25 °C. The esters: ethyl benzoates with hydroxide in 85 % ethanol at 30 °C, $k$ in L/(mol s).

| Guest | $10^5 K_\mathrm{a}$ of the acid | $10^5 k$ of the ester | σ | $\lg(k/k_0)$ |
| ------ | ------ | ------ | ------ | ------ |
| none | 6.27 | 81.7 | 0 | 0 |
| *m*-$\ce{CH3}$ | 5.35 | 57.7 | | |
| *p*-$\ce{CH3}$ | 4.24 | 38.2 | | |
| *p*-$\ce{OCH3}$ | 3.38 | 17.5 | | |
| *p*-$\ce{F}$ | 7.22 | 251 | | |
| *m*-$\ce{Cl}$ | 14.8 | 605 | | |
| *p*-$\ce{Cl}$ | 10.5 | 353 | | |
| *m*-$\ce{NO2}$ | 32.1 | 5,180 | | |
| *p*-$\ce{NO2}$ | 37.0 | 8,480 | | |

**Your work.**

1. **Say it first.** Write down the slow step of the attack of hydroxide on an ester. Which charge comes near the ring on the way to the pass? Which sign must the slope have? Write also which sign would prove you wrong.
2. **The ruler.** Compute σ for each guest from the acids (@eq:ham-sigma). Give two decimals.
3. **The rates.** Compute $\lg(k/k_0)$ for each ester.
4. **The points before the line.** Draw the nine points, with σ to the right. Do not draw a line yet. Which two points will lie worst? Put a ring round them.
5. **The line.** Fit the line. A spreadsheet has `LINEST` for the slope and its standard error (@sec:fit-linest). With paper, lay a clear ruler through the points and give the steepest and the flattest line that you could still defend. Write the slope with its error and the number of points.
6. **One guest.** By which factor is the *para* nitro ester faster than the plain one? What does your line foretell for it? Take the two numbers apart: one is measured, the other one is not.
7. **Take one away.** Fit again without *para* nitro, and then without *para* methoxy. How much does the slope move? How much does its error grow? Now put *para* nitro back, take *para* fluoro out, and look at $R^2$.
8. **A guest from outside.** Another table has the *para* amino ester, $\sigma = -0.66$. In acetone with water at 25 °C it has $k = 8.40 \times 10^{-5}$, and the plain ester has $2.87 \times 10^{-3}$ L/(mol s) [@nbs1951]. Put this point into your picture with another sign, and explain in one line why it must not go into the fit.
9. **Three sentences.** Write what the line shows, what it rules out, and what stays open.

**What you should see.** The points of step 3 go from −0.67 to 2.02. If your line has a negative slope, you have divided $k_0$ by $k$.
::::

::: figure fig:ham-milestone-sheet {fig=o3-07-milestone-sheet width=1}
A sheet for your work. The two columns on the right are yours.
:::

## If your points do not fit

If all slopes are 2.3 times too large, one of the two logarithms is a natural one. If a single point is far off, look at the place: *meta* chloro and *para* chloro are easily exchanged. If the line misses the plain ester a little, this is right. It is one point of nine and has no special right to lie on the line.

## Compare

Stop here if your three sentences are not on paper yet.

::: figure fig:ham-milestone-line {fig=o3-07-milestone-line width=1}
The nine points with the best line, the two worst points in rings, and the amino ester from the other solvent as an open point.
:::

| Step | Result |
| ------ | ------------------------------------ |
| 1 | a minus comes near the ring, so the slope is positive. A negative slope would rule this step out |
| 2 | −0.27 for *para* methoxy, −0.17, −0.07, 0, 0.06, 0.22, 0.37, 0.71, and 0.77 for *para* nitro |
| 3 | −0.67, −0.33, −0.15, 0, 0.49, 0.64, 0.87, 1.80, 2.02, in the same order |
| 4 | the worst two are *para* fluoro, 0.27 above the line, and *meta* chloro, 0.12 below it |
| 5 | $2.48 \pm 0.11$, nine points, $R^2 = 0.985$. The book has 2.43 |
| 6 | 104 times, measured. The line of the book with its σ of 0.78 foretells 79 times |
| 7 | without *para* nitro $2.45 \pm 0.15$, without *para* methoxy $2.44 \pm 0.13$, without *para* fluoro $2.52 \pm 0.06$ and $R^2 = 0.997$ |
| 8 | 34 times slower than the plain ester, and 43 times foretold. The solvent and the temperature are others, so $k_0$ is another one too |

*Step 7* is the one to think about. The point at the end has a long lever, but it happens to lie where the others want the line. So it can go, and only the error grows. *Para* fluoro lies worst, and without it the picture becomes much prettier. Do you take it out? You have no reason that you wrote down before you saw it. So it stays, and you write that it lies 0.27 above the line.

*Step 9.* Your sentences may look like this. **Shown:** with nine guests, a guest that pulls makes the attack faster, and the effect is about two and a half times the one on the acids. **Ruled out:** each mechanism in which the place beside the ring loses electrons up to the pass, for example one in which ethoxide leaves first and a plus stays behind. **Open:** how many steps there are, whether the minus is a whole one, and whether hydroxide or the water beside it makes the bond. For the steps we have other evidence, the heavy oxygen (@sec:acy-heavy-oxygen).

## Change one thing

Take the same nine esters and give each rate constant an error of 5 % up or down, with a coin for each point. Fit again. Do this three times. How far does the slope move? Compare this with the ±0.11 of step 5. Which error is the larger one here, the one of the clocks or the one of the idea that one number per guest is enough?
