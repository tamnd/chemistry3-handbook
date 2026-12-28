---
title: Three places and a step
---

At the end of the last chapter you had a message, loaded transfer RNAs and a list of 64 words. That is all the knowledge that is needed. But if you put the three into a tube, no protein forms. The words are read by nobody, and the amino acids stay where they are. A machine is missing, and we now walk through it.

## Grains in the cell {#sec:rbs-grains}

In 1955 George Palade looked at thin slices of cells in an electron microscope. He saw small dark grains, 100 to 150 Å across, on many membranes and also between them [@palade1955]. For some years they had several names. In 1958 Howard Dintzis proposed the word *ribosome* [@wikipediaribosome2026]. A cell has many of them: a cell of *E. coli* that grows fast has about 72,000. Together they are more than a third of all that is left when the water is taken away [@bionumbersribosomes2026].

::: definition def:rbs-translation (Translation) {lean="none: a definition, with nothing to prove"}
The **translation of a message** is the making of a protein chain from a messenger RNA. Each word of three letters in the message sets one amino acid, in the order of the words.
:::

::: definition def:rbs-ribosome (Ribosome) {lean="none: a definition, with nothing to prove"}
A **ribosome** is the particle that does this work. It has two halves, and each half is made of long RNA and of many small proteins. The small half holds the message. The large half joins the amino acids.
:::

::: figure fig:rbs-two-halves {fig=b3-09-two-halves width=1}
The two halves and their parts, for *E. coli*. The numbers are from a page that collects them [@wikipediaribosome2026].
:::

@fig:rbs-two-halves is a parts list. Two things stand out. First, about two thirds of the mass is RNA. This RNA carries no message for a protein. It is a part of the machine, and it has its own name, *ribosomal RNA*. Second, there are more than fifty proteins, and yet they are the smaller share. Keep this in mind, for in @sec:rbs-old-enzyme we ask which of the two does the work.

The two halves are apart when nothing is to be done. They come together around a message, and they part again at its end (@sec:rbs-start, @sec:rbs-stop).

## Three places {#sec:rbs-three-places}

Between the halves is room for three transfer RNAs side by side. The places have letters.

- Place A is for the *amino acid* that comes next. A loaded transfer RNA arrives here.
- Place P is for the *peptide*, the chain made so far. It hangs on the transfer RNA in this place.
- Place E is the *exit*. An empty transfer RNA stands here before it leaves.

Along the message they stand in the order E, P, A, from the 5′ side to the 3′ side. So a transfer RNA walks from A to P to E, against the direction in which you read the letters. Or, if you like it better, the ribosome walks along the message toward its 3′ end. Both sentences say the same.

::: figure fig:rbs-turn {fig=b3-09-turn-the-three-places interactive=turn-the-three-places width=1}
Three transfer RNAs and a piece of message in one ribosome of a bacterium that lives in hot springs. The places are measured [@pdb4y4p]. The yellow balls mark where an amino acid or the chain would hang. All else is left out. On the screen you can turn it.
:::

Take your time with @fig:rbs-turn. We measured some distances in it.

| From | To | Distance |
|---|---|---|
| yellow end in A | yellow end in P | 0.6 nm |
| yellow end in P | yellow end in E | 5.0 nm |
| the three letters of the transfer RNA in A | its yellow end | 8.5 nm |

The two ends in A and P nearly touch, and there the new bond forms. The transfer RNA in E is bent away by 5 nm, too far to take part in anything. And the word is far from the bond. We come back to this at the end of the page.

The crystal has two flaws that you should know. There are no amino acids on these transfer RNAs. And the one in E is a second copy of the one in A, which happened to stand there. Its three letters do not pair with the message.

## One step {#sec:rbs-one-step}

The ribosome does the same five things again and again. We show them with words of the insulin message.

