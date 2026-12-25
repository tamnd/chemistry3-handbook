---
title: Three side chains at work
---

Now we go back to the 400 years. The link in a protein is an *amide*, C(=O)-N. Why is it so slow to open, and what would you do about it if you had only side chains to work with?

## Why water is so slow {#sec:enz-water-slow}

To open the link, an oxygen atom must attack the carbon of the C=O. Two things stand in its way. The oxygen of water has a pair, but it holds on to it: with both its H atoms it is a poor nucleophile. And the carbon does not need the pair badly, because the nitrogen next to it shares its own pair with the C=O. Then, when the attack has happened, the nitrogen must leave, and as $\ce{R-NH-}$ it is a bad leaving group (@def:sub-leaving-group).

So there are three jobs. *Make the oxygen a better nucleophile. Hold the minus charge that comes up on the other oxygen. Give the nitrogen a proton before it leaves.* A chemist in a laboratory uses strong acid or strong base and boils for a day. The enzyme uses three side chains and two N-H groups, in neutral water.

## Three in a row {#sec:enz-three-in-a-row}

*Chymotrypsin* is a protein of the gut. It opens a chain behind a large flat side chain like phenylalanine, because such a side chain fits into an oily pocket beside the place of work [@wikipediachymotrypsin2026]. At this place three side chains lie in a row: *Ser 195, His 57 and Asp 102* (@fig:enz-triad).

::: figure fig:enz-triad {fig=b1-07-triad-in-place width=1}
The three side chains and the link that will be cut, at pH 7.4. Serine stands next to the C=O. Histidine can take the H of serine. Aspartate holds the histidine from the other side. The two N-H groups at the top wait for the oxygen. Drawn, not measured.
:::

Look at their numbers: 57, 102 and 195. They are far apart in the chain, and the fold brings them together, as in lysozyme.

What does each one do? The OH of *serine* is no better than water when nothing helps it. But next to it the ring of *histidine* has a nitrogen atom with a free pair. It takes the H of the serine at the moment when the oxygen attacks. The ring becomes positive by this, and on its other side the minus of *aspartate* holds it, in the right turn and with the right charge. The other oxygen, the one of the C=O, becomes negative. It lies between two N-H groups of the backbone, and they hold it [@wikipediaoxyanionhole2026].

::: definition def:enz-triad (Catalytic triad) {lean="none: a definition"}
A **catalytic triad** is a row of three side chains in an active site that work together: one attacks the substrate, the second takes its proton and gives it on, and the third holds the second in its place. In chymotrypsin they are serine, histidine and aspartate.
:::

## Four acts {#sec:enz-four-acts}

Take a pencil and draw along. Each act has the same pattern as the substitutions of Volume O1: a pair comes, a pair goes. Chapter 14 of Volume O2 has the same cut in the language of a chemist, and calls it an acyl transfer. The names of the acts are the same there.

*Act 1: serine attacks* (@fig:enz-attack). The pair of the oxygen of serine goes to the carbon of the C=O. The second pair of the C=O goes up to its oxygen, which becomes negative. At the same time histidine takes the H of the serine. The carbon now has four single bonds and is no longer flat. This is a short stop, and close to it, before and after, are the tops. The two N-H groups hold *this* shape better than the flat C=O of the substrate. Here is the bent box of the last section.

::: figure fig:enz-attack {fig=b1-07-triad-attack width=1}
Act 1. Left with the arrows, right the result. Follow the charge: serine had none, and now there is a minus on the oxygen above and a plus on histidine.
:::

*Act 2: the first piece leaves* (@fig:enz-first-leaves). The minus comes back down and makes the C=O again. The bond from carbon to nitrogen breaks. The nitrogen does not leave as a bad $\ce{R-NH-}$, because histidine hands it the H that it took from serine. It leaves as an amine, and the first piece of the chain drifts away. The other piece hangs on the serine. For a moment the enzyme is *not* what it was.

::: figure fig:enz-first-leaves {fig=b1-07-triad-first-leaves width=1}
Act 2. The nitrogen takes the H from histidine and goes. What stays is an ester: the rest of the substrate on the oxygen of serine.
:::

