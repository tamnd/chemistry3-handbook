---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. Use 1 $E_\mathrm{h}$ = 2625.5 kJ/mol. All of this is work on paper.

## First steps

::: exercise exr:lev-read-five-names {level=1 kind=context}
Read each name aloud. Say which method gave the energy, which set, and where the structure came from.

- *(a)* HF/cc-pVTZ
- *(b)* CCSD(T)/cc-pVTZ//MP2/cc-pVDZ
- *(c)* PBE-D4/def2-SVP
- *(d)* B3LYP-D4/def2-TZVP//GFN2-xTB
- *(e)* "All calculations were done with ωB97X-V." What is missing?
:::

::: exercise exr:lev-names-and-times {level=1 kind=estimation}
@fig:lev-jobs has a list of jobs. Each line has the time of a small run, the method and how much larger the new molecule is.

- *(a)* Guess the order of the four times before you compute.
- *(b)* Compute each time with @eq:lev-scaling.
- *(c)* Which job gives the most trouble if you guessed the size wrong by a factor of 1.5?
:::

::: figure fig:lev-jobs {fig=q2-02-problem-names-and-times width=0.95}
For @exr:lev-names-and-times. Four jobs.
:::

::: exercise exr:lev-thirty-functions {level=1 kind=computation}
A small molecule has 30 functions.

- *(a)* How many different products $ab$ are there?
- *(b)* How many different integrals $(ab\vert cd)$?
- *(c)* How much memory do they take, at eight bytes each?
- *(d)* Compare (b) with $K^4/8$. By how many percent is the short formula too small?
:::

::: exercise exr:lev-who-sees-it {level=1 kind=context}
For each pair say whether the method has the pull between two clouds that do not touch.

- *(a)* HF in a set of 1000 functions
- *(b)* PBE
- *(c)* PBE-D4
- *(d)* MP2
- *(e)* ωB97X-V
- *(f)* B3LYP in the largest set that you can pay for
:::

## A pencil and a little time

::: exercise exr:lev-power-from-two {level=2 kind=derivation}
You measure the time of one method for two molecules with $K_1$ and $K_2$ functions, and you find $t_1$ and $t_2$.

- *(a)* Show that $p = \ln(t_2/t_1)/\ln(K_2/K_1)$, if @eq:lev-scaling holds.
- *(b)* Use it for B3LYP in @fig:lev-chains: 57.2 s for butane with 106 functions, and 166.3 s for octane with 202. What is $p$?
- *(c)* Your $p$ is far from 4. Give two reasons.
- *(d)* Each time is wrong by up to 10 percent, one up and one down. By how much can $p$ be wrong?
:::

::: exercise exr:lev-guess-the-error {level=2 kind=data}
**Guess the error first.** The burning of methane, $\ce{CH4 + 2 O2 -> CO2 + 2 H2O}$, has the reference energy −811.8 kJ/mol. The nuclei are held still, so this is not the heat from a table.

- *(a)* How far off are HF/STO-3G, PBE/cc-pVTZ and B3LYP/cc-pVTZ? Write down three guesses in kJ/mol before you read on.
- *(b)* The errors are +798.7, +95.0 and +76.3 kJ/mol. Give each of them in percent of the energy.
- *(c)* An engineer needs the energy to 1 percent. Which of the three would do?
- *(d)* A chemist uses the same method for the gap between two shapes and says, "The error is only 9 percent for burning, so my gap of 2.5 kJ/mol is right to 0.2 kJ/mol." What is wrong?
:::

::: exercise exr:lev-mean-and-worst {level=2 kind=data views=true}
Two methods have these errors for six reactions, in kJ/mol. The numbers are invented. Method P: +4, +5, +3, +6, +4, +5. Method Q: −2, +1, 0, +2, −1, −18.

- *(a)* In numbers: compute for both the mean, the mean of the sizes and the worst case.
- *(b)* In a picture: draw both as a row of points on one line of numbers.
- *(c)* In one sentence for each: what kind of error does it make?
- *(d)* Which one do you take for a seventh reaction? Which one could you improve with one subtraction?
:::

::: exercise exr:lev-two-paragraphs {level=2 kind=context}
@fig:lev-paragraph has a paragraph about a calculation, in our own words.

- *(a)* Write the full name of the level for the energies.
- *(b)* One sentence breaks @law:lev-same-for-both. Which one?
- *(c)* Which information would you need to repeat the calculation, and which part of it is missing?
:::

::: figure fig:lev-paragraph {fig=q2-02-problem-methods-paragraph width=1}
For @exr:lev-two-paragraphs. An invented paragraph with one fault.
:::

