---
title: Ends that meet
---

In a word processor you cut a sentence, and it waits in the memory until you paste it. It goes where you point. A piece of DNA does not wait, and nobody points. So how does an end find another end, and what holds the two together?

## What a cut leaves {#sec:gtl-three-ends}

The enzyme cuts both strands, but not always face to face.

::: figure fig:gtl-three-kinds {fig=b3-11-three-kinds-of-ends width=1}
Three words and three kinds of ends. Above: the strand with the 5′ end is longer. In the middle: the strand with the 3′ end is longer. Below: both strands end together.
:::

In GAATTC each strand is cut behind the G. The two cuts are four pairs apart, and so each piece keeps four letters without a partner: AATT, at its 5′ end. Other enzymes leave a longer 3′ end, and others cut straight through and leave a *blunt* end [@wikipediastickyends2026].

People call the first two kinds *sticky*. The word is a good one and a bad one. The four letters are ready to pair, that is true. But there is no glue on them, as you will see in a moment.

## Which ends fit {#sec:gtl-which-fit}

Read the four free letters of the left piece, from 5′ to 3′: AATT. Do the same with the right piece: AATT again. This follows from the word that reads the same twice. *Each end that this enzyme leaves fits each other end that it leaves*, and it does not matter whether the DNA came from a virus, a bacterium or a pea. An end remembers the enzyme and not its owner. Two groups saw this in 1972 [@mertz1972; @hedgpeth1972].

::: figure fig:gtl-ends-that-fit {fig=b3-11-ends-that-fit width=1}
Six ends and the pairs that match. An end fits when its free letters, read from 5′ to 3′, are the partners of the other end, read from 3′ to 5′, and when both are longer on the same side.
:::

There is a small trap in @fig:gtl-ends-that-fit. The words GAATTC and CAATTG are cut by two different enzymes [@pingoud2001]. Both leave AATT. So these ends fit, too. But look at the seam: it reads GAATTG. This is neither the one word nor the other. *The two pieces can be joined, and neither enzyme will ever open this seam again.*

::: check chk:gtl-which-close
::: figure fig:gtl-check-close {fig=b3-11-check-which-close width=1}
Four pairs of ends. Invented for this page.
:::

1. Which of the four can close?
2. One of them fits in its letters and still cannot close. What is missing?
3. Where can two ends close and leave a seam that no longer has the word?
:::

## For a moment only {#sec:gtl-moment}

Now the ends have found each other. How long do they stay?

::: example ex:gtl-four-letters-hold (What four letters hold)
**How strong is the hold of AATT on AATT at 37 °C?** *Add the steps, as in* @sec:dhm-ten-steps [@santalucia1998]. They are for 1 mol/L of salt.

*As a small free helix.* The three steps AA, AT and TT give $-4.25 - 3.65 - 4.25 = -12.15$ kJ/mol. The two ends, each a pair of A with T, cost 8.6, and a word that pairs with its copy costs 1.8 more. The sum is −1.7 kJ/mol. This is less than one $RT$, which is 2.6. Heat shakes such a helix apart as fast as it forms.

*At the ends of two long pieces.* This count leaves something out. The four pairs also lie on the last pair of each long helix, and these two stacks hold as well. Then there are five steps, GA, AA, AT, TT and TC: $-5.5 - 4.25 - 3.65 - 4.25 - 5.5 = -23.2$ kJ/mol. The start of the helix costs 8.1. The hold is about −15 kJ/mol.

*Is this much?* The constant is $\mathrm{e}^{15/2.58} = 340$ L/mol. In a solution with 1 µmol/L of ends, one end in 3000 is joined at a given moment. The others swim.
:::

A chemist wants to know one more thing. Take *one* thread of DNA with such an end on both sides. It can close to a ring. The two ends cannot get away from each other, for the thread holds them. How crowded is the one end for the other?

