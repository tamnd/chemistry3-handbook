---
title: Spectra From a File
---

Two samples have lost their labels. One was ethanol, the other dimethyl ether. Both have the formula $\ce{C2H6O}$, so weighing the molecules does not help. In a room you would know them at once, for ethanol is a liquid and dimethyl ether is a gas. (Both catch fire easily [@pubchem2026]. This volume works on paper and in a computer. It gives no way to make or use any substance.) But suppose that all you have is a file with the two measured infrared curves of @fig:irn-opening.

::: figure fig:irn-opening {fig=q2-10-opening-two-bottles width=1}
Two measured infrared curves without names. Each comes from a thin film near 10 K, where both substances are solid. Data from the Cosmic Ice Laboratory of NASA [@hudsongerakines2019; @hudson2020ether].
:::

With a book of reference curves, @fig:irn-opening takes ten seconds. We forbid the book. You may only use a computer that has never seen either substance. It knows the masses of the nuclei, the charge of the electron, and a method from the chapters before this one. Can it put the labels back?

There is a way, but not the one that most people expect. The first computed curve that you lay over a measured one does not fit. All its bands stand too far to one side. Many a student gives up at this point and calls the calculation wrong. That is a pity, because the misfit has a pattern, and one single number repairs most of it.

Some of our own runs for this chapter have not ended yet, above all those for the carbon atoms. Each place that waits for them says so, and none has a number in its place.

Before we start, look at the three things that meet in this chapter (@fig:irn-three-views).

::: figure fig:irn-three-views {fig=q2-10-three-views-acetone width=1}
Three views of the same thing. Left: acetone, a clear liquid that catches fire easily, drawn. Middle: the motion in which carbon and oxygen swing against each other, drawn. Right: a part of the measured curve of a frozen film [@hudson2018acetone].
:::

Keep the three parts apart. The liquid is what you hold. The motion is what the computer works out, for *one* molecule in empty space. The curve is what an instrument draws, for a huge number of molecules that touch each other. This chapter goes from the middle to the right, and it counts what is lost on the way.

## Goals

After this chapter you can:

- turn a list of waves and strengths into a curve, and say what you put in by hand;
- say why computed waves are too high, and what one factor repairs;
- compute the shift of a carbon atom from a shielding, in two ways;
- name the bands and the nuclei that belong in no comparison;
- decide between two structures with numbers, and say how sure you are.

## Are you ready?

1. What does it take for a motion of a molecule to have a strong infrared band?
2. A program knows the curvature of the energy at the lowest point. How does it get a wavenumber from this?
3. In which direction does the line of a carbon atom move when an oxygen atom sits on it?
4. A liquid has two shapes of a molecule, 60 to 40. What does it take for a spectrum to show one line at the mean?
5. How many motions does ethanol have in which its atoms move against each other?

The answers: the dipole moment must change during the motion (@sec:ifr-silent). It divides the curvatures by the masses, and the square root of the result gives the swings in a second (@sec:ifr-spring for two balls, @law:nmd-count for many). To larger shifts (@sec:cnm-zones). The shapes must change into each other fast. And $3\times9-6 = 21$.

## Predict

Take the six motions of formaldehyde, computed with B3LYP/6-31G*. Will the waves be too high or too low beside the bands of the gas? And is the misfit the same number of cm⁻¹ for each band, or the same *part* of each band? Write down your answer with a reason. You need it in Section 2.
