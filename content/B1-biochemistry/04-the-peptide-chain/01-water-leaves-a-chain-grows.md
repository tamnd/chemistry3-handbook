---
title: Water leaves, a chain grows
---

An amino acid has a plus end and a minus end. Put two of them in a row, and the minus end of the first one meets the plus end of the second. How do you make *one* molecule of the two?

## The link {#sec:pep-link}

Look at @fig:pep-join. On the left are glycine and alanine as they are in water. The $\ce{COO-}$ of glycine and the $\ce{NH3+}$ of alanine have three oxygen and hydrogen atoms that are in the way: one O on the left and two H on the right. Take them out, and they are one molecule of water. The carbon and the nitrogen are now free to bond with each other.

::: figure fig:pep-join {fig=b1-04-join-two width=1}
Two amino acids become one molecule. The three atoms in the ring leave as water. The two charges in the middle are gone, and the two at the ends stay.
:::

In letters it is
$$ \ce{^+H3N-CH2-COO- + ^+H3N-CH(CH3)-COO- -> ^+H3N-CH2-CO-NH-CH(CH3)-COO- + H2O}. $$

Count the atoms, as always. Glycine has 10 and alanine has 13, and the molecule on the right has 20. Three are in the water. The charges balance too: two zwitterions go in, and one comes out.

::: definition def:pep-peptide-bond (Peptide bond) {lean="none: a definition"}
A **peptide bond** is the bond between the C of the acid group of one amino acid and the N of the amino group of the next one. Chemists of other fields call the group CO-NH around it an *amide*.
:::

Does this happen when you stir two amino acids into a glass of water? No. The way back is downhill: when water cuts a peptide bond, about 8 to 16 kJ/mol of free energy come out [@wikipediapeptidebond2026]. So a cell has to pay for every link, and it does so at a machine that you have met in Chapter 1, the ribosome. How it pays is a matter for Chapter 14. How a chemist does it on purpose is told in Volumes O4 and O11.

## What is left of an amino acid {#sec:pep-residue}

In the chain an amino acid is no longer whole. It has lost an O to the one side, or an H to the other, or both. It needs a new word.

::: definition def:pep-residue (Residue and backbone) {lean="none: a definition"}
What is left of an amino acid in a chain is a **residue**. The line N, α carbon, C, and then again N, α carbon, C, is the *backbone* of the chain. The side chains stand off from it to the left and to the right.
:::

@fig:pep-four has four residues. Follow the dark line from the left to the right with your finger. The same three atoms come again and again, whichever side chain hangs on them. So a protein is a boring line with an interesting fringe.

::: figure fig:pep-four {fig=b1-04-field-chain-of-four width=1}
Four residues in a chain, His-Glu-Lys-Ala, at pH 7.4. The dark line is the backbone. The amino end is at the left and the acid end at the right.
:::

The line has a direction. One end still has its $\ce{NH3+}$, and we call it the *amino end*. Books also write N-terminus. The other end still has its $\ce{COO-}$, and it is the *acid end*, or C-terminus. Everybody writes and counts a chain from the amino end to the acid end, and this is also the direction in which a cell builds it. So Gly-Ala and Ala-Gly are *two different* molecules. Turn the paper over, and the one does not become the other.

In the middle of the chain all the charges of the common part are gone. What is left are the two ends and the side chains. This is why the charge of a protein depends on its side chains, as you computed in @sec:ami-add-shares.

How heavy is a chain? Add the amino acids and take away one water for each link. For Gly-Ala this is $75.07 + 89.09 - 18.02 = 146.14$ g/mol. For a long chain it is easier to use residues, which are lighter by one water from the start. A mean residue has about 110 g/mol, so a chain of 300 has about 33,000 g/mol. That is the mean protein of Chapter 1.

## How many chains are there? {#sec:pep-count}

At each place of a chain there are twenty choices. The choice at the second place does not depend on the first one. So you multiply.

::: law law:pep-chain-count (The number of chains) {lean="none: a count by multiplication, told in the text"}
A chain of $N$ residues with twenty kinds of side chain can be built in
$$ 20^{N} $$ {#eq:pep-chain-count}
different ways. The two ends count as different, so a chain and the same letters from the back are two chains.
:::

::: example ex:pep-count-five (Five, and seventy-six)
How many chains of five residues are there? How many of 76, the length of a small protein called *ubiquitin* that will be with us through this chapter?

*Solution.* For five it is $20^5 = 3{,}200{,}000$. For 76 take the logarithm: $76 \times \log_{10} 20 = 76 \times 1.3010 = 98.9$. So $20^{76} = 10^{98.9}$, a number with 99 digits.

*Check.* One molecule of each chain of five is a heap of $3.2 \times 10^{6}$ molecules. With 570 g/mol it weighs $3 \times 10^{-15}$ g, and nobody could see it. One molecule of each chain of 76 would have a mass of about $10^{79}$ g. The Earth has $6 \times 10^{27}$ g.
:::

The line in @fig:pep-chains is straight because the scale goes up in powers of ten. Each residue more makes the number twenty times larger. A cell uses a few thousand of these chains. All living things together have tried only the smallest part of what is possible, and nobody has seen the rest.

::: figure fig:pep-chains {fig=b1-04-count-of-chains width=0.9}
The number of different chains against their length. Each step upwards on the scale is a factor of $10^{20}$. Computed from @eq:pep-chain-count.
:::

::: check chk:water-leaves-a-chain-grows
1. Read the chain in @fig:pep-check-read from its amino end and write it with short names. Take care: it is drawn from the right to the left.
2. How many molecules of water leave when 76 amino acids become one chain?
3. How many different chains can you build from *one* glycine, *one* alanine and *one* serine, if you use all three?
4. A chain has the letters GAG. A friend turns it over and says: "Now it is another chain." Is it?
:::

::: figure fig:pep-check-read {fig=b1-04-check-read-sequence width=0.95}
For check question 1. A chain of four residues at pH 7.4.
:::
