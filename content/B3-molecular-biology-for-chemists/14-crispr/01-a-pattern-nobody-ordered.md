---
title: A pattern that nobody ordered
---

Most discoveries of this book began with a question. This one began with an answer to a question that nobody had asked.

## Five times the same {#sec:cpr-five-times}

Yoshizumi Ishino and his colleagues wanted to know one gene of *E. coli*. They read 1664 letters with the gene in the middle [@ishino1987]. In those years this was long work. Behind the end of the gene a piece of text came. Then came 32 other letters, and then the *same* piece again. It came five times in all [@ishino2018].

::: figure fig:cpr-repeats {fig=b3-14-repeats-and-texts width=1}
Repeats and the texts between them. Above, the plan: a grey block is always the same text, and a coloured piece is each time another one. Below, one invented repeat with its other strand. The dark letters at its two ends say the same on both strands, so one strand can fold back and pair with itself.
:::

Three things in this pattern are odd, and it pays to say them slowly.

- **The copies are equal.** A text of chance does not repeat a piece of this length. You will compute it in a moment.
- **The distances are equal.** Between two copies there are always 32 letters. Copies that arose by accident would not keep a distance.
- **The texts between are all different.** So whatever keeps the distance, it does not care about these letters. Or it cares about them very much.

There was a fourth thing. The two ends of a repeat fitted each other, as in @fig:cpr-repeats. Read the upper strand from its 5′ end, then read the lower strand from its own 5′ end: both begin with the same letters. We call such a text a palindrome, although it is one of a special kind. A word like "level" reads the same backwards on one line. Here you must change the line.

A strand with such a text folds back on itself, and this made trouble in 1987. The letters were read by letting a polymerase copy them, at 37 °C. At the folded places the enzyme stopped, and the reading went wrong. So this short piece took several months. In 2018 Ishino wrote that the same piece can now be read in one day, with an enzyme that works at 72 °C [@ishino2018]. At this temperature the fold is open. You know such an enzyme from Chapter 12.

The authors put the pattern into the last part of their paper, though nobody understood it. Then they went on with their gene. Was this a weakness? No, it was good work. They kept a fact for which there was no place yet.

In 1993 the same kind of pattern was found in an archaeon that lives in salt water. Later more and more genomes were read, and it turned up again and again, in many bacteria and in most archaea [@ishino2018; @wikipediacrispr2026]. A thing that occurs once may be an accident. A thing that occurs in such different living things must have a use, or a very good way to spread. It got a name.

::: definition def:cpr-crispr (CRISPR) {lean="none: a definition, with nothing to prove"}
**CRISPR** stands for *clustered regularly interspaced short palindromic repeats*. It is a place in the DNA of many bacteria and archaea where one short text is repeated at equal distances, with a different short text between each two repeats.
:::

The repeats of most species have between 28 and 37 pairs [@wikipediacrispr2026]. Notice what the name does. It describes the *repeats* with four words, and it says nothing about the texts between them. The name shows where people were looking at that time.

## Three explanations {#sec:cpr-three-explanations}

Put yourself into the year 2000. You know the pattern and nothing else. Which ideas would you have? Here are three. We sorted them for this page, and the people of that time had more.

::: figure fig:cpr-explanations {fig=b3-14-three-explanations width=1}
Three ideas for one pattern, and what each of them foretells. The idea that foretells most is the easiest one to kill.
:::

*It is an accident of copying.* A piece of DNA was copied several times, as it happens elsewhere in genomes. Then the repeats are the remains of an accident. The idea has a hard time with the equal distances and with the many species.

*It is a handle.* A protein sits on each repeat, as the repressor of Chapter 10 sits on its place. Perhaps the row of proteins holds the DNA when the cell divides. Then only the repeats matter. The texts between them are spacers, as between the beads of a chain, and any letters would do.

*It is a memory.* The repeats are the frame, and the texts between them are the contents. Then the texts must come *from somewhere*. If you look for them in all the DNA that has ever been read, you should find them again.

See how the three ideas differ. For the second one the letters between the repeats mean nothing. For the third one they are the whole point. So you know at once which letters you should look at. *A good idea tells you where to look.*

::: check chk:cpr-what-would-show-it
::: figure fig:cpr-check-show {fig=b3-14-check-what-would-show-it width=1}
Four observations on cards. Which of the three ideas does each of them help, and which does it hurt?
:::