::: example ex:gtl-two-ends-of-a-thread (Two ends of one thread)
**A thread has as many pairs as ΦX174, 5386. What is the concentration of its one end around the other, and how often is the ring closed?**

*The ball.* The thread is $5386 \times 0.34 = 1830$ nm long. By @eq:dhm-coil its ends are $\sqrt{2 \times 50 \times 1830} = 430$ nm apart. A ball with this radius has a volume of $\qty{3.3e-16}{L}$, about a third of a bacterium.

*The concentration.* One molecule in this ball is $1/(6.02 \times 10^{23} \times 3.3 \times 10^{-16}) = 5 \times 10^{-9}$ mol/L, or 5 nmol/L. This is the trick of @sec:swi-how-crowded.

*The share.* $340 \times 5 \times 10^{-9} = 1.7 \times 10^{-6}$. The ring is closed for *two millionths* of the time.

*Back.* It is an estimate. We took all places in the ball as equally likely, and the energies were measured on short helices. A factor of three to either side would be no surprise. It would change nothing in the message.
:::

::: figure fig:gtl-for-a-moment {fig=b3-11-four-letters-hold-for-a-moment interactive=four-letters-hold-for-a-moment width=1}
The share of the time in which a thread of 5386 pairs is a ring, against the number of free letters at its ends. Computed at 37 °C with a mean step of −5.9 kJ/mol. The open circle is AATT. Its steps are weaker than the mean, so it lies below the line. On the screen you change the number of letters and the length of the thread.
:::

Each letter more counts for a factor of ten. With four letters the ring is a rare guest, and with twelve it is nearly always closed. There is an example in nature. The virus lambda has 48,502 pairs and at each end twelve free letters. When its DNA gets into a cell, it closes to a ring by itself [@wikipedialambdaphage2026].

So the picture of the word processor is wrong at the main point. *The ends meet and part, again and again, a million times, and nothing has been pasted.*

## The ligase closes {#sec:gtl-ligase-closes}

Look closer at the moment when four pairs have formed. Between G and A the backbone has a gap in each strand. On one side is a 3′ OH group, on the other side a 5′ phosphate, and they are neighbours. This is the seam of Chapter 4.

::: definition def:gtl-dna-ligase (DNA ligase) {lean="none: a definition, with nothing to prove"}
A **DNA ligase** is an enzyme that joins a 3′ OH group and a 5′ phosphate which lie side by side in double-stranded DNA. It makes the bond of the backbone and pays for it with ATP, or in bacteria with a relative of ATP.
:::

::: figure fig:gtl-ligase-closes {fig=b3-11-ligase-closes width=1}
The three steps of a ligase. AMP goes from ATP to the enzyme, then to the phosphate at the seam. Then the OH group attacks this phosphate, and AMP leaves.
:::

Why three steps? The phosphate at the seam is a poor place for an attack: it has two minus charges and nothing on it that likes to leave. The enzyme hangs AMP on it. Now there is a bond between two phosphates, as in ATP, and AMP leaves well. You have seen the same trick with the letters themselves, which come with three phosphates (@sec:rpl-three-phosphates), and with the amino acids (@sec:cdn-loading). The bill is one ATP for each seam, split into AMP and two phosphates [@lehman1974].

And now the times fit together. The ends lie side by side for two millionths of the time. A ligase needs to catch *one* of these moments. Then the bond is there, and it does not open again when the four pairs let go. To open it again takes a molecule of water and, without an enzyme, far more time than a cell has. Then the next ring is caught, and the next.

This is a pattern for all of chemistry. An equilibrium that lies far on the wrong side can feed a reaction that goes one way. *The letters choose, and the bond keeps.* Without the letters the ligase would join anything. Without the ligase the letters would join nothing.

Blunt ends show this. They have no letters that could choose, and nothing that could hold them for a moment. A ligase can still join them, though much less well [@wikipediastickyends2026]. And then each end fits each other end.
