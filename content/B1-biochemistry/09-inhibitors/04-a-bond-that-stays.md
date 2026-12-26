---
title: A bond that stays
---

A key that is put into a lock can be pulled out again. A key that is glued in cannot. Some brakes of enzymes are of the second sort. More substrate does not help, and washing does not help, because there is now a bond where there was only a visit.

This is history and chemistry. Questions about a medicine belong to a doctor or a pharmacist. So this section has no amounts and no advice. It asks one thing: what does a bond do to a rate?

## A piece of aspirin on a serine {#sec:inh-one-acetyl}

::: definition def:inh-irreversible (Irreversible inhibition) {lean="none: a definition"}
In **irreversible inhibition** the inhibitor forms a bond with the enzyme that does not open again while one watches. Each such event takes one enzyme molecule out of the work.
:::

Aspirin is an ester. A group of two carbons, the *acetyl group*, hangs on an oxygen of the ring. The enzyme that it stops is called *cyclooxygenase*. In the pocket of this enzyme stands a serine, number 530 in the chain, and its side chain ends in an OH group. You know from Chapter 7 what such an oxygen can do. In chymotrypsin it takes a piece of the substrate and gives it to water a moment later. Here it takes the acetyl group, and no water comes to fetch it (@fig:inh-acetyl).

::: figure fig:inh-acetyl {fig=b1-09-acetyl-moves width=1}
The acetyl group changes its partner. *Left:* the oxygen of the serine brings two electrons to the carbon of the C=O group. *Middle:* for a moment this carbon has four partners. *Right:* the oxygen of the ring has left with its electrons and has got the hydrogen. The protein keeps the acetyl group.
:::

Count what the protein has gained: C₂H₃O came and one H went, so C₂H₂O stays, 42 g/mol. This is less than a thousandth of the mass of the enzyme. The label on the acetyl group in @fig:inh-opening showed where this small piece had gone, long before anybody could see the pocket. And the more of the label there was on the protein, the less work the enzyme did [@roth1975].

Today one can look. In 2016 a crystal of the human enzyme with the acetyl group on it was published [@lucido2016; @pdb5f19]. In @fig:inh-aspirin you see the serine with its new end. The oxygen of the acetyl group is 0.31 nm from the OH group of a tyrosine, near enough for a hydrogen bond.

::: figure fig:inh-aspirin {fig=b1-09-aspirin-in-place width=0.97 interactive=aspirin-in-place}
Serine 530 with the acetyl group, and the side chains around it, from the file 5F19. Carbon is grey, oxygen red, nitrogen blue; the carbons of the acetyl group are orange. The protein around it is left out. On the screen you can turn it.
:::

How can so small a piece stop a machine of thousands of atoms? It is a matter of place. The substrate of this enzyme is a long bent chain of twenty carbons, and it has to slide into a narrow channel. The serine stands at the wall of this channel. With the acetyl group on it, the channel has a bolt across (@fig:inh-door).

::: figure fig:inh-door {fig=b1-09-door-is-blocked width=0.97}
An idea of the channel, and no portrait. *Left:* the chain slides past the serine and reaches the place of work. *Right:* the acetyl group is in the way. This is what happens in the first of the two human forms of the enzyme. The crystal of @fig:inh-aspirin shows the second form. Its channel is wider, and with the acetyl group it still makes another product.
:::

The enzyme is not broken, by the way. Its chain is folded as before, and its other atoms are where they were. It has a stone in the lock.

## A ring under strain {#sec:inh-ring}

A second story begins with walls. A bacterium has a wall around it, a net of sugar chains that are tied together by short peptides. The last ties are made by enzymes that work with a serine. The serine takes hold of the end of a peptide, two alanines in a row, throws off the last alanine, and gives the rest to a neighbour. So the net gets a new knot [@wikipediapenicillinbinding2026].

Penicillin looks like the two alanines, and it is no peptide. The bond that the enzyme goes for is part of a ring of four atoms (@fig:inh-ring).

::: figure fig:inh-ring {fig=b1-09-penicillin-ring width=1}
What the enzyme expects and what it gets. *Left:* the end of a peptide with two alanines; the red bond is the one that the enzyme opens. *Right:* penicillin, drawn in the same direction. The same bond is part of a ring of four. R stands for a rest that is not important here.
:::

A ring of four is a place of high energy for a C=O group. A carbon with three partners has the lowest energy when the angles between them are near 120 degrees, and the ring forces one of them down to about 90. There is a second thing. In a common amide the nitrogen shares its electron pair with the C=O group, and this makes the bond hard to open. Here a ring of five is fused to the ring of four, the nitrogen cannot lie flat, and it shares less [@wikipediapenicillin2026]. So the ring opens easily when the oxygen of the serine arrives (@fig:inh-opens).

::: figure fig:inh-opens {fig=b1-09-penicillin-opens width=1}
The ring opens on the serine. *Left:* the oxygen of the serine goes to the carbon of the C=O group, and the bond to the nitrogen breaks. *Right:* the penicillin is tied to the enzyme. Nothing has been thrown off, because the nitrogen is still held by the other ring.
:::

Look at the right side again. When the enzyme meets a real peptide, the last alanine leaves and makes room for the neighbour. Penicillin has no part that can leave. Its nitrogen hangs on by the other ring and stands in the way. The enzyme has taken the first step of its work and cannot take the second. Without new knots the wall gets weak while the cell grows, and in the end it breaks.