1. Take card A of @fig:cpr-check-show. Which idea explains it at once, and which one can live with it?
2. Card B looks like a proof of the handle. Is it one?
3. Which card would hurt the memory most?
4. Which card would you like to have first, if you could pay for only one?
:::

## A list of old enemies {#sec:cpr-list}

In 2005 the letters were looked up. Three groups did it, each without the others [@ishino2018]. They took the texts between the repeats and compared them with the DNA in the public collections. A piece without a partner said nothing, for only few viruses had been read at that time. But where a partner was found, it was often *the DNA of a virus that attacks bacteria*, a phage. Other pieces came from rings of DNA that go from cell to cell, or from a chromosome [@mojica2005].

::: figure fig:cpr-enemies {fig=b3-14-list-of-old-enemies width=1}
Pieces between the repeats, and the phages in whose DNA the same text stands. For one piece no partner is known. The newest piece stands at the left end. Drawn after the plan of such lists, and invented for this page.
:::

Francisco Mojica and his colleagues saw one thing more. A phage whose text stood in the list of a cell could *not* attack this cell. Could all this be chance? Let us see for the match.

::: example ex:cpr-could-it-be-chance (A match by accident?)
**A piece has 32 letters. The phage lambda has 48,502 pairs [@sternberg2014]. How probable is it that the piece stands in lambda by chance?** *Count the places, and then multiply by the chance for one place.*

*The places.* The piece may stand on either strand, and it may begin at any letter. This gives about $2 \times 48{,}502 = 97{,}000$ places.

*The chance for one place.* Each letter fits with the chance 1/4. For 32 letters this is $(1/4)^{32} = 5.4\times10^{-20}$.

*Together:* $97{,}000 \times 5.4\times10^{-20} = 5\times10^{-15}$.

*What does it mean?* You would have to compare such pieces with 200 million million phages of this length before you expect one accident. So a whole piece of 32 letters that fits did not come by accident. It came from the phage, or both came from the same source.
:::

This is the observation that made the memory hard to deny. A handle does not need letters of a virus. But hard to deny is not the same as shown. Two things went together, the piece in the list and the safety of the cell. Perhaps the safe cells had something else in common?

There is a way to find out, and you know it from Chapter 1: *change only the one thing.*

::: experiment xp:cpr-take-a-piece-out (A piece in, a piece out, 2007)
Rodolphe Barrangou, Philippe Horvath and their colleagues worked with a bacterium that has such a list, and with phages that attack it. They saw three things [@barrangou2007].

1. Cells that had lived through a meeting with a phage had *new* pieces in their list, and the text of these pieces was that of the phage.
2. When a piece was taken out of the list or put into it, the cell lost or gained its safety from this phage.
3. The fit had to be good. It was the text of the piece that decided against whom the cell was safe.
:::

Now the list is no longer a sign of safety. It is a cause of it. Look at the second point: the bacterium was the same, the phage was the same, and only the piece was not. (The article says how it was done. We do not need it, and it is work for a laboratory with permission.)

So this is the plan of the whole system, in three stages [@guzman2021].

1. **Take a piece.** Proteins of the cell cut a short piece from DNA that came from outside. They put it into the list, at one end of it, together with a new repeat.
2. **Copy the list.** The list is copied to one long RNA. This is cut at the repeats, and so each piece of RNA carries the text of *one* old enemy.
3. **Compare and cut.** A protein takes up one such RNA and compares it with all DNA that it meets. Where the text fits, it cuts.

New pieces go in at one end, so the list is also a diary. The newest entry stands in front and the oldest one at the far end. And because the list is DNA, it is copied when the cell divides. *The daughter remembers a phage that she has never met.* In @sec:dmg-found-in-1943 the changes came first and the phage came later. Here for once it is the other way round: the text of the cell changes because of something that the cell has met.

::: figure fig:cpr-chain {fig=b3-14-chain-of-observations width=1}
Six steps in 33 years. Each of them rests on the one before, and none of the people at the beginning could see the end.
:::

::: remark rem:cpr-who-made-it (Nature, or a laboratory?)
Read the dates in @fig:cpr-chain once more. The pattern was found in 1987, and the prize for a tool was given in 2020. So who made CRISPR? The bacteria and the archaea did, and nobody knows how long ago. What was made in a laboratory is one step, though a large one: a guide of RNA that a chemist writes instead of the bacterium.
:::

The third stage is the part for a chemist. One protein finds twenty letters among millions, and nobody shows it the way. How does it do that?
