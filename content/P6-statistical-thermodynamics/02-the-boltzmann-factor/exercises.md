---
title: Problems
---

The constant of Boltzmann and the gas constant are in the front of the volume. The lowest level of a molecule has the energy zero. Molecules and players are marked, and packets and squares are alike.

::: exercise exr:bol-three-and-four {level=1 kind=computation}
**Count it first.** Three players share four squares.

*(a)* How many ways are there with nothing in the hand of the first player? With 1, 2, 3 and 4?

*(b)* How many ways are there in all?

*(c)* How many players are empty, on average?

*(d)* An even circle is not possible. In how many ways is the circle as even as it can be?
:::

::: exercise exr:bol-short-ladder {level=1 kind=computation}
A molecule has only the levels 0, 1 and 2, with equal steps. In a store each step keeps one half.

*(a)* Find the shares of the three levels.

*(b)* What is the mean energy, in steps?

*(c)* How large can the mean energy get when the store becomes hotter and hotter?
:::

::: exercise exr:bol-match {level=1 kind=context views=true}
@fig:bol-problem-match shows three samples of one molecule in two languages. On the left are twenty molecules on their ladder, and on the right are three curves.

*(a)* Which curve belongs to which sample?

*(b)* Order the samples from cold to hot.

*(c)* One of the three ladders was drawn for a temperature at which $kT$ is just one step. Which one?
:::

::: figure fig:bol-problem-match {fig=p6-02-problem-match width=1}
Three samples of one molecule. Left: twenty molecules of each on the ladder. Right: the share of the lowest level that each higher level has, as three curves.
:::

::: exercise exr:bol-one-kj {level=1 kind=computation}
Two states of a molecule lie 1.0 kJ/mol apart.

*(a)* How many molecules are in the upper state for each hundred in the lower one, at 300 K?

*(b)* At which temperature are there fifty?

*(c)* A second pair lies 2.0 kJ/mol apart. Find its number for 300 K from your answer to (a), without a new exponential.
:::

::: exercise exr:bol-zero-two-three {level=2 kind=computation}
A molecule has the levels 0, 2 and 3. Six of them share six units.

*(a)* Find all distributions and their ways.

*(b)* Compute the mean number of molecules on each level.

*(c)* Which exchange of molecules keeps the energy on this ladder? Write the condition for the top.

*(d)* In a crowd without end with one unit for each molecule the shares are 58.3, 25.2 and 16.5 %. Find the share for one unit from two pairs of levels, and test your condition.
:::

::: exercise exr:bol-iodine-lines {level=2 kind=data}
A spectrum shows how many molecules of iodine are on each level of the shaking. The step is $\varepsilon/k = 306.9$ K. The numbers are invented.

| Level | 0 | 1 | 2 | 3 | 4 |
| ------------ | -----: | -----: | -----: | -----: | -----: |
| Sample A | 1000 | 410 | 168 | 69 | 28 |
| Sample B | 1000 | 410 | 300 | 75 | 30 |

*(a)* Find the temperature of sample A from the first two levels. Then use the levels 0 and 4.

*(b)* Do the same for sample B with the levels 0 and 1, and then with 1 and 2.

*(c)* What do you write in your report about sample B?
:::

::: exercise exr:bol-mountain {level=2 kind=estimation}
The air is a crowd in the pull of the Earth. A mole of air weighs 28.97 g. Take 273 K at all heights.

*(a)* What does it cost to lift one mole of air by 8.8 km, the height of the highest mountain? Compare it with $RT$.

*(b)* Which share of the density at the sea is left up there?

*(c)* Name two things that this picture leaves out. For each of them say if the true number is larger or smaller, or that you cannot tell.
:::

::: exercise exr:bol-double-grain {level=2 kind=derivation}
One of Perrin's larger grains falls to 0.549 for each 30 µm at 20 °C, by the calculation in @ex:bol-grains.

*(a)* Show that a grain with twice the radius falls to $0.549^8$, and compute this.

*(b)* At which height is half of the single grains left, and half of the double ones?

*(c)* The cell is 100 µm high. Why did Perrin take so much trouble to sort his grains by size?
:::

::: exercise exr:bol-add-constant {level=2 kind=derivation}
A friend measures all energies from the floor of the laboratory, and you measure them from the lowest level. Your friend's energies are all larger by the same amount $c$.

*(a)* Show that you both find the same shares.