*Whether somebody takes an antibiotic, and for how long, is a question for the doctor.* Chemistry cannot answer it.

How long does such a bond hold? On one enzyme of this family half of the bonds had opened after 9 minutes [@malhotra1992]; on others they hold for longer or go at once. Is this "for good"? Compare it with the usual work of an enzyme. Take an enzyme with ten acts in a second. Its bond to a real substrate lasts for a tenth of a second. The bond to penicillin lasts several thousand times longer. "Irreversible" is a word for a comparison and not for eternity: the bond outlives the thing that you are watching.

## Washing does not help {#sec:inh-washing}

Now to the rates. Let there be much more inhibitor than enzyme. Then each enzyme molecule has the same chance to be hit in the next minute, whatever happened before. This is a first-order reaction, as in the decay of a radioactive atom. The share that still works falls as $\mathrm{e}^{-k t}$.

::: example ex:inh-for-good (Lost for good)
An invented inhibitor "I" makes a bond with an enzyme. The rate constant is 0.1 per minute. What share of the enzyme still works after 5, 10, 20 and 30 minutes? What happens if you wash the inhibitor away after 20 minutes?

*Solution.* The shares are $\mathrm{e}^{-0.5} = 0.61$, $\mathrm{e}^{-1} = 0.37$, $\mathrm{e}^{-2} = 0.14$ and $\mathrm{e}^{-3} = 0.05$. If you wash after 20 minutes, no more enzyme is lost. But the lost ones do not come back, and the share stays at 14 percent.

*Check.* The half life is $\ln 2/0.1 = 6.9$ minutes. After three half lives, 21 minutes, one eighth should be left. That is 12.5 percent, and our 14 percent at 20 minutes fits.
:::

This gives you a test. A brake that comes and goes sets the rate at once to a lower height, and after washing the full rate is back. A brake that makes a bond pulls the rate down *with time*, and after washing the rate stays where it is (@fig:inh-lost).

::: figure fig:inh-lost {fig=b1-09-lost-for-good width=0.97}
Two invented brakes, washed away at 20 minutes. The one that comes and goes gives everything back. The one that makes a bond leaves 14 percent.
:::

What about more substrate? A substrate in the pocket covers the serine. So it *slows down* the loss, and this has been seen: with its natural substrate in the tube, the enzyme takes up the label of aspirin more slowly [@roth1975]. That is how one knew that the place of the label is near the pocket. The serine got its name later. But substrate that comes later saves nothing that is already lost.

There is an odd consequence. For such a brake the question "what is its $K_\mathrm{I}$?" has no good answer, since the rate depends on how long you wait. If somebody gives you a table with only one time in it, you cannot know which kind of brake you have.

## New ones come {#sec:inh-new-ones}

If the enzyme is lost, how does a body get out of it? It makes new enzyme. A cell with a nucleus can build it from the plan. *Blood platelets* have no nucleus. They are small pieces of a larger cell, they help a wound to close, and they live for eight to nine days [@wikipediaplatelet2026]. A platelet that has lost its cyclooxygenase stays without it. The body has to wait for new platelets.

::: example ex:inh-new-cells (Waiting for new cells)
All cells of a kind have lost an enzyme, and the inhibitor is gone. What share of the cells has the enzyme again after 3, 7 and 10 days? Take two pictures. In the first, each day 10 percent of all cells are replaced, *drawn by chance*. In the second the cells stand in a *queue*: each lives for exactly 10 days, and the oldest go first.

*Solution.* By chance, the old ones are $0.9^3 = 0.73$ after 3 days, $0.9^7 = 0.48$ after 7 and $0.9^{10} = 0.35$ after 10. So 27, 52 and 65 percent are new. In the queue 30, 70 and 100 percent are new.

*Check.* Both begin with 10 percent on the first day. By chance the last old cells take a long time to go, because some are lucky again and again. In a queue nobody is lucky.
:::

Which picture is right for platelets? In 1975 two researchers followed the question with the labelled aspirin. For two days there was no fresh enzyme at all, probably because the mother cells of the platelets had met the aspirin too [@burch1978]. Then the share rose, and it was complete after about twelve days [@rothmajerus1975]. Ten days from nothing to all: this is the queue (@fig:inh-new).

::: figure fig:inh-new {fig=b1-09-new-ones-come width=0.97}
Working enzyme after the inhibitor has gone: the two pictures of @ex:inh-new-cells, both with a pause of two days (computed). The two rings are what the paper of 1975 says: nothing after two days, everything after twelve.
:::

So an effect can last for days after the molecule that made it has left the body. If you only ask how much of the molecule is still there, you will never understand it. You have to ask how old the enzyme is.

::: figure fig:inh-check-wash {fig=b1-09-check-washing width=0.97}
For the check below. Three invented brakes *A*, *B* and *C*. Each is added at the start and washed away after 30 minutes. The substrate is always there in the same amount.
:::

::: check chk:a-bond-that-stays
1. In @fig:inh-check-wash one brake comes and goes, one makes a bond that stays, and one makes a bond that opens again slowly. Which is which?
2. Read the half life of the loss for brake *B*. What share would work after three of these half lives without washing?
3. Aspirin leaves an acetyl group on the enzyme, and penicillin leaves all of itself. Where does this difference come from?
4. Substrate protects an enzyme from a brake that makes a bond. Does it also repair an enzyme that has met it?
:::
