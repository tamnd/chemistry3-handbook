---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. Use $RT = 2.479$ kJ/mol at 298 K. All of this is work on paper.

## First steps

::: exercise exr:cnf-count-chains {level=1 kind=computation}
How many choices does each chain have, and how many different shapes, if mirror images count as one?

- *(a)* Propane
- *(b)* Butane
- *(c)* Hexane. Write the choices as words such as "a + a".
- *(d)* Hexane again. Now take out all words in which + and − are neighbours.
:::

::: exercise exr:cnf-five-kilojoule {level=1 kind=computation}
A molecule has a best shape and a second one that lies 5 kJ/mol higher.

- *(a)* Which share does the second shape have at 298 K?
- *(b)* Which share does it have if it is a pair of mirror images?
- *(c)* Do (b) again for 200 K.
- *(d)* A friend says: "5 kJ/mol is much, so I leave the second shape out." When is this right?
:::

::: exercise exr:cnf-far-pull-missing {level=1 kind=context}
Two functionals give the energy of three shapes of heptane above the stretched one, in kJ/mol. The numbers are invented.

| Shape | A | B |
| --- | --- | --- |
| one bend | 3.7 | 2.6 |
| two bends | 7.3 | 4.3 |
| curled | 14.6 | 7.0 |

- *(a)* One of the two has no far pull. Which one?
- *(b)* Why does the difference grow from line to line?
- *(c)* Which of the two gives more stretched molecules?
:::

::: exercise exr:cnf-same-or-new {level=1 kind=data}
A search for the shapes of a small molecule stopped at four results. $A$, $B$ and $C$ are the rotational constants, and the last column is the turn of the middle bond. The numbers are invented.

| Result | Energy, kJ/mol | $A$, $B$, $C$ in MHz | Turn |
| --- | --- | --- | --- |
| 1 | 0.00 | 8210, 2950, 2610 | 178° |
| 2 | 2.31 | 7105, 3390, 2890 | 64° |
| 3 | 2.31 | 7104, 3390, 2890 | −64° |
| 4 | 2.29 | 7620, 3150, 2540 | 71° |

- *(a)* How many different shapes are there?
- *(b)* Which two are mirror images? How do you see it?
- *(c)* Results 2 and 4 have nearly the same energy. Why are they not the same shape?
- *(d)* Which $g$ does each shape get in @law:cnf-share?
:::

::: exercise exr:cnf-most-stable {level=1 kind=context}
This paragraph is invented. "The structure of the chain with six flexible bonds was drawn by hand and optimized with B3LYP/6-31G\*. All frequencies are real, so this is the most stable conformer. Its dipole moment is 2.35 D, in agreement with the measured value of the gas, 2.4 D."

- *(a)* Which conclusion is wrong, and what do real frequencies prove?
- *(b)* How many choices does the chain have at most?
- *(c)* Is the agreement of the dipole moments a proof of the shape?
- *(d)* Write two sentences that you would like to read in place of the first two.
:::

## A pencil and a little time

::: exercise exr:cnf-half-anti {level=2 kind=derivation}
Butane is 60 percent anti at 298 K. At which temperature is it exactly half?

- *(a)* Guess first: 350 K, 480 K or 800 K?
- *(b)* Derive a formula for the temperature at which one low shape and $g$ equal higher ones share the molecules half and half.
- *(c)* Put in 2.76 kJ/mol and $g = 2$.
- *(d)* What does your formula say for $g = 1$? Explain it in words.
:::

::: exercise exr:cnf-mean-dipole {level=2 kind=computation}
A molecule has three shapes. The numbers are invented.

| Shape | $G$, kJ/mol | Copies | Dipole moment, D |
| --- | --- | --- | --- |
| 1 | 0.0 | 1 | 1.2 |
| 2 | 2.0 | 2 | 3.0 |
| 3 | 6.0 | 1 | 5.0 |

- *(a)* Guess first: is the mean dipole moment nearer to 1.2 D or to 3.0 D?
- *(b)* Compute the shares at 298 K, and the mean of $\mu$.
- *(c)* An experiment gives the root of the mean of $\mu^2$. How large is it?
- *(d)* Which shape can you leave out, if 0.1 D is good enough?
:::

::: exercise exr:cnf-how-many-tries {level=2 kind=computation}
In our search for alanine the rarest valley was reached by six starts of 100.

- *(a)* How probable is it that 36 starts by chance would have missed it?
- *(b)* How many starts are needed, so that it is missed with a probability of 1 percent only?
- *(c)* Suppose that there is another valley, and that a start reaches it with the probability of 1 percent. How probable is it that our 100 starts missed it?
- *(d)* Our 36 starts by rule found five valleys that the 100 starts by chance did not. All of them have the hydrogen of the acid group turned to the other side. What does this say about the assumption behind @law:cnf-missed?
:::

::: exercise exr:cnf-two-methods-two-crowds {level=2 kind=data}
@fig:cnf-problem-hexane has the shares of the shapes of hexane by three lists. Here are the energies for pentane, in kJ/mol above the stretched shape. "Reference" are the good values of @sec:cnf-fifteen.

| Shape | Copies | Reference | MMFF94 | GFN2-xTB |
| --- | --- | --- | --- | --- |
| one bend | 4 | 2.57 | 3.08 | 2.37 |
| two equal bends | 2 | 4.02 | 5.77 | 5.08 |
| two opposite bends | 4 | 11.77 | 15.91 | 10.40 |

@ex:cnf-pentane-length says why the last shape has four copies.

