---
title: The molecule with two names
---

UUU means phenylalanine. Hold the two side by side: three letters of RNA, with their flat rings and their charges, and an amino acid with a small oily ring. Does the one fit into the other, as a key into a lock? George Gamow thought so in 1954. He saw holes between the letters of the helix, and each hole should take one amino acid [@wikipediatieclub2026]. It is a pretty idea, and it is wrong. The word and the amino acid never touch.

## An adaptor {#sec:cdn-adaptor}

In January 1955 Francis Crick sent a note to his friends. He could see no reason why a chain of letters should hold an oily side chain, and even less why it should tell leucine from isoleucine. So he proposed something in between: a set of small molecules, each with an amino acid at one place and with letters at another place. The letters would find the word. Sydney Brenner gave the idea its name, *adaptor*. Crick also saw that there must be an enzyme for each amino acid that joins it to its adaptor [@wikipediaadaptor2026].

Think of a plug for travelling. One side fits the wall of the country and the other side fits your machine, and the two sides know nothing of each other. A few years later the adaptor was found in cells, as a small RNA that carries an amino acid [@wikipediaadaptor2026].

::: definition def:cdn-transfer-rna (Transfer RNA) {lean="none: a definition, with nothing to prove"}
A **transfer RNA** is a small RNA with two ends that count: three letters that pair with a codon, and a 3′ end that carries the amino acid for this codon. The three letters are its *anticodon*.
:::

::: figure fig:cdn-two-names {fig=b3-08-two-names-on-one-molecule width=1}
The transfer RNA for phenylalanine from yeast. Left the chain on paper, with its pairs. Right the same chain in space, from measured places [@pdb1ehz]. The colours are the same in both.
:::

On paper the chain of 76 units looks like a leaf of clover. It has one stem and three arms, and each of them is a short double helix (@sec:dna-rna-folds). In space the arms lie on each other in pairs, and the whole has the form of an L. The anticodon sits at the end of one leg and the amino acid at the end of the other. We measured the way between them in the entry 1EHZ: it is about 7 nm [@pdb1ehz]. An amino acid is less than 1 nm long. So there is no way in which the amino acid could feel the word.

::: figure fig:cdn-turn {fig=b3-08-turn-transfer-rna interactive=turn-transfer-rna width=1}
The same molecule from two sides. On the screen you turn it as you like. The red balls are the three letters of the anticodon, and the brown ball marks the place of the amino acid.
:::

A strange thing for a chemist: 14 of the 76 units are not one of the four usual letters [@pdb1ehz]. Enzymes have changed them after the chain was made. Some have one methyl group more, and in two places the base hangs on the sugar by a carbon atom. The four letters are what the gene says. The finished molecule has a richer alphabet.

Which way do you write an anticodon? It pairs with the codon, and paired strands run in opposite ways (@sec:dna-opposite). The codon 5′-UUC-3′ pairs with 3′-AAG-5′. From 5′ to 3′ this is GAA. In our figures the anticodon hangs below the molecule and stands from 3′ at the left to 5′ at the right. So it can be laid on the message without a turn.

## Who knows the code? {#sec:cdn-loading}

Now look for the place where the code is *known*. The ribosome checks only whether the anticodon fits the codon. The transfer RNA carries what somebody has hung on it. That somebody is an enzyme. For each amino acid there is as a rule one enzyme that loads it. It knows the amino acid, and it knows all transfer RNAs that belong to it [@wikipediasynthetase2026]. If you ask where the dictionary is in a cell, the answer is this: in about twenty enzymes.

How do you join an acid to an OH group? In a flask you make an ester, and water has to go. In water this does not run by itself, so the cell pays with ATP. It does so in two steps, and both happen on the same enzyme.

::: figure fig:cdn-loading {fig=b3-08-loading-with-atp width=1}
The two steps. R is the side chain and PP stands for two phosphates that hang together. In step 2 the pair of electrons goes by way of the oxygen above. The figure leaves this out.
:::

