---
title: Asking the machine
---

A child who learns to talk points at a thing and waits for the word. In 1961 one could do the same with the machine of the cell. One gave it a text and waited for the chain. The hard part was the text. Nobody could write a message of 300 letters in a chosen order. What people could make were messages of one kind of letter, and messages of two or three kinds in an order of chance.

## Only U {#sec:cdn-only-u}

Marshall Nirenberg and Heinrich Matthaei worked with an extract of bacteria. The cells are broken in it, but their ribosomes still work. So it builds protein from a message that you put in. In May 1961 they put in RNA that had only the letter U. They did it twenty times. Each time all twenty amino acids were there, but only one of them carried a radioactive carbon atom. Then they counted how much of the label was in the protein [@nirenberg1961; @wikipedianirenbergmatthaei2026].

::: figure fig:cdn-only-u {fig=b3-08-only-u width=1}
The experiment with one letter. With labelled phenylalanine the counts in the protein went from 70 to 38,000 for each milligram. The bars are measured, the chain is a drawing.
:::

One of the twenty tubes lit up, the one with phenylalanine. So the chain was phenylalanine again and again, and a word of only U means phenylalanine. The same trick gave proline for C and lysine for A. With only G it did not work, and it was found later that messages rich in G fold up on themselves [@nirenberg1968].

Why did they need twenty tubes and not one? The counter hears only the label. It does not say *which* amino acid it hears. So each tube asks one question: is it you?

## Mixtures by chance {#sec:cdn-mixtures}

One letter gives four words at most. For the other 60 you need two or three letters in one message. In those days an enzyme joined the letters in the order in which they came by, so the order was chance. But the *shares* of the letters were known. And from shares one can compute.

::: example ex:cdn-a-mixture (Three parts U, one part G)
A message is made from three parts of U and one part of G. How often does each word come?

The chance of a U is 3/4 and of a G 1/4. A word of three letters has the product of three chances.
$$ P(\text{UUU}) = \left(\tfrac{3}{4}\right)^{3} = \qty{0.422}{} , \qquad P(\text{UUG}) = \left(\tfrac{3}{4}\right)^{2} \cdot \tfrac{1}{4} = \qty{0.141}{} . $$
Each word with one G has 14.1 %, each with two has 4.7 %, and GGG has 1.6 %.

*Back.* There is one word without G, three have one G, three have two, and one has three. The sum is $42.2 + 3 \times 14.1 + 3 \times 4.7 + 1.6 = 100.2$. The 0.2 comes from rounding.
:::

::: figure fig:cdn-mixture {fig=b3-08-mixture-and-shares width=1}
What the table says about a message of three parts U and one part G. Left the shares of the words, right those of the amino acids.
:::

Now turn it round, as the people of 1961 had to. You do not know the table. You measure the right side of @fig:cdn-mixture, and you find cysteine with a third of the amount of phenylalanine. So its word has two U and one G. But *which* place has the G? UUG, UGU and GUU all have the same share. A mixture tells you the letters of a word and hides their order.

And look at valine: 19 % fits no single word. It has two words, one with one G and one with two, and $14.1 + 4.7 = 18.8$. So one also saw that an amino acid can have more than one name.

In this way the letters of about 50 words were found, each without its order [@nirenberg1968]. That is like a puzzle where you have all the letters of each word in a small bag.

## Three letters on a filter {#sec:cdn-triplets}

In 1964 Marshall Nirenberg and Philip Leder found a question that shows the order. You do not need a chain at all. You need only the first step of its making: the ribosome holds a message, and the message holds its partner. The partner is a small RNA that brings the amino acid. The next section of this chapter is about it.

A ribosome is large, and it sticks to a certain filter. The small RNAs with their amino acids go through. Now give the ribosome a message of three letters, a *triplet*. If it holds a partner, this partner stays on the filter too, and with it the label [@nirenbergleder1964; @wikipedianirenbergleder2026].

::: figure fig:cdn-filter {fig=b3-08-triplet-holds-its-partner width=1}
The question of 1964. What stays on the filter is held by the three letters. The small RNA stands with its three letters downwards, and the drawing makes the ribosome much too small.
:::

Three letters are enough. The triplet AAA held the partner for lysine as well as four or five A did. The pair AA held nothing [@nirenberg1968]. This settles the doubt of @sec:cdn-one-two-three: a word has three letters, not six.

A triplet has an order that is known. So one filter gives one word, without any sum. GUU held valine, UGU cysteine and UUG leucine. The mixture had left these three open, for each of them has two U and one G. For the filter they are three different questions.

::: figure fig:cdn-years {fig=b3-08-words-found-by-year width=1}
How the list grew. We found numbers for these three dates only, so no line joins the points. For 1966 the source says that nearly the whole list was read [@wikipedianirenbergleder2026]. It gives no exact number.
:::

## Messages that repeat {#sec:cdn-repeats}

Not every triplet held its partner well. About 50 words could be read on the filter without doubt. The others were found in a third way. Har Gobind Khorana was a chemist, and his group could join letters in a chosen order. It made all 64 triplets [@nirenberg1968]. It also made long messages in which a short piece comes again and again [@wikipediakhorana2026].

Take UCUCUCUC. Read it in words: UCU, CUC, UCU, CUC. In any frame the same two words come in turn. And the chain had two amino acids in turn, serine and leucine. So one of the two words is serine and the other one leucine.

Now take a piece of three letters, UAC UAC UAC. There is no fixed start in such a short test, so the machine begins in any of the three frames. In the first one it reads only UAC, in the second one only ACU, and in the third one only CUA. Out come three different chains, and each has only one amino acid.

And a piece of four letters? Take GUAA, again and again, and cut it into words: GUA, AGU, AAG, UAA, and then GUA again. Every frame runs through the same four words, so no frame can go round UAA. Repeats of four letters that hold UAG, UAA or UGA gave only pieces of two or three amino acids. So these three words end the chain [@wikipediakhorana2026].

In 1968 Nirenberg and Khorana got the Nobel Prize, together with Robert Holley, who had worked out the structure of a transfer RNA [@wikipediageneticcode2026]. From the first word to the prize it took seven years.

::: check chk:cdn-solve-a-word
::: figure fig:cdn-check-solve {fig=b3-08-check-solve-a-word width=1}
Two messages that repeat, and what the machine makes of them.
:::

1. Which two words are in message 1 of @fig:cdn-check-solve? Which three can the machine read in message 2?
2. Which word do both messages have? Which amino acid do both answers have?
3. What do you know now for sure, and what is still open?
:::
