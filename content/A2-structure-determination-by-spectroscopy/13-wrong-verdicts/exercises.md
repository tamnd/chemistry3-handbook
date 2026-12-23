---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. A pencil and a calculator are enough, and no problem needs a substance.

## First steps

::: exercise exr:wrg-mean (Mean and worst) {level=1 kind=computation}
Two suspects and six carbon lines. The deviations in ppm are invented.

| Carbon atom | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| M | 1.1 | −0.7 | 1.9 | −1.4 | 0.6 | −0.9 |
| N | 0.4 | −0.3 | 0.6 | −5.6 | 0.2 | −0.5 |

1. Compute the mean deviation and the largest deviation of each suspect.
2. Tests with known substances gave a mean of 1.2 ppm and a worst line of 3 ppm. Which suspect stays on the list?
3. What would you get for N if you took the mean *with* the signs?
:::

::: exercise exr:wrg-aquatolide-count {level=1 kind=computation}
Aquatolide is $\ce{C15H18O3}$.

1. How many rings and double bonds does the formula ask for?
2. Compute the exact mass, with H = 1.007825 and O = 15.994915.
3. Count the double bonds and the rings in both structures of @fig:wrg-aquatolide.
4. Which of these three numbers could have shown the error of 1989?
:::

::: exercise exr:wrg-order (Put it in order) {level=1 kind=context}
Here are six events from @sec:wrg-printed, in a wrong order: (a) a crystal of hexacyclinol is published; (b) the paper on the first synthesis is withdrawn; (c) a computed carbon list does not fit the first structure; (d) the first structure is printed; (e) the new structure is made in a flask; (f) a synthesis of the first structure is printed.

1. Put them in order and write the year beside each.
2. Which event first gave a reason for doubt?
3. Which events would still speak for the new structure if nobody had computed anything?
:::

## Two ideas at once

::: exercise exr:wrg-three-odds {level=2 kind=computation}
Three suspects A, B and C have the sums of squares 12, 40 and 44 ppm².

1. Take $\sigma = 2$ ppm. Compute the odds of A against B and of A against C.
2. Give each suspect its share, so that the three add to 100 %.
3. Do the same for $\sigma = 3$ ppm.
4. There are ten carbon lines. Is suspect A a good suspect, or only the best of three?
:::

::: exercise exr:wrg-one-bad-line (One bad line, or two?) {level=2 kind=data}
@fig:wrg-two-bad has the measured and the computed lines of one suspect, invented for this page.

| Carbon atom | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| ------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Measured | 14.0 | 19.5 | 26.3 | 31.0 | 34.2 | 38.1 | 40.0 | 56.7 | 72.4 | 171.8 |
| Computed | 13.1 | 20.6 | 25.5 | 40.1 | 35.1 | 36.9 | 31.2 | 57.9 | 71.1 | 173.0 |

1. Compute the mean deviation and find the two worst lines.
2. The two misses are nearly equal and have opposite signs. Which simple mistake would make such a pair, although the structure is right?
3. Exchange the two measured lines and compute the mean again.
4. You are not allowed to exchange lines only because it helps. Which spectrum decides whether you may?
5. How would your answer change if only carbon atom 4 were wrong, by the same 9.1 ppm?
:::

::: figure fig:wrg-two-bad {fig=a2-13-problem-one-bad-line width=1}
Ten carbon atoms: the measured shift across, the computed one up. Two points leave the line. How do they lie to each other? Nine points are drawn. The tenth, at 171.8, lies near the line outside the picture. Invented for this page.
:::

::: exercise exr:wrg-which-map {level=2 kind=context}
You are in 1989 with both structures of aquatolide on the table (@fig:wrg-aquatolide). The protons have the numbers of their carbon atoms.

1. Count the bonds between the protons of C2 and C10, and between the protons of C2 and C9, in both structures.
2. Which coupling would you expect for each of the four cases by the rule for chains, and what was measured (@sec:wrg-two-readings)?
3. Over how many bonds does the proton of C2 reach the carbon atom C8 in each structure? Would you expect an HMBC spot?
4. The spot from question 3 was seen. Write one sentence about what it says, and one about what it does not say.
:::

::: exercise exr:wrg-strike-out (Strike out) {level=2 kind=data views=true}
Five suspects with the formula $\ce{C6H10}$ hang on the board of @fig:wrg-suspects. Take the clues one after the other. For each suspect write "excluded because" or "still here".

1. No carbon line stands above 100 ppm.
2. A DEPT spectrum shows at least one line of a $\ce{CH}$ group.
3. The whole spectrum has three lines, and one of them is of $\ce{CH}$.
4. Now make the first of the five tests. Draw two more structures with this formula that are *not* on the board and have no double bond between two $\ce{CH}$ groups. Strike them out, or leave them in.
:::

::: figure fig:wrg-suspects {fig=a2-13-problem-suspects width=1}
Five suspects with one formula. Mark the carbon atoms that change places when you turn or mirror the molecule. They share a line.
:::

::: exercise exr:wrg-same-spectra {level=2 kind=context}
A group makes a substance in twelve steps. At the end they lay its proton and carbon spectra over those of the natural substance. All lines agree.

