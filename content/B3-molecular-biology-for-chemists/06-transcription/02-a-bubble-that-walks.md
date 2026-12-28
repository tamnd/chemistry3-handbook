---
title: A bubble that walks
---

The letters that must be read lie inside the helix, face to face with their partners. From the outside you see sugars and phosphates, and they look the same all along the line. So somebody has to open the helix. And somebody must close it again, or the cell would soon be full of loose strands.

One machine does both, and it writes in between.

## The machine {#sec:trx-machine}

::: definition def:trx-rna-polymerase (RNA polymerase) {lean="none: a definition of a word, with nothing to prove"}
An **RNA polymerase** is an enzyme that makes a strand of RNA along a strand of DNA. It opens the two strands itself, and it can put down the first letter without a [[primer>]].
:::

Both halves of the second sentence should surprise you a little, if you remember Chapter 4. The machine there needed another one to open the helix, and a third one to make a beginning. This machine does it all without help. It pays for it with speed: about 40 to 80 letters in a second in *E. coli* [@milo2015faster], where a fork makes up to a thousand.

::: figure fig:trx-bubble {fig=b3-06-bubble width=1}
The bubble in the gene of insulin, from letter 5 to letter 31. Thirteen pairs are open. The last ten letters of the message sit on the read strand, and the older ones have come off and hang out at the back. The machine goes to the right.
:::

Take a minute for this picture, for it holds the whole section. Three strands are in it.

- **The read strand** lies below. The message is built on it, letter against letter. Other books call it the *template strand*.
- **The printed strand** lies above. It has nothing to do at the moment. It is called so here because its letters are the ones that you find printed in a data bank. Other books call it the *coding strand*.
- **The message** pairs with the read strand over the last ten letters or so. Then it lets go and leaves the machine through a channel of its own.

The open part is called a *bubble*. In a living cell 12 to 14 pairs are usually open [@wikipediabubble2026]. The number is not the same in all pictures of the machine. In the one that we will turn around in a moment ten letters of the read strand have no partner in the other strand [@pdb6alh].

## The same step, with two differences {#sec:trx-same-step}

How is a letter added? You know it already. It is so much the same as in @sec:rpl-arrows that you can cover the text and draw it first.

::: figure fig:trx-same-step {fig=b3-06-same-step-two-differences width=1}
The step that adds a letter of RNA. The arrows are those of Chapter 4. The two differences are in colour: an OH group on carbon 2′ of each sugar, and U, which is T without its methyl group.
:::

The oxygen on carbon 3′ of the last letter attacks the first phosphorus of the new letter. On the far side the oxygen leaves with two more phosphates. Two magnesium ions stand by, one at the attacking oxygen and one at the row of phosphates.

So what is different?

1. *One oxygen more.* Each letter has an OH group on carbon 2′. It takes no part in this step. But later it can turn against its own strand and cut it (@sec:dna-rna-breaks). For a slip that is to be thrown away it is no fault.
2. *One methyl group less.* U pairs with A just as T does, for the methyl group sits on the far side and does not touch the partner. Why DNA goes to the trouble of using T was the question of @sec:dmg-why-t.

Everything else is Chapter 4 again: a new letter only at the 3′ end, a push that the letter brings along, and a pocket that checks the shape.

## Look at it from all sides {#sec:trx-turn}

Is the bubble only a drawing? Look at a measured one. In 2017 the machine of *E. coli* was stopped on short strands of DNA, frozen, and seen with an electron microscope. The places of its atoms are in the entry 6ALH of the Protein Data Bank [@pdb6alh].

::: figure fig:trx-turn-machine {fig=b3-06-turn-the-machine interactive=turn-the-machine width=1}
The strands inside the machine, entry 6ALH. The protein is drawn as a cloud, with one dot for every fifth amino acid. The seven letters of the printed strand inside the bubble were not seen, so there is a gap.
:::

Start on the right, where the helix comes in. Follow the dark strand to the left. It parts from its partner, makes a sharp bend at the green ion, and here the message begins to sit on it. Nine pairs of DNA with RNA follow. Then the two DNA strands find each other again, and the helix goes out at the top.