::: exercise exr:lev-pairs-of-butane {level=2 kind=estimation}
One determinant misses 1 to 2 eV for each pair of electrons (@sec:mis-count-pairs). One electronvolt is 96.5 kJ/mol.

- *(a)* How many electrons does butane, $\ce{C4H10}$, have, and how many pairs?
- *(b)* About how much energy does HF miss for the molecule, in kJ/mol?
- *(c)* A chemist needs the gap between two shapes of butane, about 2.5 kJ/mol. Which part of (b) is this?
- *(d)* Still, HF does not miss the gap by thousands of kJ/mol. Why?
:::

::: exercise exr:lev-exists-but-unknown {level=2 kind=context}
"The exact functional exists, and nobody knows it."

- *(a)* Give an example from daily life or from mathematics of something that must exist although nobody can name it.
- *(b)* A friend says, "Then a proof like this is useless." Give one reason against him.
- *(c)* How would you find out whether a new functional is good, if you cannot compare it with the exact one?
:::

## An evening

::: exercise exr:lev-three-gates {level=3 kind=estimation}
A study has 200 molecules. Gate 1 computes 50 shapes of each by GFN2-xTB, 2 s for each. Gate 2 takes the best 3 shapes of each and finds their structures with a functional, 20 min for each. Gate 3 takes 10 molecules and needs 2 energies for each by CCSD(T), 5 hours for each energy.

- *(a)* How long does each gate take, and the whole study?
- *(b)* You have four processors, and each run uses one. How long do you wait?
- *(c)* The next study has molecules 1.5 times as large. Take the powers 3, 4 and 7. Which gate is now the dearest?
- *(d)* You must save half of the time of (c). Where do you save, and what do you risk?
:::

::: exercise exr:lev-rounds-that-swing {level=3 kind=derivation}
Near the end, one round turns the rest $r$ into $-q\,r$ with a positive number $q$. Now you do not take the new cloud, but mix a share $m$ of it with $1 - m$ of the old one.

- *(a)* What happens without mixing for $q$ = 0.5, for $q$ = 1 and for $q$ = 1.2?
- *(b)* Show that with mixing each round multiplies the rest by $1 - m(1 + q)$.
- *(c)* For which $m$ do the rounds come to rest for $q$ = 1.2? Which $m$ is best?
- *(d)* In a real molecule there are many such $q$, one for each way in which the cloud can move. Two of them are 0.2 and 1.2. Which $m$ makes the larger of the two factors as small as possible?
:::

::: exercise exr:lev-error-that-grows {level=3 kind=data}
A method gives the energy that takes an alkane apart into atoms too small: by 6, 11, 16 and 21 kJ/mol for one, two, three and four carbon atoms. The numbers are invented.

- *(a)* Write the error as a formula with the number $n$ of carbon atoms.
- *(b)* What do you expect for $n$ = 20? The energy itself is 1759 kJ/mol for methane, and each further carbon atom with its hydrogen adds about 1220 kJ/mol. Is the error in percent larger or smaller than for methane?
- *(c)* What is the error for the reaction $\ce{C3H8 + CH4 -> 2 C2H6}$?
- *(d)* And for $\ce{C4H10 + 3 H2 -> 4 CH4}$, if the method is exact for $\ce{H2}$?
- *(e)* Which rule for good reactions do you see in (c) and (d)?
:::

::: exercise exr:lev-stretched-bond {level=3 kind=context views=true}
Someone wants the whole curve of ethane when its two halves are pulled apart, up to five times the length of the bond.

- *(a)* In a picture: sketch the curve that you expect from HF and the true one. Where do the two begin to part?
- *(b)* In words for a friend without quantum chemistry: why does one determinant fail far out?
- *(c)* In numbers: use @fig:lev-gap. By how much does HF miss for $\ce{H2}$ at 529 pm, the last point?
- *(d)* CCSD(T) also begins with one determinant. Would you trust it at five times the length? What do you tell the person?
:::

::: exercise exr:lev-six-constants {level=3 kind=data}
A new method has six constants. Its authors fitted them to 100 energies. The mean size of the error is 5 kJ/mol for these 100. For 30 other energies of the same kind it is 6 kJ/mol. For 30 pairs of molecules that touch it is 22 kJ/mol. All numbers are invented.

- *(a)* Which of the three numbers should stand on the box? Why not the first one?
- *(b)* What does the small difference between 5 and 6 tell you? And the large one to 22?
- *(c)* Another method has 60 constants, fitted to the same 100 energies, and reaches 2 kJ/mol. What do you ask before you buy it?
- *(d)* Two of the six constants always change together when the fit is repeated with other energies. What does this say about them?
:::
