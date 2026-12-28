---
title: A protein with a guide
---

A protein that should find a text has a hard task. The repressor of Chapter 10 solves it with its own side chains. They lie in the groove and feel the edges of the pairs, and each of them fits to a few atoms. This works well, and it has one drawback. *For another text you need another protein.*

A bacterium cannot invent a new protein for each new phage. It has a better way.

## Give it a note {#sec:cpr-guide}

The protein of this chapter is called Cas9. The letters are short for *CRISPR-associated*, for its gene stands beside the list. Cas9 has one shape for all enemies. What differs is a piece of RNA that it holds, and in this RNA stand twenty letters copied from the list. The protein carries a note, so to speak, and the note says what to look for.

::: definition def:cpr-cas9 (Cas9) {lean="none: a definition, with nothing to prove"}
**Cas9** is a protein from the defence of some bacteria. It holds a guide of RNA and cuts both strands of a DNA at the place where twenty letters of this guide pair with one strand and a few fixed letters stand beside them.
:::

Why is RNA good at this work? You know the answer since Chapter 1. A strand of RNA can pair with a strand of DNA, letter by letter: A with T, U with A, G with C. No new chemistry is needed for a new text. So the *protein* does what is always the same, and the *RNA* does what changes.

In the cell there are two RNAs, one with the text from the list and one that holds it in the protein. In 2012 the group of Jennifer Doudna and Emmanuelle Charpentier showed in a test tube that these two are all that Cas9 needs. They also joined the two to a single one, and that worked too [@jinek2012]. This is the step in which the defence of a bacterium became a tool. Whoever can write RNA can now write the note. In 2020 the two women got the Nobel Prize in Chemistry for it [@nobelchemistry2020].

How does it look? Since 2014 there is a structure with all its parts in place. @fig:cpr-turn shows it.

::: figure fig:cpr-turn {fig=b3-14-turn-cas9 interactive=turn-cas9 width=1}
Cas9 with its guide and one strand of the target. Pink: the RNA. Blue: the DNA. Dark teal: the half of the protein that holds the guide. Light teal: the half that cuts. Only every second amino acid is drawn, as a point on a line. Places from the entry 4OO8 of the Protein Data Bank, which is free of copyright (CC0 1.0); we smoothed the lines [@nishimasu2014].
:::

Turn it until you look into the groove. The protein has two halves, like a hand with a thumb. Between them lie the twenty pairs of RNA and DNA, wound to a helix. The groove is lined with plus charges, as you would expect for a place that holds two strands with minus charges. The whole thing is about 10 nanometres wide, and the protein has 1368 amino acids.

This crystal shows a protein that was made harmless. Two of its amino acids were changed, so that it holds and does not cut. Two others were changed so that it behaves better in solution, and these do no harm to the cut [@nishimasu2014]. And the second strand of the DNA is missing. *A structure shows one moment, and here it shows a moment that was made for the picture.*

## Two letters first {#sec:cpr-two-letters-first}

Now the real riddle. The letters of a DNA are hidden inside the helix. To compare them with the RNA, somebody must open the helix. Our own genome has 6.1 thousand million places to begin, if you count both strands. Should Cas9 open all of them, one after the other?

It does not. It looks for something small that can be felt *from outside*, without opening. For the best-known Cas9 these are two letters G beside each other, one place behind the end of the text. People call this the *PAM*. We call it the two fixed letters. The guide has no say in them, for the protein itself feels them in the groove, just as a repressor would. (Relatives of this protein look for other letters.)

::: figure fig:cpr-two-letters {fig=b3-14-two-letters-first width=1}
How the protein looks. It meets the DNA by chance. Where no GG stands, it leaves at once, whatever the other letters say. Where GG stands, it stays a little longer, and only there does it open the helix.
:::

How do we know? Samuel Sternberg and his colleagues stretched many molecules of phage DNA beside each other on a glass and watched single Cas9 molecules that glowed [@sternberg2014]. They saw three things.

- The protein did not slide along the DNA in search of its place. It came out of the water, touched, left, and came again somewhere else.
- At wrong places it stayed for some seconds, seldom for a minute, and it did so mostly where many GG stand.
- A text that fitted the guide in *all twenty letters*, but had no GG beside it, was not noticed at all.

The third one is the best. The text was right, and it made no difference. *What is not asked for first is never read.*

::: example ex:cpr-first-look (How much work does the first look save?)
**At how many places can Cas9 leave without opening the helix?** *Compute the chance for two fixed letters, and then check it with a real DNA.*

*The chance.* Each of two letters is a G with the chance 1/4. Both are G with the chance $1/4 \times 1/4 = 1/16$. So 15 places of 16 are done after one touch.

*Check it.* The phage lambda has 48,502 pairs, so there are 97,004 places on both strands. We expect $97{,}004/16 = 6063$ places with GG. The group counted 5677 [@sternberg2014].

*What does it mean?* The estimate is 7 percent too high. The letters of a real DNA do not come by chance with equal shares. But the idea holds: *the cheap question comes first, and it saves fifteen openings of sixteen.*
:::

## The helix opens {#sec:cpr-helix-opens}

