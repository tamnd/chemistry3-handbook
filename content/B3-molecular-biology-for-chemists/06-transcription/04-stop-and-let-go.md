---
title: Stop and let go
---

A book has a last page. What does the machine find there? In our library there is no blank page, for the next book begins at once. And the machine holds its message with ten pairs and the DNA with a strong grip, so it will not fall off by accident. It must be *made* to let go.

One way to do this is so simple that you can draw it on a paper napkin. It needs no other protein. The message does it itself.

## A knot and a slippery end {#sec:trx-hairpin}

Near the end of many genes of *E. coli* the message has two special pieces [@wikipediabacterialtranscription2026].

::: figure fig:trx-hairpin {fig=b3-06-hairpin-and-u width=1}
The end of an invented message. A piece that is rich in G and C folds back on itself. Behind it comes a row of U, and only these U still hold the message on the read strand.
:::

1. *A piece that pairs with itself.* It has a run of letters and, a little later, the partners of these letters in the opposite order. As soon as both have left the machine, they find each other and form a small helix with a loop, a *hairpin*. It is rich in G and C, so it is firm (@sec:dna-rna-folds).
2. *A row of U.* When the hairpin forms, the machine is just writing U after U. So the last pairs between message and read strand are all pairs of U with A.

The hairpin forms right behind the machine and tugs at the message. The machine halts for a moment at the row of U. And the row of U cannot hold. The message slips off, the bubble closes, and the machine leaves the DNA.

## Why U? {#sec:trx-weak-end}

Why should the last letters be U? Would any weak pair do? Here chemistry has a small surprise.

You may think like this: U pairs with A with two hydrogen bonds, just as T does, so the pairs of U and A should be as good as those of T and A. In 1980 Martin and Tinoco measured short helices with one strand of RNA and one of DNA. They took five such pairs in a row, with a pair of G and C at each end. The helix with U in the RNA and A in the DNA was at least 200 times less stable at room temperature than the one with A in the RNA and T in the DNA [@martin1980]. The two look almost alike on paper. What makes the difference is how the pairs lie *on top of one another*, and not the bonds across (@law:dna-neighbours).

A study of 2020 measured all sixteen steps for one strand of RNA and one of DNA [@banerjee2020].

::: figure fig:trx-weak-end {fig=b3-06-weak-end width=1}
How much each step from one pair to the next holds a helix of RNA and DNA together, at 37 °C and with little salt. The letters are those of the RNA. The step from U to U does not hold at all.
:::

The step from G to G gives 9.6 kJ/mol. The step from A to U gives 1.7. And the step from U to U gives *less than nothing*: it costs 0.8 kJ/mol.

Now compare two ends. The nine pairs that were seen in 6ALH, with the message GGAGAGGUA, hold with about 42 kJ/mol. A row of nine U would come out at 18 kJ/mol on the wrong side. Such a helix does not hold, not even for a moment. In the machine it holds only because the protein keeps its hands around it. (Both sums count the price of the beginning of a helix, 8 to 11 kJ/mol.)

So the two signals divide the work. The hairpin pulls, and the row of U has nothing to pull against.

::: check chk:trx-no-hairpin
::: figure fig:trx-check-hairpin {fig=b3-06-check-remove-the-hairpin width=1}
Three ends of a message, invented. All three are drawn upright, as if their arms had paired. In two of them something was changed.
:::

1. Which of the three messages comes off well?
2. What is missing in each of the other two?
3. In message c four letters of the right arm were changed. Leave this arm as it is. Which four letters of the other arm would you change so that it works again?
:::

There is a second way in *E. coli*. A protein called rho sits down on the message, runs after the machine and pulls the message off when it catches up [@wikipediabacterialtranscription2026]. In human cells the end is made in another way again: the message is *cut*, while the machine is still running on (@sec:rnp-cap-and-tail).

Did you miss the stop codon? It has nothing to do with all this. A stop codon tells the *ribosome* where the protein ends. The machine of this chapter runs over it as over any other letters, and it goes on for a good while. We come back to it in @mis:trx-stop-codon.

## A small mistake and a short life {#sec:trx-mistakes}

Does the machine make mistakes? Yes, and many more than the fork of Chapter 4. In messages of *E. coli* 46 wrong letters were found in a million [@traverse2016]. That is one in 22,000. In a copy of the DNA of *E. coli* it is one in five billion.

There is a second look here, too. When a wrong letter is in place, the machine gets stuck, goes back by one step and cuts off a piece with two letters. Then it goes on [@wikipediarnapolymerase2026]. But there is no third test, and no repair that comes later.

::: example ex:trx-wrong-messages (How many messages are without a mistake?)
Take a message of 1000 letters and a share of errors of $4.6 \times 10^{-5}$ for each letter. Every letter must be right:

$$ (1 - \qty{4.6}{} \times 10^{-5})^{1000} = \qty{0.955}{} . $$

So 95.5 percent of these messages are whole, and 4.5 percent have at least one wrong letter.

*Check.* On average a message has $1000 \times 4.6 \times 10^{-5} = 0.046$ errors. For so small a number the share of bad messages must be a little less than 4.6 percent, and it is.

*Back.* The study counted what is wrong in the message. A letter may be put in wrongly, or it may be damaged later. The number has both.
:::

One message in twenty with a mistake! Should a cell not worry?

::: example ex:trx-why-errors-matter-less (The same mistake in two places)
Put one wrong letter into the *gene*, and one wrong letter into a *message*. What happens in the next hour?

*In the message.* The message of a bacterium lives for about five minutes. In this time it may be read up to about 40 times [@traverse2016]. So there are some 40 proteins with a wrong part. But its sisters, made from the same gene, are right. After an hour nothing is left of the wrong message.

*In the gene.* Every message has the mistake from now on, and every protein. After the next division both daughters may have it, and so on for ever.

*Check.* The cell takes 200,000 times more care where a mistake stays: $4.6 \times 10^{-5}$ in the message against $2.1 \times 10^{-10}$ in the copy of the DNA.

*Back.* Care costs something (@sec:rpl-race). You proofread a book, and you do not proofread a shopping list. It is not the machine that is worse. The job is another one.
:::
