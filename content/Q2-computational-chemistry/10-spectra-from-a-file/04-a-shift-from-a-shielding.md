---
title: A shift from a shielding
---

Infrared light has put the labels back. A second instrument would be a better judge, for it gives a line for each kind of carbon atom. But ask a program for the *shift* of a carbon atom, and it does not know the word. What does it give you in its place?

## What the program computes {#sec:irn-sigma}

A molecule stands in a strong magnet. Its electrons begin to go round, and each round is a small current. A current makes a field of its own, and at the nucleus this field points mostly against that of the magnet (@fig:irn-cloud-turns). So the nucleus feels a little less.

::: figure fig:irn-cloud-turns {fig=q2-10-cloud-turns-in-a-field width=1}
A closed cloud in a strong magnet, drawn. The electrons go round (blue), and their own field (red) points against the field of the magnet at the nucleus.
:::

::: definition def:irn-shielding (Chemical shielding) {concept=chemical-shielding lean="none: a name"}
The **chemical shielding** $\sigma$ is the part of the field of the magnet that the electrons keep away from a nucleus. It is given in ppm, millionths of this field.
:::

This is the shielding of @def:shi-nuclear-shielding, now as a number from a program. The program needs the cloud, and it needs the answer of the cloud to a weak field. For a round closed atom the electrons only shield. In a molecule there is a second part, and it does the opposite: where an empty orbital lies close above a full one, the field can mix them, and the nucleus feels *more*. Carbon in a C=O bond has such a pair of orbitals. Its $\sigma$ can even be less than zero.

The carbon atoms of our nine molecules have shieldings between @siglow and @sighigh ppm in B3LYP/6-31G*. An instrument, though, gives you shifts from 0 to 220 ppm. The two scales run in opposite directions and have their zeros at different places.

## First way: take away a reference {#sec:irn-reference}

An instrument compares each line with the line of tetramethylsilane (@sec:cnm-zero). The computer can do the same. It computes tetramethylsilane too, with the same method.

::: law law:irn-reference (Shift from a reference) {evidence=xp:irn-thirteen-carbons lean="none: a definition of the shift, with a small number left out"}
With the same method and the same set for both molecules,
$$ \delta \approx \sigma_\mathrm{ref} - \sigma . $$ {#eq:irn-reference}
:::

A2 has the exact form of this rule (@eq:shi-shift-from-shielding). What we leave out changes the shift by less than one part in five thousand. @fig:irn-two-scales puts the two scales side by side.

::: figure fig:irn-two-scales {fig=q2-10-shielding-to-shift width=1}
The two scales, with the carbon atoms of ethanol and acetone in B3LYP/6-31G*. A large shielding is a small shift.
:::

::: example ex:irn-ethanol-shift (The two carbon atoms of ethanol)
In B3LYP/6-31G* the carbon atoms of tetramethylsilane have $\sigma = @tmsb$ ppm. In the anti shape of ethanol the CH₃ carbon has @ethch3 and the CH₂ carbon @ethch2. Where are the lines?

$$ \delta(\ce{CH3}) = @tmsb - @ethch3 = @dch3 \text{ ppm}, \qquad \delta(\ce{CH2}) = @tmsb - @ethch2 = @dch2 \text{ ppm}. $$

*Look back.* The oxygen atom pulls the line of its neighbour to a larger shift, as it should. Measured in deuterochloroform, the lines stand at 18.41 and 58.28 ppm [@fulmer2010]. @ethlook
:::

Does the reference do more than set the zero? Look at @fig:irn-reference-work. @refworktext

::: figure fig:irn-reference-work {fig=q2-10-reference-does-half-the-work width=1}
The CH₃ carbon atom of acetone by four ways to compute. Left: its shielding. Right: its shift, after the shielding of tetramethylsilane from the same way. The filled mark is measured.
:::

The rule behind it is an old friend from Chapter 2: an error that sits in both numbers falls out of the difference. It works as long as the two atoms are alike. *Tetramethylsilane and a CH₃ group are alike. Tetramethylsilane and a carbon atom of C=O are not.*

## Seven molecules, thirteen lines {#sec:irn-thirteen}

::: experiment xp:irn-thirteen-carbons (Thirteen measured lines)
Fulmer and others measured the lines of many small molecules in the same solvent, chloroform with heavy hydrogen [@fulmer2010]. Seven of them have thirteen kinds of carbon atom. The lines stand at these shifts in ppm:

- ethane 6.89; propane 16.37 and 16.63; ethanol 18.41 and 58.28; methanol 50.41;
- propene 19.50, 115.74 and 133.91;
- acetic acid 20.81 and 175.99; acetone 30.92 and 207.07.
:::

(Ethane, propane and propene are gases that catch fire easily, and so does the vapour of tetramethylsilane. Pure acetic acid burns the skin and the eyes [@pubchem2026].) @fig:irn-carbon-shifts compares these thirteen lines with the computed shifts.

::: figure fig:irn-carbon-shifts {fig=q2-10-carbon-shifts-computed width=1}
Computed shift (B3LYP/6-31G*, tetramethylsilane as the reference) against measured shift for the thirteen carbon atoms. On the thin line the two are equal.
:::

From the far side of the room, this is a success: the thirteen dots lie along the line, over a range of 200 ppm. From nearby it is less so. @carbontext

## Second way: a line through known molecules {#sec:irn-line}

You know this kind of misfit from Section 2. The larger the number, the larger the error, and nearly in proportion. There one factor did the work. Here two numbers do it, a slope and a start.

::: law law:irn-line (Shift from a line through known molecules) {evidence=xp:irn-thirteen-carbons lean="none: a fit to measured shifts"}
Take molecules with measured shifts, compute their shieldings, and draw the best straight line
<!-- chb:allow U003 shifts and shieldings are in ppm here, so a is in ppm and b is a plain number -->
$$ \delta = a - b\,\sigma . $$ {#eq:irn-line}
Then read the shift of the unknown atom from the line. The line holds for one method, one set and one solvent.
:::

@fig:irn-known-line has this line for our thirteen atoms.

::: figure fig:irn-known-line {fig=q2-10-line-through-known-ones width=1 interactive=line-through-known-ones}
The thirteen measured shifts against the computed shieldings, B3LYP/6-31G*, with the best line. Below: what is left, measured minus line. On the web page you take single molecules out of the fit.
:::

@linetext

The line no longer needs tetramethylsilane. A bad result for the reference would go into every shift of the first way, and it does not matter at all for the second. But the line has a price as well: somebody must have measured the known molecules, and they must be of the same kind as yours. A line through CH₃ groups says nothing about C=O.

## The same atom in other sets {#sec:irn-sets}

So far all shieldings came from one set of functions. @fig:irn-sets repeats four of them with a smaller set and with a larger one.

::: figure fig:irn-sets {fig=q2-10-shift-and-set width=1}
The two carbon atoms of ethanol (anti) and the two of acetone with B3LYP and three sets, tetramethylsilane as the reference, at the shapes of B3LYP/6-31G*. The last column is measured.
:::

@settext

Which number do you print? The one of the way that you have tested on known molecules. *A larger set without a test is worse than a small one with a test.*

::: check chk:irn-sigma-delta
@fig:irn-check-sigma has a table with five shieldings from one file.

1. Which carbon atom has the largest shift, and which the smallest?
2. Work out the shifts of the first way, and then of the line $\delta = @la - @lb\,\sigma$.
3. Somebody takes the reference from another file, computed with a larger set. What happens to all five shifts, and what stays?
:::

::: figure fig:irn-check-sigma {fig=q2-10-check-from-sigma-to-delta width=1}
Five shieldings and a reference.
:::
