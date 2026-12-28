---
title: Problems
---

All traces, ladders and machines without a source are invented for this page. The human text has $3.055 \times 10^9$ letters. When nothing else is said, reads fall on chance places.

## First steps

::: exercise exr:sqc-read-a-ladder {level=1 kind=context views=true}
@fig:sqc-problem-ladder shows a ladder with ten rungs.

1. Read the text of the new strand and write its two ends beside it.
2. Write the text of the pattern in this place, from 5′ to 3′.
3. In which lane does the longest chain lie, and what is its last letter?
4. Draw this last letter as a molecule in words: which atom stands at carbon 3′, and what follows from it?
:::

::: figure fig:sqc-problem-ladder {fig=b3-13-problem-ladder width=1}
A ladder for two problems. The short chains lie at the bottom.
:::

::: exercise exr:sqc-three-times-over {level=1 kind=computation}
You read the human text to a coverage of 3 with reads of 150 letters.

1. How many reads are these?
2. Which share of the text has no read met, and how many letters are this?
3. You read as much again. How many letters are still unread?
4. By which factor did the unread share fall? Say in one sentence why this factor is the same for each further step of 3.
:::

::: exercise exr:sqc-hundred-letters {level=1 kind=computation}
A read has 100 letters, and all of them have the quality Q20.

1. How many errors do you expect in it?
2. How often is the whole read without an error?
3. Answer both questions for Q30.
4. Which quality would each letter need if half of all reads of 100 letters were to be faultless?
:::

::: exercise exr:sqc-read-from-above {level=1 kind=context views=true}
A student reads the ladder of @fig:sqc-problem-ladder from the top to the bottom and writes 5′-ACCAGATTCG-3′.

1. Are the letters right? Is the order right? Are the ends right?
2. Change as few signs as you can and make a true line of it.
3. Another student says: "It does not matter, for this is the text of the other strand." Check it with the first three letters.
4. How do you see in the picture of a ladder where the 5′ end is?
:::

## Two ideas at once

::: exercise exr:sqc-e-coli {level=2 kind=computation}
The genome of *E. coli* has 4,639,221 pairs [@blattner1997].

1. Which coverage leaves fewer than 100 letters unread?
2. How many reads of 150 letters are these?
3. Compute the unread letters for coverages of 10 and 11.
4. Which coverage leaves less than one letter unread? Why does nobody promise that the text is complete then?
:::

::: exercise exr:sqc-vote-of-seven {level=2 kind=computation}
Seven reads lie over one letter. Take the letter that at least four of them give. The errors fall by chance.

1. How often is the vote wrong when a read is wrong in 5 percent of its letters?
2. How often with 1 percent, and with 10 percent?
3. How many wrong letters are left in the 1431 letters of the gene of insulin in the three cases?
4. In one place of the text all seven reads have the same weak spot. What is wrong with the sum there?
:::

::: exercise exr:sqc-two-peaks {level=2 kind=data}
@fig:sqc-problem-two-peaks shows a trace of a piece from the DNA of one person, made with the ladder in four colours. The numbers are the heights of the peaks at the places 6 to 10, for the tallest and for the second colour.

| Place | 6 | 7 | 8 | 9 | 10 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Tallest | T 98 | C 101 | A 52 | G 97 | T 95 |
| Second | C 3 | A 2 | G 49 | T 4 | G 2 |

1. Where do two peaks stand in one place? What are their heights together, beside a normal peak?
2. A person has two copies of this piece, one from the mother and one from the father. Explain the trace with this.
3. Now 30 reads of dots lie over this place. How many A do you expect? How likely is it that all 30 have the same letter?
4. How would the trace look after place 8 if one of the two copies had an additional letter there?
:::

::: figure fig:sqc-problem-two-peaks {fig=b3-13-problem-two-peaks width=1}
A trace with something odd in it. Computed for this page.
:::

::: exercise exr:sqc-ten-in-a-pore {level=2 kind=computation}
A strand goes through a pore with 450 letters in a second. The instrument takes 4000 readings in a second.

1. How long does a run of ten equal letters take, and how many readings are these?
2. In one read the strand is 10 percent slower, in another one 10 percent faster. How many letters does a program count in each, if it knows only the usual speed?
3. Up to which length of a run is an error of 10 percent smaller than half a letter?
4. Would 20,000 readings in a second help?
:::

