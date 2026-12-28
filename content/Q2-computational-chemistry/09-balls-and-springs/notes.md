---
title: Notes
---

## History

::: note {for=history}
In 1964 Aneesur Rahman let 864 balls move on a computer with the name CDC 3600, with a pair curve for argon at 94.4 K [@rahman1964]. He compared the shells with those from X-rays, and the wandering of the balls with that of real atoms. We read the summary of his paper. In 1967 Loup Verlet did runs with 864 balls at many temperatures and densities [@verlet1967]. The way in which he wrote the step is still in use. Our rule is a sister of it that also gives the speeds.
:::

::: note {for=history}
Force fields for chains were fitted to what one could measure or compute at the time. In 1995 the charges of a well-known one came from Hartree-Fock with a small set, because such calculations were possible for the pieces of a protein [@cornell1995]. A constant can live much longer than the reason for it. When you use a force field, look up what it was fitted to.
:::

## Our numbers

*The box.* All runs of 108 balls are our own. The places, the energies and the counts are in `data/Q2/argon-108`, with the program that made them. The Go program of this chapter was written apart from it. It gives the same first run, to all digits that are printed.

*The pair curve.* It is the one of P6, Chapter 10, and it was fitted to a gas. We cut it at 0.8 nm and added a small straight term. A box that sees the whole pull would be bound more strongly.

*Two seeds are not enough.* The two quiet runs differ by 1.4 K and by 0.07 kJ/mol for each ball. This is more than chance within one run would give. The energy that is in the box when we let it go depends on the last cooling step.

*The small molecules.* The springs and the twists were fitted to points that we computed with GFN2-xTB and MMFF94. They are in `data/Q2/small-field`. Another choice of points gives other last digits.

*The times of Section 1.* They come from a server that had other work at the same time. Do not take them as a test of the programs. We looked only at the powers of ten.

*What nobody has done.* No person has yet worked through the two labs. The numbers in them come from a program.

## One open question

Our box has its first peak 3 % too far out, and P6 found that its larger box is bound too strongly. The same two numbers, size and depth, were right for the gas. Is it the form of the curve, with its powers 12 and 6? Or is it the third atom, which changes the pull of a pair when the atoms are close together? With the runs of this chapter we cannot tell. One would need a finer pair curve, and one run with and one without the third atom.

## Where it goes

Q5 holds the temperature and the pressure of a box, lets it run for longer, and gets free energies. Q7 explains the pull with the sixth power. Q10 has the force fields that learn. Chapter 13 takes a box of water. P6, Chapter 13 has the other way through a liquid, with chance in place of time.

## Other books

F1, Chapter 7 has the step in time as mathematics, and F5, Chapter 8 has it for reactions. O1, Chapter 5 explains why butane rests where it does. Take the program of this chapter and change the depth of the pair to half. Look at the shells, and at the temperature after the first run.

## Talk about it

1. A film shows a protein that folds, in bright colours. Which parts of the film were computed, and which were chosen by somebody?
2. A force field gives the density of a liquid to 1 %. Its makers used this density for the fit. What does the agreement show?
3. You have one week on a computer. Do you do one long run, or ten short ones with different seeds? For which question would you choose the other way?

And one thing to do. Find a film of a moving molecule on the internet, or in a talk. Look for three things: the time from start to end, the force field, and a number that was compared with a measurement. Tell somebody which of them you did not find.