- *(a)* Guess the error first: by how many of 100 does the share of the stretched shape differ between MMFF94 and the reference?
- *(b)* Compute the shares of the stretched shape with all three lists.
- *(c)* For which shape is the share of GFN2-xTB worse than its share of the stretched one?
- *(d)* Look at the bars for hexane in the figure. Which method is nearer to the reference for the shape with three equal bends?
:::

::: figure fig:cnf-problem-hexane {fig=q2-07-problem-hexane width=1}
For @exr:cnf-two-methods-two-crowds. Shares of the shapes of hexane at 298 K, from the energies of the reference, of MMFF94 and of GFN2-xTB. The shapes with a bump are left out.
:::

::: exercise exr:cnf-energy-or-gibbs {level=2 kind=computation views=true}
A molecule has two shapes. In shape A a hydrogen bond closes a ring. In shape B the molecule is open. By the energies A lies 1.5 kJ/mol *lower* than B. By the Gibbs energies at 298 K it lies 1.0 kJ/mol *higher*. The numbers are invented.

- *(a)* Compute the share of A with the energies.
- *(b)* Compute it with the Gibbs energies.
- *(c)* Which one do you compare with a measurement in the gas at 298 K?
- *(d)* Why does a ring with a hydrogen bond lose entropy? Explain it once with the motion of the atoms, and once with the wavenumbers of the vibrations.
- *(e)* What do you expect at 20 K?
:::

::: exercise exr:cnf-crystal-shape {level=2 kind=context views=true}
A student takes the places of the atoms of alanine from a crystal and optimizes them with B3LYP-D4 as a single molecule. After some steps a hydrogen atom has moved from the nitrogen to an oxygen. The student thinks that the program has an error.

- *(a)* What happened?
- *(b)* What does the free molecule lack that the crystal has?
- *(c)* Draw the energy against the place of this hydrogen atom, once for the crystal and once for the free molecule.
- *(d)* Name two ways to compute something that can be compared with the crystal.
:::

## An evening

::: exercise exr:cnf-the-crowd-wins {level=3 kind=derivation}
One shape lies low, and $n$ others lie higher by the same energy $E$.

- *(a)* Show that the share of the low shape is $1/(1 + n\,\mathrm e^{-E/RT})$.
- *(b)* How many higher shapes are needed so that half of the molecules are in them? Compute it for 5 kJ/mol at 298 K, and find the energy that belongs to $n = 1000$.
- *(c)* How far does the Gibbs energy of the mixture lie below that of the low shape, for twenty shapes at 5 kJ/mol?
- *(d)* A chain with $n_\mathrm b$ bonds has $n = 3^{n_\mathrm b} - 1$ higher shapes. Suppose that all of them lie at $E = n_\mathrm b \times 2$ kJ/mol. Show that a long chain is never mostly stretched at 298 K. At which price of one bond does this change?
:::

::: exercise exr:cnf-full-search {level=3 kind=estimation}
You want all shapes of a chain with 12 bonds that turn.

- *(a)* How many choices are there?
- *(b)* Estimate the time of a full search with one processor: 0.05 s for a shape with a force field, one minute with GFN2-xTB, three hours with a good functional.
- *(c)* Plan a funnel that ends within a week. How many shapes may enter each step?
- *(d)* The force field has an error of about 5 kJ/mol. How wide do you make the window after the first step, and what happens if it is too narrow?
- *(e)* Which shapes would you take out before the first step, without any energy?
:::

::: exercise exr:cnf-share-to-energy {level=3 kind=data}
In a gas at 298 K the signals of two shapes were measured. For each molecule in the upper shape there are $4.0 \pm 0.4$ in the lower one. Each shape occurs once. The numbers are invented.

- *(a)* Which difference of the Gibbs energy belongs to it?
- *(b)* Give the error of this energy. Why is it so much smaller than the error of a good calculation?
- *(c)* A calculation gives 1.5 kJ/mol, and its error is 1 kJ/mol. Does it agree with the measurement?
- *(d)* Later somebody finds that the upper shape is a pair of mirror images with the same signal. What changes in (a)?
- *(e)* The gas was cooled from 298 to 10 K within a millisecond, and the pass between the two shapes is 45 kJ/mol high. The signals were read in the cold. Which temperature belongs into the formula?
:::

::: exercise exr:cnf-one-group-on-a-ring {level=3 kind=data}
In methylcyclohexane the $\ce{CH3}$ group can point outward or stand upright (@sec:trn-shares). The measured energy of the upright shape is 7.3 kJ/mol above the other one [@booth1976]. MMFF94 gives 5.8 and GFN2-xTB 6.3 kJ/mol, both computed here.

- *(a)* Compute the share of the upright shape for each of the three numbers.
- *(b)* Which error of the energy would be needed to make the upright shape as common as one molecule in ten?
- *(c)* The ring has six bonds that turn. Why does @law:cnf-count not give $3^6 = 729$ shapes?
- *(d)* We made 200 starts by chance. With MMFF94 98 of them ended in the chair with the group outward, 33 in the chair with the group upright, and 69 in three twisted shapes that lie 26 to 32 kJ/mol higher. Are these numbers shares at 298 K? And how many starts are needed, so that the upright chair is missed with a probability of 1 percent only?
:::

::: figure fig:cnf-problem-axial {fig=q2-07-problem-axial width=0.9}
For @exr:cnf-one-group-on-a-ring. The two chairs of methylcyclohexane, with the group outward and upright.
:::
