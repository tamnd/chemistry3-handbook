---
title: Switches that talk
---

One riddle from the first page is still open. The cells of Monod had milk sugar from the first minute, and they left it lying until the grape sugar was gone. With our repressor only, the gene would open at once. *Something must also have heard about the grape sugar.*

## A helper beside the brake {#sec:swi-helper}

The promoter of the three genes is a poor one. The polymerase sits down there badly, so $w_\mathrm{P}$ is small even when the place is free. Beside the promoter is a place for a second protein. When this one sits there, the polymerase finds a neighbour that it can hold on to, and it stays more often. A protein that raises $w_\mathrm{P}$ in this way is a *helper*. (The books say *activator*.)

The helper has a pocket too. It holds the DNA only when a small signal molecule is in it, and the cell makes much of this signal when it is hungry. So we have two proteins, two small molecules and four cases [@wikipedialacoperon2026].

::: figure fig:swi-helper-and-brake {fig=b3-10-helper-and-brake width=1}
The four cases of the operon. The repressor is the brake, the polymerase does the work, and the helper makes it stay. Only one case gives a strong product.
:::

Read @fig:swi-helper-and-brake line by line. Without milk sugar the brake is on, and it does not matter what the helper does. With both sugars the brake is off, but no helper is there, so there is a little. *Only with milk sugar and without grape sugar are both conditions met.* Two proteins that know nothing have worked out "this and not that". Weights can do logic.

Now an honest word. This story stands in most books, and it explains the four cases well. Does it also explain the pause of Monod? People still argue about that. In one set of measurements the level of the signal was the same in cells that grew on the one sugar and on the other. The other explanation looks at the door: while grape sugar comes in, the door for milk sugar is held shut. So hardly any milk sugar gets in, no allolactose is made, and the brake stays on [@wikipediadiauxie2026]. *The parts are certain. What each of them does for the pause is not.*

## Two places and a loop {#sec:swi-loop}

The repressor of the crystal had two hands. The whole one has four, so it is two such pairs back to back. What does it do with the other pair?

It holds a second place. Beside the main place the DNA has two more that look like it, one on each side. When the repressor sits on the main place and on one of the others, the DNA between them stands out as a loop.

::: figure fig:swi-loop-of-dna {fig=b3-10-loop-of-dna width=1}
One repressor on two places, with a loop of DNA between them. If one pair of hands lets go, the other still holds, and the free pair stays near its place.
:::

How much does it help? People took the places away one by one [@oehler1990].

- With the main place and nothing else, the gene is turned down about 20 times.
- One extra place lost: the repressor works two to three times less well.
- Both extra places lost: it works more than 50 times less well.

So with all three places it is $20 \times 50 = 1000$ times or more. That is the factor from the beginning of this chapter. *The other places are no spare parts. They make up most of the switch.*

::: example ex:swi-loop (What is a neighbour worth?)
Twenty times down means $1 + w_\mathrm{R} = 20$, so $w_\mathrm{R} = 19$. A thousand times means $w_\mathrm{R} = 999$. The second place makes the weight $999/19 = 53$ times as large.

With one place only, the cell would need 53 times as many repressors for the same effect. In place of 10 copies this is about 530. *A loop saves the cell 500 proteins.*

*Back.* You know the reason from the ligands with many teeth (@sec:che-tied-arm). When one hand is held, the other hand does not swim away. It stays near its place and comes back soon.
:::

## Two genes that hold each other down {#sec:swi-memory}

What happens when a repressor turns down the gene of another repressor, and this one turns down the first? Let $a$ and $b$ be the amounts of the two proteins, in units of the amount that halves the other gene. We choose equations as simple as possible, with two copies of a protein needed for one grip:

$$ a = \frac{4}{1 + b^2} , \qquad b = \frac{4}{1 + a^2} . $$ {#eq:swi-two-genes}

The 4 is what each gene makes when nobody holds it down. Which amounts fit both equations?

::: example ex:swi-memory (Two answers to one question)
Try $a = 3.73$. Then $b = 4/(1 + 13.9) = 0.27$, and back again $a = 4/(1 + 0.072) = 3.73$. It fits. But the equations look the same for $a$ and $b$, so $a = 0.27$ with $b = 3.73$ fits too.

There is a third pair, $a = b = 1.38$. It does not last. Start a little beside it, at $a = 2$, and compute $b$, then $a$ from this $b$, and so on:

$$ a:\quad 2 \to \qty{2.44}{} \to \qty{3.00}{} \to \qty{3.45}{} \to \dots \to \qty{3.73}{} . $$

*A small lead grows until one gene has won.*

*Back.* The two lasting pairs are $2 + \sqrt{3}$ and $2 - \sqrt{3}$. Their sum is 4 and their product is 1.
:::

::: figure fig:swi-two-that-hold {fig=b3-10-two-that-hold-each-other width=1}
Two genes, and each makes the brake of the other. There are two lasting states. Which one it is depends on what was before.
:::

This is a memory. Both cells in @fig:swi-two-that-hold have the same DNA and the same broth, and still they differ, because their past was different. In 2000 such a pair was built and shown to work [@gardner2000]. We leave it at the equations.

*Would one copy per grip be enough?* Write $b$ in place of $b^2$. Then only one pair fits both equations, the one with $a = b$. So the steepness of the last section is no ornament. A memory needs it.

Our milk sugar cells have a memory of this kind. The door lets in the sugar that opens the gene of the door. In a broth with a middling amount of a similar sugar, cells with the same genes come in two kinds: some are full of the door protein, and some have almost none. And what turns a cell of the one kind into the other? One rare event with *one* molecule. The repressor falls off all its places at once, a burst of messages is made, and the new doors keep the cell open [@choi2008]. You have met that rare event already, as a free spell in @fig:swi-share-of-the-time.

## Four numbers and what they leave {#sec:swi-what-is-left}

Our model has four numbers: the copies $n$, the wrong places $N$, the energy $\Delta\varepsilon$ and the weight $w_\mathrm{P}$ of the polymerase. With them it says how far a gene is turned down, what more copies do, and what a better or worse place does. In @lab:swi-model-and-cells you test it against measured cells.

What does it leave out?

- *It has no clock.* Shares are for a balance. How long the cell needs to get there stands in no weight.
- *It has no chance.* The share is an average over many cells or a long time. One cell with ten repressors can be far from it.
- *It takes for granted that a taken place means no copy, and a free one the usual chance.* People timed how long a repressor stays on its place, once on the common place and once on a stronger one. The times and the shares did not fit together as our simple picture says. Perhaps each start of a copy disturbs the balance [@hammar2014].

The last point is a good one to remember. A model with four numbers that fits many cells is a success. The place where it fails is where the next question begins.

Whole networks of such switches are the subject of Volume P17, and Volume B13 tells how hormones act on proteins of this kind in our own cells.

::: check chk:swi-four-cases
::: figure fig:swi-check-cases {fig=b3-10-check-four-cases width=1}
Two genes X and Y, and two small molecules S and T. The bars show how much product each gene makes in the four cases. Invented for this page.
:::

1. Which of the two genes works like the milk sugar operon? Which molecule plays the part of the milk sugar?
2. Gene Y has a repressor, too. When does it hold?
3. Gene Y belongs to an enzyme with which the cell makes the building block S. Why is its switch a sensible one?
:::
