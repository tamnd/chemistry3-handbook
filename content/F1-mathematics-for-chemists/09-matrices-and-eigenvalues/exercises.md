---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, squared paper, and a calculator with roots. In every problem the last step is the same: put your arrow back into the matrix and see whether it stays.

## First steps

::: exercise exr:eig-image-square {level=1 kind=computation views=true}
@fig:eig-prob-squares shows what three matrices make of the unit square. The blue side is where (1, 0) went, and the red-brown side is where (0, 1) went.

1. Write down the three matrices, and find their determinants. Compare each one with the area that you count.
2. Say in words what each matrix does to the sheet, without a number.
3. Find for each picture one arrow that keeps its line. Look first, and check it with the table.
:::

::: figure fig:eig-prob-squares {fig=f1-09-prob-squares width=1}
For @exr:eig-image-square. The unit square is dashed, and its image has two coloured sides.
:::

::: exercise exr:eig-three-tables {level=1 kind=computation}
Find both eigenvalues and an arrow for each. Test the numbers with the sum and the product.

1. rows (3, 1) and (1, 3);
2. rows (5, 2) and (2, 2);
3. rows (1, 2) and (0, 3).

In which of the three do the two arrows stand at a right angle? Could you have said so before?
:::

::: exercise exr:eig-which-arrow {level=1 kind=estimation}
One and the same matrix has worked on the five arrows of @fig:eig-prob-arrows. The thin arrow went in, and the thick one came out. Nobody tells you the matrix. Which two of the five are eigenvectors? Estimate their eigenvalues from the lengths.
:::

::: figure fig:eig-prob-arrows {fig=f1-09-prob-arrows width=1}
For @exr:eig-which-arrow. Five arrows and what one matrix makes of them.
:::

::: exercise exr:eig-two-orders {level=1 kind=context}
A chemist needs B. In the flask is A, and in an hour half of the A turns into B. With a shake with another solvent she can take out nine tenths of the A, and the B stays in the flask. She has time for one hour of reaction and one shake.

Write both steps as a matrix for (A, B). Multiply them in both orders, and start with 100 mmol of A. How much B does she have in the end, and how much A is still in the flask? Which order does she choose, and what would a different aim be, for which the other order is better?
:::

::: exercise exr:eig-slowest {level=1 kind=estimation}
In a chain A → B → C → D the rate constants are 2.0, 0.030 and 0.50 per minute. Nobody measures anything before the end. After what time are 99 % of the molecules D? Estimate it in one line, and say which part of the chain you left out.
:::

::: exercise exr:eig-four-pictures {level=1 kind=data}
A student has drawn four "vibrations" of $\ce{CO2}$ (@fig:eig-prob-modes). Two of them are normal modes for which a table lists a wavenumber. One is a motion that no spectrum shows as a vibration, and one does not keep its form. Which is which? Which wavenumbers belong to the two?
:::

::: figure fig:eig-prob-modes {fig=f1-09-prob-modes width=1}
For @exr:eig-four-pictures. The arrows show how far each atom is moved at the start.
:::

## Two ideas

::: exercise exr:eig-there-and-back {level=2 kind=derivation}
The reaction A ⇌ B has the rate constant $k_\mathrm{f}$ for the way there and $k_\mathrm{r}$ for the way back.

1. Write the matrix of the slopes for ([A], [B]). Find its two eigenvalues with the sum and the product.
2. Find both arrows. What does each of them mean in the flask?
3. Show that every start comes nearer to the state of rest with the half-life $\ln 2/(k_\mathrm{f} + k_\mathrm{r})$, and not with a half-life of $k_\mathrm{f}$. Why does the way *back* make the mixture come to rest *faster*?
4. Use 0.020 and 0.030 per minute, and start with pure A. How much B is there in the end, and when is half of this reached?
:::

::: exercise exr:eig-three-places {level=2 kind=derivation}
In @der:eig-co2 we looked at the two bonds. Now take the places $x_1, x_2, x_3$ of the three atoms O, C and O.

