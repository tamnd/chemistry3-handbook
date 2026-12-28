---
title: Problems
---

One set of our chromosomes has $3.055\times10^9$ pairs, and *E. coli* has $4.64\times10^6$. One place in 16 has GG beside it. A text of twenty letters is one of $4^{20} = 1.1\times10^{12}$. All texts in the problems are invented. Everything is on paper.

## First steps

::: exercise exr:cpr-fold-a-repeat {level=1 kind=context views=true}
::: figure fig:cpr-problem-fold {fig=b3-14-problem-fold-a-repeat width=1}
An invented repeat and the empty fields of its other strand.
:::

1. Write the letters of the lower strand.
2. Read the lower strand from its own 5′ end. How many letters at the beginning are the same as in the upper strand?
3. Fold the *upper* strand back on itself. Which letters pair with each other, and which stay in the loop?
4. In 1987 an enzyme stopped at such a place. Say in one sentence each what a reader of the gel sees, what the molecule does, and what the paper with the letters shows.
:::

::: exercise exr:cpr-sixteen-letters {level=1 kind=computation}
Suppose that a guide had only 16 letters, with GG beside its place.

1. At how many places of our genome does its text stand by chance, with no letter wrong?
2. How many texts have at most one wrong letter?
3. At how many places do you expect them?
4. The phage lambda has 6063 places with GG by the same estimate. What is the answer to question 3 for lambda?
5. For which of the two houses is this guard good enough?
:::

::: exercise exr:cpr-one-three-seven {level=1 kind=context}
Write THE BIG DOG SAW THE OLD CAT without gaps. A cut stands behind the fourth letter. When the ends are joined, some letters *behind* the cut are missing.

1. Take out one letter, and write the rest in words of three letters.
2. Do it again with three letters missing, and then with seven.
3. In which case can you read the end of the sentence?
4. Compare the ends of the texts with one and with seven letters missing. What do you notice, and why is it so?
5. Which losses from 1 to 12 letters keep the frame?
:::

::: exercise exr:cpr-which-way-round {level=1 kind=context views=true}
::: figure fig:cpr-problem-which {fig=b3-14-problem-which-way-round width=1}
Three drawings of a guide at the same open DNA. The two fixed letters are orange.
:::

1. In which drawing does the guide lie as Cas9 needs it?
2. In one drawing the guide does not pair at all. Which one is it, and which *two* things are wrong with it?
3. In one drawing all eight letters pair, and still the protein would not cut there. What is missing?
4. Why must the guide run against the direction of the strand that it pairs with?
:::

## Two ideas at once

::: exercise exr:cpr-small-house {level=2 kind=computation}
A guide has twenty letters. We look at the genome of *E. coli*.

1. How many places with GG are there on both strands?
2. How many places do you expect for a text that is wrong in one letter at most? Use @eq:cpr-near-matches.
3. And in three letters at most?
4. How many guides that are drawn by lot must you take until you expect one place of question 3?
5. Why is the same protein safer in a bacterium than in us, although it is no stricter there?
:::

::: exercise exr:cpr-three-lists {level=2 kind=context}
::: figure fig:cpr-problem-lists {fig=b3-14-problem-three-lists width=1}
The lists of three cells of one kind of bacterium. Equal letters mean equal pieces. New pieces come in at the left. Invented.
:::

1. Which piece is the oldest in all three lists?
2. Which two cells had a common mother for the longest time? How do you see it?
3. Cell Z has d and e where the others have b and c. Tell a story that explains it.
4. Which of the three explanations of @sec:cpr-three-explanations foretells such a picture? What would the other two foretell for the pieces?
5. A fourth cell has the list h, b, a. Give two stories for it.
:::

::: exercise exr:cpr-a-fault-in-the-list {level=2 kind=context views=true}
::: figure fig:cpr-problem-fault {fig=b3-14-problem-a-fault-in-the-list width=1}
A list in which one repeat is not like the others.
:::

By an accident one repeat of a list has got two other letters. The guard of this cell looks for one letter of any kind and then GG.

1. Which piece of the list can now be cut by its own guide?
2. Why are the two other pieces still safe?
3. Where does the cut lie?
4. Tell it in three views: what happens to the cell, what happens at the molecule, and what has changed on paper?
5. We hardly ever find cells with such a fault. Does this show that the fault never happens?
:::

::: exercise exr:cpr-hundred-repairs {level=2 kind=data}
::: figure fig:cpr-problem-hundred {fig=b3-14-problem-hundred-repairs width=1}
One hundred texts after a cut and the joining, sorted by the letters that were added or lost. Unchanged texts are not counted. Invented numbers.
:::

