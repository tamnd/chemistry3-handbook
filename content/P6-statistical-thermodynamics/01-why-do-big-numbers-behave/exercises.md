---
title: Problems
---

The constant of Boltzmann and the gas constant are in the front of the volume. Say in each solution if your things are marked or alike. In this chapter they are always marked.

::: exercise exr:thr-nine-or-ten {level=1 kind=computation}
**Count it first.** Two dice, and then three dice.

*(a)* In how many ways do two dice show the sum 9? What is the chance?

*(b)* In how many ways do three dice show the sum 9? Begin with the third die: it shows 1, 2, 3 and so on, and the other two do the rest. Use the piles of @fig:thr-two-dice-table.

*(c)* With which number of dice is a 9 more likely?
:::

::: exercise exr:thr-birthdays {level=1 kind=estimation}
A school class has 30 pupils. How many of them have their birthday in the first half of the year? Give a number and a width. Would you be surprised by 19? By 25?
:::

::: exercise exr:thr-four-hundred {level=1 kind=computation}
You throw 400 squares of paper.

*(a)* What is the standard deviation of the number of dots, and of their share?

*(b)* Between which two numbers do about two of three throws lie?

*(c)* How many squares do you need, so that the share is only half as wide?
:::

::: exercise exr:thr-two-boards {level=1 kind=context views=true}
@fig:thr-problem-two-pictures shows two pictures of a box with sixteen places and eight atoms. Your instrument reads only one thing: how many atoms are in the left half.

*(a)* Write down what the instrument shows for each picture.

*(b)* How many ways has each of these readings? The left half has eight places, and the right half has eight.

*(c)* A classmate says: "Picture B is more probable than picture A." What is right in this sentence and what is wrong?
:::

::: figure fig:thr-problem-two-pictures {fig=p6-01-problem-two-pictures width=1}
Two pictures of a box with sixteen places. A dot is an atom, and the line in the middle divides the box into halves.
:::

::: exercise exr:thr-four-shares {level=2 kind=computation}
Half of all things are in state 1, a quarter in state 2, an eighth in state 3 and an eighth in state 4.

*(a)* Compute $\ln W$ for each thing with @eq:thr-shares. Then write the result as a number times $\ln 2$. What do you notice?

*(b)* Count $W$ for eight things in full. How far is the formula from it?

*(c)* For 800 things the count gives $\ln W = 960.7$. How far is the formula now, in percent?
:::

::: exercise exr:thr-two-throws {level=2 kind=derivation}
You throw $N_1$ squares and I throw $N_2$ squares. We add our dots.

*(a)* The spread of your number is $\tfrac12\sqrt{N_1}$ and that of mine $\tfrac12\sqrt{N_2}$. Find the spread of the sum from the rule that squares of spreads add.

*(b)* Compare it with one throw of $N_1 + N_2$ squares. Must the two agree?

*(c)* We do not add our dots, but we take the *difference*, your number minus mine. What is its spread now?
:::

::: exercise exr:thr-mixing {level=2 kind=derivation}
A wall divides a vessel. On the left are $n_1$ moles of helium, and on the right are $n_2$ moles of argon, at the same temperature and the same pressure. The wall is taken away.

*(a)* By which factor does the room of each helium atom grow? Use the shares $x_1$ and $x_2$ of the two gases.

*(b)* Add up the gain of entropy of both gases, and show that for one mole of mixture it is $-R(x_1\ln x_1 + x_2\ln x_2)$.

*(c)* Compute it for 80 % helium and 20 % argon.

*(d)* Compare with @eq:thr-shares. Why is it the same sum?

*(e)* Now there is helium on both sides. What does the calculation say, and what do you expect? You need not solve this contradiction. Chapter 4 does it.
:::

::: exercise exr:thr-election {level=2 kind=context}
A newspaper asks 1000 people, and 520 of them are for a new bridge. It writes: "A clear majority wants the bridge."

*(a)* Suppose the whole town is divided exactly half and half. How wide is the result of 1000 random people?

*(b)* How many widths is 520 away from 500? In a town divided half and half, a result of 520 or more comes in 11 % of all such polls. Is the majority clear?

*(c)* How many people must they ask, so that 2 % is two widths?

*(d)* The people were asked in front of the building office. Does a larger number help against this?
:::

::: exercise exr:thr-quarter-minute {level=2 kind=data}
In their paper Rutherford and Geiger print five minutes of their record as an example [@rutherford1910, p. 700]. We added the counts in pairs, so each number stands for a quarter of a minute: 10, 8, 5, 2, 7, 9, 8, 6, 9, 4, 4, 7, 10, 4, 7, 8, 11, 8, 9, 14.