$$ \text{amino acid} + \text{ATP} \longrightarrow \text{amino acid-AMP} + \text{PP} $$ {#eq:cdn-activate}
$$ \text{amino acid-AMP} + \text{transfer RNA} \longrightarrow \text{loaded transfer RNA} + \text{AMP} $$ {#eq:cdn-load}

Follow the arrows in @fig:cdn-loading.

1. The acid group attacks the first phosphorus atom of ATP, and two phosphates leave. Now the amino acid hangs on AMP. The bond is a poor one: AMP leaves easily.
2. The OH group at the 3′ end of the transfer RNA attacks the carbon atom of the acid group. AMP leaves, and the amino acid hangs on the transfer RNA by an ester bond.

What did this cost? ATP lost two phosphates and became AMP, so two bonds between phosphates are gone for one amino acid. Keep the number two in mind, for in the next chapter you add up the price of a whole protein. And the ester is worth something. It will pay for the bond between two amino acids (Chapter 9).

## The enzyme looks twice {#sec:cdn-two-looks}

What happens if the enzyme takes the wrong amino acid? The transfer RNA has no eyes, and the ribosome looks only at the anticodon. The wrong amino acid goes into the chain at the place of the right one, and nobody sees it. *An error here is an error for good.* So this is the place where care pays.

The hardest case is isoleucine. Valine has the same form, with one CH₂ group less. What fits a large thing fits also a smaller one, only a little worse. One look cannot tell the two apart better than about 1 in 100 ($10^{-2}$) [@hopfield1976].

::: figure fig:cdn-two-pockets {fig=b3-08-two-pockets width=1}
The enzyme for isoleucine as two sieves. The first pocket stops what is too large. The second one takes what is too small and cuts it off. This is a model, and the sizes are not to scale.
:::

The enzyme has a second pocket, and it does the opposite of the first. What is small enough to go into it is cut off again. Valine goes in, and isoleucine is too large. The structure of 1998 shows both pockets, in two different parts of the protein [@nureki1998]. Together the two looks let about 1 error in 10,000 through ($10^{-4}$) [@hopfield1976].

The second look costs ATP, for a load that is cut off was paid for. This was measured in 1976. For one loaded transfer RNA with isoleucine the enzyme used 1.5 ATP. For one with valine it used 270 [@hopfield1976]. It makes the product again and again, and it throws it away nearly each time. This is how a cell buys care: with energy.

## The third letter has room {#sec:cdn-wobble}

There are 61 codons with an amino acid. Must a cell have 61 kinds of transfer RNA? Most have fewer than 45 [@wikipediawobble2026]. So some transfer RNAs read more than one codon.

Francis Crick saw in 1966 how this can be. The first two letters of the codon must pair as in the double helix. At the third letter there is a little room, and pairs of another form can stand there too. He called it *wobble* [@wikipediawobble2026].

::: figure fig:cdn-wobble {fig=b3-08-one-word-many-partners width=1}
A G in the transfer RNA holds C and also U. With U the two bases are shifted against each other, and two hydrogen bonds are left. The dashed lines show the places of the sugars in a usual pair.
:::

Here are the rules. The left column is the letter of the anticodon that stands over the *third* letter of the codon. It is the first letter of the anticodon if you write it from 5′ to 3′.

| Letter in the transfer RNA | Third letters that it reads |
|---|---|
| C | G |
| A | U |
| G | C and U |
| U | A and G |
| I (inosine, an A that lost its amino group) | C, U and A |

Look again at the square in @fig:cdn-two-forms. In every block, U and C at the third place have the same meaning. There is no exception. G in the transfer RNA cannot tell U from C, and the table never asks for it.

::: check chk:cdn-wrong-load
::: figure fig:cdn-check-load {fig=b3-08-check-wrong-load width=1}
Three loaded transfer RNAs and a message, invented for this page. The anticodons stand from 3′ to 5′.
:::

1. One of the three transfer RNAs in @fig:cdn-check-load carries a wrong load. Which one, and what should it carry?
2. Which chain does the ribosome build from the message?
3. Which of the molecules in the cell could have stopped this error, and when?
:::