1. Write the three accelerations and the matrix with three rows, with a minus in front as before.
2. Show that (1, 1, 1) is an eigenvector. What is its eigenvalue, and what does the molecule do?
3. Test (1, 0, −1), and find $q$ so that $(1, -q, 1)$ is an eigenvector. Take 12 and 16 for the masses.
4. Only the left oxygen is pushed: (1, 0, 0). Write this start as a sum of the three arrows. Which of the four pictures in @fig:eig-prob-modes is it?
:::

::: exercise exr:eig-cs2 {level=2 kind=data}
Carbon disulfide has the same shape as $\ce{CO2}$. A table lists 658 cm⁻¹ for its symmetric stretch and 1,535 cm⁻¹ for the antisymmetric one [@nistcs2vib2022]. The atom of ³²S has the mass 31.97 u.

1. How stiff is a bond of $\ce{CS2}$? Compare it with the 1,675 N/m of $\ce{CO2}$.
2. Predict the antisymmetric stretch from the 658. How far off is the model? Is it better or worse than for $\ce{CO2}$?
3. In both molecules the miss has the same sign. What does this tell you about the bonds?
:::

::: exercise exr:eig-far-levels {level=2 kind=derivation}
Two levels have a gap $\Delta$ that is much larger than the coupling $\beta$. Show with @eq:eig-levels that the lower one goes down by about $\beta^2/\Delta$. (For a small number $u$ the root $\sqrt{1 + u}$ is about $1 + u/2$.) Compare the short formula with the exact one for the gaps 5, 10 and 20, in units of the coupling. Mark your numbers in @fig:eig-prob-far-levels. How large is the share of the far orbital at a gap of 10?
:::

::: figure fig:eig-prob-far-levels {fig=f1-09-prob-far-levels width=0.85}
For @exr:eig-far-levels. How far the lower level goes down, for gaps between 0 and 20. The dashed curve is the short formula.
:::

::: exercise exr:eig-not-put-back {level=2 kind=computation}
Find the mistake. A friend has the matrix with the rows (1, 4) and (2, 3), and writes:

> The sum is 4 and the determinant is 3 − 8 = −5, so λ = 5 and λ = −1. For 5: x + 4y = 5x gives y = x, so the arrow is (1, 1). For −1: x + 4y = −x gives 4y = −2x, so the arrow is (1, −2).

Which line is wrong? Show it with one multiplication that needs none of the friend's work. What is the right arrow? What did the friend do with the two numbers 4 and 2, and how can you protect yourself from this slip?
:::

::: exercise exr:eig-unequal-shares {level=2 kind=computation views=true}
Two atoms have orbitals at −12 eV and −4 eV, and the coupling is −3 eV. The numbers are made up, but they are of the size that you find in molecules. Each atom brings one electron.

1. *With numbers.* Find the two new levels and both arrows, and the shares of the two atoms.
2. *With a picture.* Draw the four levels to scale, with lines from old to new and with the electrons. Write the shares beside the lines.
3. *With words.* Tell somebody who has never seen a matrix where the pair of electrons is, how much energy is gained, and what changes if each atom brings two electrons.
:::

::: exercise exr:eig-beat-reading {level=2 kind=data}
@fig:eig-prob-beat shows only the *first* of two equal pendulums on a string. The second one hung still at the start. The pendulum makes 0.80 swings per second.

1. When does it stand still for the first time, and when again?
2. How many swings per second do the two modes make? Find both periods.
3. How large are $\omega_0^2$ and $\kappa$?
:::

::: figure fig:eig-prob-beat {fig=f1-09-prob-beat width=1}
For @exr:eig-beat-reading. The place of one pendulum during 80 seconds.
:::

::: exercise exr:eig-heavy-carbon {level=2 kind=data}
Doctors use a breath test for a bacterium of the stomach. The patient drinks a little urea with carbon-13 in it. The bacterium makes carbon dioxide from the urea, and some minutes later the breath contains more ¹³CO₂ than before. An instrument can count the two kinds of carbon dioxide in one breath, because ¹²CO₂ takes light at about 2,349 cm⁻¹ and ¹³CO₂ at about 2,280 [@floresrangel2025].

