---
title: Weigh it
---

How do you weigh something that no scale in the world can feel? You let it race. Give two runners the same push, and the light one arrives first. The instrument is the mass spectrometer, and A2 has built it (@sec:weigh-by-racing). There is only one condition. The runner has to fly through empty space, and it needs a charge.

## A chain that flies {#sec:wgh-make-it-fly}

A protein does neither. It does not become a gas when you warm it; it goes brown, as an egg does. And the usual way of making a charge, a hit by a fast electron, would break such a large molecule into pieces.

The way out is a spray (@fig:wgh-spray). The protein is dissolved in water with a little acid, and the liquid leaves a fine needle that has a high voltage. Out come drops with a plus charge. The water leaves the drops as vapour and the charge stays, so the drops become smaller and more crowded with charge, and in the end they burst into smaller ones. After many rounds the last water is gone. What is left hanging in the empty space is one chain of protein, with some of the protons still on it. Nothing has hit it, and nothing in it is broken.

::: figure fig:wgh-spray {fig=b1-13-spray-of-drops width=1}
From left to right: the needle, a drop that shrinks and gets crowded, the smaller drops, and one protein with its protons. A drawing, not to scale.
:::

John Fenn and his group showed in 1988 that this works for proteins, and it brought him a part of the Nobel Prize of 2002 [@nobelchemistry2002]. A year later they had weighed proteins of up to 130,000 g/mol in this way and saw no limit yet [@fenn1989].

## A family of peaks {#sec:wgh-family}

Send lysozyme through the spray. You expect one peak, for it is one protein. You get a whole row (@fig:wgh-family).

::: figure fig:wgh-family {fig=b1-13-family-of-peaks width=1 interactive=protein-charge-finder}
Lysozyme after the spray, computed. All these peaks belong to one protein. Above each peak stands the number of its protons. In the reader you try charges for the peaks and see when the masses agree.
:::

Where does the row come from? A mass spectrometer does not see the mass $M$. It sees the mass divided by the number of charges, $m/z$. Lysozyme has 6 lysines, 11 arginines, one histidine and an amino end, and a proton can sit on each of them. One molecule comes out of the spray with 9 protons, the next with 11. Each proton brings one plus charge and also its own mass, 1.0073 g/mol. So a molecule with $z$ protons stands at

