---
title: Problems
---

All genes, bands and glasses without a source are invented for this page. The gene of insulin is the one of this book, with 1431 letters in its copy, and its pieces are in @sec:rnp-five-pieces.

## First steps

::: exercise exr:rnp-lengths-of-the-pieces {level=1 kind=computation}
The copy of a gene has 2400 letters. Its exons are the letters 1 to 150, 401 to 620 and 1501 to 2400.

1. How long are the two introns?
2. How long is the message?
3. Which part of the copy is thrown away, in percent?
4. The text for the protein begins at letter 420 of the copy. At which letter of the message does it begin?
:::

::: exercise exr:rnp-both-borders {level=1 kind=context views=true}
Here is a short gene and its message.

- gene: 5′-CCATGGCAGGTAAGTCTAACTTTCAGGATTAA-3′
- message: 5′-CCAUGGCAGGAUUAA-3′

1. How many letters has the intron? You can find this without looking for a border.
2. Find the intron with the rule of GT and AG.
3. How many other pairs of borders give the same message?
4. Draw what you would see if the message lay on the right strand of this gene, as in @fig:rnp-loops. Which strand must it be?
:::

::: exercise exr:rnp-four-free-exons {level=1 kind=computation}
A gene has six exons. The first and the last one always stay. The four in the middle may stay or go.

1. How many messages are possible?
2. How many of them have exactly two of the four?
3. Now exons 3 and 4 never stay together. How many messages are left?
4. How many proteins are there at most, and why may there be fewer?
:::

::: exercise exr:rnp-which-end {level=1 kind=context views=true}
A student has drawn a lariat and written five lines beside it.

- a: The first letter of the intron is held at the A of the branch.
- b: The bond goes from 5′ of the first letter to 3′ of the A.
- c: The end of the tail is a free 3′-OH group.
- d: The loop is the long part, and the tail is the short one.
- e: The sugar of the A holds three phosphates.

1. Which line is wrong, and what must it say?
2. Draw the A with its sugar and its three phosphates. Write 2′, 3′ and 5′ at the right places.
3. How many free ends has a lariat?
4. An enzyme eats RNA from free 5′ ends. What does it do to a lariat?
:::

## Two ideas at once

::: exercise exr:rnp-loops-and-introns {level=2 kind=context views=true}
::: figure fig:rnp-problem-loops {fig=b3-07-problem-a-loop-too-many width=1}
A message lies on one strand of a gene. Invented for this page.
:::

1. How many introns do you see in @fig:rnp-problem-loops? Which loops are they?
2. How many exons has the message at least?
3. Loop b is on the other side. What does it mean?
4. The piece of DNA came from another person than the message. Give a simple reason for loop b.
5. Would you see an intron of 20 letters in such a picture? One letter in a double strand takes about 0.3 nm, and a picture shows nothing under some 10 nm.
:::

::: exercise exr:rnp-three-introns {level=2 kind=computation}
A copy has 5000 letters and three introns of 300, 1200 and 2100 letters. Count only phosphates that hold two sugars together.

1. How many are there before splicing?
2. How many are in the message and in each lariat afterwards? Close the books.
3. How many are left when the three branches have been opened with water?
4. How many are left when the introns have been cut into single letters, and the message is whole?
:::

::: exercise exr:rnp-seam-one-letter-off {level=2 kind=context views=true}
In the message of insulin the words around the second seam are GAG GAC CUG CAG G|UG GGG CAG GUG. The line shows the seam.

1. Now the cut comes one letter too *early*, and the last G of exon 2 goes with the intron. Write the letters and mark the new words.
2. How many letters has the message now?
3. In another slip the machine takes the last border three letters too late, and UGG is lost at the beginning of exon 3. Write the words again. How many words are gone, and how many are new?
4. Draw the three rows below each other. Which of the two slips would you rather have in a protein, and why?
:::

::: exercise exr:rnp-gt-by-chance {level=2 kind=computation}
The gene of insulin has 456 letters G, 259 letters T, 247 letters A and 469 letters C.

1. In @ex:rnp-gt-and-ag we expected 89 times GT, with four equal letters. What do you expect with the true numbers?
2. The gene has 70 times GT. A count of $N$ by chance scatters by about $\sqrt{N}$. Is 70 a surprise?
3. How many letters must a sign have so that it stands in this gene less than once by chance? Take four equal letters.
4. How many for a whole set of the genome, with $3.055 \times 10^{9}$ pairs, when both strands count?
:::

::: exercise exr:rnp-no-oxygen-at-two {level=2 kind=context}
A chemist makes a short RNA with one intron. At the A of the branch the sugar has H at carbon 2′ in place of OH, as in DNA. Everything else is as before.

