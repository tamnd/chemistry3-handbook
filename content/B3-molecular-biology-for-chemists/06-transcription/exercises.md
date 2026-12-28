---
title: Problems
---

All genes, cells and messages without a source are invented for this page. Take 9.28 million letters for both strands of *E. coli*, 6.11 billion for both strands of one human set, 50 letters in a second for the machine, and $4.63 \times 10^{-5}$ wrong letters for each letter of a message.

## First steps

::: exercise exr:trx-three-lines-six-ends {level=1 kind=context views=true}
A data bank prints a piece of a gene: 5′-ATGCCATTGC-3′.

1. Draw the piece as three lines, both strands of the DNA and the message between them, with all six ends. Mark the end at which the message grows.
2. Write the message.
3. On another chromosome the same ten letters stand in the strand that is *read*. Write that message from its 5′ end.
4. How many diphosphates come out in the first case?
:::

::: exercise exr:trx-longer-words {level=1 kind=computation}
1. How many places in *E. coli* carry a certain word of five letters by chance? How many for eight letters, and for ten?
2. A word has eight places, and at one of them T is as good as C. How many chance places are there now?
3. A friend says: "Two words of five letters give twice as many chance places as one." When is this right, and when is it wrong by a factor of two thousand?
:::

::: exercise exr:trx-one-gene-in-time {level=1 kind=computation}
A gene has 3000 letters.

1. How long does one machine need at 40 letters in a second, and at 80?
2. A new machine starts every 6 s. How many are on the gene at the same time, if each makes 50 letters in a second?
3. How many letters lie between one machine and the next?
4. Half of the messages are gone after 5 minutes. Which takes longer, to make this message or to lose it?
:::

::: exercise exr:trx-two-wrong-ends {level=1 kind=context views=true}
A drawing from a school folder, in words: the read strand lies below, and from left to right it is 3′-TACGGA-5′. The message lies on it, from left to right 3′-AUGCCU-5′. An arrow says that the machine goes to the right.

1. Draw it as it is described, and then draw it right.
2. How many ends were wrong?
3. Can the letters stay where they are?
4. In which direction would the machine have to go, if the ends of the message were as in the folder? Why does no machine do this?
:::

## Two ideas at once

::: exercise exr:trx-find-the-start {level=2 kind=data views=true}
::: figure fig:trx-problem-start {fig=b3-06-problem-find-the-start width=1}
A text of 120 letters, invented. It is the printed strand. One start is hidden in it.
:::

1. Find every place with a perfect TATAAT, and every place with a perfect TTGACA.
2. Which of them belong to a real start? Test the partner box at a distance of 17 letters.
3. The message begins seven letters behind the last letter of the −10 box. Which letter of the text is +1?
4. Write the first ten letters of the message.
5. Why could you not decide this with nothing but the box TATAAT?
:::

::: exercise exr:trx-five-hundred-messages {level=2 kind=computation}
The message of insulin has 465 letters after cutting. Take the error rate of *E. coli*.

1. What share of these messages has at least one wrong letter?
2. A cell makes 500 of them. How many of them have a mistake?
3. Each message is read 40 times. How many proteins come from messages with a mistake? Does each of them have a wrong amino acid?
4. In another cell the *gene* has one wrong letter. How many of the 500 messages have it?
:::

::: exercise exr:trx-who-pays {level=2 kind=context}
1. The machine walks through a piece that is rich in G and C. In front of it a pair must open, and that is hard. Where does it get the energy back?
2. Why does this sum not work for the *first* bubble?
3. A change in a gene turns TATAAT into GCCGGC, and the machine still binds there equally well. What do you expect for the number of messages?
4. The walk needs no ATP for the opening. Yet each step uses ATP, CTP, GTP or UTP. What are they needed for?
:::

::: exercise exr:trx-hands-that-help-each-other {level=2 kind=computation}
At body temperature $RT$ is 2.58 kJ/mol. At a start the machine has the weight 0.01 against 1 for the empty place. Each of two helpers touches it with only 3.0 kJ/mol.

