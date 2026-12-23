---
title: How Many Hydrogens on It?
---

A line has a place, and now we know how to count the lines. Can a line also say how many hydrogen atoms sit on its carbon? It can, if somebody asks the hydrogen atoms first.

## A message handed over {#sec:cnm-handed-over}

The trick is to push the protons and to listen to the carbon. A proton and the $\ce{^{13}C}$ on which it sits feel each other through the bond. With a few pushes at the right moments, the protons hand over their larger share of order to the carbon, and the carbon rings. The experiment has a long name, *distortionless enhancement by polarization transfer*. Everybody says DEPT [@wikipediacarbonnmr2026].

Two things follow at once. A carbon without hydrogen gets no message, so it stays silent. Here is the second meaning of the title: these are the *quiet carbons*, and they are quiet only in this experiment. And the sign of the answer depends on how many protons have handed something over. The last push on the protons can have different strengths, which people name by an angle. The two that you will meet are these:

| Spectrum | $\ce{CH3}$ | $\ce{CH2}$ | $\ce{CH}$ | C without H |
| --- | --- | --- | --- | --- |
| all carbon atoms | up | up | up | up |
| DEPT-90 | gone | gone | up | gone |
| DEPT-135 | up | **down** | up | gone |

::: definition def:cnm-dept (DEPT) {lean="none: the name of an experiment and the way to read it"}
**DEPT** is a pair of carbon spectra in which the protons start the signal. DEPT-90 shows only $\ce{CH}$. DEPT-135 shows $\ce{CH}$ and $\ce{CH3}$ upward and $\ce{CH2}$ downward. A carbon without hydrogen is missing in both.
:::

We do not derive the angles here. Volume P15 has the theory of pulses. For reading you need the table, and you will know it after three files.

How do you use it? Lay the three spectra one below the other and ask for each line, from left to right:

1. Is it gone in DEPT-135? Then no hydrogen sits on this carbon.
2. Does it point down in DEPT-135? Then it is a $\ce{CH2}$.
3. Does it point up in DEPT-135 *and* stand in DEPT-90? Then it is a $\ce{CH}$.
4. Does it point up in DEPT-135, and is it gone in DEPT-90? Then it is a $\ce{CH3}$.

## Ten lines, ten answers {#sec:cnm-linalool}

Try it with a real file. Linalool, 3,7-dimethylocta-1,6-dien-3-ol, is a part of the smell of lavender. Its formula is $\ce{C10H18O}$. It has no mirror, and its carbon spectrum has ten lines (@fig:cnm-dept-traces). The two $\ce{CH3}$ on the double bond look like a pair, but a double bond does not turn. One of them always stands on the side of the long chain, and the other on the side of the hydrogen atom. So they are two kinds.

::: figure fig:cnm-dept-traces {fig=a2-06-dept-three-traces width=1}
Linalool asked three times: all carbon atoms, CH only, and up or down. The grey line of the solvent has no hydrogen on its carbon, so it goes too. Measured: record 1138 of the BMRB, by Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson and John Markley, 500 MHz, in CDCl₃; we took steps of 0.1 ppm and cut the solvent off at the top.
:::

::: example ex:cnm-dept (The hydrogen that nobody reported)
*Question.* What does the file of linalool say about its hydrogen atoms?

*Way.* Go line by line. At 145.00 and 124.28 both DEPT spectra point up: two $\ce{CH}$. At 111.70, 42.00 and 22.79 the lines point down: three $\ce{CH2}$. At 27.89, 25.72 and 17.71 they point up and are gone in DEPT-90: three $\ce{CH3}$. The lines at 132.01 and 73.51 are gone in both: two carbon atoms without hydrogen.

*Count.* $2 \times 1 + 3 \times 2 + 3 \times 3 + 2 \times 0 = 17$ hydrogen atoms on carbon.

*Compare.* The formula has 18. One is left over, and in this molecule it can only sit on the oxygen atom.

*Answer.* The molecule has one OH. No line of the file has said "OH". The sum did.
:::

::: figure fig:cnm-left-over {fig=a2-06-hydrogens-left-over width=1}
The account of the hydrogen atoms of linalool. On carbon there are 17, the formula has 18, and one is left for the oxygen.
:::

This little account works in every file with DEPT and a formula. Hydrogen atoms on O and N are the ones that carbon cannot report. But be careful with one step: DEPT counts for each *line*, and you must count for each *atom*. A line that stands for two $\ce{CH}$ has two hydrogen atoms in it.

Look again at the line at 73.51. The zone says: a carbon with one bond to oxygen. DEPT says: no hydrogen on it. Together: the OH sits on a carbon with three carbon neighbours. You have built a piece of the molecule from two clues, and neither of them could have done it without the other.

You can go through the three traces step by step in @fig:cnm-dept-switch.

::: figure fig:cnm-dept-switch {fig=a2-06-dept-switch interactive=dept-switch width=1}
The same ten lines with a sign on each: a ring for CH₃, a triangle downward for CH₂, a filled circle for CH and a cross for carbon without hydrogen. In the web edition you can switch from one trace to the next and give the signs yourself. Drawn from the list of record 1138 of the BMRB, with the names as in @fig:cnm-dept-traces.
:::

## When the machine is a little off {#sec:cnm-leaks}

In a textbook the lines in DEPT-90 are there or gone. In the measured trace of linalool there are small remains at 111.7, 42.0 and 22.8, about a fifth as high as the two real lines. These belong to the three $\ce{CH2}$. Is the rule wrong?

The rule is for a push of exactly the right strength and a wait of exactly the right length. The right length is not the same for each bond between C and H, so the instrument uses a mean value. A small remain is what you would expect. The way out is easy: compare with DEPT-135. There these three point down, and only $\ce{CH2}$ can do this. Two spectra that agree are worth more than one with a clean floor.

::: check chk:cnm-dept
@fig:cnm-check-dept has the list of an alcohol $\ce{C5H12O}$ in three traces.

1. Give each of the four lines its number of hydrogen atoms.
2. The molecule has five carbon atoms. Which line stands for two of them? Use the count of the hydrogen atoms to find out.
3. On which carbon does the OH sit: on a $\ce{CH2}$, a $\ce{CH}$ or a carbon without hydrogen?
4. Draw the molecule.
:::

::: figure fig:cnm-check-dept {fig=a2-06-check-dept width=1}
For the check. Four lines of one alcohol. The shifts are measured values from a public list [@pubchem3methyl1butanol2026]. We drew the three traces from the rules, all lines at one height.
:::
