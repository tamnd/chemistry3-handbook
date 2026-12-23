---
title: Why Heights Lie
---

Here is the most natural mistake of this chapter. The line at 128.92 of 1,4-dimethylbenzene is five times as high as the one at 134.70. So five times as many atoms stand behind it?

## Loud is not many {#sec:cnm-loud}

You know the molecule, so you can test the idea. There are two $\ce{CH3}$, two ring atoms that carry them, and four other ring atoms. In the record the three lines are 347, 196 and 1037 units high. Divide by the number of atoms: 174, 98 and 259 units for each atom. If height were number, these three would be the same (@fig:cnm-heights).

::: figure fig:cnm-heights {fig=a2-06-heights-lie width=1}
Height against the number of atoms. Left: the three lines of 1,4-dimethylbenzene do not lie on one line through zero. Right: ten lines of linalool, one atom each, and the heights go from 2.0 to 5.0. Measured: records 834 and 1138 of the BMRB, by the authors named at @fig:cnm-three-xylenes and @fig:cnm-dept-traces, 500 MHz, in CDCl₃.
:::

Linalool shows it even better. Each of its ten lines stands for one atom. The heights in the list go from 2.0 to 5.0. So a factor of two and a half can come from nothing at all, as far as the number of atoms goes.

Why? There are two reasons, and both have to do with the hydrogen atoms [@wikipediacarbonnmr2026].

- **Rest.** After a push the nuclei need time to go back to their rest. The next push comes before all have done so. A carbon without hydrogen goes back slowly, because the protons that sit close to a carbon are what helps it most. Such a carbon starts each round tired, and its line is low.
- **Help.** The second sender keeps the protons busy all the time. A carbon beside a proton gets a stronger signal from this, up to a few times. A carbon without a proton gets less of it, or none.

Both effects press on the same lines. Carbon atoms without hydrogen give low lines, and you have seen it: 196 units for the two that carry the $\ce{CH3}$, and 2.01 for the C at 132 ppm of linalool. This is a useful hint, and it is no more than a hint. The other quiet one of linalool, at 73.5, has 2.93, and a $\ce{CH}$ is at 3.98.

Can one do better? Yes, with a long wait between the pushes and with the second sender on only while the coil listens. Then the areas do count atoms. It costs much more time, and most files that you meet were not measured like this. The proton spectrum of Chapter 7 is the witness who can count.

## Two lines in one place {#sec:cnm-one-place}

A list may also have too *few* lines. 1-Methoxy-4-methylbenzene has a ring with two different groups opposite each other: four kinds. The $\ce{OCH3}$ and the $\ce{CH3}$ make six. The list in a public collection has five lines: 157.65, 129.94, 113.81, 55.15 and 20.41 [@pubchem4methylanisole2026]. Where is the sixth?

Look at the zones. The ring should give four lines and gives three. The $\ce{CH}$ beside the $\ce{CH3}$ is expected near 130, and the carbon that carries the $\ce{CH3}$ as well. They most likely lie in the one line at 129.94. How could you see it? In DEPT-135 a line at 129.9 stays, because there is a $\ce{CH}$ in it. Nothing looks odd. Only the *count* of the ring says that a kind has no line of its own.

This is why the theorem says "at most". Six kinds can give five lines. Five kinds can never give six.

## Lines from nobody {#sec:cnm-nobody}

And a list may have too *many* lines. Three sources are common.

- *The solvent.* Three lines near 77 for $\ce{CDCl3}$. Other solvents have their own, and tables list them.
- *Another substance.* A rest of the start, water from the glass, a trace of the liquid from a wash. All of them are honest molecules in the wrong file. A line that is much lower than all others is a suspect of this sort.
- *The instrument.* The record of 1,3-dimethylbenzene has two short spikes, at 94.2 and 67.0 ppm, and the first points down in a spectrum in which nothing should. No carbon of the molecule sits there. We do not know where they come from. We drew them in grey and say so.

There is a fourth trap, a quiet one. In the same record the *list* of lines does not agree with the *curve*. In the list all five lines are 2.68 ppm higher than in the curve that lies beside it. Somebody, or some program, put the zero at the wrong place. All distances are right, and all places are wrong. Which of the two is right, and how can you know? The problem *A ruler that slipped* asks you (@exr:cnm-slipped-ruler).

So how much is a list of lines worth? A great deal, if you treat it as a witness and not as a judge. The number of lines strikes out suspects with too few kinds. The places strike out suspects without the right neighbours. DEPT counts the hydrogen atoms. The heights strike out nobody.

::: figure fig:cnm-three-readings-table {fig=a2-06-what-a-line-says width=1}
What a line says and what it does not say. Three of the four readings may strike out a suspect. The fourth may not.
:::

::: check chk:cnm-heights
1. A file of a hydrocarbon has three lines with the heights 20, 100 and 33. Somebody writes "one, five and two atoms". The sum is eight, and the formula is $\ce{C8H10}$. Why is the answer still wrong?
2. A suspect has six kinds of carbon, and the file has five lines. Do you strike it out?
3. A suspect has five kinds of carbon, and the file has eight lines. Three of them stand close together at 77. What do you do?
4. Which two lines of a new file would you expect to be low, before you see it?
:::
