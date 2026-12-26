---
title: Two steps, no loss
---

To take a piece out of a film, you cut twice, throw the piece away and glue the ends. While you look for the glue, both ends lie loose on the table. In a cell a loose end of RNA would drift away in no time, and enzymes that eat loose ends are everywhere. So the cell does it in another way. The cut *is* the glue.

## The first step: an A attacks {#sec:rnp-first-step}

Somewhere inside the intron, most often 20 to 50 letters before its end, there is a certain letter A [@wikipediarnasplicing2026]. As each letter in RNA, it has an OH group at carbon 2′. In a loose chain this group is a danger, for it can attack the phosphorus atom beside it (@sec:dna-rna-breaks). Here it attacks a phosphorus atom too, but a far one: the one at the border between exon 1 and the intron.

::: figure fig:rnp-first-step {fig=b3-07-first-step width=1}
The first step. The oxygen atom at carbon 2′ of the A attacks the phosphorus atom at the first border. The bond to the oxygen atom at carbon 3′ of exon 1 opens.
:::

Take a pencil and follow the arrows in @fig:rnp-first-step.

1. The oxygen atom at 2′ loses its proton and brings a pair of electrons to the phosphorus atom.
2. For a moment phosphorus has five neighbours, and the attacker stands on one side in line with the group that will leave on the other side.
3. The oxygen atom at 3′ of the last letter of exon 1 leaves with the pair of the old bond and takes a proton.

What do you have now? Exon 1 ends with a free 3′-OH group. And the first letter of the intron is tied to an A in the middle of the same intron. The intron has become a loop with a tail, like a rope with a noose. A rope of this kind is called a *lariat*.

::: figure fig:rnp-three-bonds {fig=b3-07-three-bonds-at-one-a width=1}
The branch. The sugar of one A holds three phosphates. Those at 3′ and 5′ belong to the chain, and the one at 2′ holds the first letter of the intron.
:::

In a normal chain each sugar holds two phosphates. The sugar of this A holds three: at 2′, at 3′ and at 5′ (@fig:rnp-three-bonds). In 1984 two groups found this branch in what an intron leaves behind [@padgett1984; @ruskin1984]. In one human intron it was at an A 28 to 37 letters before the end [@ruskin1984]. For the introns of insulin we have found no such measurement. So we do not know which A it is in our gene, and our figures leave it open.

## The second step: the free end attacks {#sec:rnp-second-step}

Now exon 1 has a free OH group at its end. It is the same group with which a chain of RNA grows. It attacks the phosphorus atom at the *second* border, between the intron and exon 2.

::: figure fig:rnp-second-step {fig=b3-07-second-step width=1}
The second step. The free 3′-OH group of exon 1 attacks the phosphorus atom at the second border. The seam closes, and the intron leaves with a free 3′-OH group.
:::

The oxygen atom at 3′ of the last letter of the intron leaves. The two exons are now one chain. And look at the bond between them: it goes from 3′ over a phosphate to 5′, as every other bond in the chain. No one who reads the message can see that there was a seam.

Which phosphate is it in the seam? It is the one that stood at the second border. The one from the first border has gone with the lariat. This was measured, with a radioactive phosphorus atom as a label [@padgett1984].

::: definition def:rnp-splicing (RNA splicing) {lean="none: a definition, with nothing to prove"}
**RNA splicing** is the removal of introns from a chain of RNA and the joining of the exons in their order. For each intron it takes two steps, and in both of them an OH group attacks a phosphate of the chain.
:::

The word comes from sailors. To splice two ropes is to join them without a knot.

## The books of the bonds {#sec:rnp-close-the-books}

::: figure fig:rnp-two-steps {fig=b3-07-two-steps-no-loss interactive=two-steps-no-loss width=1}
Both steps with a chain of twelve letters. The circles are the phosphates that hold two sugars together. On the screen you go from step to step and count them.
:::

::: law law:rnp-bonds-stay (The bonds stay) {lean="none: a count of bonds in a plan of a reaction, not a sentence about numbers that Lean has"}
In each step of splicing one phosphate changes one of its partners. One bond between phosphorus and oxygen forms, and one opens. So the number of phosphates that hold two sugars together stays the same.
:::

*Where does this come from?* Count in @fig:rnp-first-step and @fig:rnp-second-step. In each of them there is one arrow to a phosphorus atom and one arrow away from it. The phosphorus atom had two sugars before, and it has two sugars afterwards. Only one of them is another sugar. No water comes in, and no phosphate leaves.

::: example ex:rnp-books-of-splicing (The books of insulin)
The copy of our gene has 1431 letters, so $1431 - 1 = 1430$ phosphates hold two sugars together. We leave out the phosphates at the very front, for they hold only one. What is there after both introns are out?

| Piece | Along the chain | At the branch | Sum |
| --- | ---: | ---: | ---: |
| the message, 465 letters | 464 | 0 | 464 |
| intron 1, 179 letters | 178 | 1 | 179 |
| intron 2, 787 letters | 786 | 1 | 787 |
| all | | | 1430 |

It closes: 1430 before and 1430 after. A chain fell into three pieces, and not one bond of this kind was lost.
:::

Now take out your prediction. The chemistry itself needs *none*. No ATP is split to make the seam, for no new bond must be paid. The price of the new bond is the old one, and the two are nearly equal. If you wrote "one", you thought as most people do: two cuts are free, and a new bond costs one ATP. But a cut with water would have thrown the energy of the bond away. An attack by an OH group of the chain hands it on.

One more thought, for chemists. When a step costs nothing and brings nothing, it can run back as well as forward. What then makes splicing go one way? The products go away. The message leaves, and the lariat is opened by an enzyme and cut into letters. In B1 you met this trick as *one pulls the other* (@sec:nrg-partner).

Later, an enzyme cuts the branch with water. This is where the books finally lose a bond.

::: check chk:rnp-close-the-books
::: figure fig:rnp-check-books {fig=b3-07-check-close-the-books width=1}
Three states of one chain with 60 letters. One of the numbers is wrong.
:::

1. In @fig:rnp-check-books, which number is wrong, and what must it be?
2. How many free 3′-OH groups are there in each state?
3. Somebody finds that the message after splicing has one phosphate more than the table says. What did he count?
:::

## Two ions hold the place {#sec:rnp-two-ions}

An OH group does not like to lose its proton, and a phosphate with its negative charge does not like to be attacked. In warm water nothing of all this would happen at a border in a useful time. Something must help.

In 1993 Thomas and Joan Steitz proposed what it could be. Protein enzymes that cut or build chains of nucleic acid often hold two metal ions, about 4 Å apart. An RNA could hold two ions in the same way [@steitz1993]. The first ion sits at the oxygen atom that attacks, and there the proton goes off more easily. The second one sits at the oxygen atom that leaves, and it takes the charge that is born there. Both touch the phosphate and pull its electrons.

::: figure fig:rnp-two-ions {fig=b3-07-two-magnesiums-again width=1}
Two magnesium ions at a phosphate. On the left a chain grows by one letter, as in Chapter 4. On the right is the second step of splicing. A plan, not a structure.
:::

Compare the two halves of @fig:rnp-two-ions. A free 3′-OH group attacks a phosphorus atom, on the left and on the right. On the left two phosphates leave as one piece, and on the right the end of the intron leaves. The two ions stand at the same places. It is one piece of chemistry with two uses.

When crystals of an intron came, the ions could be looked for. In the entry 4R0D of the Protein Data Bank two of them stand at the seam, and we measured 3.7 Å between them [@pdb4r0d]. At a resolution of 3.68 Å one should not trust the last digit. But the guess of 1993 was 3.9 Å.
