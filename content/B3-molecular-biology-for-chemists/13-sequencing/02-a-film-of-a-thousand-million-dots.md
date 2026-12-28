---
title: A film of a thousand million dots
---

A ladder sorts first and reads afterwards. This needs a gel, a lane and an hour or more, and in the end one lane gives one text. Could you read *while* the chain grows? Then nothing would have to be sorted, and you could watch many texts at once.

## A stopper that can be undone {#sec:sqc-undone}

There is a difficulty. A polymerase does not wait for a camera. In *E. coli* it adds hundreds of letters in a second. You would have to hold it after each letter, look, and let it go on.

The stopper of the last section holds it for good. So chemists built a stopper that holds *for a while*. Its OH at the 3′ end is there, but a small group sits on it like a cap on a pen. A dye hangs on the letter, in another colour for each of the four. Both the cap and the dye can be cut off, and then the 3′ end is as free as before [@bentley2008].

::: figure fig:sqc-undone {fig=b3-13-stopper-that-can-be-undone width=1}
One round: add one letter, look, free the end. Then again.
:::

One round has three moves.

1. *Add.* All four letters come together, each with its cap and its dye. The enzyme takes the one that fits, and the cap stops it.
2. *Look.* What did not bind is washed away. A lamp makes the dyes glow, and the colour says which letter came.
3. *Free.* The dye and the cap are cut off. The chain is ready for the next letter.

Compare this with the ladder. There the stopper was rare, and each chain met it once. Here *every* letter is a stopper, and each chain is stopped in every round. What was the end of the chain has become a red light at a crossing.

The four letters also compete with each other for the place, for all of them are there at the same time. This helps to keep wrong ones out.

## Why a dot and not a molecule {#sec:sqc-dots}

One dye on one molecule gives little light. So each molecule is copied *on the spot* before the reading begins. A single strand is bound to a glass plate, and it is copied with primers that are bound to the plate as well. The copies cannot swim away. After some rounds there is a small patch with the same text many times over. It is about one micrometre wide [@bentley2008]. Under the microscope it is one dot.

Now the plate can carry a great many texts side by side, each one with its own place. Take four pictures in each round, one for each colour. A dot that is bright in the picture for G has just added a G.

::: figure fig:sqc-dots {fig=b3-13-dots-in-four-frames width=1}
The same corner of a plate in four rounds. Follow one dot from picture to picture, and you read its text. Invented for this page.
:::

How many dots fit? Say that there is one on each square micrometre. Then a thousand million dots need a thousand million square micrometres, and this is only 10 cm², the area of a large stamp. If each dot gives 150 letters, one plate gives $1.5 \times 10^{11}$ letters. This is 49 times the length of the human text.

::: definition def:sqc-read (Sequencing read) {lean="none: a definition, with nothing to prove"}
A **sequencing read** is the row of letters that a method gives for one piece of DNA, in one go. Its length is the number of its letters. A read has no address: it does not say from which place of the text it came.
:::

The last sentence is the important one. The plate does not know where a dot has its text from. It gives a thousand million snips in the order in which the camera finds them.

## Why the reads are short {#sec:sqc-out-of-step}

A chain could grow for thousands of letters. Why does one stop after about 150 rounds? Because a dot is a crowd, and a crowd must march in step.

In each round, a few chains of the dot do not get their letter, or their cap stays on. From then on they are one letter behind. A few others go two letters ahead. The dot then glows in the colour of the right letter, mixed with the colours of its neighbours. Say that in each round a share $f$ of the strands falls out of step. After $n$ rounds the share that has kept step is
$$ s_n = (1 - f)^n . $$ {#eq:sqc-in-step}

::: figure fig:sqc-out-of-step {fig=b3-13-out-of-step width=1}
The share of the strands in one dot that are still in step, for three values of $f$. The values are examples and do not belong to a certain machine.
:::

With $f = 0.005$, one strand in two hundred, 78 percent are in step after 50 rounds, 47 percent after 150 and 22 percent after 300. It is the same power as in the ladder of @sec:sqc-how-far, and it does the same work: *each step may be nearly perfect, and yet the length has an end.*

Notice what is *not* the reason. The strands do not break, and the enzyme does not get tired. If you could read one single molecule, no neighbour could get out of step with it. Keep this for the next section.

## How good is a letter? {#sec:sqc-quality}

A machine that sees a dot shine half green and half red should not write "G" and be silent about its doubt. So beside each letter stands a number for the chance $P$ that this letter is wrong.

::: definition def:sqc-quality (Quality of a letter) {lean="none: a definition, with nothing to prove"}
The *quality* of a letter in a read is $Q = -10 \log_{10} P$, where $P$ is the chance that the letter is wrong [@wikipediaphred2026].
:::

Ten steps more in $Q$ are ten times fewer errors.

| Quality | Chance of an error | Errors expected in 150 letters |
| ---: | ---: | ---: |
| Q10 | 1 in 10 | 15 |
| Q20 | 1 in 100 | 1.5 |
| Q30 | 1 in 1000 | 0.15 |
| Q40 | 1 in 10,000 | 0.015 |

::: example ex:sqc-150-letters (A hundred and fifty good letters)
A read has 150 letters, all with Q30. How often is the whole read without a fault?

Each letter is right with the chance 0.999, so the whole read is right with $0.999^{150} = 0.86$. About one read in seven has a fault somewhere.

With Q20 the answer is $0.99^{150} = 0.22$. A letter with "99 percent" sounds good, and four of five reads have a fault.
:::

::: figure fig:sqc-quality {fig=b3-13-quality-in-tens width=1}
The share of reads of 150 letters without a fault, against the quality of the letters.
:::

The number is a *claim of the machine*. Nobody has looked at the letter a second time. When reads are laid beside a text that is known well, one can check whether Q30 does mean one error in a thousand. A good laboratory does this.

::: figure fig:sqc-check-dots {fig=b3-13-check-dots width=1}
Five rounds of one small corner with three dots.
:::

::: check chk:sqc-dots
Look at @fig:sqc-check-dots.

1. Read the texts of the dots 1 and 2.
2. Dot 3 glows in two colours from the second round on. Give two reasons how a dot can do this.
3. In one round the camera moves by the width of a dot. What happens to the reads?
4. Why must *all* four letters be in the glass with a cap, also those that do not fit?
:::