GG is found. Now the helix must open, and here a chemist asks about the price. In @sec:rpl-open-the-zip a machine pulls the strands apart and pays with ATP. Cas9 has no ATP. *Who pays?*

Look at one step in @fig:cpr-helix-opens. One pair of DNA opens, and that costs something. In the same moment one strand of the DNA gets a new partner, the next letter of the RNA. That gives nearly the same back. Open one, close one. The two strands of the DNA are not torn apart by force. *One of them changes its partner.*

::: figure fig:cpr-helix-opens {fig=b3-14-helix-opens interactive=helix-opens width=1}
The strand changes its partner. It begins beside the fixed letters at the right and runs to the left, letter by letter. The RNA pairs with the lower strand, and the upper strand is left over. Text invented for this page.
:::

But the first step is dear. At the beginning two or three pairs must open before the RNA has a good hold. The protein helps here. It sits on the two G, loosens the DNA beside them, and offers the first letters of the RNA in the right shape. The rest of the push comes from the warmth of the water, as with every zip in Chapter 2: it opens and shuts, opens and shuts, and each new pair with the RNA makes the way back a little harder.

So the opening has a *direction*. It starts beside the GG and goes to the far end. Set a wrong letter in @fig:cpr-helix-opens, once near the GG and once at the far end. What happens? Near the start the RNA has only a few pairs to hold on to, and one bad step sends it back. At the far end seventeen good pairs hold already, and one bad step is easily passed. We come back to this in @sec:cpr-near-or-far.

## Why is the list not cut? {#sec:cpr-why-not-own-list}

Did you notice a danger? The guide was copied from the list. So the list itself has a text that fits in all letters, and it lies in the DNA of the same cell. *Why does the bacterium not cut its own list to pieces?*

::: figure fig:cpr-own-list {fig=b3-14-why-not-its-own-list width=1}
The same twenty letters at two places. In the phage GG stands beside them. In the list a repeat begins there, and it has no GG at this place. Invented letters.
:::

You have all you need for the answer. In the list a repeat follows each piece, and the repeat does not have GG at this place [@guzman2021]. So the protein never opens the helix there. It does not know that this DNA is its own, for a protein knows nothing. The difference lies in two letters.

This also explains what the fixed letters are good for. At first they look like a flaw: why should a protein not find *every* text? But a protein that found every text would destroy its own memory first.

## Two cuts {#sec:cpr-two-cuts}

All twenty pairs are closed. Only now does the protein cut, and it cuts twice. It has two places for this work. One of them cuts the strand that pairs with the RNA. The other one cuts the strand that is left over [@jinek2012]. Both cuts lie three letters away from the fixed letters [@wikipediacrispr2026]. So about 85 of 100 ends are blunt, with no letter that stands over. In most others one cut lies one letter further on [@wikipediacas92026].

::: figure fig:cpr-two-cuts {fig=b3-14-one-cut-in-each-strand width=1}
One of the two cuts. An oxygen of water goes to the phosphorus, and the oxygen of carbon 3′ leaves. A magnesium ion holds the phosphate, and a base takes the H⁺. The other strand is cut in the same way at the other working place.
:::

Follow the arrows in @fig:cpr-two-cuts. You have seen them in @sec:rpl-arrows, and only the guest is new. There an OH group of a sugar went to the phosphorus, and the chain got longer. Here *water* goes to it, and the chain falls apart. One end keeps the phosphate at its 5′ side. The other end has an OH at 3′. These are just the ends that a ligase needs. Keep that for @sec:cpr-two-ways.

::: example ex:cpr-two-bonds (The books of a cut)
**How many bonds are broken when a double strand is cut, and what does it cost in ATP?** *Count both strands, then ask which way is downhill.*

*The strands.* One bond from phosphorus to oxygen breaks in each strand. That makes two bonds, and two molecules of water are used up.

*The pairs.* The cut lies between two pairs, and no pair is broken by it. (While the protein sits there, the pairs around the cut are open. They close again when it is gone.)

*The price.* To *join* two ends costs ATP, as you saw in @sec:rpl-seams. So the other direction, with water, goes downhill by itself. The strand does not fall apart in water only because the step is slow. The protein makes it fast, and it needs *no ATP* for it.

*What does it mean?* A cut is cheap, and closing it is dear. In the whole search and the cut Cas9 spends nothing. The cell will spend something afterwards.
:::

Two odd things remain. In the crystal of @fig:cpr-turn the working place for the paired strand is more than 3 nanometres away from the bond that it should cut. So this part of the protein must swing round before it can work. We think that this is one more check: *no full helix, no swing, no cut.*

And after the cut the protein does not let go. It holds both ends, for a long time. In the test tube the group had to use strong urea to get it off, and one protein made one cut and no second one [@sternberg2014]. For an enzyme this is a poor show. For a guard it is enough.

::: check chk:cpr-who-does-what
::: figure fig:cpr-check-who {fig=b3-14-check-who-does-what width=1}
Five things that must be done. Who does each of them: the protein or the RNA?
:::

1. Put a letter into the field of each card of @fig:cpr-check-who: P for the protein, R for the RNA.
2. You want to cut at another place. Which of the two must you change?
3. The other place has no GG beside it. Does your change help?
:::
