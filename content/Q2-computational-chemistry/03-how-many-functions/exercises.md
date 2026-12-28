---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. Use 1 $E_\mathrm{h}$ = 2625.5 kJ/mol. All of this is work on paper.

## First steps

::: exercise exr:bas-count-three {level=1 kind=computation}
Count the functions of each molecule in STO-3G, 6-31G\*, cc-pVDZ and cc-pVTZ.

- *(a)* Ammonia, $\ce{NH3}$
- *(b)* Methanol, $\ce{CH3OH}$
- *(c)* Propane, $\ce{C3H8}$
- *(d)* Which share of the functions of propane in cc-pVTZ sits on the hydrogen atoms? Compare with cc-pVDZ.
:::

::: exercise exr:bas-star-or-plus {level=1 kind=context}
Someone tells you a task and a set. Is anything missing? If yes, what: functions for leaning or wide functions?

- *(a)* The angle of water in 6-31G
- *(b)* The energy that a chlorine atom gains with one more electron, in cc-pVTZ
- *(c)* The polarizability of methane in 6-31G\*
- *(d)* The length of the bond in $\ce{N2}$ in def2-TZVP
- *(e)* The pull between two neon atoms in cc-pVDZ
:::

::: exercise exr:bas-which-label {level=1 kind=context}
@fig:bas-problem-label has a table of exponents for hydrogen, without the name of the set.

- *(a)* How many functions does the set give to a hydrogen atom, and how many bells?
- *(b)* Which name fits: STO-3G, 6-31G, 6-31G\*\* or cc-pVDZ?
- *(c)* Which bell is the widest? Can the set describe an ion $\ce{H-}$ well?
:::

::: figure fig:bas-problem-label {fig=q2-03-problem-label width=0.9}
For @exr:bas-which-label. Exponents and weights of one set for hydrogen.
:::

::: exercise exr:bas-second-star {level=1 kind=computation}
Take 6-31G\* and 6-31G\*\* from the table of @sec:bas-ladder-energy.

- *(a)* Which functions does the second star add to water, and how many?
- *(b)* By how many kJ/mol does the energy fall?
- *(c)* The first star added five functions. How many kJ/mol did each of them bring on average? And each function of the second star?
- *(d)* Does (c) tell you which star is more important for a dipole moment? Look into the last column.
:::

::: exercise exr:bas-methods-paragraph {level=1 kind=context}
This paragraph is invented. "The structures of the two ions and of the pair of molecules were computed with B3LYP/6-31G\*. The binding energy of the pair is −31.2 kJ/mol. No correction was needed, because the method is well tested. The dipole moments were taken from the same runs and are given with four digits."

- *(a)* Name three things that you would criticize.
- *(b)* Which run do you ask for first?
- *(c)* Which sentence would you like to read in place of the third one?
:::

## A pencil and a little time

::: exercise exr:bas-one-fit-for-all {level=2 kind=derivation}
The function $\mathrm e^{-\zeta r}$ is narrower than $\mathrm e^{-r}$ by the factor $\zeta$.

- *(a)* Put $\zeta r$ in place of $r$ in the bell $\mathrm e^{-gr^2}$. Show that the exponent becomes $\zeta^2g$.
- *(b)* The three exponents of the inner shell of oxygen in STO-3G are 130.709, 23.8089 and 6.44361. Divide them by the exponents of the table in @sec:bas-why-bells. What do you find?
- *(c)* Which $\zeta$ belongs to it?
- *(d)* The three exponents of hydrogen in STO-3G are 3.42525, 0.623914 and 0.168855. Which $\zeta$ was taken here, and why is it not 1?
:::

::: exercise exr:bas-two-rungs {level=2 kind=computation}
The correlation energy of a molecule is −0.26500 $E_\mathrm{h}$ in cc-pVTZ and −0.28000 $E_\mathrm{h}$ in cc-pVQZ. The numbers are invented.

- *(a)* Guess first: is the end nearer to −0.285, −0.291 or −0.310?
- *(b)* Compute it with @eq:bas-two-rungs.
- *(c)* How far is cc-pVQZ from the end, in kJ/mol?
- *(d)* The next rung is computed and gives −0.28530. Is this what the formula says for $X = 5$?
- *(e)* Compute the end again from the rungs 4 and 5. Which of the two limits do you believe more?
:::

::: exercise exr:bas-jumping-dipole {level=2 kind=data}
Two friends quarrel about the dipole moment of water by HF. Both used "a triple zeta set". Anna has 2.159 D from def2-TZVP, and Ben has 2.026 D from cc-pVTZ. In def2-TZVPD, a set with 15 more functions than def2-TZVP, it is 1.986 D. In aug-cc-pVTZ it is 1.984 D.

- *(a)* Which kind of functions does the letter D at the end add? How do you see it in the numbers?
- *(b)* How far are Anna and Ben from the end?
- *(c)* The energies are −76.05900, −76.05713, −76.06124 and −76.06057 $E_\mathrm{h}$, in the same order. Who has the better energy? Does it help with the dipole moment?
- *(d)* A third friend says that 2.026 D is nearer to the measured 1.855 D and that Ben is therefore right. What do you answer?
:::

