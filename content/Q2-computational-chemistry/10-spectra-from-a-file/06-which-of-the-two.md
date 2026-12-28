---
title: Which of the two?
---

A bottle has lost its label again. This time you have two measured carbon lines, 58.28 and 18.41 ppm, and two candidates of the formula $\ce{C2H6O}$. (They are the lines of ethanol from Section 4. We act as if we did not know it.) For both you have computed shifts. How do you get from numbers to a decision, and what do you write into the report?

## First count, then compute {#sec:irn-count-first}

Dimethyl ether has two CH₃ groups that a mirror brings together. Whatever the method, it has *one* carbon line. The bottle has two. The case is closed, and no computer was needed.

This is no joke at the cost of the computer. Counting lines is the strongest test that you have, because it has no error in ppm. Always do it first. The computed numbers begin where counting ends: with two candidates that have the same number of lines, or with the question which line belongs to which atom.

## The errors on known molecules {#sec:irn-known-errors}

A misfit of 3 ppm: is it much or little? You cannot tell from the misfit. You need to know how wrong your way of computing is when the structure is *right*. That you find with molecules whose structure is known.

::: algorithm alg:irn-decide (Decide between candidates)
1. Fix the way: method, set, reference or line, and the list of what you leave out.
2. Use this way on known molecules. Write down the misfits and their spread $s$.
3. Count the lines of each candidate. Strike out those with the wrong count.
4. Compute the shifts of the others, and pair them with the measured lines in the order of size.
5. Compare the misfits of each candidate with $s$.
6. If one candidate has misfits like the known molecules, and the others have much larger ones, name it. If two of them fit, say that the way cannot decide.
:::

For step 2 the thirteen atoms of Section 4 will serve. Our shieldings for them are still to come (@rem:irn-shifts-to-come), so the spread $s$ stays a letter in this section.

There is a trap in step 2. The line is fitted to these same thirteen atoms, so it has to fit them well. The honest spread comes from atoms that the line has not seen. So take one molecule out, fit the line to the others, and forecast the one that is out. Do this for each molecule in turn.

## Two candidates and one spread {#sec:irn-two-misfits}

Now let us make the task harder, and forget the count. Propane also has two carbon lines. Suppose that somebody proposes ethanol and propane for the bottle. Here even the measured lines of propane help: they stand at 16.37 and 16.63 ppm. A perfect calculation of propane would miss the line at 58.28 by 42 ppm.

So write the misfits of each candidate beside the spread $s$. If $s$ is some ppm, a misfit of 42 stands far outside, and one line is enough to strike propane out. The line at 18.41 does not help at all: propane misses it by only 2 ppm. *The line that decides is the one where the candidates differ, as it was for the bands.*

How much surer than "it fits better" can one be? One can turn misfits into odds, and A2 shows how (@sec:wrg-odds). A well-known way has the name DP4 [@smithgoodman2010]. It gives each candidate a probability. The people who built a newer form of it say plainly what this number assumes: that *one of the candidates is the right one* [@howarth2020]. If the true structure is not on your list, the best wrong one still gets its 99 %.

## A case that stays open {#sec:irn-open-case}

The two measured lines of propane lie only 0.26 ppm apart. Which one belongs to the CH₃ groups, and which to the CH₂ group? In the paper the CH₃ groups have the line at 16.63 [@fulmer2010]. Could you find this from a calculation?

Compare the distance with the spread. If your way misses known molecules by 1 ppm, it cannot tell two lines apart that differ by a quarter of this. The computed lines may even come out in the right order. This would be luck, and you could not know it.

Could a better method decide it? Perhaps, with much more work. But look at the other road: the areas of the lines, or an experiment that counts the hydrogen atoms on each carbon atom, settle it in minutes (@def:cnm-dept). *When two answers differ by less than the spread, change the question or the instrument.* Do not compute until a number falls on the side that you like.

## The sentence for the report {#sec:irn-sentence}

A decision ends as a sentence in a report. @fig:irn-sentence has a good one and a poor one.

::: figure fig:irn-sentence {fig=q2-10-sentence-for-the-report width=1}
Two sentences about the same calculation.
:::

What does the good sentence have, and the poor one does not? It names the method, the set and the way to the shift. It says how wrong this way is on known molecules. It gives the misfit of *each* candidate. And it says against which list the winner has won.

You can do the same for the two bottles of this chapter. Here is our sentence, as far as we can write it today:

> "We compared the films with waves from B3LYP/6-31G*, scaled by 0.960, with lines 40 cm⁻¹ wide, from 700 to 1600 cm⁻¹. Bottle A has a likeness of 0.68 with dimethyl ether and 0.20 with anti ethanol. Bottle B has 0.29 and 0.32. So the calculation names bottle A and leaves bottle B open. We have not compared gauche ethanol with this method, and no other substances. The measured bands of single molecules give bottle B the name ethanol."

Is it a pity that the sentence leaves bottle B open? No. Now you can see which name rests on which number (@sec:irn-score-limits).

## How far to trust it {#sec:irn-trust}

What was left over in this chapter, after each repair?

- *Waves.* With B3LYP/6-31G* and its own best factor, the six bands of formaldehyde are left with misfits of up to 26 cm⁻¹. With the factor 0.960 from many molecules it is up to 32. Hartree-Fock and PBE leave up to 37 after their own factors. In @lab:irn-four-unknowns the largest misfit of a strong line is 39 at one film, and the lines of O-H groups are not counted there. All these molecules are small.
- *Strengths.* Good for strong, middle and weak. Not for amounts.
- *Carbon shifts.* We cannot give a spread of ours yet (@rem:irn-shifts-to-come). Do not believe a computed shift for which nobody tells you the spread on known molecules.
- *Protons on oxygen.* Do not compare them.
- *Two candidates.* If their computed lines differ by less than the spread, the calculation does not decide.
- *A factor or a line* belongs to one method, one set, and to molecules like those of the fit. A list of many factors is in the paper of Scott and Radom [@scottradom1996]; a review of computed shifts is that of Lodewyk, Siebert and Tantillo [@lodewyktantillo2012]. We have not opened these two.

::: check chk:irn-decide
@fig:irn-check-decide has three cases. In each of them two candidates A and B have a misfit, and the bar shows the spread of the method on known molecules. In which case can you name one, in which can you name none, and in which should you look for a third candidate?
:::

::: figure fig:irn-check-decide {fig=q2-10-check-decide-or-not width=1}
Three cases, invented for this page.
:::
