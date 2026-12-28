---
title: Summary
---

Why does the bacterium not cut itself to pieces? There are two enzymes that read the same word. One cuts there, and the other one marks it with a methyl group. A marked word is read by the machine for copying as before, and the scissors no longer grip it. The virus from outside has no marks.

Take out your prediction. For the gene of insulin with 1431 letters the rule says 0.35 places. So "none" was the best guess, and for GAATTC it is right. For CTGCAG it is wrong, for this word stands there four times. *Chance foretells a mean, and a gene is one text.*

::: figure fig:gtl-summary {fig=b3-11-summary-cut-and-paste width=1}
The four questions of the chapter: does the word stand there, do the ends fit, who closes the seam, and can the reader read it?
:::

- *The word.* A restriction enzyme is a pair of equal chains, and its word reads the same on both strands. It feels the groups at the edge of the pairs, and no pair is opened (@def:gtl-restriction-enzyme).
- *How often.* A word of $k$ letters has about $n/4^k$ places in $n$ letters (@eq:gtl-expected-places). For six letters this is one place in 4096.
- *The ends.* A cut leaves free letters on the 5′ side or on the 3′ side, or none. Two ends fit when their letters pair and both are long on the same side.
- *For a moment.* Four letters hold with about 15 kJ/mol on the ends of long pieces. A ring of 5386 pairs is closed for two millionths of the time. Each letter more makes this ten times longer.
- *The seam.* A ligase makes the bond when a 3′ OH group and a 5′ phosphate lie side by side (@def:gtl-dna-ligase). The letters choose, and the bond keeps.
- *Any two.* DNA from different sources has the same bond and the same letters (@def:gtl-recombinant-dna). In 1974 and 1975 the people who could join them stopped, and talked about the risk first.
- *The stranger.* A bacterium reads the words of our genes. It does not know our signs, and it does not take introns out.

## What goes wrong, and what helps

| What goes wrong | What helps |
| --- | --- |
| You look for a word that reads the same backward on one strand | Read the *other* strand from its own 5′ end |
| You count the places on both strands and add them | A word that reads the same twice has one place for both |
| You count pieces like cuts | A ring has as many pieces as cuts, a thread has one more |
| You take "sticky" for glue | Compute the hold, and compare it with $RT$ |
| You join ends by their letters only | Look which strand is the longer one, and whether there is a phosphate |
| You take 0.35 places for "none" | It is a mean. The chance for none is $\mathrm{e}^{-0.35}$ |
| You give a bacterium a gene with introns | Look for the signs around the words |

## Five questions for tomorrow

1. Why does a word that reads the same twice need an enzyme of two equal chains?
2. How many places do you expect for a word of six letters in 48,502 letters, and how far may a count be from this?
3. Why does a ligase need the pairs, and why do the pairs need a ligase?
4. A piece has the same ends on both sides. In how many ways can it go into a ring?
5. A human gene lies in a bacterium behind a promoter that works. Name two things that can still go wrong.