::: exercise exr:bas-too-strong {level=2 kind=data}
Two molecules are computed as a pair in three sets of one family. The table has the two sums for the binding energy in kJ/mol. The numbers are invented.

| Rung $X$ | Plain | Counterpoise |
| --- | --- | --- |
| 2 | −31.0 | −16.5 |
| 3 | −25.0 | −19.4 |
| 4 | −22.8 | −20.4 |

- *(a)* Compute the loan and the mean on each rung.
- *(b)* Between which two numbers would you look for the end? Why does the mean move so little?
- *(c)* Put the plain sums of the rungs 3 and 4 into @eq:bas-two-rungs, and then the counterpoise sums. Do the two estimates agree? What did you suppose?
- *(d)* A friend has only the plain sum of the rung 2 and writes "−31.0 kJ/mol". What do you ask for next, and what will it tell?
:::

::: exercise exr:bas-one-rises-one-falls {level=2 kind=context views=true}
Why can the HF energy only fall when functions are added, while the dipole moment can go up and down?

- *(a)* In a picture: draw a valley with the best mixture at its bottom. Add a second direction in which one may walk. Show why the lowest point cannot rise.
- *(b)* In words, for a friend who knows no quantum chemistry. You may use the cup made of squares.
- *(c)* In signs: the energy is a lowest value over all mixtures. What is the dipole moment?
- *(d)* Name one other number of a molecule for which there is a law like that of the energy, or say that you know none.
:::

::: exercise exr:bas-count-cube {level=2 kind=derivation}
In the ladder of Dunning an atom from boron to neon has, on the rung $X$, $X + 1$ functions of the kind s, $X$ sets of p, $X - 1$ sets of d, and so on, down to one set of the highest kind.

- *(a)* Test the rule for cc-pVDZ and cc-pVTZ.
- *(b)* The number of functions of such an atom is $n_X = \tfrac16(X+1)(X+2)(2X+3)$. Test it for $X = 2$ to 5.
- *(c)* A hydrogen atom has on the rung $X$ as many functions as a heavy atom on the rung $X - 1$. How many functions has water in cc-pV5Z?
- *(d)* For large $X$ the number grows as $X^3/3$. The missing part of the correlation energy falls as $1/X^3$. How many times more functions do you need to make it ten times smaller? What does this cost for a step that grows as $K^4$?
:::

## An evening

::: exercise exr:bas-one-night {level=3 kind=estimation}
A HF energy of ethanol takes 10 s in cc-pVDZ on your computer, and the time grows as $K^4$. You have one night of ten hours. The time is invented.

- *(a)* How many functions can the molecule have?
- *(b)* What is the largest set of the ladder of Dunning that ends before the morning?
- *(c)* You need the difference of two shapes, so there are two runs, and you also want to know whether the set is large enough. Which two sets do you choose?
- *(d)* The molecule is replaced by one that is three times as large. What now?
:::

::: exercise exr:bas-loan-grows {level=3 kind=estimation}
Two unbranched alkanes lie side by side. For each pair of $\ce{CH2}$ groups that touch, the true pull is 4 kJ/mol and the loan in a small set is 3 kJ/mol. The numbers are invented.

- *(a)* How large are the pull and the loan for 2, 6 and 20 pairs of groups?
- *(b)* The error in percent does not grow. Why is it a larger trouble for the long chains all the same? Think of the energy that keeps the chain straight, and of a second shape that you compare with.
- *(c)* One single long chain can fold in the middle, so that its halves lie side by side. Which shape does the small set favour, and by how much for 6 pairs of groups?
- *(d)* Why can you not use @eq:bas-counterpoise in (c)? Name two things that you can do.
:::

::: exercise exr:bas-another-method {level=3 kind=context views=true}
A set has been fitted so that HF energies become as low as possible for a given number of functions. Someone uses it with CCSD(T).

- *(a)* In a picture: where is the cloud of an electron pair when the two electrons are far from each other? Draw where functions are needed that HF does not ask for.
- *(b)* In words: why can the best set for one method be a poor one for another?
- *(c)* With letters: what do the letters cc in cc-pVTZ promise?
- *(d)* A functional uses only the density. Does it need functions of the kinds f and g as much as CCSD(T) does? Say what you expect, and how you would test it with six runs.
:::

::: exercise exr:bas-find-the-set {level=3 kind=data}
An old output has lost its first page. It says "34 basis functions" for methane, $\ce{CH4}$, and further down "24 basis functions" for water.

- *(a)* Which of the sets of this chapter fit both numbers? There are three.
- *(b)* The same output has the HF energy of water: −76.0227 $E_\mathrm{h}$. The shape is not printed. Which set is likely?
- *(c)* A second output has 35 functions for methane and 25 for water. What happened there? Read the end of @sec:bas-count again.
- *(d)* What should stand in a report so that nobody has to do such detective work?
:::
