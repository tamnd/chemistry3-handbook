---
title: Sixteen is too few
---

A message has four letters, and a protein has twenty amino acids. So one letter cannot be the name of one amino acid. Four names are not enough for twenty things. The names have to be longer. How long?

## Count the words {#sec:cdn-count-words}

This is a sum that a child can do, and still it was a new thought in 1954. George Gamow, who was a physicist, read the paper about the double helix and saw a problem of counting in it. Two letters give $4 \times 4 = 16$ words, and that is too few. Three give 64, and that is more than enough [@wikipediatieclub2026; @wikipediageneticcode2026].

A word of $n$ letters has $n$ places, and each place has four choices. So the number of words is

$$ N = 4^{n} . $$ {#eq:cdn-words}

::: figure fig:cdn-two-three-four {fig=b3-08-two-three-four-letters width=1}
How many words there are for one, two, three and four letters. The line stands at 21: twenty amino acids and one sign for the end.
:::

::: example ex:cdn-count-words (The shortest word)
A code must name 20 amino acids, and it must say where the chain ends. That makes 21 meanings.
$$ 4^{1} = 4 , \qquad 4^{2} = 16 , \qquad 4^{3} = 64 . $$
Two letters fall short by five words. Three letters leave $64 - 21 = 43$ words over.

*Back.* Ask it the other way round. For which $n$ is $4^{n} = 21$? The answer is $n = \log 21/\log 4 = 2.2$. A word cannot have 2.2 letters, so the next whole number is 3.
:::

Look at what this sum shows, and at what it does not show. It shows that *two are too few*, if all words have the same length. It does not show that a cell takes three. A code with words of four letters would work as well. So would a code with short words for some amino acids and long words for others, as in the signs of the old telegraph. A sum can rule out a thing. That a thing is so, you must ask nature. This comes in @sec:cdn-one-two-three.

And 43 words are left over. What does the cell do with them? There are two simple guesses. Most of the 43 could mean nothing at all. Or many amino acids could have more than one name. Keep your own guess in mind while you read the next figure.

## The whole list {#sec:cdn-the-list}

::: definition def:cdn-codon (Codon) {lean="none: a definition, with nothing to prove"}
A **codon** is a group of three letters of a message that is read as one word. We often say "word" for short.
:::

::: definition def:cdn-genetic-code (Genetic code) {lean="none: a definition, with nothing to prove"}
The **genetic code** is the list that gives each of the 64 codons its meaning: one of twenty amino acids, or the end of the chain.
:::

Here is the list. It is printed twice, with the same entries and the same colours.

::: figure fig:cdn-two-forms {fig=b3-08-code-in-two-forms width=1}
The genetic code as a square and as a wheel. The colours show the kind of the side chain, as in the book on proteins. The word is always read from 5′ to 3′. In the wheel this is from the middle to the edge.
:::

Take the square first. All words that begin with the same letter stand in one row of blocks. All words with the same letter in the middle stand in one column. In a block only the third letter changes. Now the wheel: begin in the middle with the first letter, go outwards to the second and to the third, and read the name at the edge. Try both ways with the word AUG. You should come to methionine, Met.

What do you see? No word is empty. Sixty-one words name an amino acid and three words, UAA, UAG and UGA, mean the end. They are *stop words*. So the second guess was right: most amino acids have several names. Leucine, serine and arginine have six each. Only methionine and tryptophan have one.

And the names of one amino acid do not lie here and there in the table. They are neighbours. In eight of the 16 blocks the third letter can change as it likes, and the meaning stays. We come back to this order in @sec:cdn-neighbours, for it does something useful.

::: figure fig:cdn-wheel {fig=b3-08-wheel-with-side-chains interactive=wheel-with-side-chains width=1}
The wheel with the side chain of each amino acid. On the screen you choose the three letters one after the other, and you see what is still possible after each of them.
:::

Choose the letters in @fig:cdn-wheel one by one. After the first letter many amino acids are still possible, and after the second letter one or two of them. The third letter often adds nothing. Which letter tells you most about the *kind* of the side chain? Go round the wheel and look at the colours. All words with a U in the middle are oily.

## A list of names, and nothing more {#sec:cdn-names}

People say many things of the word "code", so we say here what we mean. A code of this kind is no secret writing. Nobody hid something. It is a list in which a sign stands for a thing, as in the list of the signs of the elements. It is also not the same as the *text*. The text of your genome is your own, and it differs a little from that of your neighbour. The list of 64 words is the same for you, for your neighbour, for an oak and for a bacterium, with a few small exceptions (@sec:cdn-dialects). Your genome is a book, and the genetic code is the dictionary of all the books.

::: example ex:cdn-read-insulin (The first words of insulin)
The text of our gene begins at ATG (@fig:tfp-gene-of-insulin). Its message is AUG GCC CUG UGG AUG CGC and so on. What does it say?

Go word by word through @fig:cdn-two-forms: AUG is Met, GCC is Ala, CUG is Leu, UGG is Trp, AUG is Met again, and CGC is Arg. With the signs of one letter this is M A L W M R.

*Back.* The data base of proteins lists the 110 amino acids of this chain, and it begins with MALWMR [@uniprotinsulinhuman2026]. A program read our whole text in the same way, and all 110 agree. For the first six this is a weak test, because the list has them from a gene, read with the same table. But 82 of the 110 were also found by taking the protein itself apart, without any gene, and these agree too. The word after the last one is UAG, a stop word.
:::

::: check chk:cdn-read-three-words
::: figure fig:cdn-check-read {fig=b3-08-check-read-three-words width=1}
A short message of three words, invented for this page, and a part of the square.
:::

1. Which chain does the message in @fig:cdn-check-read give?
2. Somebody reads the first word from right to left. Which amino acid does he get?
3. Change the last letter of the second word as you like. When does the chain change?
:::
