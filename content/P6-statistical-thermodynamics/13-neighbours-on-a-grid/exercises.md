---
title: Problems
---

All energies are in units of the price $\varepsilon_\mathrm{n}$, and $K = \varepsilon_\mathrm{n}/(kT)$. "Joined edges" means that the last square of a row or column is a neighbour of the first one.

::: exercise exr:nei-ring-of-three {level=1 kind=derivation}
**Count it first.** Three squares lie in a ring, so each is a neighbour of the other two.

*(a)* Write down all eight ways and their energies.

*(b)* Add up the sum for $K = 1$. With which share do all three agree?

*(c)* Test your sum with @eq:nei-ring.

*(d)* In a ring of four the squares can take turns, dark and light. Why is this not possible here?
:::

::: exercise exr:nei-energy-of-a-grid {level=1 kind=computation views=true}
A grid of 16 squares has joined edges.

*(a)* Draw four grids: one square dark and all others light; a dark block of 2 times 2; columns that are dark, dark, light, light; columns that take turns, dark, light, dark, light.

*(b)* Mark each break with a short line, and count. What is the energy of each grid?

*(c)* Read the block of 2 times 2 as four molecules on a surface. In which other way can four molecules lie with the same number of neighbours? Draw one with fewer.

*(d)* Which squares of your second grid can turn at no cost?
:::

::: exercise exr:nei-other-dice {level=1 kind=computation}
In a shop for games you find a die with eight sides.

*(a)* You turn a square that costs 4 only when you throw an eight. Which temperature is this? How many eights in a row do you need for a cost of 8?

*(b)* Will all 16 squares agree more often than with an ordinary die, or less often?

*(c)* You want to play at the change itself, at $kT = 2.269\,\varepsilon_\mathrm{n}$. Which chance must a turn have that costs 4? How do you make it with two digits from 00 to 99?
:::

::: exercise exr:nei-half-full {level=1 kind=computation}
A ring of four places on a surface has the bonus $b = 4$ for full neighbours.

*(a)* At which $x$ is the ring half full?

*(b)* Compute the five terms of @eq:nei-surface at this $x$, and the share of rings with 0, 1, 2, 3 and 4 full places.

*(c)* Do the same with $b = 1$. What did the bonus do to the middle, and what to the two ends?

*(d)* How large is the pull for $b = 4$ at 25 °C, in kJ/mol?
:::

::: exercise exr:nei-open-row {level=2 kind=derivation}
Cut a ring open. Now $N$ squares lie in a row with two ends, and there are $N-1$ pairs.

*(a)* Show that $Q = 2\,(2\cosh K)^{N-1}$. Begin with the colour of the first square, and then decide at each pair: equal or break.

*(b)* Compute $Q$ for four squares at $K = 1$, and test it by sorting the ways by their breaks: 0, 1, 2 and 3.

*(c)* The ring of four has 121.23. Where does the difference come from?

*(d)* Why does the open row need no condition of an even number of breaks?
:::

::: exercise exr:nei-heat-of-the-ring {level=2 kind=computation}
The ring of four has the energies $-4$, 0 and $+4$ with 2, 12 and 2 ways.

*(a)* Compute the mean energy at $kT = 0.9$, 1.0 and 1.1 $\varepsilon_\mathrm{n}$.

*(b)* Find the heat capacity at $kT = \varepsilon_\mathrm{n}$ from the first and the last value, in units of $k$.

*(c)* What does the mean energy come to when it gets hotter and hotter? And the heat capacity?

*(d)* The heat capacity has a hump, and a sheet with 32 squares on a side has a peak. What do both have in common with the hump of @eq:prt-hump, and what is new in the sheet?
:::

::: exercise exr:nei-chess {level=2 kind=context views=true}
Turn the price round: now neighbours that *differ* have $-\varepsilon_\mathrm{n}$, and equal ones $+\varepsilon_\mathrm{n}$.

*(a)* Draw the two best ways for 16 squares with joined edges.

*(b)* Take a chess board and turn over each square that lies on a white field. What happens to each pair of neighbours? Use this to show that the new grid has exactly the same sum $Q$ as the old one.

*(c)* So at which temperature does a large sheet of this kind lose its order? Is its mean mark an order parameter? If not, make a better one.

*(d)* Draw a ring of three with the new price. What is its lowest energy, and how many ways have it?
:::