$$ m = \frac{M + \qty{1.0073}{}\,z}{z}. $$ {#eq:wgh-mz}

This is the answer to the first question of *Predict*. With ten protons, lysozyme stands at $14{,}315.2/10 = 1431.5$. A heavy protein comes down to a place where even a small instrument can see it.

But no peak has a number written on it. How do you know that it was ten? A single peak will not tell you. Something at 1431.52 could be a molecule of 1430.5 with one proton, or one of 2861 with two. *Two* neighbours will tell you. Both come from the same $M$, and the left one has exactly one proton more. That is enough:

$$ z = \frac{m_2 - \qty{1.0073}{}}{m_1 - m_2}, \qquad m_1 > m_2, $$ {#eq:wgh-charge}

and this $z$ belongs to $m_1$, the peak on the right with the larger $m/z$. You derive the formula yourself in @exr:wgh-derive-charge. Its idea fits in one line: the more charges a molecule has, the less does one more of them move it, so the peaks on the left stand closer together.

::: example ex:wgh-lysozyme-family (Which charge, which mass?)
Two neighbours stand at 1590.46 and at 1431.52. What are their charges, and how heavy is the protein?

*Solution.* With $m_1 = 1590.46$ and $m_2 = 1431.52$

$$ z = \frac{\qty{1431.52}{} - \qty{1.0073}{}}{\qty{1590.46}{} - \qty{1431.52}{}} = \frac{\qty{1430.51}{}}{\qty{158.94}{}} = \qty{9.000}{}. $$

The peak at 1590.46 has 9 protons, and its neighbour has 10. From the first peak we get the mass: $M = 9 \times (1590.46 - 1.0073) = 14{,}305.1$ g/mol.

*Check.* The second peak must give the same mass. It does: $10 \times (1431.52 - 1.0073) = 14{,}305.1$ g/mol. And $z$ has come out as a whole number by itself. If it does not, the two peaks are no neighbours, or they do not belong to one protein.
:::

What if you had guessed wrong? Take 8 for the first peak and 9, 10, 11 for the next ones. Then the four peaks give 12,716, then 12,875, 13,005 and 13,113 g/mol. They do not agree with each other. With 9 all four give 14,305. The moving figure lets you try it. *A wrong charge shows itself at once.*

## What a whole mass tells {#sec:wgh-whole-mass}

Compare with the sum of the parts. If you add the 129 residues of lysozyme and one water, you get 14,313.2 g/mol. The peaks have given 14,305.1. Eight are missing. That is no error, for the instrument is far better than that. Lysozyme has eight cysteines, and each disulfide bond costs two hydrogen atoms, as Chapter 3 has shown. Four bonds, eight hydrogen atoms: *all four bridges are closed*. One number has told us this, and nobody had to look at the shape.

In the same way the instrument sees whatever else has happened to the chain. An added oxygen atom shows as 16 more, a phosphate group as 80 more, and a missing amino acid shows as its own mass. And our two proteins T and D, which made one band in the gel, now make two families. With 30,000 and 31,200 g/mol they are far apart.

What can this method not do? It has trouble with counting. A peak that is twice as high does not mean twice as much protein, because one protein takes up protons more willingly than another. And two chains with the same amino acids in another order have the same mass. For the *order* you need the next step.

## Cut it, and weigh the pieces {#sec:wgh-pieces}

You find a page torn out of a book. Its weight does not tell you the book. But cut the page behind each comma and weigh the strips, and you have a list of numbers that no other page has.

Trypsin is an enzyme that cuts a chain in this way. It cuts on the acid side of each lysine and each arginine, unless a proline comes next [@wikipediatrypsin2026]. Ubiquitin has 76 residues, and trypsin makes 12 pieces of it (@fig:wgh-cut). When you know a sequence, you can say beforehand which pieces will come and what each one weighs.

::: figure fig:wgh-cut {fig=b1-13-cut-into-pieces width=1}
The chain of human ubiquitin in letters, with a cut behind each K and each R. Below, the twelve pieces and the place $m/z$ of each with one proton. Computed from the sequence.
:::

::: example ex:wgh-pieces (The weight of a strip)
One piece of ubiquitin is LIFAGK. Where does it stand with one proton?

*Solution.* Take the masses of the residues, each with the lightest isotopes: L 113.0841, I 113.0841, F 147.0684, A 71.0371, G 57.0215, K 128.0950. The sum is 629.3902. A free piece has one water more than its residues, 18.0106, for the H at one end and the OH at the other. And it carries a proton, 1.0073. Together 648.4081.

*Check.* Six residues with 110 g/mol each would be 660, so the size is right. We use the lightest isotopes here because a small piece shows its isotopes as separate peaks, and the first one is the piece without any heavy atom. For a whole protein we used the mean masses.
:::

::: definition def:wgh-peptide-map (List of peptide masses) {lean="none: a definition"}
Cut a protein with an enzyme that cuts at known places, and measure the masses of the pieces. This is its **list of peptide masses**. One compares it with the lists that a computer makes from all known sequences, and the protein whose list fits best is the candidate.
:::

::: figure fig:wgh-two-lists {fig=b1-13-list-against-list width=1}
The list of ubiquitin, with a small scatter added, against the computed lists of two proteins. Each stroke is one piece. With ubiquitin every stroke finds its partner. With lysozyme none does. Computed for this page.
:::

How sure is such a name? One mass is a weak witness. Among thousands of proteins, many have some piece with nearly the same mass. Suppose that for one stroke a wrong protein fits in one case of fifty. Then two strokes fit by accident in one case of $50 \times 50 = 2500$, and five in one of about 300 million. It is the *number* of agreeing pieces that convinces. So one also says how many pieces did *not* fit. A protein may bear an extra group that is in no list, and a sample may hold two proteins.

A last question stays open. Which order do the letters in a piece have? LIFAGK and IFLAGK weigh the same. For this one lets the flying pieces collide with a thin gas. They break mostly at the peptide bonds, and the steps between the fragments spell the letters one by one. A single pair stays silent even then. L and I are made of the same atoms, so they have the same mass to the last digit.

::: check chk:weigh-it
1. A protein with 20 protons stands at 1501.0. What is its mass, to the nearest hundred?
2. In a family of peaks the ones at small $m/z$ stand closer together. Why?
3. A protein with six cysteines weighs 4 g/mol less than the sum of its parts. What do you think?
4. Look at @fig:wgh-check-which. Which of the two proteins was in the tube?
:::

::: figure fig:wgh-check-which {fig=b1-13-check-which-protein width=0.95}
For check question 4. Five pieces with a small scatter added, as a machine would measure them (simulated), and the computed pieces of two proteins, P and Q. Computed for this page.
:::
