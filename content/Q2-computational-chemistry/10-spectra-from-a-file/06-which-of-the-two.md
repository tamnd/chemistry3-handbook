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

For step 2 we have the thirteen atoms of Section 4. @fig:irn-heap piles up their misfits.

::: figure fig:irn-heap {fig=q2-10-errors-on-known-molecules width=1}
The thirteen misfits of the line of Section 4, measured minus line, B3LYP/6-31G*. Each block is one carbon atom.
:::

@heaptext

There is a trap in step 2. The line was fitted to these same thirteen atoms, so it has to fit them well. The honest spread comes from atoms that the line has not seen. So take one molecule out, fit the line to the others, and forecast the one that is out. Do this for each molecule in turn. @leaveouttext

## Two candidates over the heap {#sec:irn-two-misfits}

Now let us make the task harder, and forget the count. Propane also has two carbon lines. Suppose that somebody proposes ethanol, propane and @thirdcandidate for the bottle. @fig:irn-two-misfits lays their misfits over the heap.

::: figure fig:irn-two-misfits {fig=q2-10-two-candidates-two-misfits width=1}
The heap of @fig:irn-heap, now with the misfits of the candidates. Ethanol lies inside the heap. The others have at least one line far outside.
:::

@twotext

How much surer than "it fits better" can one be? One can turn misfits into odds, and A2 shows how (@sec:wrg-odds). A well-known way has the name DP4 [@smithgoodman2010]. It gives each candidate a probability. The people who built a newer form of it say plainly what this number assumes: that *one of the candidates is the right one* [@howarth2020]. If the true structure is not on your list, the best wrong one still gets its 99 %.

## A case that stays open {#sec:irn-open-case}

The two lines of propane lie only 0.26 ppm apart (@fig:irn-both-fit). Which one belongs to the CH₃ groups, and which to the CH₂ group?

::: figure fig:irn-both-fit {fig=q2-10-when-both-fit width=1}
Propane: the two measured lines, 16.63 and 16.37 ppm, and the two computed ones, each with its spread (B3LYP/6-31G*, line of Section 4).
:::

@bothtext

Could a better method decide it? Perhaps, with much more work. But look at the other road: the areas of the lines, or an experiment that counts the hydrogen atoms on each carbon atom, settle it in minutes (@def:cnm-dept). *When two answers differ by less than the spread, change the question or the instrument.* Do not compute until a number falls on the side that you like.

## The sentence for the report {#sec:irn-sentence}

A decision ends as a sentence in a report. @fig:irn-sentence has a good one and a poor one.

::: figure fig:irn-sentence {fig=q2-10-sentence-for-the-report width=1}
Two sentences about the same calculation.
:::

What does the good sentence have, and the poor one does not? It names the method, the set and the way to the shift. It says how wrong this way is on known molecules. It gives the misfit of *each* candidate. And it says against which list the winner has won.

You can do the same for the two bottles of this chapter. Here is our sentence: "@reportsentence"

## How far to trust it {#sec:irn-trust}

@fig:irn-trust collects what was left over in this chapter, for waves and for shifts.

::: figure fig:irn-trust {fig=q2-10-how-far-to-trust width=1}
What is left after the best repair. Left: the six bands of formaldehyde, for three methods with the factors of CCCBDB. Right: the thirteen carbon shifts with B3LYP, first with tetramethylsilane as the reference, then with the line through the other molecules. All with 6-31G*.
:::

- *Waves.* @trustwaves
- *Strengths.* Good for strong, middle and weak. Not for amounts.
- *Carbon shifts.* @trustshifts
- *Protons on oxygen.* Do not compare them.
- *Two candidates.* If their computed lines differ by less than the spread, the calculation does not decide.
- *A factor or a line* belongs to one method, one set, and to molecules like those of the fit. A list of many factors is in the paper of Scott and Radom [@scottradom1996]; a review of computed shifts is that of Lodewyk, Siebert and Tantillo [@lodewyktantillo2012]. We have not opened these two.

::: check chk:irn-decide
@fig:irn-check-decide has three cases. In each of them two candidates A and B have a misfit, and the bar shows the spread of the method on known molecules. In which case can you name one, in which can you name none, and in which should you look for a third candidate?
:::

::: figure fig:irn-check-decide {fig=q2-10-check-decide-or-not width=1}
Three cases, invented for this page.
:::
