---
title: A hole and a current
---

Ladders and dots watch how a strand is *built*. The third way builds nothing. It takes one strand that is there already and pulls it through a hole.

## Ions tell on the thread {#sec:sqc-hole}

Take a thin film that lets no ions through, with salt water on both sides. There is one hole in the film, a protein with a channel. Put a voltage of a bit more than a tenth of a volt across the film. Now ions wander through the hole, and you can measure them as a current.

Let a single strand of DNA go into the hole. Its phosphates are negative, so the voltage pulls it towards the positive side. The strand fills most of the narrow place, and the ions have to squeeze past it. The current falls. *By how much depends on the letters that sit in the narrow place.*

::: figure fig:sqc-strand-in-a-hole {fig=b3-13-strand-in-a-hole width=1}
A film, a pore, a strand and the ions that pass it. The motor protein on top opens the double strand and lets one strand through, step by step. Not to scale.
:::

One thing is still missing. When a strand is left to itself, the voltage pulls it through far too fast to tell one letter from the next. So a protein sits on top of the pore like a hand on a rope. It is a motor protein that moves along DNA. It opens the double strand and lets one strand down, letter by letter [@jain2026].

::: example ex:sqc-current (How many ions for a letter?)
Take a current of 100 pA through a pore, and a strand that moves by 450 letters in a second. How many ions pass while one letter goes by?

A current of $1.00 \times 10^{-10}$ A is $1.00 \times 10^{-10}$ C in a second. One ion with a single charge carries $1.602 \times 10^{-19}$ C. So $6.2 \times 10^8$ ions pass in a second, and
$$ \frac{\qty{6.2}{} \times 10^8}{450} = \qty{1.4}{} \times 10^6 $$
of them for one letter.
:::

This is the secret of the method. One dye on one molecule is hard to see. One letter in a pore steers more than a million ions. *The hole is an amplifier*, and so one single molecule is enough.

## A cup with nine walls {#sec:sqc-pore}

Which pore does one use? A well-known one is made from a protein with the name CsgG. In nature it sits in the outer skin of *E. coli* and lets protein threads out. Nine copies of it stand in a ring. The machines use a changed form of it [@jain2026].

::: figure fig:sqc-turn-the-pore {fig=b3-13-turn-the-pore width=1 interactive=turn-the-pore}
The pore CsgG from the entry 4UV3 of the Protein Data Bank [@pdb4uv3], from the side and from above. Each of the nine chains is one thread. In the moving figure you can turn it and look through the hole.
:::

We measured in this entry. The ring is about 9 nm high and up to 12 nm wide. Inside there is a wide room, and in its floor a hole. Around the hole stand 27 side chains, three from each copy. From atom to atom across it there are 1.27 nm. Take off the size of two atoms, and 0.93 nm stay free. The authors of the structure give 0.9 nm [@goyal2014].

A double strand is 2 nm wide. So it does not fit, and a single strand just does. This is why somebody must open the double strand first.

## Five letters speak at once {#sec:sqc-five-at-once}

It would be fine if there were four currents, one for A, one for C, one for G and one for T. There are many more. The narrow place is about as long as several letters are, and all letters in it and near it take part in the current. As a working picture one takes five letters at a time [@teng2018; @jain2026]. It is a simplification, for the neighbours farther out have a little say too.

There are $4^5 = 1024$ words of five letters. Some of them have nearly the same current. So a single step in the current does *not* tell its word.

::: figure fig:sqc-steps {fig=b3-13-steps-in-a-current width=1}
A computed trace. At each step the strand moves by one letter, and the word in the narrow place changes. The currents of the words are invented for this page.
:::

But the words come in a row, and here is the help. When the strand moves on by one letter, four of the five letters stay. After ACGTA only four words are possible: CGTAA, CGTAC, CGTAG and CGTAT. So each letter is seen in five words, one after the other. A program looks for the text whose *whole row* of words fits the whole trace best. This is a game of chance and of much practice, and today programs that were trained on known texts play it [@teng2018].

## How long is a long silence? {#sec:sqc-silence}

Think of the text AAAAAAAAAA. The word in the narrow place is AAAAA. The strand moves on, and the word is AAAAA. And again. *The current does not change.* So all ten letters are one flat stretch, and only its *time* can say how many they are.

The instrument takes 4000 readings in a second. The strand goes by with 450 letters a second, so there are about nine readings for each letter. If the hand on the rope were as even as a clock, one could divide the time. But it is not even. In a study of such reads the most common speed was near 450 letters in a second, and it changed from read to read and within a read. Where five letters or more were lost in a row, the strand had passed at least twice as fast [@delahaye2021].

::: figure fig:sqc-same-letter {fig=b3-13-same-letter-ten-times width=1}
A flat stretch in a computed trace. Did ten letters pass here, or eight, or twelve?
:::

The result can be measured. In that study about half of all errors sat in runs of one letter or in short pieces that repeat, and most of them were letters that were missing [@delahaye2021]. You will count this yourself in @lab:sqc-a-pore-that-stammers.

::: example ex:sqc-our-gene (Our gene in three seconds)
The gene of insulin has 1431 letters. At 450 letters in a second a strand of it passes in $1431/450 = 3.2$ s.

A plate with dots needs 150 rounds for 150 letters, each with washing and pictures. But it does so for a thousand million dots at once.
:::

There is no crowd in this method that could fall out of step. A single strand goes through, and it may be as long as it likes. In one large project many reads were longer than 100,000 letters [@nurk2022]. The price is that there is also no crowd that votes. One molecule, one look, and the error stays in the read.

## Three ways side by side {#sec:sqc-three-ways}

::: figure fig:sqc-two-traces {fig=b3-13-two-traces-side-by-side width=1}
One text, two traces. Above, four colours after a ladder: one peak for each letter. Below, a pore: one step for each word of five. Both are computed.
:::

| | A ladder | Dots | A pore |
| --- | --- | --- | --- |
| What is seen | length and colour | colour in each round | a current |
| Who speaks | a crowd of stopped chains | a crowd in step | one strand |
| Length of a read | up to about 900 letters | 35 letters in 2008, 150 in the sums of this chapter | thousands, some more than 100,000 |
| What ends it | rungs too close | the crowd falls out of step | the end of the strand |
| Errors of one read | few, except at both ends | few, more near the end | some in a hundred letters |
| Typical error | two rungs run together | a wrong letter | a missing letter in a run |
| Texts at once | one in a lane | up to thousands of millions | one in each pore |

The numbers move from year to year, and most of all those of the pore. New pores and new programs make fewer errors. What stays is the last word of each column's story: *how the signal is made decides which mistakes are made.*

::: figure fig:sqc-check-pore {fig=b3-13-check-pore width=1}
Two pieces of a trace of a pore. Computed for this page.
:::

::: check chk:sqc-pore
Look at @fig:sqc-check-pore.

1. In piece A you count seven steps, each to another current. How many letters has the strand moved, at least?
2. In piece B there is one flat stretch, about five times as long as a normal step. Write down two texts that would give it.
3. A double strand comes to the pore without a motor protein. What happens?
4. The voltage is turned round. Which way is the strand pulled?
:::
