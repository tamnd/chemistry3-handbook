---
title: Start, stop and price
---

A ribosome that walks is a simple thing. The hard moments are the first word and the last one. At the first word a mistake of a single letter spoils the whole text (@sec:cdn-three-frames). At the last word the chain has to be cut from its holder. And when all is done, somebody has to pay.

## Find the first word {#sec:rbs-start}

There is no gap before the first word, and no sign that says "begin here" to a reader who knows nothing. So how does the machine find it? Living things have two answers.

::: figure fig:rbs-start {fig=b3-09-start-in-the-right-frame width=1}
Two ways to the first word. Above, a pair of short pieces sets the place; this message is invented. Below, the small half walks from the end; these are letters 52 to 68 of the insulin message.
:::

**A bacterium** uses a pair of short pieces. In 1974 John Shine and Lynn Dalgarno read the last letters of the long RNA in the small half. They saw that these letters can pair with a short piece that stands in front of the first word in many messages [@shinedalgarno1974]. A year later Joan Steitz and Karen Jakes found the two really held together, message and ribosomal RNA, as a pair [@steitzjakes1975]. In *E. coli* the piece reads AGGAGGU, and it lies about eight letters before the AUG [@wikipediashinedalgarno2026]. When it is paired, the AUG lies in place P. So the frame is set by a small double helix, and nobody has to count.

**An animal** has no such piece. The small half sits down at the 5′ end, at the cap (@sec:rnp-cap-and-tail). Then it walks along the message until it meets the first AUG [@wikipediatranslation2026]. In the insulin message this is at the letters 60 to 62. You did the same with your finger in @sec:cdn-find-the-frame.

In both cases the first transfer RNA carries methionine, and it is the only one that goes straight into place P. Then the large half comes down on top, and the round of five steps begins.

The rule has its own exceptions. In *E. coli* 83 % of the genes begin with AUG, 14 % with GUG and 3 % with UUG [@wikipediastartcodon2026]. Even there the first amino acid is methionine, because the same first transfer RNA is used [@wikipediastartcodon2026].

## The last word {#sec:rbs-stop}

There is no transfer RNA for UAA, UAG and UGA. Does the ribosome stop because nothing comes? For a long time this seemed possible. In 1967 Mario Capecchi found that something does come. But it is a protein and no transfer RNA [@wikipediareleasefactor2026].

::: figure fig:rbs-stop {fig=b3-09-stop-word width=1}
The end of the insulin message. The word AAC stands in place P and the stop word UAG in place A. The form of the protein is a sketch.
:::

This protein is called a *release factor*. It has about the shape of a transfer RNA, and it stands in place A in the same way. One end touches the stop word. The other end reaches the place where the bonds are made. There it helps a water molecule to do what the amino group of the next amino acid would do. Water attacks the ester, and the chain comes off with a free acid group at its end [@wikipediareleasefactor2026].

Look at the chemistry once more. It is step 3 with another partner. If an amine attacks, the chain gets longer. If water attacks, the chain is finished. *The place of the bond does not know the difference.* So it is important that water does not get in earlier.

## Four bonds for one amino acid {#sec:rbs-price}

Now the bill. We count in phosphate bonds, because that is the coin of the cell. One of them pays about 50 kJ/mol there (@ex:nrg-per-day).

| What | Phosphate bonds for one amino acid |
|---|---|
| Loading the transfer RNA (ATP becomes AMP) | 2 |
| The test in place A (GTP becomes GDP) | 1 |
| The bond between two amino acids | 0 |
| The shift by three letters (GTP becomes GDP) | 1 |
| Together | 4 |

The third line surprises most people. The bond itself costs nothing at the ribosome. It was paid for at the loading, as we saw in @sec:rbs-amine. The exact sum for a chain of $n$ amino acids is $4n - 1$ [@wikipediatranslation2026], because the first one goes straight into place P. For a long chain we say $4n$.

::: example ex:rbs-price (The price of one chain)
What does the chain of 110 amino acids cost that insulin is cut from? How does this compare with what the bonds need?

It takes $4 \times 110 = 440$ phosphate bonds. For one mole of amino acids in the chain that is
$$ 4 \times 50\ \text{kJ/mol} = 200\ \text{kJ/mol} . $$

A peptide bond itself lies only 8 to 16 kJ/mol above its two parts in water [@wikipediapeptidebond2026]. So the cell pays between 12 and 25 times as much as the bond needs.

*Back.* $200/16 = 12.5$ and $200/8 = 25$. One mole of whole chains costs $440 \times 50\ \text{kJ} = 22\,000\ \text{kJ}$, and such a mole weighs about 12 kg.
:::

::: figure fig:rbs-price {fig=b3-09-price-of-a-protein width=1}
The price of one mole of amino acids in the insulin chain. The message has 465 letters, and each letter costs two phosphate bonds. Computed with 50 kJ/mol for one bond.
:::

Where does all the rest go? Into heat, and that is not waste. It buys *order*. A pot of amino acids and heat gives chains in any order. Here 110 amino acids stand in one order, and each place was tested. The two GTP pay for the test and for the direction of the walk. A machine without a price would walk forward and backward, and it would have only one test.

@fig:rbs-price shows one more thing. If a message were used once, it would cost more than the protein. So a message is used again and again.

## Many at once {#sec:rbs-many}

A second ribosome does not wait until the first one is through. As soon as the first word is free, it can begin.

::: figure fig:rbs-many {fig=b3-09-many-at-once width=1}
Five ribosomes on one message. Which one began first?
:::

Such a row is called a *polysome*. It was first described in 1962 [@wikipediapolysome2026]. The ribosome at the right in @fig:rbs-many began first, and so it has the longest chain. All of them make the same protein.

In a bacterium the first ribosome does not even wait for the end of the message. In 1970 Oscar Miller and colleagues spread out the content of broken cells under an electron microscope. They saw that the two works are coupled: the ribosomes sit on a message that is still being made [@miller1970]. In a cell with a nucleus this cannot be. There the message is made and cut inside, and the ribosomes are outside.

::: check chk:rbs-bill
::: figure fig:rbs-check-bill {fig=b3-09-check-count-the-bonds width=1}
Three bills for a chain of 300 amino acids. One is right, apart from the small correction for the first one.
:::

1. Which bill in @fig:rbs-check-bill is right? What is the mistake in each of the other two?
2. How many kJ does one mole of this chain cost, at 50 kJ/mol for each phosphate bond?
:::
