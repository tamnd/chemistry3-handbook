---
title: Problems
---

Use $k = 1.381\times10^{-23}$ J/K. At 25 °C $kT$ is $4.116\times10^{-21}$ J, or 4.116 pN nm. The table of @sec:ups-pull has the pull of both chains.

## First steps

::: exercise exr:ups-four-links {level=1 kind=computation}
**Count it first.** A chain on a line has four links.

*(a)* How many ways has it? Write down the place of the end for each way, or draw them.

*(b)* How many ways end at the start, how many at 2 links to the right, and how many at 4?

*(c)* Find the mean of the squares of the distance. Compare it with $N$.

*(d)* A hand pulls so that a link to the right gets the factor 2 and a link to the left the factor 1. What is now the chance of the end that is 4 links to the right, and of the one 4 links to the left?
:::

::: exercise exr:ups-four-hundred {level=1 kind=computation}
A counter shows 400 flashes in one minute.

*(a)* How far will the next minute stray from this, as a rule?

*(b)* Express it in percent.

*(c)* Somebody wants a count that is sure within 1 %. How many flashes does he need, and how many minutes?

*(d)* Two samples give 400 and 440 flashes. Are they different?
:::

::: exercise exr:ups-hundred-links {level=1 kind=computation}
A chain has 100 links of 0.5 nm each.

*(a)* How long is it when it is pulled straight?

*(b)* How far apart are its ends when nobody pulls?

*(c)* How many links must a chain have to be twice as wide?

*(d)* You throw 100 chains of this kind on a page. Will most of their ends lie at exactly the distance of (b)?
:::

::: exercise exr:ups-three-cubes {level=1 kind=context views=true}
@fig:ups-three-cubes shows how often three cubes of water have which temperature. The store has 25 °C. The cubes have the edges 3, 10 and 30 nm.

*(a)* Which curve belongs to which cube?

*(b)* Read the spread of curve B from the picture, at 0.6 of its height, and compare it with @ex:ups-cube-of-water.

*(c)* The spreads of A and B differ by a factor of about 6. How many times as much water is in B? Check it with the edges.

*(d)* All three curves have their top at 25 °C. What would it mean if one had not?
:::

::: figure fig:ups-three-cubes {fig=p6-12-problem-three-cubes width=1}
How often a cube of water has which temperature, for three sizes. Each curve is drawn with the same height. Computed from @eq:ups-sigma-t.
:::

## Two ideas at once

::: exercise exr:ups-cubes-of-air {level=2 kind=computation}
One cubic micrometre of air at 25 °C and 1 bar holds $2.43\times10^7$ molecules.

*(a)* How far does this number wobble, as a count and in percent?

*(b)* Answer the same for a cube with an edge of 10 nm.

*(c)* The chance that a window is empty is $(1-p)^N$. Show that this is $\mathrm{e}^{-\langle n\rangle}$ for a small $p$.

*(d)* How often is a cube of 5 nm empty? And one of 10 nm?
:::

::: exercise exr:ups-a-tenth {level=2 kind=computation}
Take the chain of @ex:ups-long-chain with 10,000 links of 0.4 nm, in space, at 300 K. Pull its ends to one tenth of its length.

*(a)* How far apart are they? How many times is this the distance without a pull?

*(b)* What force do you need? Use the table.

*(c)* Find the stiffness from @eq:ups-soft-spring, and check (b) with it.

*(d)* How large is a drop of water whose weight is this force?
:::

::: exercise exr:ups-another-lift {level=2 kind=computation}
The upper level of a molecule with two states is lifted at one stroke from 0.5 to 1.5 $kT$.

*(a)* Find the mean work, $\Delta A$ and the waste.

*(b)* Compute the mean of the factors, and show that it gives $\Delta A$.

*(c)* Now turn it round. The molecule comes to rest with the gap 1.5 $kT$, and the level falls to 0.5. Which pieces of work are there? Take care of the sign.

*(d)* Show that the equality holds on the way back too. How do the two means of the factors belong together?
:::

::: exercise exr:ups-three-speeds {level=2 kind=data}
**Is this a test?** Somebody opens a thread at three speeds and writes down mean and spread of the work, in $kT$. The numbers are invented.

| Speed | Mean | Spread |
| ----- | ---: | ---: |
| slow | 20.5 | 1.0 |
| middle | 22.0 | 2.0 |
| fast | 24.5 | 3.0 |

*(a)* Find $\Delta A$ from each row with the rule for bells.

*(b)* Does the agreement test anything, or did the formula put it in?

*(c)* A fourth row has the mean 26.0 and the spread 2.0. What does it give? Name two things that may have gone wrong.

