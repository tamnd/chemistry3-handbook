---
title: Problems
---

All messages without a source are invented for this page. The text of insulin is in @lab:cdn-read-insulin. You may use the square and the wheel of @fig:cdn-two-forms for each problem.

## First steps

::: exercise exr:cdn-four-letter-words {level=1 kind=computation}
Think of a living thing whose words have four letters. It uses the same four letters, the same twenty amino acids and one kind of stop.

1. How many words are there, and how many are left over for second names?
2. How many amino acids can a text of 330 letters name at most?
3. How many letters must you put in, not far from each other, until the old words come back?
4. A cell with words of three letters makes the same protein. Whose gene is longer, and by which factor?
:::

::: exercise exr:cdn-twelve-letters {level=1 kind=context views=true}
A short message is 5′-AUGAAACUGUGA-3′.

1. Read it from the first letter. Which chain comes out?
2. Draw the message as fields with a line under each word, and the chain as beads below.
3. The machine begins one letter later. What comes out now?
4. Write the two strands of the DNA from which this message was copied. Mark both ends of each strand.
:::

::: exercise exr:cdn-one-to-one {level=1 kind=computation}
A message is made from U and G by chance, one part of each.

1. How large is the share of each of the eight words?
2. What are the shares of the amino acids?
3. In @ex:cdn-a-mixture there were three parts U and one part G. What could you conclude from that answer, and cannot conclude from this one?
4. Which mixture of U and G would you take next?
:::

::: exercise exr:cdn-which-end {level=1 kind=context views=true}
A codon is 5′-CAG-3′.

1. Write the anticodon below it, with both ends. Then write it once more from 5′ to 3′.
2. Which amino acid hangs on this transfer RNA?
3. A student writes only "GUC" and gives the note to a friend. The friend reads it from 5′ to 3′. Which codon does he find, and which amino acid?
4. Draw the transfer RNA as an L with the anticodon on the codon. Mark the 3′ end that carries the amino acid.
:::

## Two ideas at once

::: exercise exr:cdn-find-the-frame {level=2 kind=context views=true}
Here is a piece from the middle of a message. You do not know where the words begin.

5′-GCUCGUAGUAUGCUUCAACGUUAGAAACA-3′

1. Cut it into words in all three ways and look for stop words. Draw the three rows below each other.
2. The piece lies in the middle of a gene. Which frame is the right one?
3. How likely is it that a frame of nine words has no stop word by chance? How sure are you of your answer?
4. In another frame there is an AUG and later a stop word. Which short chain would this give? Why do you not take it at once?
:::

::: exercise exr:cdn-two-letters-a-c {level=2 kind=data}
::: figure fig:cdn-problem-two-letters {fig=b3-08-problem-two-letters width=1}
What the table gives for a mixture of three parts A and one part C.
:::

1. Compute the shares of a word with three A, with two A, with one A and with none.
2. Which word can you name at once from @fig:cdn-problem-two-letters?
3. Say for each of the other five amino acids how many A and how many C its word or its words have.
4. A message of A and C in turn gives threonine and histidine in turn. Which two words do you know now?
5. Which words with A and C are still open?
:::

::: exercise exr:cdn-thousand-words {level=2 kind=computation}
A program makes 1000 words by chance, with four equal letters.

1. How many stop words do you expect?
2. A count $N$ of this kind scatters by about $\sqrt{N}$. Between which numbers do most tries lie?
3. A real text of 1000 words, read in one frame, has 12 stop words. What do you think of it?
4. In a genome with many G and C the stop words are rarer. Say why, and what this means for a program that looks for long open frames.
:::

::: exercise exr:cdn-price-of-loading {level=2 kind=computation}
For one loaded transfer RNA one ATP becomes AMP.

1. How many bonds between phosphates are broken to load transfer RNA for the 110 amino acids of the insulin chain?
2. The cell makes ADP from AMP with a second ATP: AMP + ATP → 2 ADP. How many ATP become ADP in all?
3. The enzyme for isoleucine used 1.5 ATP for each right load that left it [@hopfield1976]. Which part of the ATP was lost to the second look?
4. For each load with valine it used 270 ATP. In how many of 270 tries was valine stopped?
5. What would the first pocket have to be able to do so that the second one is not needed?
:::