::: figure fig:rbs-step {fig=b3-09-one-step-in-five-frames interactive=one-step-in-five-frames width=1}
One round. Blue is the transfer RNA that holds the chain at the start. Orange is the one that brings the next amino acid. On the screen you go through two rounds, with the letters.
:::

1. **Come.** A loaded transfer RNA drifts into place A. A protein with the name EF-Tu holds it by its loaded end, and this protein carries one GTP, a close relative of ATP [@wikipediaeftu2026].
2. **Test.** The three letters of the transfer RNA meet the word. If they pair, the ribosome changes its shape a little, and the GTP is cut. EF-Tu lets go and leaves [@wikipediaeftu2026]. If they do not pair, the transfer RNA as a rule drifts out again, still loaded.
3. **Join.** The chain goes over from the transfer RNA in P to the new amino acid in A. The chain is now longer by one, and it hangs in A.
4. **Shift.** The message and both transfer RNAs move by three letters. A second protein, EF-G, takes part, and a second GTP is cut [@wikipediaefg2026].
5. **Leave.** The empty transfer RNA goes out of E. The next word stands in A, and A is open.

Look at frame 3 once more. Most people expect that the new amino acid jumps onto the chain. It is the other way round. *The whole chain jumps onto the new amino acid.* It may have three beads or three hundred. This is how a ribosome can keep hold of a chain that gets longer all the time. The chain is always tied to a transfer RNA, and the transfer RNA is held by the machine.

It also tells you in which direction a protein grows. The first amino acid keeps its free amino group to the end. Each new one is added at the acid side. So the 5′ end of the message is the amino end of the protein.

How fast is one round? In 1976 it was measured in *E. coli*: 17 amino acids in a second in cells that grow fast, and 12 in cells that grow slowly [@youngbremer1976]. Other collections say about 20 [@bionumbersrates2026].

::: example ex:rbs-how-long (How long for one chain?)
The message of insulin has 110 words with an amino acid. How long does a ribosome need for the chain, at 20 words in a second?
$$ t = \frac{110}{20\ \text{s}^{-1}} = \qty{5.5}{}\ \text{s} . $$

One round takes $1/20\ \text{s} = 50\ \text{ms}$. In this time all five things happen, and also the visits of all the wrong transfer RNAs.

*Back.* Insulin is made in animals, and there the ribosomes are slower. With 6 to 9 words in a second [@wikipediatranslation2026] the same chain takes 12 to 18 s. That is still a short time for a molecule with 1680 atoms.
:::

## Two ends that do not know each other {#sec:rbs-far-away}

Many books say that the ribosome *reads the word and fetches the amino acid*. It is a handy sentence, and it hides the most interesting thing.

::: figure fig:rbs-far-away {fig=b3-09-words-meet-far-away width=1}
The word is tested at the bottom, and the bond is made at the top. The distance is from @fig:rbs-turn. The sizes are not to scale.
:::

Nothing is fetched. Loaded transfer RNAs of all kinds drift through the cell. They bump into place A by chance, one after the other, as people try a door. For a given word only one or two kinds fit, and a cell has some tens of kinds. *Most of those that come are wrong, and they leave.*

And nothing is read in the sense that somebody understands it. The test happens at one end of the transfer RNA, in the small half. The bond is made at the other end, in the large half, 8 nm away. An amino acid is less than 1 nm long, so it cannot reach the word. The place of the bond takes any amino acid that hangs there. The only link between the two ends is the transfer RNA itself, and an enzyme loaded it long before (@sec:cdn-loading).

So the ribosome does two plain things. It asks whether three pairs fit, and it closes one bond. The next page is about the bond, and the one after it is about the question.

::: check chk:rbs-where-is-the-chain
::: figure fig:rbs-check-chain {fig=b3-09-check-where-is-the-chain width=1}
Three pictures of a ribosome. One of them can never be.
:::

1. Which picture in @fig:rbs-check-chain cannot be, and why?
2. Put the other two in order. What happens between them?
3. What has to happen before the next loaded transfer RNA can come?
:::
