---
title: The Name Aquatolide
---

One wrong structure could be an accident. Here is a second one, and this time you can put your finger on the place in the map where two readings were possible.

## Four carbon atoms change places {#sec:wrg-aquatolide}

Aquatolide comes from a plant, *Asteriscus aquaticus*. Its formula is $\ce{C15H18O3}$, and its first structure was printed in 1989 [@sanfeliciano1989]. Lodewyk and colleagues printed another one in 2012 [@lodewyk2012]. Again a computer spoke first. Bachrach reports the numbers: for the old structure the carbon lines missed by 7.23 ppm in the mean and by 24.3 ppm at the worst place. The group then looked at some 60 other suspects. One of them missed by 1.37 ppm in the mean and by 4.3 at worst [@bachrachaquatolide2012].

This time nobody had to rely on the computer. The substance was isolated again from the plant, new spectra were taken, and a crystal of it was measured [@lodewyk2012]. All of them fit the new structure. Later the substance was also made in a flask [@pauli2016].

::: figure fig:wrg-aquatolide {fig=a2-13-aquatolide-old-new width=1}
The structure of 1989 and the one of 2012. All atoms are drawn at the same places. The two bonds in colour are the only ones that differ. Follow the ring of four carbon atoms with the numbers 2, 3, 9 and 10 in both. Drawn from the structures in the paper of Pauli and colleagues [@pauli2016].
:::

What changed? Look at the four carbon atoms C2, C3, C9 and C10 in @fig:wrg-aquatolide. They make a ring of four in both structures. In the old one you walk around it in the order 2, 3, 9, 10. In the new one the order is 2, 3, 10, 9. So C9 and C10 have changed places. Two bonds went, C2-C10 and C3-C9, and two came, C2-C9 and C3-C10.

That looks like a small thing on paper. In space it is not. The atoms C1 and C11 make a short bridge between C2 and C10. In the old structure these two are neighbours in the square, so the bridge leans on one *side* of it. In the new one they are opposite corners, and the bridge spans the square from corner to corner. Chemists call the first shape a bicyclo[2.2.0]hexane and the second one a bicyclo[2.1.1]hexane.

::: figure fig:wrg-aquatolide-space {fig=a2-13-aquatolide-in-space width=1 interactive=aquatolide-in-space}
The new structure of aquatolide in space. The square is in colour, and the bridge goes over it from corner to corner. On a screen you turn it. Find the two hydrogen atoms at C2 and C10 that look away from each other. The shape is computed.
:::

::: figure fig:wrg-check-bonds {fig=a2-13-check-changed-bonds width=1}
Two small molecules with the same pieces, and the same two shapes as in aquatolide. The corners have no numbers. You put them there.
:::

::: check chk:wrg-changed-bonds
The two molecules of @fig:wrg-check-bonds have the formula $\ce{C6H10}$. Each has two $\ce{CH}$ and four $\ce{CH2}$ groups.

1. In which one do the two $\ce{CH}$ groups have a bond with each other?
2. How many carbon lines does each of them give? Look for groups that change places when you turn or mirror the molecule.
3. Would a DEPT spectrum with its *kinds* of carbon atoms part them, or do you need the number of lines?
:::

## One number with two readings {#sec:wrg-two-readings}

How could a careful group read the wrong order? We cannot look into their heads. But we can look at the numbers in the later paper by Pauli and colleagues, which we read [@pauli2016].

The proton at C2 couples with the proton at C10. The coupling is 7.2 Hz. You know such numbers from Chapter 8: 7 Hz is what two neighbours have, with three bonds between them. The proton at C9 is a singlet, with no visible coupling to the proton at C2. So C10 must be the neighbour of C2, and C9 must be further away. That is the old structure, and each step of this reasoning is a rule from this book.

Both steps are wrong here, for two reasons of shape.

- In the new structure four bonds lie between the protons of C2 and C10. But there are *two* such ways, and each has the form of a W, along which a coupling travels well. Together they give 7.2 Hz.
- The protons of C2 and C9 are true neighbours in the new structure, with three bonds between them. They stand at nearly a right angle, and at a right angle this coupling is close to zero.

Pauli and colleagues write that the reading of 1989 "may have seemed more reasonable" to its authors. It was. A rule that holds for chains of carbon atoms was used in a cage, and there the angles are different.

And the HMBC map? It joins a proton and a carbon atom over two or three bonds. @fig:wrg-spots has the places where the two structures disagree.

::: figure fig:wrg-spots {fig=a2-13-spot-read-again width=1}
Eleven places in the HMBC map of aquatolide. In the upper group the new structure has three bonds between proton and carbon atom, and the old one has four. In the lower group it is the other way round. A filled spot was seen, an empty ring was not. Count the filled spots in each group. A plan without shifts, drawn from the list in the paper of Pauli and colleagues [@pauli2016].
:::

Of the seven spots that only the new structure expects, five were seen. Of the four that only the old one expects, one was seen. So the map *favours* the new structure, and that is also the word of the authors. It does not close the case. Two expected spots are missing, and one spot is there that should be missing. You know both effects from Chapter 10: a missing spot says little, and now and then a coupling gets over four bonds.

There is one more trap. In the map for nearness in space, the NOESY, a spot joins the protons of C2 and C10. That seems to speak for the *old* structure! The authors think that this spot comes from the coupling of the two protons and not from their distance [@pauli2016]. A clue can be a real spot on real paper and still tell another story.

Do you see why no single witness ended this case? The computed lines, the couplings, the HMBC map and the NOESY each had a weak place. Together, and with a crystal, they left one suspect of some 60.