::: exercise exr:cdn-two-changes-heal {level=2 kind=context views=true}
A message is 5′-AUGGCUGAACUUGGCAAAUAA-3′.

1. Which chain does it give?
2. Letter 5 is lost. Write the new message and its chain. What happens at the end?
3. In the message of part 2 a C comes in between letter 11 and letter 12. Write the message and the chain.
4. Draw the three rows below each other, and mark the words of the third row that are the old ones.
5. The gene of part 3 works. What does this say about the second, third and fourth amino acid?
:::

::: exercise exr:cdn-size-of-the-third {level=2 kind=context}
C and U have one ring, and A and G have two.

1. Write down all words of the square with C or U at the third place. In how many of the 16 pairs does the change from C to U change the meaning?
2. Do the same for A and G. Which pairs are the exceptions?
3. Explain the first result with the pairs of @fig:cdn-wobble.
4. Suppose that a copying machine takes a U for a C more often than an A for a C. Why would this be good luck for the cell?
:::

::: exercise exr:cdn-six-words-and-one {level=2 kind=data}
We counted the words in the text of insulin with a program. Leucine comes 20 times and tryptophan twice.

| Word | CTG | CTC | CTA | CTT | TTG | TTA | TGG |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Times | 14 | 4 | 1 | 0 | 1 | 0 | 2 |

1. Suppose all 61 words were equally common. How often would you expect leucine and tryptophan among 110 amino acids?
2. Does the number of names explain why there is so much leucine?
3. Which share of the leucine words is CTG? In all human genes together it is 40 percent, CTC is 20, CTT and TTG are 13 each, TTA is 8 and CTA is 7 [@wikipediageneticcode2026]. Compare.
4. All six words give the same protein. Name one thing in a cell that could still make them different.
5. Why should you not conclude much from 20 words?
:::

## A long evening

::: exercise exr:cdn-mean-to-the-stop {level=3 kind=derivation}
Words come by chance, and each one is a stop with the chance $p$. Let $L$ be the number of the word at which the first stop stands.

1. Show that $L = n$ has the chance $(1-p)^{n-1}p$.
2. Show that the mean of $L$ is $1/p$. (There is a way without a long sum.)
3. Put in $p = 3/64$. Where in this chapter did you meet the result?
4. After which number of words is the chance of no stop one half? Why is this less than the mean?
5. A cell reads UGA as an amino acid, as mitochondria do, but has only the two other stops. What becomes of the mean?
:::

::: exercise exr:cdn-two-letters-only {level=3 kind=derivation}
A code has only two letters, which pair with each other, and words of one fixed length $n$.

1. How large must $n$ be for 21 meanings? Give the formula for $a$ letters and $M$ meanings.
2. How many changes of one letter has a word? Compare with our code.
3. How long is a gene for 110 amino acids and a stop? Compare with our 333 letters.
4. The machine must move by exactly one word. How many letters must come in until the old words are back?
5. Two letters make one pair, so there is only one kind of step in the double strand. Give one reason for and one reason against such a gene in a living thing. Which parts of your answer are a proof, and which are a guess?
:::

::: exercise exr:cdn-alien-code {level=3 kind=computation}
On another planet the proteins have 30 amino acids, and the messages have 6 letters. All words are equally long, and there is one meaning "stop".

1. How long must a word be?
2. How many words are left over?
3. Suppose all words left over are second names for amino acids. After how many words does a text of chance stop, as a mean?
4. How many changes of one letter are possible in one word, and how many in the whole table without the stop word?
5. A change is silent only if two words with one letter in common have the same meaning. How many of the changes in part 4 can be silent at most? Compare the share with our 24 percent.
:::

::: exercise exr:cdn-better-than-most {level=3 kind=context}
Somebody tells you: "I made a million tables by chance, and only 3011 are as good as ours. So the genetic code was made by selection."

1. What exactly did he compute? Name three choices that he had to make.
2. The number 3011 scatters by about its square root. Is that the largest doubt?
3. With the square of the change in place of the change itself the number is 7739. What does this tell you?
4. Name another way in which neighbours in the table could have become similar.
5. Think of an observation that would speak for one of the two stories and against the other. You need not know whether it was made.
:::