1. Which step stops, and why?
2. Does the other step still go? Say why or why not.
3. In a second RNA the H is at the last letter of exon 1, and the A is normal. Which atoms of this letter are needed in the two steps? What do you expect?
4. In a real glass with the first RNA a little message is found after all. Give two reasons that one would have to test.
:::

::: exercise exr:rnp-ten-long-introns {level=2 kind=computation}
A gene has ten introns of 6000 letters each, and exons with 2000 letters in all.

1. Which part of the copy reaches the message?
2. The longest intron of the fly has 3.6 million letters, and the copying machine needs three days for the gene. How many letters does it add in one second?
3. How long does the copy of our gene with ten introns take at this speed? And the copy of the insulin gene?
4. The introns are taken out while the copy still grows. What would the cell lose if it waited until the end?
:::

::: exercise exr:rnp-two-bands {level=2 kind=data}
An RNA of 900 letters has an intron of 413 letters that cuts itself out. All its letters carry the same small amount of label. The pieces are parted by their length, and the counts of each band are taken. (Leave out the loose letter G that the intron takes along.)

| Band, letters | Counts at the start | Counts later |
| ---: | ---: | ---: |
| 900 | 7200 | 3600 |
| 487 | 0 | 1948 |
| 413 | 0 | 1239 |

1. What are the bands at 487 and 413 letters?
2. The counts say how many *letters* are in a band. Compute numbers that are proportional to the number of *molecules*.
3. Which part of the RNA has been spliced?
4. Do the books close, in letters and in molecules? What may have happened to some introns?
5. Somebody sees only the counts and says: "Less than a third of the RNA was spliced, for 1948 is less than a third of 7200." What is wrong?
:::

## A long evening

::: exercise exr:rnp-any-number-of-introns {level=3 kind=derivation}
A copy has $L$ letters and $k$ introns with the lengths $n_1, n_2, \dots, n_k$. Count phosphates that hold two sugars together.

1. How many are there in the copy, in the message and in one lariat?
2. Show that the sum after splicing is $L - 1$, for each $k$.
3. Does it matter in which order the introns leave?
4. What is the sum when all $k$ branches have been opened with water?
5. An intron like that of 1982 takes a loose letter G to its front and makes no branch. Show that these books close too. What do you have to count on the left side?
:::

::: exercise exr:rnp-price-of-letters {level=3 kind=estimation}
To put one letter into a chain of RNA costs the cell two energy-rich phosphate bonds, if the letters of old chains are used again. To put one amino acid into a protein costs four.

1. What do the 966 letters cost that are thrown away for one message of insulin?
2. What does one chain of 110 amino acids cost?
3. One message is read 1000 times. How large is the price of the introns, compared with that of the protein?
4. The mean human gene has introns of 60,000 letters in all. Take a protein of 430 amino acids. How often must a message be read so that the introns cost less than one tenth of the protein?
5. Which cells would you expect to have few introns: those that must grow fast and make many short-lived messages, or others? What does your estimate leave out?
:::

::: exercise exr:rnp-no-border-by-chance {level=3 kind=estimation}
One sure letter in a sign makes it four times rarer. We say that it has 2 bits, because $4 = 2^{2}$. A sign with $b$ bits stands by chance at one place in $2^{b}$.

1. How many bits must a sign have so that it stands less than once by chance in a copy of 62,000 letters?
2. And so that it happens in one gene of 100?
3. GU and AG have how many bits each? Is one of them enough?
4. A letter that is right in half of the cases, with the others equally common, has 0.2 bits. Why is a border made of many such letters weak, but not useless?
5. A machine asks for three signs in the right order: a first border with 8 bits, a branch with 4 bits, and a last border with its stretch of C and T with 9 bits. Compare the sum with parts 1 and 2. Why does the sum say too little about how often the machine is wrong?
:::

::: exercise exr:rnp-show-no-protein {level=3 kind=context}
You have an RNA that cuts itself, and a colleague says: "There is a trace of an enzyme in your glass, and you did not find it." Think on paper only.

1. There are $10^{12}$ RNA molecules in the glass, and a test for protein finds $\qty{1}{ng}$ or more. The enzyme has 50,000 g/mol. How many molecules of it can hide?
2. Half of the RNA is spliced in one hour. How many introns must each hidden enzyme cut in that hour? Does this number refute your colleague?
3. You make the glass ten times thinner, with the same water and the same ions. What happens to the *time* for one half if a loose enzyme must first find each RNA? And what happens if each RNA cuts itself?
4. Give two more tests that take the ground from under the trace. Which one do you find the strongest?
:::
