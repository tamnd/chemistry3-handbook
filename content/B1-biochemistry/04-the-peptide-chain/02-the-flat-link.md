---
title: The flat link
---

On paper the bond between C and N is a single line. A single bond turns, and a chain of single bonds would be a wet string. If you want to know whether a line on paper is right, measure its length.

## A ruler for bonds {#sec:pep-ruler}

You know the rule: the more electrons two atoms share, the shorter the bond between them. For carbon and nitrogen there are two marks to compare with. In methylamine, $\ce{CH3-NH2}$, the bond is single and 1.47 Å long (1 Å is 0.1 nm). In a molecule with a double bond $\ce{C=N}$ it is about 1.28 Å long [@wikipediacnbond2026].

And in a protein? The file 1UBQ of the Protein Data Bank has the places of all atoms of ubiquitin except the hydrogens, from the scattering of X-rays by a crystal [@vijaykumar1987]. The chain has 76 residues and so 75 links. @fig:pep-ruler has the length of each of them.

::: figure fig:pep-ruler {fig=b1-04-bond-length-ruler width=1}
The 75 bonds C-N between the residues of ubiquitin on a ruler, computed from the places of the atoms in 1UBQ. The two marks are the single bond of methylamine and a double bond C=N.
:::

::: example ex:pep-bond-lengths (Three bonds in the backbone)
From the file 1UBQ one gets these mean lengths: N to α carbon 1.473 Å, α carbon to C 1.522 Å, C to the next N 1.319 Å. Which bond is not what the drawing says?

*Solution.* The first one is as long as the single bond in methylamine, 1.469 Å. The second one joins two carbons and is close to the 1.54 Å of a single bond C-C. The third one is drawn single and is 0.15 Å shorter than a single bond. It lies nearer to the double bond than to the single one.

*Check.* A bond to a carbon with only three neighbours is a little shorter in any case, so not all of the 0.15 Å comes from extra electrons. But the C=O beside it speaks too. It has 1.245 Å, longer than the 1.21 Å of an ordinary C=O. One bond has got something, and its neighbour has given something.
:::

One warning belongs to these numbers. A crystal at 1.8 Å does not show each bond to a hundredth of an ångström. The people who built the model into the measured data used a table of usual bond lengths, from small molecules that are known better, and the program held the model near to it. So 1UBQ *agrees* with the short bond, but the best measurement of the short bond is in small crystals. For acetamide, a small molecule with the same group, it is 1.325 Å [@wikipediacnbond2026].

## Two drawings, one bond {#sec:pep-two-drawings}

Why is it short? The nitrogen has a lone pair, and next to it stands a C=O. You have met this case in @sec:more-than-one-drawing: when one drawing is not enough, draw all of them (@fig:pep-two-drawings).

::: figure fig:pep-two-drawings {fig=b1-04-two-drawings-one-bond width=1}
Two drawings of one link. In the left one the lone pair is on N. In the right one it is part of a double bond between C and N, and the oxygen has the minus sign. The link is one thing between the two, all the time.
:::

The molecule does not jump between the two. It has a share of both. The left one counts for more, because it has no separated charges. But the right one counts enough that you can *see* three things.

- The bond C-N is short, and the bond C=O is a little long.
- The nitrogen is hardly a base. Its lone pair is busy, so it takes no proton in a cell. This is why asparagine had no charge in @sec:ami-polar.
- The oxygen is a little more negative and the H on nitrogen a little more positive than you would guess from the left drawing. Keep this for @sec:pep-hungry.

## Six atoms in one plane {#sec:pep-flat}

A double bond does not turn. Half of it is enough to make turning expensive. For the flat form to twist, the share of the right drawing must be given up, and that costs about 80 kJ/mol at the top of the hill [@wikipediapeptidebond2026]. At 25 °C a link gets over this hill about once in 20 seconds. For a bond that sounds slow, and it is: an ordinary single bond C-C turns more than a billion times in one second.

So six atoms lie in one plane: the α carbon, C and O of the one residue, and N, H and the α carbon of the next one (@fig:pep-flat-six). Turn the model and look along the edge. It is a card.