1. In how many of the hundred texts is the frame kept?
2. Now look at the lost letters only. Which share of them keeps the frame? Compare it with one in three.
3. Which single bar has most to do with the difference between the answers to 1 and 2?
4. The bar at −7 is higher than its neighbours. Give a reason that has to do with the text at the cut.
5. Can you say from this figure how many cuts were mended without a change?
6. The sample was read with a window of 100 letters. Which changes are missing here?
:::

::: exercise exr:cpr-books-of-bonds {level=2 kind=computation}
We count only the bonds from phosphorus to oxygen in the two strands of the DNA. In our cells a ligase splits one ATP for each bond that it makes.

1. How many bonds does Cas9 break, and how many molecules of water does it use?
2. The ends are joined at once, without a loss. How many bonds are made, and how many ATP are split?
3. Before the joining, three letters are taken off at one end, from both strands, one by one. How many more bonds are broken?
4. What do the books of question 2 say when the cell has cut and closed the same place five times?
5. Cas9 is an enzyme, and it does not change which way is downhill. Where does the push for the cut come from?
:::

::: exercise exr:cpr-both-copies {level=2 kind=computation}
A cell has two copies of a gene. In a test, 90 of 100 copies are changed at the cut, and one changed copy in four keeps the frame.

1. Which share of all copies has a wrong frame?
2. Suppose that the two copies of a cell know nothing of each other. Which share of the cells has a wrong frame in both copies, in one, and in none?
3. Do the three shares make one?
4. Somebody reports: "In 68 percent the gene is broken." Of what is this 68 percent? What will a reader think?
5. In a real sample more cells than you computed have both copies unchanged. What could be the reason?
:::

::: exercise exr:cpr-eight-sentences {level=2 kind=context}
Sort these sentences: fact, value, or mixed. A sentence of fact may also be a wrong one. Take one of the mixed ones apart.

1. Of 61 statements, 40 say that changes in the germ line should not be allowed now.
2. So it should not be allowed.
3. Cas9 needs ATP for the cut.
4. A person who is not born yet cannot be asked.
5. Therefore the parents may decide.
6. The treatment is too dear.
7. Half of the cuts at this place are mended after four hours.
8. The method is precise enough for a trial with people.
:::

## A long evening

::: exercise exr:cpr-count-the-near-ones {level=3 kind=derivation}
We go on with the sum in @eq:cpr-near-matches.

1. Show that the number of texts with exactly $i+1$ wrong letters is $3(k-i)/(i+1)$ times the number with exactly $i$.
2. For $k = 20$ compute this factor for $i = 0$, 1, 2 and 3. Do you get the texts of @ex:cpr-near-matches?
3. For which $i$ does the factor fall below 1? What does it mean?
4. Show that the sum over *all* $i$ from 0 to $k$ is $4^k$. Do you need a computation for it?
5. Now a protein that is strict only near GG. The twelve letters beside GG must fit, and the other eight do not matter. How many places do you expect in our genome? Between which two rows of the table does this lie?
:::

::: exercise exr:cpr-how-long-to-search {level=3 kind=estimation}
Suppose that a visit at a place with GG takes one thousandth of a second, and that the ways between the visits take no time. Both numbers are made up for this problem.

1. How long does one protein need for as many visits as our genome has places with GG?
2. And in *E. coli*?
3. The protein does not go in order. It comes to each place by chance. After as many visits as there are places, how probable is it that the right one was among them?
4. How many proteins must search at the same time, if it should take about one hour in our cell?
5. Each visit without a gain is lost. Would the search be faster if the protein asked for *four* fixed letters? What would it cost the bacterium?
:::

::: exercise exr:cpr-the-price-of-strictness {level=3 kind=estimation}
Two invented proteins cut the same DNA for one hour. It has one right place and ten places that nearly fit.

| Protein | Right place is cut | Each wrong place is cut |
| --- | ---: | ---: |
| M, the mild one | 90 of 100 | 2 of 100 |
| S, the strict one | 60 of 100 | 2 of 10,000 |

The places know nothing of each other.

1. In which share of the cells is no wrong place cut, for M and for S?
2. In which share is the right place cut and no wrong one?
3. Which protein is better?
4. Give a cell one point for a right cut, and take away $w$ points if there is any wrong cut. For which $w$ do M and S have the same mean?
5. Who can tell you how large $w$ should be?
6. Which protein never cuts at a wrong place?
:::

::: exercise exr:cpr-what-would-change-your-mind {level=3 kind=context}
Choose one question of @sec:cpr-fact-or-value or @sec:cpr-positions on which you have an opinion. Write half a page, and show it to nobody if you prefer that.

1. Write your opinion in one sentence.
2. Split it into its facts and its values.
3. For each fact: what would you have to read or measure to give it up?
4. For the value: whose reasons have you heard, and whose not?
5. Write the best reason *against* your opinion, so that somebody who holds it would say "yes, that is what I mean".
:::