1. By what factor does one touch change the weight?
2. What share of the time is the start taken with no helper, with one and with two?
3. Now the two helpers also hold each other when the machine is there, and this touch is worth 3.0 kJ/mol, too. What is the share now?
4. By how much does the third touch change the share? Compare it with the first one.
:::

::: exercise exr:trx-books-of-five-hundred {level=2 kind=computation}
A gene of 1000 letters is written out 500 times.

1. How many letters are used, and how many diphosphates come out?
2. How many helices of this gene are there before and after?
3. A letter in the strand has one phosphate left. To load it up to three again, two phosphate bonds must be made. How many bonds do the 500 messages cost?
4. All the messages are broken down to single letters with one phosphate each. Which of the numbers above can be used again, and which is lost for good?
:::

::: exercise exr:trx-free-piece {level=2 kind=context views=true}
A thread has beads of 147 pairs, and between two beads 50 pairs are free. A start needs both boxes and the 17 letters between them, 29 letters in all.

1. Draw three beads with their thread, and one start in the free piece and one on a bead.
2. A gene is laid at random on this thread. At how many of the 197 places of one repeat do all 29 letters lie free? What share is this?
3. A helper pushes one bead aside, so that 200 letters are free. At how many places does the start fit now?
4. Not one letter of the text was changed. What was changed?
:::

::: exercise exr:trx-a-queue {level=2 kind=estimation}
On a busy gene of 3000 letters the machines walk at a distance of 100 letters.

1. How many machines are on the gene?
2. How many whole messages come off in a minute, at 50 letters in a second?
3. How many would come off if a machine had to wait until the one in front is done?
4. Does the length of the gene matter for your answer to question 2? And for question 3?
:::

## A long evening

::: exercise exr:trx-how-many-letters {level=3 kind=derivation}
A signal of $n$ letters shall stand less than once by chance in a text with $G$ letters on both strands.

1. Show that $n$ must be larger than $\log G / \log 4$.
2. Compute the limit for *E. coli* and for one human set.
3. Now one letter of the signal may be wrong. Show that $1 + 3n$ words count as "right".
4. How many letters does the human set need now? Try 18, 19 and 20.
5. The two boxes of *E. coli* have twelve letters. How many chance places are there if two of the twelve may be wrong? What does this tell you about the real machine?
:::

::: exercise exr:trx-price-of-a-slip {level=3 kind=estimation}
Loading a letter with one phosphate up to three costs two phosphate bonds.

1. What does one message of 1431 letters cost?
2. The introns are cut out, and 465 letters are left. What share of the price was paid for letters that are thrown away?
3. A start is used once every 10 s, for a whole day. How many messages is this, and how many bonds?
4. A gene in the DNA is copied once, with two strands. Compare the price of this copy with the price of the messages of one day.
5. Would a cell save much if it made messages with fewer mistakes? Name what must be known to answer.
:::

::: exercise exr:trx-small-mistakes {level=3 kind=derivation}
Each letter of a message is wrong with the chance $e$, and $N$ is the number of letters.

1. Write the share $S$ of whole messages, and take its logarithm.
2. For a small $e$ the natural logarithm of $1 - e$ is nearly $-e$. Show that $S$ is nearly $2.718^{-eN}$.
3. For which $eN$ is half of the messages whole? What length is this for $4.63 \times 10^{-5}$ and for $2.69 \times 10^{-5}$?
4. Many people compute $S = 1 - eN$. Test it for 1000 and for 10,000 letters. When is it good enough?
5. What comes out of $1 - eN$ for 30,000 letters, and why can this not be true?
:::

::: exercise exr:trx-a-larger-library {level=3 kind=context}
1. A library gets twice as many letters. By how much must a signal grow, so that it is as safe as before?
2. The human set has 658 times as many letters as *E. coli*. How many more letters does a signal need?
3. A cell could have one long word of 17 letters for each gene, and one reader for each word. Name two troubles with this plan.
4. With helpers that each read a short word, 1600 proteins serve some 20,000 genes. What is the trick?
5. What is the price of the trick? Think of a gene that has the right words by accident.
:::