*(b)* Show it a second time with the store: what does the constant do to its ways?

*(c)* Does the same hold when all energies are *multiplied* by a number?
:::

::: exercise exr:bol-town {level=2 kind=context}
Somebody writes in a newspaper: "Physics has proved that a free market must make a few people rich." The proof is our game.

*(a)* What did the game show, in one sentence?

*(b)* Name three rules of the game that do not hold for people and money.

*(c)* In the game the rich become poor again (@fig:bol-shape-stays). What does this say about the word "must"?
:::

::: exercise exr:bol-one-or-ten {level=2 kind=data views=true}
@fig:bol-problem-one-player shows one player of the game with 30 squares, at 40 moments with 20 draws between them. Beside it are three sets of bars.

*(a)* Which set of bars was made from this line?

*(b)* In what share of the moments was the player empty? The count over all ways says 0.23.

*(c)* The mean of the line is 2.2 squares. Why is it not 3?

*(d)* You could look at one player for a long time, or at many players for a moment. When do both give the same bars?
:::

::: figure fig:bol-problem-one-player {fig=p6-02-problem-one-player width=1}
Left: the squares of one player at 40 moments. Right: three sets of bars for 0 to 4 and for 5 or more squares. Only one of them belongs to the line. A program drew the game.
:::

::: exercise exr:bol-two-kinds {level=3 kind=derivation}
Solid A has 100 places with packets of one unit. Solid B has 100 places with packets of *two* units. They touch and share 200 units.

*(a)* In a large solid a place keeps the share $x$ for each unit. Then a place in A has $x/(1-x)$ packets on average. (The sum behind this is in F1.) How many packets has a place in B?

*(b)* Write the condition that all energies add up to two units for each pair of places. Show that $5x^2 + x - 2 = 0$.

*(c)* Find $x$ and the energies of A and B. Compare with the count, 118 and 82.

*(d)* Which solid has more energy? Why is this no contradiction to "equal temperature"?
:::

::: exercise exr:bol-four-levels {level=3 kind=derivation}
A crowd on the levels 0, 1, 2 and 3 has one unit of energy for each molecule.

*(a)* Write down two exchanges that keep the energy. Show that their conditions together give one factor $x$ for all three steps.

*(b)* Show from the energy that $x^2 + 2x^3 = 1$.

*(c)* Find $x$ to three digits by trying, and then the four shares.

*(d)* The ladder 0, 2, 3 of @exr:bol-zero-two-three has the same $x$, although the level 1 is missing there. Why?
:::

::: exercise exr:bol-how-many-draws {level=3 kind=estimation}
How long must you play before the start is forgotten? Ten players have 30 squares.

*(a)* What is the chance that one given player gives or takes in one draw? Leave out the draws in which nothing moves for want of a square.

*(b)* The number of squares of a player walks at random, one step up or down. After $m$ moves it is about $\sqrt m$ away (@exr:thr-ink). The bars have a width of about 3.1 squares. How many draws does a player need to walk so far?

*(c)* How many draws do you need with 100 players and 300 squares?

*(d)* The even circle is one of 211,915,132 ways. If you play one draw each minute, how long do you wait on average until it comes back?
:::

::: exercise exr:bol-a-zero {level=3 kind=data}
You count grains at three heights, each 50 µm above the one before, in fifty looks each. You find 40, 9 and 0 grains. (The numbers are invented.)

*(a)* You want to draw $\ln n$ against the height. What happens with the third point?

*(b)* A friend leaves it out, because "zero is not a number for a logarithm". What is lost?

*(c)* How many grains does the factor of the first two heights predict for the third? For a rare event with the mean $m$ the chance of none is $\mathrm{e}^{-m}$. How likely was the zero?

*(d)* What would you do to get a better third point?
:::

::: exercise exr:bol-upside-down {level=3 kind=context}
In the material of a laser, light has lifted more molecules to an upper state than are left below.

*(a)* Put $n_j > n_i$ into @eq:bol-read-t. What sign does the temperature get?

*(b)* Take ten marked molecules that have only two states, 0 and 1. How many ways are there with an energy of 8 units, and how many with 9? What does @def:bol-temperature say about the temperature here?

*(c)* This crowd touches a normal store. In which direction does energy flow? Is the crowd "colder than zero" or "hotter than hot"?

*(d)* Why can a crowd on an endless ladder not do this?
:::