*(a)* Compute the mean and the variance (divide by 20).

*(b)* Compute the ratio of the two, and how far it may stray with 20 intervals. Is this pure chance?

*(c)* The counts for an eighth of a minute have the mean 3.75. By which factor does the *relative* spread get smaller when the time is doubled?
:::

::: exercise exr:thr-ink {level=2 kind=data views=true}
Three hundred specks of ink start in the middle of a long, narrow dish of water. Each speck makes steps to the left or to the right at random. @fig:thr-problem-ink shows the dish from above at three times. The order of the pictures was mixed up.

*(a)* Which picture is the first, and which is the last?

*(b)* Look at the dish from the side. Draw for each picture how dark the water is along the dish, as a curve.

*(c)* The pictures belong to 25, 100 and 400 steps. A speck that made $M$ steps is $2\times$(steps to the right) $-\,M$ steps away from the start. Show that the width of the cloud is $\sqrt M$ steps, and compute it three times.

*(d)* Does any speck "know" that there is clear water at the ends?
:::

::: figure fig:thr-problem-ink {fig=p6-01-problem-ink width=1}
Three hundred specks of ink in a long dish, seen from above, at three times. The pictures were computed with random steps, and their order was mixed up.
:::

::: exercise exr:thr-ten-atoms {level=2 kind=estimation}
Ten atoms fly in a box of 1 µm. Estimate how often you find all ten in the left half.

*(a)* Which share of all looks shows them there?

*(b)* An atom flies about 400 m/s. How long does it need to cross the box? Take this time as the time after which a new look is really new.

*(c)* How long do you wait? And with 100 atoms?
:::

::: exercise exr:thr-neighbours {level=3 kind=derivation}
A thousand squares have the largest number of ways at 500 dots.

*(a)* Show that $W(501)/W(500) = 500/501$, without computing any factorial.

*(b)* Show with the same idea that $W(510)/W(500)$ is about $\mathrm{e}^{-0.2}$. The exact value is 0.8189.

*(c)* The even split by itself has 2.5 % of all ways. Estimate how many splits around it you must take together to have 99.9 % of them.

*(d)* Which part of the 1001 splits is this? And for $10^{22}$ molecules?
:::

::: exercise exr:thr-tenth-percent {level=3 kind=estimation}
Open a jar of 1 cm³ in still air of 25 °C and 1 bar. On average it holds $2.4\times10^{19}$ molecules, and they come and go.

*(a)* How large is the spread of their number? Use that each molecule of the room is in the jar with a tiny chance (@eq:cha-root).

*(b)* How many widths away is a jar with 0.1 % too few molecules?

*(c)* The chance falls as $\mathrm{e}^{-z^2/2}$ for a gap of $z$ widths. Write the chance of (b) as a power of ten.

*(d)* How small must a cube be, so that it misses 0.1 % or more in about a third of all looks?
:::

::: exercise exr:thr-red-beads {level=3 kind=derivation}
Ten beads lie in a row. Some are red and the others are white, and no two red beads may touch. @fig:thr-problem-beads shows one allowed row and one that is not allowed.

*(a)* In how many ways can you place exactly three red beads? Hint for the start: put down the seven white ones first, and look at the gaps.

*(b)* Show that for $r$ red beads in $N$ places the number is $\binom{N-r+1}{r}$.

*(c)* Now the number of red beads is free. Let $F_N$ be the number of allowed rows with $N$ beads. Show that $F_N = F_{N-1} + F_{N-2}$, and find $F_{10}$.

*(d)* Compare with the $2^{10}$ rows without the rule. How much entropy does the rule cost for one bead, in units of $k$?
:::

::: figure fig:thr-problem-beads {fig=p6-01-problem-two-colours width=1}
Two rows of ten beads. The first one obeys the rule that no two red beads touch. The second one does not.
:::

::: exercise exr:thr-bag {level=3 kind=data}
A bag has 30 squares of paper, and the dots were painted with thick ink. Twenty throws gave 16, 14, 18, 19, 21, 19, 15, 17, 23, 15, 17, 18, 22, 16, 16, 18, 21, 18, 13 and 24 dots. (These numbers are invented, with random numbers of a program.)

*(a)* Is the bag fair? Compute the mean, and say how many spreads of the mean it is away from 15.

*(b)* Estimate the chance that one square lands with the dot up, with its error.

*(c)* Are all ways still equally likely? Find the chance of one given way with $k$ dots.

*(d)* The way with 30 dots is now the most likely single way. Why do you never see it?
:::
