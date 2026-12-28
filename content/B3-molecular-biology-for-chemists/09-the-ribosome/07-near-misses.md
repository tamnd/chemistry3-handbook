---
title: Near misses
---

**A lab on paper.** You need a pencil, the square of @fig:cdn-two-forms and the numbers of this page.

## The question {#sec:rbs-misses-question}

An error of one in a thousand is a mean over all words. Are all words in the same danger? I expect that the worst word is ______ times worse than the best one.

::: lab lab:rbs-near-misses (Near misses) {kind=data data=B3/genetic-code}

These are measured shares of errors in living cells. Each time a transfer RNA sat down on a word that is not its own. The anticodons stand from 3′ to 5′, so that you can write them below the word.

| | The word | What came | Its anticodon | Errors for one word |
| --- | --- | --- | --- | ---: |
| a | UGG, Trp | Cys | 3′-ACG-5′ | 3 to 4 in 1000 [@bouadloun1983] |
| b | CGU or CGC, Arg | Cys | 3′-ACG-5′ | 1 in 1000 [@bouadloun1983] |
| c | GGA, Gly | Glu | 3′-CUU-5′ | 1 in 10,000 [@joshi2018] |
| d | its rarest error | Glu | 3′-CUU-5′ | 1 in 1,000,000 [@joshi2018] |
| e | the rarest that could be seen | several | several | 1 in 500,000 [@manickam2014] |

Rows a and b are from *E. coli*. Rows c and d are from yeast. The paper behind row b names the amino acid, but its summary does not name the word. We chose the two words that fit the anticodon best.

**Your work.**

1. **Find the bad pair.** For the rows a, b and c write the anticodon below the word. Mark the pair that does not fit. At which of the three letters does it stand?
2. **Lay it out.** Draw a line with marks at $10^{-6}$, $10^{-5}$, $10^{-4}$, $10^{-3}$ and $10^{-2}$. Put in all five rows. How many times worse is the worst than the best?
3. **All neighbours.** The anticodon 3′-CUU-5′ belongs to GAA. Write down the nine words that differ from GAA in one letter. For each one write the pair that does not fit, and look up the amino acid.
4. **A rule.** In 2014 a group found that the most frequent errors have one of three bad pairs: U with U, U with C, or U with G. In the ribosome these three can take nearly the form of a usual pair [@manickam2014]. Mark the words of your list that are in danger by this rule.
5. **Test the rule.** Do the rows a, b and c obey it?
6. **What a mean hides.** Invented: a message has 300 words. Five of them have an error of 1 in 1000, and 295 an error of 1 in 100,000. How many errors do you expect in one chain? Which share of them comes from the five?
:::

::: figure fig:rbs-data-misses {fig=b3-09-data-near-misses width=1}
The rows a to e on one scale. The grey band is the usual range of means.
:::

## Compare {#sec:rbs-misses-compare}

*Step 1.* In row a it is G with G at the third letter. In row b it is C with A at the first letter. The pair of U or C with G at the third letter is allowed (@sec:cdn-wobble). In row c it is G with U at the second letter.

*Step 2.* From $10^{-6}$ to 3 or $4 \times 10^{-3}$ is a factor of 3000 to 4000. But do not take it too seriously. The two ends come from two living things and two ways of counting.

*Steps 3 and 4.*

| Changed letter | Word, bad pair, amino acid |
| --- | --- |
| first | **UAA** U with C, stop; CAA C with C, Gln; AAA A with C, Lys |
| second | **GUA** U with U, Val; **GCA** C with U, Ala; **GGA** G with U, Gly |
| third | **GAU** U with U, Asp; **GAC** C with U, Asp; GAG G with U, Glu |

GAG is no error, for it is a second word for Glu. So eight words are left, and six of them are in danger by the rule. But only one of them, GGA, had the most frequent errors in the test [@joshi2018].

*Step 5.* Only row c does. The two worst rows have pairs that the rule does not allow. Is the rule wrong, or were the older numbers something else? They come from different years and different methods. We read only the summaries of these papers, so we cannot decide it for you. *Write it down as open.* That is a result too.

*Step 6.* The five give 0.005 errors and the 295 others give 0.00295, together 0.008. So 63 % of the errors come from less than 2 % of the words. The mean for one word is 1 in 38,000, and hardly any word has it. A review of 2019 says just this of real cells. Errors come in two classes, a few frequent ones and many rare ones, and one mean for all is misleading [@joshi2019].

## Which words are in danger? {#sec:rbs-misses-danger}

Two things come together. The first one you know now: a neighbour must exist whose bad pair can hide in the form of a good one. That is a matter of three pairs.

The second one is a matter of numbers. Think of a word whose own transfer RNA is rare in the cell. Then place A stays empty longer, and nearly right ones have more tries. In 2007 this was found for *E. coli*: if there is little of the right transfer RNA, errors are more frequent [@kramer2007]. The test did not get worse. *There were fewer right ones to take the place.*

So the share of errors belongs to a word in a certain cell, and not to the ribosome by itself.

## What these numbers cannot say {#sec:rbs-misses-limits}

They say how often an error happens. They do not say what it does. A wrong amino acid on the surface of a protein may do nothing, and the same one in the active site may stop all work.

They also cannot tell you what is typical. People measure where they can see something. Tryptophan stands only once in the protein of row a, and this made the count possible. The words that nobody could test are not in the table.