::: figure fig:pep-flat-six {fig=b1-04-flat-six interactive=b1-04-flat-six width=0.9}
Six atoms of one link, between residues 24 and 25 of ubiquitin, with the side chains cut away. Turn it until you see the edge. The atoms are from 1UBQ, and the H is computed.
:::

::: example ex:pep-flatness (How flat?)
Take the dihedral angle of the four atoms α carbon, C, N, α carbon for each of the 75 links of ubiquitin. If the link is flat, with the two α carbons on opposite sides, it is 180°. The mean distance from 180° is 2.4°, and the largest one is 7.9°, at the link from residue 41 to 42. How far out of the plane is the last α carbon then?

*Solution.* The bond N to α carbon is 1.47 Å long and makes an angle of about 121° with C-N. So the α carbon is $1.47 \times \sin 121° = 1.26$ Å away from the line C-N. A twist of 2.4° lifts it by $1.26 \times \sin 2.4° = 0.05$ Å. The worst one is $1.26 \times \sin 7.9° = 0.17$ Å.

*Check.* An atom of carbon has a radius of 1.7 Å. The worst link of this protein is out of the plane by a tenth of that.
:::

The two α carbons could also be on the *same* side. Chemists call the first form *trans* and the second one *cis*. In the cis form the two side chains get into each other's way. So for about a thousand trans links in an open chain there is one cis link. Before proline it is about one in thirty, because proline has a carbon on both sides of its N, and both forms are crowded [@wikipediapeptidebond2026]. All 75 links of ubiquitin are trans.

## A slow death in water {#sec:pep-slow}

Water can cut the link again, and energy comes out when it does. Your skin is full of links and full of water. Why do you not dissolve?

Because the reaction is slow beyond all patience. In water at 25 °C and pH 7 the half life of a peptide bond is somewhere between 350 and 600 years [@wikipediapeptidebond2026]. "Downhill" says where a reaction goes. It says nothing about when.

::: example ex:pep-slow-water (A year in water)
Take 400 years for the half life of one link. What is the rate constant? How many of 1000 links are cut in one year?

*Solution.* From @eq:fas-half-life, $k = \ln 2 / t_{1/2}$. In seconds, 400 years are $400 \times 3.156 \times 10^{7} = 1.26 \times 10^{10}$ s, so $k = 0.693 / (1.26 \times 10^{10}) = 5.5 \times 10^{-11}$ s⁻¹. In one year the share $0.693/400 = 0.0017$ is cut. That is about 2 links of 1000.

*Check.* After 400 years, 500 of them would be cut. If the pace of the first year stayed the same, it would be 690. The number falls short because fewer links are left. The two fit.
:::

A long chain has many links, and *one* cut makes two pieces of it. With $n$ links the whole chain has $n$ chances, so its half life is $n$ times shorter. A chain with the 75 links of ubiquitin would have a half life of $400/75 = 5.3$ years in plain water (@fig:pep-life).

::: figure fig:pep-life {fig=b1-04-how-long-it-lasts width=0.9}
How long a whole chain lasts in water at 25 °C before half of all chains have a first cut. Computed as 400 years divided by the number of links. Water alone is meant, without an enzyme.
:::

This slowness is a gift. A protein stays whole for as long as a cell needs it, and nobody has to repair it each hour. But a stomach has to take proteins apart in a few hours. It has *enzymes* for this, and they make the same reaction faster by a factor of many billions. Chapter 7 opens with this number.

::: check chk:the-flat-link
1. In @fig:pep-check-turns five bonds have a letter. Which of them turn freely, and which one does not?
2. A friend says: "The link is a single bond for half of the time and a double bond for the other half." What would you say?
3. The nitrogen of lysine takes a proton at pH 7, and the nitrogen of a link does not. Why?
4. Two chains have 10 and 100 links. In plain water, how do their half lives compare?
:::

::: figure fig:pep-check-turns {fig=b1-04-check-which-turns width=0.9}
For check question 1. A piece of a chain with five bonds, *a* to *e*.
:::
