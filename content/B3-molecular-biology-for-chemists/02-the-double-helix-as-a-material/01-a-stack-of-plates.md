---
title: A stack of plates
---

Everybody has seen the picture: two long rails, and between them the pairs with dotted lines, two for A with T and three for G with C. The dotted lines look like the thing that holds the ladder together. If they do, a helix without them would fall apart, and one with more of them would be firmer. That sounds right. Let us ask the helix.

## Two jobs {#sec:dhm-two-jobs}

::: figure fig:dhm-stack-of-plates {fig=b3-02-a-stack-of-plates interactive=turn-four-pairs width=1}
Four pairs from the side and along the axis. Each pair is a flat plate, 0.33 nm above the last one and turned by 34 degrees. There is no room between them, not even for one molecule of water. Drawn with the mean measures of the helix [@wikipediadnahelix2026]. On the screen you can turn the stack.
:::

A pair is flat and about 1 nm long. The next one lies on it at a distance of 0.33 nm (@fig:dhm-stack-of-plates). This is as close as two flat rings can come, for a carbon atom is about that thick. So the inside of a helix is a full stack with nothing in the gaps.

There are two kinds of contact in it. The hydrogen bonds lie *in* the plates and point from one strand to the other. The flat faces touch *between* the plates, along the axis. The first contact is what everybody draws. The second one has a name.

::: definition def:dhm-stacking (Base stacking) {lean="none: a definition, with nothing to prove"}
**Base stacking** is the contact between the flat faces of two bases, or of two pairs, that lie on each other. The *stacking energy* of a step is the Gibbs energy that the helix gains when two neighbouring pairs close up.
:::

Now ask what happens to each contact when the helix opens in *water*. It does not open in empty space. The groups at the edge of a base were bound to the partner, and now they are bound to water. One bond is broken and another one is made (@fig:dhm-bonds-to-water). The flat faces have no such second choice. Water can only sit on them, and there it gets nothing that it did not have before.

::: figure fig:dhm-bonds-to-water {fig=b3-02-bonds-to-water width=1}
A pair of A with T, closed at the left and open at the right. In the open pair each group has a molecule of water in place of the partner. The number of hydrogen bonds hardly changes.
:::

So here is a guess. The faces hold the helix, and the dotted lines do something else. To test it one must measure the two *one at a time*, and this looks impossible, because no pair closes without its neighbours.

## One cut is enough {#sec:dhm-one-cut}

A group around Maxim Frank-Kamenetskii found a way in [@yakovchuk2006]. Take a piece of DNA and cut *one* of its two strands at one place. All pairs are still there, and no letter is missing. Only the backbone has a cut. What does the helix do at the cut? It has two states. In the first one the two plates at the cut still lie on each other, and the piece is straight. In the second one they have let go, and the piece has a sharp bend, like a tent pole that comes apart at a joint.

A bent piece moves more slowly through a gel than a straight one. Each molecule goes to and fro between the two states many times on its way. So its speed says which part of the time it is straight. This is an equilibrium, and an equilibrium gives a Gibbs energy: $\Delta G^\circ = -RT\ln K$ with $K$ = straight/bent. *No pair opens in this experiment.* What you measure is the stacking.

They did this for all kinds of steps. They also knew what a whole step is worth, from melting. The rest is the part of the pair.

| At 37 °C and 0.015 mol/L of $\ce{Na+}$ | stacking, kJ/mol | pairing, kJ/mol |
| --- | ---: | ---: |
| for a pair of A with T | −3.8 | +2.6 |
| for a pair of G with C | −6.0 | 0.0 |

A minus holds the helix. Read the last column twice. The hydrogen bonds of G with C pay for what is lost to water, and nothing is left over. Those of A with T do not even pay for that. *The pairing of A with T makes the helix weaker.* In Volume B1 the same story had other numbers, from an encyclopaedia and an earlier paper of the group: +0.3 and −2.2 (@sec:dna-who-holds). The two sets do not agree in size. They agree in the message: the stacking holds.

::: figure fig:dhm-holds-and-chooses {fig=b3-02-what-holds-what-chooses width=1}
Two contacts and two jobs. The faces between the plates hold. The edges in the plates choose the partner.
:::

What are the hydrogen bonds good for? Think of a wrong partner. Its edge does not fit. A group that had water before now looks at a group that gives it nothing. The bond to water is lost and no other one is made. *A right pair costs little. A wrong pair costs a lot.* That is how a contact can choose without holding. The price of the wrong pair is the subject of @sec:dhm-wrong-pairs.

And why do flat faces hold at all? The question is older than it looks, and it is not fully closed. A computation from 1995 gives the main part to the forces that need no charge: the attraction between large flat rings, and the water that loses less when two faces hide each other. The charges as a whole work against the stack [@friedman1995]. Do not call it one force with one name. It is a sum with a good end.

## Ten steps {#sec:dhm-ten-steps}

If the contact between neighbours is the thing that counts, then a helix is a sum of *steps* and not of pairs. This is the rule of @law:dna-neighbours, and now you see why it works. The table of @sec:dna-sum has a number for each of the ten steps. John SantaLucia fitted such a set to 108 short helices, and it gave their melting temperatures within about 2 degrees [@santalucia1998].

::: figure fig:dhm-ten-steps {fig=b3-02-ten-steps width=1}
The ten steps in 1 mol/L of salt at 37 °C, from the weakest to the strongest. The colour shows how many pairs of G with C are in the step: none, one or two. Numbers from the table in Volume B1, which has them from an encyclopaedia.
:::

Look at @fig:dhm-ten-steps. The colours come in groups: two weak pairs, one of each, two strong ones. So the old rule "more G and C, firmer helix" is not wrong. But look inside a group. TA is worth 2.5 and AA 4.3 kJ/mol, with the same letters. The *order* counts, because the order says which faces lie on each other.

::: example ex:dhm-same-letters (The same pairs, another order)
**Which helix is firmer at 37 °C, GCGCGC or GGGGGG, each with its right partner?** *Both have six pairs of G with C and eighteen hydrogen bonds. If only bonds counted, they would be equal.*

*GCGCGC* has three steps GC and two steps CG: $3(-9.36) + 2(-9.07) = -46.22$ kJ/mol.

*GGGGGG* has five steps GG: $5(-7.66) = -38.30$ kJ/mol.

*The ends.* In both helices each end is a pair of G with C, and it costs 4.05: together 8.10 kJ/mol. The sums are −38.1 and −30.2 kJ/mol.

*One small thing.* GCGCGC pairs with a copy of itself, and this costs $RT\ln 2 = 1.8$ kJ/mol (@sec:dna-melt). So the numbers are −36.3 and −30.2 kJ/mol.

*What it means.* A difference of 6.1 kJ/mol is a factor of $\mathrm{e}^{6.1/2.58} = 11$ in the constant. The bonds are the same, and the stacks are not.
:::

Keep one warning in mind. These numbers are for 1 mol/L of salt, and those of the small table above for 0.015. Do not mix the two sets. Why should salt matter so much for a contact that has nothing to do with charge? That is the next section.

::: check chk:dhm-add-the-steps
::: figure fig:dhm-check-add {fig=b3-02-check-add-the-steps width=1}
Two short helices, P and Q. Both texts are pieces of the gene of insulin.
:::

1. How many hydrogen bonds has each of the two helices of @fig:dhm-check-add?
2. Which one is firmer? Say it from @fig:dhm-ten-steps, without a sum.
3. Now add the steps. How large is the difference?
4. Somebody says: "A with T *weakens* the helix. So a helix of nothing but A and T cannot exist." What is wrong with this?
:::