*Act 3: water attacks* (@fig:enz-water-comes). A molecule of water comes to the empty place. It does what serine did in act 1, with the same help. Histidine takes one of its H atoms, and its oxygen attacks the C=O.

::: figure fig:enz-water-comes {fig=b1-07-triad-water-comes width=1}
Act 3. The same arrows as in act 1, with water in the role of serine. The oxygen of water is marked with a star, so that you can find it again.
:::

*Act 4: the second piece leaves* (@fig:enz-second-leaves). The minus comes down once more. This time the bond to the oxygen of *serine* breaks, and serine takes its H back from histidine. The second piece goes with the oxygen of the water in its new acid group. In water of pH 7.4 it loses a proton and becomes $\ce{COO-}$.

::: figure fig:enz-second-leaves {fig=b1-07-triad-second-leaves width=1}
Act 4. The enzyme is again what it was in act 1. Compare the three side chains here with those of @fig:enz-triad, atom by atom.
:::

Now count. One link is open, one water is used, and *nothing* in the enzyme has changed. That is what @def:enz-enzyme asked for. In between it held a part of the substrate with a real bond. "Not changed in the end" is not the same as "did not take part" (@def:cat-catalyst).

::: figure fig:enz-two-halves {fig=b1-07-profile-of-two-halves width=1 interactive=triad-all-steps}
The profile of the four acts. The deep valley in the middle is the piece on the serine. Each half has a small valley with the negative oxygen near its top. In the reader you go through the acts one by one, and a point on the profile shows where you are. Drawn, not measured.
:::

## What is each one worth? {#sec:enz-worth}

How do you find out whether a side chain matters? Take it away and measure. One can make the enzyme with another amino acid at one place, one that has nothing to give there. Paul Carter and James Wells did this with *subtilisin*, an enzyme with the same three side chains, and published it in 1988.

::: example ex:enz-triad-worth (A bill in kJ/mol)
Subtilisin opens a link $10^9$ to $10^{10}$ times faster than water does. Of this, the three side chains together give a factor of about $2 \times 10^6$ [@carter1988]. What part of the energy is it, and what is left for the rest of the pocket?

*Solution.* At 25 °C, $RT \ln(2 \times 10^6) = \qty{36.0}{kJ/mol}$. The whole is $RT \ln 10^9 = \qty{51.4}{kJ/mol}$ to $RT \ln 10^{10} = \qty{57.1}{kJ/mol}$. So the triad gives about two thirds. The rest is a factor of $10^9/(2 \times 10^6) = 500$ to 5000, or 15 to \qty{21}{kJ/mol}. It comes from the pocket without the triad: from the place, and from the N-H groups that hold the oxygen.

*Check.* Factors multiply and energies add: $36.0 + 15.4 = \qty{51.4}{kJ/mol}$.
:::

So an enzyme that has lost all its three working side chains is still hundreds of times faster than water. Even without them, a good place is worth something. And one more result: when only the aspartate of chymotrypsin is missing, the enzyme is more than 10,000 times slower [@wikipediacatalytictriad2026]. The aspartate never touches the substrate. It holds the one that holds the proton.

Here is a last surprise. Subtilisin comes from a bacterium. Its fold is different from the fold of chymotrypsin, and its three side chains have other numbers: Asp 32, His 64 and Ser 221 [@wikipediasubtilisin2026]. Even their order in the chain is different. The two proteins are not relatives. The same three side chains in the same row were *found twice*, and by now people know more than twenty families of proteins that have such a row, each with its own fold [@wikipediacatalytictriad2026]. There seem to be only a few good ways to do this job with the twenty amino acids.

::: check chk:three-side-chains-at-work
1. In which acts does histidine take a proton, and in which does it give one?
2. @fig:enz-check-arrow shows act 3 with one arrow missing. Which one?
3. After act 2 all water is taken away. What happens to the enzyme?
4. Where is the oxygen atom of the water after act 4?
:::

::: figure fig:enz-check-arrow {fig=b1-07-check-arrow-missing width=0.95}
For check question 2. Act 3 with one arrow missing.
:::