::: exercise exr:sqc-two-thousand-pores {level=2 kind=computation}
A plate has 2000 pores, and each of them reads 450 letters in a second without a pause.

1. How long does it take to read as many letters as the human text has?
2. How long for a coverage of 30?
3. A plate with a thousand million dots needs five minutes for each round and makes 150 rounds. How many letters does it give in a second, as a mean? Which plate is faster?
4. Name one thing that the slower plate can do and the faster one cannot.
:::

::: exercise exr:sqc-close-the-gap {level=2 kind=context views=true}
In a text the piece R stands three times. It is 500 letters long. All rows are finished, and two orders remain:

A R B R C R D and A R C R B R D

@fig:sqc-problem-gap shows four new reads. They have 150, 400, 700 and 2000 letters.

1. Where does each of the four reads lie, and what does it say about the order?
2. Which reads decide?
3. Somebody offers you a coverage of 30 more, in reads of 150 letters. How many of them lie wholly inside one of the three R? What do you learn from them?
4. B, C and D begin with three different letters. How long must a read be at least to decide?
:::

::: figure fig:sqc-problem-gap {fig=b3-13-problem-a-gap width=1}
Two orders, and four reads that are laid below the first one.
:::

::: exercise exr:sqc-rare-or-always {level=2 kind=context}
In the ladder one letter in some hundreds is a stopper. On the plate with the dots every letter is one.

1. What would a ladder show if every letter were a stopper?
2. What would a dot show if only one letter in 500 were a stopper, and the rest were usual letters?
3. Which of the two stoppers must be one that can be undone, and why?
4. Both methods use the same enzyme step. Which one watches *when* a chain stops, and which one watches *where*?
:::

## A long evening

::: exercise exr:sqc-derive-unread {level=3 kind=derivation}
Derive the share of letters that no read has met.

1. A text is a ring of $L$ letters. A read of $l$ letters begins at a chance place. Show that it misses a given letter with the chance $1 - l/L$.
2. $N$ reads do not know of each other. Write the chance that all of them miss the letter, and use $\ln(1 - x) \approx -x$ for a small $x$.
3. Expand one step further, with $\ln(1 - x) \approx -x - x^2/2$. By which factor is $\mathrm{e}^{-c}$ wrong? Put in $l/L = 0.2$ and $c = 1$.
4. In @fig:sqc-unread the real reads at a coverage of 1 lie below the line. Does your factor go in the right direction?
:::

::: exercise exr:sqc-best-stopper {level=3 kind=derivation}
You want to read letter $n$ of a ladder as well as possible. A chain stops at each letter with the chance $p$.

1. Show that the share of the chains that end exactly at letter $n$ is $p(1 - p)^{n-1}$.
2. Find the $p$ that makes this share largest.
3. Compute the share at letter 500 for $p$ = 0.0005, 0.002 and 0.005.
4. Your choice is best for letter 500. How much stronger is rung 10 than rung 500 then? Is this good or bad?
:::

::: exercise exr:sqc-number-of-gaps {level=3 kind=estimation}
You read the human text with reads of 150 letters, or with reads of 10,000 letters. Use @eq:sqc-gaps.

1. Estimate the number of rows for both kinds at a coverage of 10.
2. The number of unread letters is the same for both. Why is the number of rows not?
3. Someone reads 5 times over with long reads, and someone else 10 times over with short ones. Who has fewer rows?
4. With short reads and a coverage of 20 the estimate gives about one row. Say why nobody ever got this result.
:::

::: exercise exr:sqc-which-method {level=3 kind=context}
You have three methods: the ladder in four colours, the plate with dots, and the pore. Choose one or two for each case, and give the reason with the words *length*, *errors* and *number*.

1. Somebody has copied one piece of 600 letters and wants to know whether every letter in it is right.
2. The text of a species is known. In another plant of this species one looks for single letters that differ, in the whole text of a thousand million letters.
3. Nobody has ever seen the text of a rare fern. It is full of repeats of 5000 to 15,000 letters.
4. For each of your choices name the mistake that you should expect, and what you would do about it.
:::
