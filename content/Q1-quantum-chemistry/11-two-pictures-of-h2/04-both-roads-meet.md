---
title: Both roads meet
---

The first picture has an error with a name: too much of the ionic terms. The second one has the opposite error: none of them. A repair is near at hand. Chapter 7 says how, for it mixes a second function into the first.

## A second function for the first picture {#sec:pic-second-function}

What can we mix in? There is one more orbital, the difference $\psi_-$. Put *both* electrons into it and multiply out:
$$ \psi_-(1)\,\psi_-(2) = \frac{[\mathrm{A}(1) - \mathrm{B}(1)]\,[\mathrm{A}(2) - \mathrm{B}(2)]}{2 - 2S} = \frac{I - C}{2 - 2S} . $$ {#eq:pic-second-function}
The ionic terms keep their plus sign, and the covalent terms have a minus (@fig:pic-second-function).

::: figure fig:pic-second-function {fig=q1-11-second-function width=1}
Left, both electrons in the sum: four hills of one sign. Middle, both in the difference: the covalent corners have the other sign. Right, the first minus some of the second: the ionic corners get smaller and the covalent ones get larger.
:::

By itself this second function is hopeless. At 1.4 bohr its energy is +0.153 hartree. Two electrons there would be 31 eV above two free atoms. But a mixture can use it. *Take away* a little of it from the first one. On the ionic corners you take something away from something. On the covalent corners you take away something negative, and that adds. This is what we wanted.

Mixing whole arrangements of the electrons like this has a name, **configuration interaction**. A configuration is a list that says which orbitals are filled.

## One mixing for each road {#sec:pic-one-mixing}

And the second picture? It lacks ionic terms, so we add some: $C + \lambda I$. The number $\lambda$ is open, and the energy will choose it.

::: figure fig:pic-both-roads {fig=q1-11-both-roads-meet width=1}
Two roads. From above: one orbital for both, and take away a part of the second configuration. From below: one electron at each atom, and add a part of the ionic terms. The function at the end is the same. The number 0.11 belongs to functions of length 1. In the second configuration the pieces of such a function are about five times as large, so 0.11 of it changes the circles by much more than a tenth.
:::

::: derivation der:pic-one-mixing (Two roads, one function)
*Step 1. The first road.* Mix the second configuration with the number $c$, and sort by $C$ and $I$:
$$ \frac{C + I}{2 + 2S} + c\,\frac{I - C}{2 - 2S} = \frac{1}{2 + 2S}\,\bigl[(1 + t)\,C + (1 - t)\,I\bigr], \qquad t = -c\,\frac{1 + S}{1 - S} . $$

*Step 2. The second road.* $C + \lambda I$.

*Step 3. Compare.* The two are the same function, up to a number in front of the whole, when
$$ \lambda = \frac{1 - t}{1 + t} . $$ {#eq:pic-lambda}

*Step 4. The energy decides.* For every $t$ there is a $\lambda$, and the other way round. So both roads lead through the same set of functions. The variational principle looks for the lowest energy in this set. It finds the same function from both sides, and the same energy.
:::

Look at the two ends of @eq:pic-lambda. For $t = 0$, no mixing, $\lambda$ is 1: the first picture. For $t = 1$, $\lambda$ is 0: the second picture. The two books are two points on one line, and the best function lies between them.

Why is one mixing enough? There are only four products of A and B for two electrons. The combination $\mathrm{A}(1)\mathrm{B}(2) - \mathrm{B}(1)\mathrm{A}(2)$ changes its sign when you exchange the electrons, so it belongs to the triplet. The combination $\mathrm{A}(1)\mathrm{A}(2) - \mathrm{B}(1)\mathrm{B}(2)$ changes its sign when you exchange the *atoms*, so it cannot help a state that is equal on both sides. Two are left, $C$ and $I$. The two books are two pairs of axes on one sheet of paper.

::: example ex:pic-small-table (Both roads with a pencil)
*The question.* Do the two roads give the same number? Take unchanged atoms at 1.4 bohr.

*From above.* The configurations have −1.0909 and +0.1532, no overlap, and $H_{12} = 0.1403$. The mean is −0.4689 and half of the gap is 0.6221. So
$$ E = -\qty{0.4689}{} - \sqrt{\qty{0.6221}{}^2 + \qty{0.1403}{}^2} = -\qty{1.1066}{} . $$

*From below.* The normalized covalent and ionic functions have −1.1055 and −1.0279, $H_{12} = -1.0727$, and a large overlap, $S_{12} = 0.9611$. Now @eq:pic-heitler-london is no longer enough, and we need the equation of Chapter 7 for functions that overlap:
$$ (\qty{-1.10547}{} - E)(\qty{-1.02795}{} - E) = (\qty{-1.07268}{} - \qty{0.96105}{}\,E)^2 . $$
Its lower root is −1.1066.

*Does it make sense?* Yes, to the last figure. On the first road the energy went down by 0.0156, and on the second one by 0.0011. The two started at different heights and met.
:::

@fig:pic-mix-by-hand has the mixing with a slider. Go slowly from one end to the other, and watch the corners and the energy.

::: figure fig:pic-mix-by-hand {fig=q1-11-mix-by-hand width=1 interactive=mix-by-hand}
Move the mixing from the first picture to the second. Left the corners, right the energy at three distances. The lowest place lies between the two ends, and far away it moves to the end of the second picture.
:::

## How ionic is it? {#sec:pic-how-ionic}

::: example ex:pic-how-ionic (The weight at the best place)
*The question.* How much of the ionic terms does the best mixture have?

*The numbers.* Let the size of the atoms, the distance and the mixing all go to their best values. The program finds $\zeta = 1.194$, 75.7 pm and a depth of 4.03 eV. The second configuration has the number $c = -0.116$, and the overlap of the atoms is $S = 0.667$.

*The calculation.*
$$ t = \qty{0.116}{} \times \frac{\qty{1.667}{}}{\qty{0.333}{}} = \qty{0.58}{}, \qquad \lambda = \frac{1 - \qty{0.58}{}}{1 + \qty{0.58}{}} = \qty{0.26}{} . $$

*Read it.* The ionic terms have a weight of about a quarter of the covalent ones. The squares have the ratio $0.26^2 = 0.07$. The second configuration has only $0.116^2 = 0.013$ of the square of the first one.
:::

So is hydrogen "7 percent ionic", or is it "99 percent one orbital"? Both numbers come from *one* function. They use different axes. And there is one more warning. At this distance the normalized functions $C$ and $I$ have an overlap of 0.92. They are nearly the same function. To ask how much of the one and how much of the other is in the molecule is like asking a painter how much of the grey is light grey.

The count of halves needs no axes, and you can see it in @fig:pic-weights. At 1.4 bohr both electrons are in the same half in 50 percent of all looks for the first picture, in 36 percent for the second one, and in 41 percent for the mixture, all with their best size. Our best function with many terms has 42 percent. *The truth lies between the two books*, here about in the middle. Far away it goes to zero, and there it is with the second book.

::: figure fig:pic-weights {fig=q1-11-mixing-weights width=1}
Left, the number in front of the ionic terms, with that of the covalent ones set to 1. Right, how often both electrons are in the same half. The best size at each distance.
:::

::: figure fig:pic-table-of-weights {fig=q1-11-small-table-of-weights width=1}
Four functions in one table, at 1.4 bohr with the best size of each. The numbers on the corners are the weights, with the largest one set to 1.
:::

::: figure fig:pic-check-equal {fig=q1-11-check-equal-functions width=0.95}
For question 1 of the check. Four sets of weights on the four corners.
:::

::: check chk:both-roads-meet
1. Two of the four sheets in @fig:pic-check-equal are one and the same state. Which two, and why?
2. For a mixture $t$ is 0.5. How large is $\lambda$, and what is the ratio of the squares?
3. Far away $c$ goes to −1, and $S$ goes to zero. What are $t$ and $\lambda$ there, and what does this mean for two free atoms?
4. A page says: "Our calculation shows that the bond in $\ce{H2}$ is 7 percent ionic." What do you ask the author?
:::

Both roads end at 4.03 eV. The curve that is known says 4.75. Who has the rest?