1. Predict the 2,280 from the 2,349 and the masses. The springs do not change. The atom of ¹³C has the mass 13.003 u.
2. In @pit:eig-two-for-two we wanted a third number as a test. Is this one? Show that the coupling between the two bonds does not change your prediction.
3. What do you predict for $\ce{CO2}$ with two atoms of ¹⁸O, 17.999 u? And why can the 1,333 not tell ¹³C from ¹²C?
:::

## An evening each

::: exercise exr:eig-ring {level=3 kind=derivation}
Join the ends of a chain of three equal orbitals, as in @fig:eig-prob-ring. Now each orbital couples with both of the others.

1. Write the table, and find one eigenvector by looking at it.
2. Take any arrow whose three numbers have the sum zero. What does the table make of it? How many independent arrows of this kind are there? Choose two at a right angle.
3. Draw the levels. Compare the energy of two electrons in the ring and in the open chain. Then do the same for four electrons.
4. Which of the two rings would you rather try to make in a flask, C₃H₃⁺ or C₃H₃⁻? Each carbon has one orbital of this kind, and the neutral ring has three such electrons.
:::

::: figure fig:eig-prob-ring {fig=f1-09-prob-ring width=0.9}
For @exr:eig-ring. An open chain and a ring of three equal orbitals. Each line is a coupling.
:::

::: exercise exr:eig-equal-constants {level=3 kind=derivation}
In @der:eig-chain the two constants were different. Now let $k_1 = k_2 = k$.

1. Write the matrix, and look for its arrows. How many independent ones do you find for the eigenvalue $-k$? Where does the way of the section break down?
2. Nature does not stop at this place. Set $k_1 = k + h$ and $k_2 = k$ in @eq:eig-chain-b and let $h$ go to zero. What is [B]?
3. Put your result back into the rule for B and check it. When is B at its top, and how high is this top?
:::

::: exercise exr:eig-radon-chain {level=3 kind=context}
Air from a cellar is drawn through a filter, and the filter catches dust with atoms from the decay of radon. Let us start with 1,000 atoms of polonium-218 and nothing else. Polonium-218 becomes lead-214, this becomes bismuth-214, and this becomes lead-210. (Between the last two there is an atom that lives for less than a thousandth of a second. We leave it out.) The half-lives are 3.10, 27.06 and 19.71 minutes. Lead-210 has 22 years, and in an evening it is an end [@iaearadonchain2026].

1. Write the table with four rows. Read the eigenvalues from it without a calculation. Why may you do this here?
2. Which curve of @fig:eig-prob-four-boxes belongs to which atom? Give a reason for each.
3. After a long time only one of the arrows that die is left. Find it. Which ratio of bismuth-214 to lead-214 does it have?
4. The lead has the longer half-life of the two, and still there is more bismuth in the end. How can that be?
:::

::: figure fig:eig-prob-four-boxes {fig=f1-09-prob-four-boxes width=0.95}
For @exr:eig-radon-chain. Four kinds of atoms on one filter during three hours, computed from the half-lives.
:::

::: exercise exr:eig-unequal-pendulums {level=3 kind=computation}
Two pendulums on a string are never exactly equal. Then the two numbers on the diagonal of @eq:eig-pendulum-matrix are different, $\omega_1^2 + \kappa$ and $\omega_2^2 + \kappa$. Call half of their difference $d$.

1. Take over the triangle from @fig:eig-level-triangle. Which are its sides now?
2. The first pendulum starts. Show that at the best moment its swing has still the part $d/\sqrt{d^2 + \kappa^2}$ of its first size. (Split the start into the two modes, and let one of them get half a swing ahead.)
3. Compute this part for a first thread of 50 cm and a second one of 49.8, 49.0 and 48.0 cm. Use the loose string of @sec:eig-beats with $\kappa = 0.43$ per square second, and $\omega^2 = g/L$ with $g = \qty{9.81}{m/s^2}$.
4. @fig:eig-prob-unequal shows two of these cases. Which ones? What do you advise somebody who hopes to see a pendulum stand still?
:::

::: figure fig:eig-prob-unequal {fig=f1-09-prob-unequal width=1}
For @exr:eig-unequal-pendulums. The first pendulum on the loose string, with two different partners.
:::