*(d)* Predict the mean work of *closing*, if its spread is 2.0.
:::

::: exercise exr:ups-hot-water {level=2 kind=computation}
A chain with links of 0.4 nm hangs in water. A weight pulls at it with 5 pN, always the same.

*(a)* Which part of its length has it at 25 °C and at 80 °C, for links in space? For $y$ below 0.6 you may take $y/3$.

*(b)* Does the weight rise or sink when the water gets hot?

*(c)* A chain has 1000 links. By how many nanometres does the weight move?

*(d)* Which way would a steel wire move? What is the difference inside?
:::

::: exercise exr:ups-thirty-nanometres {level=2 kind=context views=true}
A thread is 30 nm long when it is straight, and its links have $b$ = 2 nm. The numbers are round ones. Use the curve for a chain in space in @fig:ups-force.

*(a)* How many links are there, and how far apart are the ends without a pull?

*(b)* What is $kT/b$ at 25 °C, in pN?

*(c)* Read from the figure which force brings the ends half of the length apart, and which one nine tenths.

*(d)* The hairpin of @sec:ups-six-rows opens at about 18 pN. How long is this thread at that force? Could one call it straight?
:::

## An evening each

::: exercise exr:ups-two-strokes {level=3 kind=derivation}
Lift the upper level of @sec:ups-lift from 1 to 2 $kT$ in two strokes, with a rest in between.

*(a)* Which pieces of work can come out, and with which shares?

*(b)* Compute the mean work, the waste and the mean of the factors.

*(c)* Prove for any levels: with a rest after each stroke, the mean of the factors of the whole is the product of the means of the strokes. Where do you need the rest?

*(d)* What becomes of the waste when you cut the lift into $M$ strokes, and $M$ is large? Look at @fig:ups-slow-fast for a guess, and give a reason with @eq:ups-bell.
:::

::: exercise exr:ups-three-counts {level=3 kind=derivation}
Three things can be counted: heads of a coin, grains in a drop, and packets in a spring.

*(a)* The mean number of packets in a spring is $n = 1/(\mathrm{e}^x - 1)$ with $x = \varepsilon/(kT)$. Use @eq:ups-energy to show that its variance is $n(1+n)$.

*(b)* Write the three variances side by side, each with its own mean: a coin with $p$, a count of grains with $\langle n\rangle$, a spring with $n$. Where do they agree?

*(c)* Compute mean and spread for $x = 1$. How large are they for 100 springs?

*(d)* For small $x$ the spread of one spring is as large as its mean. What does this say about a hot spring, if you look at it once?
:::

::: exercise exr:ups-no-turn-back {level=3 kind=derivation}
On squared paper a chain may go straight on, left or right after each link, each with the same chance. It may not turn back.

*(a)* What is the mean of $\vec b_i\cdot\vec b_{i+1}$, in units of $b^2$? And of $\vec b_i\cdot\vec b_{i+k}$?

*(b)* Find $\langle R^2\rangle$ for 2 and for 3 links.

*(c)* Show that for a long chain $\langle R^2\rangle$ comes close to $2Nb^2$.

*(d)* A chain with this rule and links of 0.4 nm looks from far away like an ideal chain with longer links. It has the same full length $Nb$. How long are the new links, and how many are there?
:::

::: exercise exr:ups-which-pulls {level=3 kind=computation}
The work of a pull is a bell with the mean waste $W$, in $kT$.

*(a)* Find its spread. How far below the mean lie the pulls that decide about the mean of the factors?

*(b)* How many spreads is this? Compute it for $W$ = 1, 3, 5 and 10.

*(c)* A bell has 7.9 %, 0.72 %, 0.078 % and 0.000 39 % of its area beyond 1.41, 2.45, 3.16 and 4.47 spreads on one side. How many pulls do you need to see *one* such pull?

*(d)* Compare with the table of @sec:ups-how-many. Why does the error for $W = 10$ hardly fall from 1000 to 10,000 pulls?
:::

::: exercise exr:ups-restless-clock {level=3 kind=derivation}
A counter counts flashes. Its clock is bad: the length of a look strays by the part $r$ of itself.

*(a)* Take a perfect clock first. What is the variance of a count with the mean $m$?

*(b)* Show that the bad clock gives the variance $m + (rm)^2$.

*(c)* The mean is 400 and the variance 800 (invented). How bad is the clock?

*(d)* Predict the quotient of variance and mean for $m$ = 100 and $m$ = 1600. Grains in clumps give a quotient above 1, too. How do you tell the two stories apart?
:::