1. What does this say about the two *substances*?
2. What does it say about the *structure*? On what does this second verdict rest?
3. Why does it matter that the spectra themselves are printed, and not only the sentence "the data agreed"?
4. The rotation of light has the same size and the opposite sign. What follows?
:::

::: exercise exr:wrg-trust {level=2 kind=computation}
1. A program gives 97 % for a structure, and you trust the list with 60 %. What is left?
2. The program gives 97 %. How large must your trust in the list be so that 95 % are left?
3. You add five more suspects to the list. The share of the winner falls from 97 to 92 %, and your trust rises from 60 to 85 %. Are you better off?
4. Two programs with different methods both give 97 % for the same structure from the same list of suspects. Does your trust in the list grow?
:::

::: exercise exr:wrg-powder (The crystal and the powder) {level=2 kind=context}
A flask has 200 mg of white powder. Somebody finds one good crystal in it, and the crystal gives a clean structure. The carbon spectrum of the powder has two lines more than the structure has kinds of carbon atoms.

1. Give two explanations in which both measurements are right.
2. Which measurement would you make next, with the crystal or with the powder?
3. Write the verdict with its doubt in three sentences.
:::

## Three stars

::: exercise exr:wrg-ln-odds {level=3 kind=derivation}
Start with @eq:wrg-odds.

1. Show that $\ln(P_\mathrm{A}/P_\mathrm{B})$ falls to a quarter when $\sigma$ doubles, for each pair of lists.
2. For the lists of @ex:wrg-two-lists, at which $\sigma$ are the odds 19 to 1, so that A has 95 %?
3. The odds never turn around: show that A leads at each $\sigma$ when $S_\mathrm{A} < S_\mathrm{B}$.
4. What do the odds become when $\sigma$ grows without a limit? Say in words why this makes sense.
:::

::: exercise exr:wrg-cannot-part {level=3 kind=estimation}
Two suspects differ only in the arrangement of one group in space. Their computed lines differ by about $\delta = 1$ ppm for each of $N$ carbon atoms. The error of the computation is $\sigma = 2$ ppm.

1. Suspect A is right. Show that $S_\mathrm{B} - S_\mathrm{A}$ is about $N\delta^2$ in the mean.
2. How many carbon lines do you need for odds of 20 to 1?
3. How many do you need when $\delta$ is only 0.5 ppm?
4. In which case do the carbon lines never part two suspects, no matter how many there are?
:::

::: exercise exr:wrg-two-verdicts (Two verdicts for one list) {level=3 kind=data views=true}
@fig:wrg-two-verdicts has the 23 carbon lines of hexacyclinol as they were printed in 2002 [@schlegel2002], with the kind of each line. Lay it beside the two structures of @fig:wrg-two-structures.

1. Sort the lines into three ranges: above 100, from 45 to 100, and below 45 ppm. How many lines does each range have?
2. How many carbon atoms with a bond to oxygen, and without a double bond, does each structure have?
3. Can this count exclude one of the two? Look also at the lines that are left over.
4. The structure of 2002 needs two $\ce{CH}$ groups at the peroxide bridge. The one of today needs two epoxides. Which one of the lines would you ask a computer about?
5. Write the verdict that a careful person could have written in 2002 from this list.
:::

::: figure fig:wrg-two-verdicts {fig=a2-13-problem-two-verdicts width=1}
The carbon lines of hexacyclinol, with a letter for the kind: 3 for $\ce{CH3}$, 1 for $\ce{CH}$, 0 for a carbon atom without hydrogen. There is no $\ce{CH2}$. All sticks have the same height, because the paper gives no heights. Drawn from the measured list of Schlegel and colleagues [@schlegel2002].
:::

::: exercise exr:wrg-reviewer (The letter of a reviewer) {level=3 kind=context}
This text is invented. "We isolated a new substance. The mass spectrum has the molecular ion at 194, and so the formula is $\ce{C11H14O3}$. All eleven carbon lines agree with structure 1. A computer program compared structure 1 with structure 2 and gave 98 % for structure 1. A crystal confirmed the result. The structure is thus proved."

Write a letter of about ten lines to the authors. It has to be friendly, and it has to ask for at least five things that you would need before you believe the last sentence. Say for each why you need it.
:::

::: exercise exr:wrg-break-it (Break it) {level=3 kind=data}
In a drawer lies a closed file. Formula $\ce{C7H12O3}$. Seven carbon lines: 207, 173, 61, 38, 30, 28 and 14 ppm. On the cover stands a verdict, "ethyl tetrahydrofuran-2-carboxylate" (@fig:wrg-broken). The list is invented with the ranges of Chapter 6.

1. How many rings and double bonds does the formula ask for, and does the verdict have them?
2. Which line does the verdict not explain? Which lines should it have that are not in the list?
3. Find a structure that explains all seven lines.
4. Foretell for your structure how many lines of $\ce{CH3}$, $\ce{CH2}$ and $\ce{CH}$ a DEPT spectrum has, and what the infrared spectrum shows near 1700 cm⁻¹. Do the same for the old verdict. Is this a fair test?
5. Find one more suspect that explains nearly all lines, and say which line stands against it.
6. Write the new verdict with its doubt.
:::

::: figure fig:wrg-broken {fig=a2-13-problem-break-it width=1}
The file from the drawer: seven lines, and the structure on its cover. Which line has no atom, and which atoms have no line? Invented for this page.
:::
