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

An instrument, though, gives you shifts, from 0 to about 220 ppm for carbon. The two scales run in opposite directions and have their zeros at different places. A large shielding is a small shift.

::: remark rem:irn-shifts-to-come (Numbers that are still to come)
None of our runs for shieldings has ended yet: ten molecules or shapes with one method, and two of them with a second method and a larger set. When they have, this section will show the computed shifts of thirteen carbon atoms beside the measured ones, in both ways that follow. Until then you find no shielding of ours in this chapter. We leave these places open and put nothing into them. The measured shifts have their source beside them.
:::

## First way: take away a reference {#sec:irn-reference}

An instrument compares each line with the line of tetramethylsilane (@sec:cnm-zero). The computer can do the same. It computes tetramethylsilane too, with the same method.

::: law law:irn-reference (Shift from a reference) {evidence=xp:irn-thirteen-carbons lean="none: a definition of the shift, with a small number left out"}
With the same method and the same set for both molecules,
$$ \delta \approx \sigma_\mathrm{ref} - \sigma . $$ {#eq:irn-reference}
:::

A2 has the exact form of this rule (@eq:shi-shift-from-shielding). What we leave out changes the shift by less than one part in five thousand.

What do you expect for ethanol? The oxygen atom pulls electrons away from its neighbour. So the CH₂ carbon has the smaller shielding, and by the rule the larger shift. The measured lines stand at 18.41 ppm for CH₃ and at 58.28 for CH₂ [@fulmer2010]. The order is right, and it cost no computer. A program must do better than the order.

Does the reference do more than set the zero? Say that a method makes the shielding of *every* carbon atom 8 ppm too small. Then $\sigma_\mathrm{ref}$ and $\sigma$ are both 8 too small, and the shift is right.

The rule behind it is an old friend from Chapter 2: an error that sits in both numbers falls out of the difference. It works as long as the two atoms are alike. *Tetramethylsilane and a CH₃ group are alike. Tetramethylsilane and a carbon atom of C=O are not.*

## Seven molecules, thirteen lines {#sec:irn-thirteen}

::: experiment xp:irn-thirteen-carbons (Thirteen measured lines)
Fulmer and others measured the lines of many small molecules in the same solvent, chloroform with heavy hydrogen [@fulmer2010]. Seven of them have thirteen kinds of carbon atom. The lines stand at these shifts in ppm:

- ethane 6.89; propane 16.37 and 16.63; ethanol 18.41 and 58.28; methanol 50.41;
- propene 19.50, 115.74 and 133.91;
- acetic acid 20.81 and 175.99; acetone 30.92 and 207.07.
:::

(Ethane, propane and propene are gases that catch fire easily, and so does the vapour of tetramethylsilane. Pure acetic acid burns the skin and the eyes [@pubchem2026].)

These thirteen lines are the test for the first way. For each atom we shall compute $\sigma_\mathrm{ref}-\sigma$ and lay it beside the measured shift. Our own shieldings are still to come (@rem:irn-shifts-to-come), so we cannot give the misfits here. But you can say now what to look at. The lines go over 200 ppm, so even a poor method will look good on a graph from the far side of the room. Look at the misfit of each atom by itself, and look first at the C=O atoms, which are least like the reference.

## Second way: a line through known molecules {#sec:irn-line}

In Section 2 the misfits had a pattern: the larger the number, the larger the error. One factor did the work. Suppose that shifts have such a pattern too. Then we can repair them in the same way. Here two numbers do it, a slope and a start, because the two scales have different zeros.

::: law law:irn-line (Shift from a line through known molecules) {evidence=xp:irn-thirteen-carbons lean="none: a fit to measured shifts"}
Take molecules with measured shifts, compute their shieldings, and draw the best straight line
<!-- chb:allow U003 shifts and shieldings are in ppm here, so a is in ppm and b is a plain number -->
$$ \delta = a - b\,\sigma . $$ {#eq:irn-line}
Then read the shift of the unknown atom from the line. The line holds for one method, one set and one solvent.
:::

A perfect method would give $b = 1$. If a method makes each distance between two shieldings too large by the same part, $b$ is smaller than 1, and the line takes this error away. What stays is the scatter around the line, and nothing in this way repairs it.

The line no longer needs tetramethylsilane. A bad result for the reference would go into every shift of the first way, and it does not matter at all for the second. But the line has a price as well: somebody must have measured the known molecules, and they must be of the same kind as yours. A line through CH₃ groups says nothing about C=O.

## The same atom in other sets {#sec:irn-sets}

A shielding asks more of a set of functions than an energy does. The currents near the nucleus must be right, and also those in the bonds. So a larger set moves the numbers, and it moves them for the reference too. For acetone we have two runs in the queue, one with a small set and one with a larger one (@rem:irn-shifts-to-come).

Which number will you print, if the two differ? The one of the way that you have tested on known molecules. *A larger set without a test is worse than a small one with a test.*

::: check chk:irn-sigma-delta
A file has the shieldings of five carbon atoms and of the reference.

1. The first atom has the smallest number of the five. What do you know about its shift?
2. One of the numbers is less than zero. Is the file broken? Which kind of carbon atom could it be?
3. Somebody takes the reference from another file, computed with a larger set. What happens to all five shifts, and what stays?
:::