Did you expect the helix to go straight through? It does not. It comes in from one side and leaves upwards. The bend puts the end of the message right at the magnesium ion: the last sugar of the message is 5.6 Å away from it.

## Which strand is read? {#sec:trx-which-strand}

This is the place where most mistakes happen, and they happen to people who understand the rest. So let us go slowly. Here are the first twelve letters of the gene of insulin, with both strands.

::: figure fig:trx-two-strands {fig=b3-06-two-strands-one-message width=1}
The first twelve letters of the gene of insulin. Above, the two strands of DNA. Below, the read strand with the message on it. Compare the message with the printed strand.
:::

The message grows from its 5′ end to its 3′ end, as every strand does. It lies on the read strand the other way round, so *the read strand is read from its 3′ end to its 5′ end*. And look what comes out. The message has the same letters as the *other* strand, the one that was not read. Only T has become U.

Is this strange? No. Take a stamp and press it on paper. The print looks like the drawing from which the stamp was cut, and not like the stamp.

::: example ex:trx-from-either-strand (One message from either strand)
A textbook gives you a piece of a gene. It may print the one strand or the other one. How do you find the message?

*You have the printed strand,* 5′-AGCCCTCCAGGA-3′. Write U for T, and you are done: 5′-AGCCCUCCAGGA-3′.

*You have the read strand,* and it is written from its own 5′ end: 5′-TCCTGGAGGGCT-3′. Now you must do two things. Turn it round, so that you read from 3′ to 5′: 3′-TCGGGAGGTCCT-5′. Then write the partner of each letter, with U opposite A: 5′-AGCCCUCCAGGA-3′.

*Check.* Both ways give the same message, and they must.

*Back.* A quick test for your own drawings: the message must look like one strand and pair with the other. If it does both with the same strand, something is wrong.
:::

Which of the two strands is the read one? That depends on the gene. One gene lies on the line this way, the next one the other way. So "the read strand" is not a name for one whole strand of the chromosome. It is decided anew for each gene, and it is decided by the place where the machine sits down. We come to it in the next section.

## Ten letters later {#sec:trx-walk}

Now let the machine walk. It opens one pair in front, adds one letter, lets one letter of the message go at the back, and closes one pair behind. Then it does the same again.

::: figure fig:trx-walk {fig=b3-06-walk-along-the-gene interactive=walk-along-the-gene width=1}
The same piece of the gene after 12 letters and after 22. The bubble has moved by ten letters and is as long as before. Behind it the DNA is closed again.
:::

Look at the DNA on the left in the lower picture. It is a normal helix, with all its letters in the old order. If you came by later, you would not see that anybody had been here. *That* is what the first page meant by "it is not used up".

And who pays for the opening? For each pair that opens in front, one closes behind. One pair of DNA with RNA is made in front, and one is lost at the back. So in the balance, walking costs nothing for the bubble. Only the *first* opening has to be paid, and we will see in @sec:trx-open who pays it. The push for going on comes from the letters, with their three phosphates.

::: example ex:trx-time-for-insulin (How long does one gene take?)
A machine of *E. coli* makes about 50 letters in a second. How long would it need for a gene of 1431 letters?

$$ t = \frac{1431}{\qty{50}{s^{-1}}} = \qty{29}{s} . $$

*Check.* With 40 letters in a second it is 36 s, and with 80 it is 18 s. Half a minute is a fair answer.

*Back.* The gene of insulin is a human gene, and a human machine does not run at the speed of a bacterium. In cells of a common human cell line 30 to 100 letters in a second were measured, and 60 lies in the middle. But some of the machines stop and rest on the way, and with the rests the mean can be far lower [@milo2015faster]. So say "half a minute without a rest" and no more.
:::

A gene need not wait until one machine is done. As soon as the first one has left the start, the next one can begin. On a busy gene many machines walk behind one another, each with its own bubble and its own message.

::: check chk:trx-write-the-message
::: figure fig:trx-check-write {fig=b3-06-check-write-the-message width=1}
A machine comes from the left. The lower strand is read.
:::

1. Write the first five letters of the message, with its ends.
2. A second machine comes from the right and reads the *upper* strand. What are its first five letters?
3. Both machines run to the end of the ten letters. Are the two whole messages partners of each other?
:::