::: exercise exr:nei-average-other-grids {level=2 kind=computation}
The average neighbour can be used on each grid, if you only know the number $z$ of neighbours.

*(a)* Show that it puts the change at $kT_\mathrm{c} = z\,\varepsilon_\mathrm{n}$.

*(b)* Compute this for a row, a sheet of squares and a grid in space. Which of these three can you compare with something exact, and what comes out?

*(c)* Where would you look for the true change in space: near 0.6 of the estimate, near 0.8, or above 1? Give a reason. No formula is known.

*(d)* Suppose that each square were a neighbour of *all* others, each with a tiny price. Would the average neighbour be good or bad then?
:::

::: exercise exr:nei-two-kinds {level=2 kind=derivation}
A surface has two kinds of places, equal numbers of each, and no neighbours count. A place of the first kind has the factor $x$, one of the second kind $9x$, because the molecule is held better there.

*(a)* Show that the share of full places is
$$ \theta = \frac12\left(\frac{x}{1+x} + \frac{9x}{1+9x}\right). $$

*(b)* At which $x$ is the surface half full?

*(c)* The surface is 10 % full at $x = 0.0238$ and 90 % full at $x = 4.66$. By which factor must the pressure rise? Compare with a surface that has one kind of places.

*(d)* A measured curve rises over a *smaller* range than that of one kind of places. Can a mixture of places explain this? What can?
:::

::: exercise exr:nei-boiling-line {level=2 kind=context}
On the grid the middle of the two densities is always one half. For carbon dioxide it is 0.5910, 0.5463, 0.5026 and 0.4692 g/cm³ at 219.95, 250.03, 280.04 and 303.17 K [@nistgas2026].

*(a)* Why must it be one half on the grid? Think of turning over all squares.

*(b)* By how much does the middle of carbon dioxide fall for each kelvin, in the first, second and third step?

*(c)* Go on with a straight line to the top at 304.13 K. Which density do you expect there? The data have 0.4676.

*(d)* What do real molecules do that places on a grid cannot, so that the middle moves? Name one thing in the liquid.
:::

::: exercise exr:nei-helix-forty {level=2 kind=computation}
A thread has 40 links, with a start of $a = 1/1000$ and a step of $s = 1$. Use the rule of one wound piece.

*(a)* How many pieces are possible, counted with their places? What is $q$?

*(b)* Which share of the threads has a wound piece? For $s = 1$ the mean length of a piece is $(n+2)/3$. Which share of all links is wound?

*(c)* From which length on have more than half of the threads a wound piece at $s = 1$?

*(d)* A chemist changes one link in the middle of a thread, so that this link can never be wound. What does this do to a thread of 40 links, compared with two threads of 20?
:::

::: exercise exr:nei-is-this-a-test {level=2 kind=data}
**Is this a test?** An author writes an equation for a fluid. Near the top it has a term with the power 0.325 built in. The equation is fitted to 700 measured densities, and it fits them well. Then the author draws the difference of the densities on paper with powers of ten, computed from the equation, and reads the slope 0.325.

*(a)* Does the drawing show that the fluid has the power 0.325?

*(b)* The equation fits the measured points well. Is *this* a test of the power? What else would you have to try?

*(c)* Our lab took its numbers from an equation, too (@lab:nei-carbon-dioxide-near-the-top). Which of its two results is safe: "not 1/2", or "0.350"? Give the reason.

*(d)* Describe a test that could go wrong for the power 0.325.
:::

::: exercise exr:nei-one-half {level=3 kind=derivation}
Near its change the average neighbour gives a small mark $m$. Find how small.

*(a)* Write $T_\mathrm{c}$ for the change of the average neighbour, so $4\varepsilon_\mathrm{n} = kT_\mathrm{c}$. Show that $m = \tanh y$ with $y = m\,T_\mathrm{c}/T$.

*(b)* For small $y$ is $\tanh y \approx y - y^3/3$. Find $m^2$.

*(c)* Set $T = (1-d)\,T_\mathrm{c}$ with a small $d$, and show that $m \approx \sqrt{3d}$.

*(d)* A program solves the full equation for $d = 0.01$ and gets 0.1725, and for $d = 0.1$ it gets 0.525. How good is your formula?
:::

::: exercise exr:nei-partner {level=3 kind=derivation}
Where is the change of the flat sheet? In 1941 Hendrik Kramers and Gregory Wannier found the place without the sum itself [@deoliveira2025]. They saw that a cold sheet and a warm sheet are partners. Take a large sheet of $N$ squares with $2N$ pairs, and forget its edge.

