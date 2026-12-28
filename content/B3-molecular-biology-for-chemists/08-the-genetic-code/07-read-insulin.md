---
title: Read insulin
---

**A lab on paper.** You need a pencil, squared paper and the wheel of @fig:cdn-two-forms.

## The question {#sec:cdn-read-question}

Can you read a human gene without a computer? I expect that I need ______ minutes for thirty words.

::: lab lab:cdn-read-insulin (Read insulin) {kind=data data=B3/insulin-gene}

Here is the text of the gene of insulin from its first word to its stop word, 333 letters. The introns are out [@ensemblinsulin2026]. It is written as DNA, so read T as U. The number is that of the first letter in the row.

| Letter | Text |
| ---: | --- |
| 1 | ATGGCCCTGT GGATGCGCCT CCTGCCCCTG CTGGCGCTGC TGGCCCTCTG GGGACCTGAC |
| 61 | CCAGCCGCAG CCTTTGTGAA CCAACACCTG TGCGGCTCAC ACCTGGTGGA AGCTCTCTAC |
| 121 | CTAGTGTGCG GGGAACGAGG CTTCTTCTAC ACACCCAAGA CCCGCCGGGA GGCAGAGGAC |
| 181 | CTGCAGGTGG GGCAGGTGGA GCTGGGCGGG GGCCCTGGTG CAGGCAGCCT GCAGCCCTTG |
| 241 | GCCCTGGAGG GGTCCCTGCA GAAGCGTGGC ATTGTGGAAC AATGCTGTAC CAGCATCTGC |
| 301 | TCCCTCTACC AGCTGGAGAA CTACTGCAAC TAG |

The gaps after ten letters are only for your eyes. They are no commas, and they cut words in two.

**Your work.**

1. **The start.** ATG stands three times in this text. Find all three places. Which of them are in the frame of the first one?
2. **Thirty words.** Copy the letters 1 to 90 onto squared paper, one letter in each square. Put a line under each word. Read the words with the wheel and write the sign of one letter below each.
3. **Compare.** Open the entry P01308 of UniProt, or look at the end of this page. How many of your thirty are right? Go back to each wrong one. Did you slip by one letter, or did you go wrong in the wheel?
4. **One letter later.** Begin at letter 2 and read on until a stop word comes. Which word is it, and at which letter does it begin?
5. **Two pairs.** The cell cuts a piece out of this protein later. On both sides of the piece stand two amino acids with a positive charge, Arg or Lys, one beside the other. Read the letters 151 to 180 and 256 to 273, and find both pairs. Mind the frame.
6. **The pieces.** The first 24 amino acids are a signal and are cut off. Chain B goes from number 25 to the first pair. Chain A goes from the second pair to the end. How long are B, A and the piece between the pairs?
:::

::: figure fig:cdn-data-insulin {fig=b3-08-data-insulin-read width=1}
The first 20 words, with an empty line for your reading.
:::

## Compare {#sec:cdn-read-compare}

*Step 1.* The places are 1, 13 and 282. The distance from 1 to 13 is 12, and three divides it. So the second ATG is in the frame, and it is the methionine number 5. The distance from 1 to 282 is 281, and three does not divide it. That ATG is no word of this gene. The three letters lie across two words, GAA CAA TGC.

*Steps 2 and 3.* The chain is MALWMRLLPL LALLALWGPD PAAAFVNQHL [@uniprotinsulinhuman2026]. If all is right up to a certain word and nothing after it, you lost a letter. If one single amino acid is wrong, you went wrong in the wheel.

*Step 4.* TGA, and it begins at letter 77.

*Step 5.* The first pair is CGC CGG, Arg and Arg, the letters 163 to 168. The second one is AAG CGT, Lys and Arg, the letters 262 to 267.

*Step 6.* The first pair has the numbers 55 and 56, and the second one 88 and 89. Chain B has 30 amino acids, from 25 to 54. The piece between has 31, from 57 to 87. Chain A has 21, from 90 to 110. So insulin has 51 amino acids, and more than half of the 110 are cut off or out [@uniprotinsulinhuman2026].

## What these letters cannot do {#sec:cdn-read-limits}

The text says nothing of the *form* of the protein. You read a chain, and the chain folds by itself (the book on proteins tells how). It says nothing of the bonds between the two chains, which hold the insulin together after the cut. And no word says "cut here". The pair of positive charges is a sign for an enzyme, not for the ribosome.

You also did not find the gene. We gave you the first letter. In a text of three thousand million letters the start is the hard part (@sec:cdn-find-the-frame).
