---
title: The round trip by hand
---

You have a circle, a formula for the energy and a card. Now you walk. This section does each round for $\ce{HeH+}$ with all its numbers, and then $\ce{H2}$ in one step. In @sec:scf-lab-work you do it yourself.

## The formulas for two functions {#sec:scf-formulas}

For two functions, the long sum of @eq:scf-fock has only a few terms. Write it out once and you never need the four indices again. The density matrix has three different elements, and so has the Fock matrix:
$$ F_{11} = H_{11} + \tfrac12P_{11}(11|11) + P_{12}(11|12) + P_{22}\left[(11|22) - \tfrac12(12|12)\right] $$ {#eq:scf-f11}
$$ F_{22} = H_{22} + \tfrac12P_{22}(22|22) + P_{12}(22|12) + P_{11}\left[(11|22) - \tfrac12(12|12)\right] $$ {#eq:scf-f22}
$$ F_{12} = H_{12} + \tfrac12P_{11}(11|12) + \tfrac12P_{22}(22|12) + P_{12}\left[\tfrac32(12|12) - \tfrac12(11|22)\right] $$ {#eq:scf-f12}

All brackets are fixed numbers. For $\ce{HeH+}$ they are $(11|22) - \tfrac12(12|12) = 0.5171$ and $\tfrac32(12|12) - \tfrac12(11|22) = -0.0369$. Compute them once and keep them.

The energy of the electrons comes from @eq:scf-half-sum. In terms of the tables it is
$$ E_\mathrm{el} = \tfrac12\left[P_{11}(H_{11} + F_{11}) + 2P_{12}(H_{12} + F_{12}) + P_{22}(H_{22} + F_{22})\right]. $$ {#eq:scf-energy-from-p}

Then comes the 2×2 problem of Chapter 7. The determinant of $\mathsf F - \varepsilon\mathsf S$ must be zero:
$$ (1 - S^2)\,\varepsilon^2 - (F_{11} + F_{22} - 2SF_{12})\,\varepsilon + F_{11}F_{22} - F_{12}^2 = 0. $$ {#eq:scf-quadratic}
Take the *lower* solution. The ratio of the coefficients is
$$ k = \frac{c_1}{c_2} = -\frac{F_{12} - \varepsilon S}{F_{11} - \varepsilon}, \qquad c_2 = \frac{1}{\sqrt{k^2 + 2kS + 1}}, \qquad c_1 = kc_2, $$ {#eq:scf-ratio}
and the new density matrix has $2c_1^2$, $2c_1c_2$ and $2c_2^2$.

## Five rounds for HeH⁺ {#sec:scf-five-rounds}

How do you begin? With the simplest wrong guess that there is: no push at all. All $P$ are zero, and $\mathsf F = \mathsf H$.

::: example ex:scf-heh-round-by-round (Five rounds)
*What is the energy of $\ce{HeH+}$ at 1.4632 bohr?* All numbers are computed with the four figures of the card and written with four or five.

*Round 1.* $\mathsf F = \mathsf H$. The numbers of the square equation are $1 - S^2 = 0.7968$, the sum $-2.6527 - 1.7318 + 2 \cdot 0.4508 \cdot 1.3472 = -3.1699$, and the product $4.5939 - 1.8149 = 2.7790$.
$$ \varepsilon = \frac{-\qty{3.1699}{} - \sqrt{\qty{10.0480}{} - \qty{8.8569}{}}}{\qty{1.5936}{}} = -\qty{2.6740}{} $$
Then $k = 6.65$, $c_1 = 0.929$ and $c_2 = 0.140$. An electron without a partner sits nearly all at the helium. $P$ is 1.7269, 0.2596 and 0.0390.

*Round 2.* Now there is a push.
$$ F_{11} = -\qty{2.6527}{} + \qty{1.1287}{} + \qty{0.1135}{} + \qty{0.0202}{} = -\qty{1.3903}{} $$
$$ F_{22} = -\qty{1.7318}{} + \qty{0.0151}{} + \qty{0.0809}{} + \qty{0.8929}{} = -\qty{0.7428}{} $$
$$ F_{12} = -\qty{1.3472}{} + \qty{0.3776}{} + \qty{0.0061}{} - \qty{0.0096}{} = -\qty{0.9731}{} $$
The place at the helium has lost half of its depth, because both electrons are there. The energy of this cloud is −4.1417 $E_\mathrm{h}$. The new level is −1.5044, with $k = 2.58$. The cloud flows back to the hydrogen: $P$ is 1.3342, 0.5166 and 0.2000.

You can follow the whole of round 2 in @fig:scf-round-one.

*Rounds 3, 4 and 5.*

| Round | Electrons at He, at the start | $E_\mathrm{el}$ | with the nuclei | $\varepsilon$ | $k$ |
| --- | --- | --- | --- | --- | --- |
| 1 | no push | | | −2.6740 | 6.65 |
| 2 | 1.844 | −4.1417 | −2.7748 | −1.5045 | 2.583 |
| 3 | 1.567 | −4.2263 | −2.8595 | −1.5880 | 2.396 |
| 4 | 1.533 | −4.2274 | −2.8605 | −1.5966 | 2.382 |
| 5 | 1.530 | −4.2274 | −2.8605 | −1.5973 | 2.381 |

The table comes from the program of @sec:scf-program, which keeps all its figures. On a page where you round each line, the last figure of a number can differ by one or two, as the level of round 2 does.

*The nuclei.* Their push is $2/1.4632 = 1.3669$ $E_\mathrm{h}$, and it is the same in each round.

*The result.* −2.8605 $E_\mathrm{h}$. With all figures in the integrals, a program gets −4.1419, −4.2265, −4.2275 and −4.2275 for the electrons, and −2.8607 $E_\mathrm{h}$ in the end. You lose 0.0002 by the four figures of the card.
:::

::: figure fig:scf-round-one {fig=q1-13-round-one width=1}
Round 2 with all its numbers. Three elements of $\mathsf P$ come in at the left. They make three elements of $\mathsf F$, a level and a ratio, and three new elements of $\mathsf P$ go out at the right.
:::

Look at the pattern in @fig:scf-rounds-converge. From round 3 on, each round makes the miss of the cloud about 13 times smaller. The miss of the energy gets smaller too, and by a much larger factor, about 170. Do you see how the two belong together? $13 \cdot 13 = 169$. The energy has its lowest place there, and near the bottom of a valley the height goes with the *square* of the distance.

::: figure fig:scf-rounds-converge {fig=q1-13-rounds-converge width=1}
How far each round is from the end, on a scale where each step down is a factor of ten. Purple: the number of electrons at the helium. Black: the energy. A straight line means the same factor in each round.
:::

What does the cloud look like? The table $\mathsf P$ holds all of it, and @fig:scf-density-as-a-map shows how a few numbers become a picture.

::: figure fig:scf-density-as-a-map {fig=q1-13-density-matrix-as-a-map width=1}
From three numbers to a cloud. $P_{11}$ belongs to the cloud at the helium, $P_{22}$ to the one at the hydrogen, and $P_{12}$ comes twice, for the cloud between them. The sum is the density of the two electrons.
:::

Count the electrons. Each atom gets its own part and half of the shared one: $P_{11} + P_{12}S = 1.530$ at the helium and $P_{22} + P_{12}S = 0.470$ at the hydrogen. The sum is 2, and this is a good check for each round. A neutral helium atom has two electrons. So in the bond it gives about half an electron to the proton (@fig:scf-cloud-of-heh). Take the half as a way of counting and not as a measurement, because the cut through the shared part is our choice.

::: figure fig:scf-cloud-of-heh {fig=q1-13-cloud-of-heh width=1}
The cloud of $\ce{HeH+}$ after the last round, along the axis and as 2000 dots drawn by chance from it. Most dots are around the helium, and the cloud reaches over to the proton.
:::

Is the ion bound? Compare with its parts. One helium atom in the same function has −2.6439 $E_\mathrm{h}$ and the proton has nothing. So the bond seems to be 0.217 $E_\mathrm{h}$, or 5.9 eV. Be careful here: our function was made for the molecule and is bad for the single atom. With large sets of functions for both, one determinant gives 0.071 $E_\mathrm{h}$, or 1.9 eV. The ion is bound, but a small set exaggerates by a factor of three.

## Another start {#sec:scf-another-start}

Now the question of the beginning. Put both electrons at the hydrogen, $P_{22} = 2$ and all else zero, which is absurd. What comes out?

| Start | first cloud | after 1 round | after 2 rounds | after 3 rounds |
| --- | --- | --- | --- | --- |
| no push | | −4.1419 | −4.2265 | −4.2275 |
| both at the helium | −3.9983 | −4.2231 | −4.2275 | −4.2275 |
| both at the hydrogen | −2.6890 | −4.2227 | −4.2275 | −4.2275 |

These are energies of the electrons in $E_\mathrm{h}$, with all figures. The answer to "Predict" is B. The end is the same, and the absurd start gets there *faster* than no push at all. Is this so strange? Both electrons at the hydrogen make a push at the wrong place. The next orbital avoids it and goes to the helium, which is where it should go. "No push" sounds more careful, but it is wrong in a way that lasts longer.

Do not make a law out of this. For $\ce{HeH+}$ all starts that we tried lead to one end. The swing in @sec:scf-swing shows that other molecules are not so patient.

## H₂ in one step {#sec:scf-h2-one-step}

For $\ce{H2}$ you need no rounds at all. The two atoms are equal, so the best orbital has equal parts of both: $c_1 = c_2$. You know the end before you begin, and what is left is to add up (@fig:scf-h2-one-step).

::: figure fig:scf-h2-one-step {fig=q1-13-h2-in-one-step width=1}
What the symmetry saves. For $\ce{HeH+}$ the coefficients come out of the rounds. For $\ce{H2}$ they are fixed by the two equal atoms, and the energy is one sum.
:::

::: example ex:scf-h2-one-round (Hydrogen)
*What is the energy of $\ce{H2}$ at 1.4 bohr?*

*The orbital.* $c_1 = c_2 = 1/\sqrt{2(1 + S)} = 0.5489$.

*One electron.* $h = \frac{H_{11} + H_{12}}{1 + S} = \frac{-1.1204 - 0.9584}{1.6593} = -1.2528$ $E_\mathrm{h}$.

*The push.* Write out $(\psi\psi|\psi\psi)$ with the four numbers of the card:
$$ J = \frac{(11|11) + (11|22) + 4(11|12) + 2(12|12)}{2(1 + S)^2} = \frac{\qty{0.7746}{} + \qty{0.5697}{} + \qty{1.7764}{} + \qty{0.5940}{}}{\qty{5.5066}{}} = \qty{0.6746}{} $$

*The sum.* The electrons have $2h + J = -2.5056 + 0.6746 = -1.8310$. The protons add $1/1.4 = 0.7143$.
$$ E = -\qty{1.1167}{}\ E_\mathrm{h} $$

*Check.* The level is $h + J = -0.5782$, and $\varepsilon + h$ is −1.8310 again. Two separate atoms have −1 $E_\mathrm{h}$. So the bond is 0.117 $E_\mathrm{h}$, or 3.2 eV. The exact energy at this distance is −1.1745, and the depth 4.7 eV.
:::

So the smallest calculation finds two thirds of the bond. Where the rest hides is the first question of the next section.

::: check chk:scf-rounds
1. @fig:scf-check-round has one round of a friend with $\ce{HeH+}$, and it has a mistake. Which *check* finds it, before you compute anything new?
2. In the first round $F_{11}$ is −2.65 and in the second −1.39. Which single term makes most of the difference?
3. Why does @eq:scf-quadratic have two solutions, and what is the upper one good for?
4. A friend finds −4.2275 $E_\mathrm{h}$ and says that this is the energy of the molecule. What is missing?
:::

::: figure fig:scf-check-round {fig=q1-13-check-round width=0.95}
For question 1 of @chk:scf-rounds. A page from a notebook, with one mistake.
:::