*(a)* *Cold.* Begin with one colour, and draw a line around each island. If all lines together have the length $\ell$, the grid has $\ell$ breaks. Show that $Q = 2\,\mathrm{e}^{2NK}\sum \mathrm{e}^{-2K\ell}$, where the sum runs over all drawings of closed lines.

*(b)* *Warm.* For one pair write $u$ for the product of its two marks. Show that $\mathrm{e}^{Ku} = \cosh K\,(1 + u\tanh K)$ for $u = 1$ and for $u = -1$.

*(c)* Now $Q$ is a sum over all ways of a product of $2N$ such brackets. Multiply out. Each term picks some pairs, and you can draw each picked pair as a short line. In the sum over all marks a term is zero as soon as one square has an odd number of lines. Why? So here, too, only closed lines are left, and $Q = 2^N(\cosh K)^{2N}\sum(\tanh K)^{\ell}$.

*(d)* The same drawings, with $\mathrm{e}^{-2K}$ in the cold sum and $\tanh K$ in the warm one. A cold sheet with $K$ is the partner of a warm one with $K'$ if $\mathrm{e}^{-2K} = \tanh K'$. Suppose that there is *one* change only. Then it must be its own partner. Solve $\mathrm{e}^{-2K} = \tanh K$.
:::

::: exercise exr:nei-alloy {level=3 kind=context}
Two metals A and B are mixed, half and half. Their atoms sit on a net in which each atom has eight neighbours: the corners and the middles of cubes (@fig:nei-alloy). A pair A with B has a lower energy than the mean of a pair A with A and a pair B with B.

*(a)* What are the two best ways to fill the net?

*(b)* Call the corners "white fields" and the middles "black fields". How does this problem become the grid of @def:nei-grid-energy? Use @exr:nei-chess.

*(c)* At some temperature 80 % of the A atoms sit on corners. Define an order parameter that is 1 for perfect order and 0 for chance, and compute it.

*(d)* Where does the average neighbour put the change? In the 1930s this was the first theory of order in alloys. Is its temperature too high or too low?

*(e)* What happens in the cold if a pair A with B is *dearer* than the mean of the other two? Which figure of this chapter shows it?
:::

::: figure fig:nei-alloy {fig=p6-13-problem-alloy width=1}
For @exr:nei-alloy. Two metals on one net, in order on the left and by chance on the right. Each atom in the middle of a cube has eight neighbours at its corners.
:::

::: exercise exr:nei-island {level=3 kind=estimation}
Guess the change of the flat sheet from the edge of an island. An island has an edge of $L$ steps, and each step costs $2\varepsilon_\mathrm{n}$.

*(a)* Follow the edge step by step. At each corner it can go straight on, to the left or to the right. How many forms has an edge of $L$ steps at most, if it begins at a given point?

*(b)* Multiply the number of forms with the factor. At which temperatures do long edges have less and less weight, and at which more and more?

*(c)* What do you get for $kT_\mathrm{c}$? Compare with 2.269.

*(d)* Do the same for a piece in a row. How many "steps" has its edge, and in how many places can its second end lie? Which temperature comes out?
:::

::: exercise exr:nei-oxygen {level=3 kind=data}
Haemoglobin has four places for oxygen. From 10 to 90 % full the pressure must rise by a factor of 81 if the places know nothing of each other, and in blood by a factor of about 5.1 (@ex:hbn-factor-81).

Here is the factor for four places with a bonus $b$ for full neighbours:

| Bonus $b$ | 1 | 4 | 5 | 9 | 12 | 13 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| ring, each place has 2 neighbours | 81 | 12.4 | 9.9 | 6.2 | 5.2 | 5.0 |
| all touch, each place has 3 neighbours | 81 | 6.1 | 5.0 | 3.7 | 3.4 | 3.4 |

*(a)* Which bonus does blood need in each of the two models? How large is the pull in kJ/mol at 37 °C, where $RT = 2.579$ kJ/mol?

*(b)* Write down the five terms of $q$ for four places that all touch.

*(c)* Both models can give 5.1. Which of them is right? Can this number decide?

*(d)* The iron atoms of two places are 2.4 nm or more apart (@sec:hbn-halves), and an oxygen molecule is 0.12 nm long. Is it likely that the oxygen molecules pull at each other? What could "neighbour" mean here?
:::
