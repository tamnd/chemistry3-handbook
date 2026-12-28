---
title: A number that stays
---

Two rings of a chain are linked. You can pull, bend and shake them, and they stay linked. If you want them apart, you must cut one. This is so plain that nobody thinks of it as a law. But for a closed ring of DNA it has a sharp consequence: it carries a *number* that no warmth and no salt can change.

## Count the crossings {#sec:pkg-count}

::: figure fig:pkg-number-stays {fig=b3-03-a-number-that-stays width=1}
Two closed lines, drawn flat. At each place where one passes over the other stands +1 or −1. Half the sum is the linking number. The second drawing has two more crossings than the first, and the sum is the same.
:::

Draw both strands of a ring as closed lines on paper, and give both the same direction. Go to each place where strand 1 crosses strand 2. Point one finger along the upper line, and turn it by the shorter way to the lower line. If you turn against the clock, write +1. If you turn with the clock, write −1. Add up and take half.

::: definition def:pkg-linking-number (Linking number) {lean="none: a definition, with nothing to prove"}
The *linking number* $\mathrm{Lk}$ of two closed lines is half the sum of the signs at the places where one line crosses the other in a drawing. For the two strands of a DNA ring, both followed in the same direction, it says how often one strand goes round the other. A right-handed helix counts positive.
:::

Why half? Each full turn makes two crossings. And why do we need the signs? If you push one loop of a line over the other line, you make two new crossings, one +1 and one −1. The drawing changes, and the sum does not. You see it on the right of @fig:pkg-number-stays. So the **linking number** is a property of the two rings and not of your drawing.

::: law law:pkg-lk-stays (The number stays) {lean="none: a theorem about closed curves, shown here with a strip of paper"}
As long as both strands of a DNA ring stay whole, its linking number $\mathrm{Lk}$ does not change. It is always a whole number.
:::

*Whole*, because each strand meets itself again after one round. The proof is in every book about knots, and Math 3.0 has it. Here you can hold it in your hands: in @lab:pkg-a-strip-with-a-turn you cut a ring of paper along its middle, and the two halves stay linked exactly as often as you turned the strip.

## Twist and writhe {#sec:pkg-twist-writhe}

But something did change on the table. The turned strip became an 8, and its turns were gone. Two numbers share the job:

$$ \mathrm{Lk} = \mathrm{Tw} + \mathrm{Wr} . $$ {#eq:pkg-lk-tw-wr}

*Tw*, the *twist*, says how often the strands turn round the axis of the helix. *Wr*, the *writhe*, says how often the axis passes over itself: for a slim coil it is close to the number of crossings, with the sign of @def:pkg-linking-number. Either of them can be 4.7 or −2.3. Their sum is whole and stays. Fuller and Crick taught chemists to count like this [@fuller1971; @crick1976].

::: figure fig:pkg-twist-to-writhe {fig=b3-03-twist-becomes-writhe interactive=twist-becomes-writhe width=1}
A ring of 5250 pairs with three missing turns. At rest it would have 500. Its three missing turns can sit in the twist or in the coil, and the sum is 497 in each picture.
:::

Step through @fig:pkg-twist-to-writhe. In the first picture the ring lies open, and the helix has only 497 turns and is strained. In the last one it has all 500 turns, and it passes over itself three times, −1 each. *The missing turns can move, and they cannot leave.*

How many turns should be there? Take the number of pairs and divide by 10.5. We call this $\mathrm{Lk}_0$, the number at rest. The missing part is usually given as a share, $(\mathrm{Lk} - \mathrm{Lk}_0)/\mathrm{Lk}_0$, for a share does not depend on the size of the ring.

::: example ex:pkg-missing-turns (How many are missing?)
**A ring of 5000 pairs comes out of a bacterium with 6 percent too few turns. How often does it pass over itself, if all its missing turns go into the coil?** *First the turns at rest, then the share.*

*At rest:* $\mathrm{Lk}_0 = 5000/10.5 = 476$.

*Missing:* $0.06 \times 476 = 29$ turns. So $\mathrm{Lk} = 447$.

*The coil:* $\mathrm{Wr} = -29$. Two halves of the ring wind round each other and make 29 crossings. Between two crossings lie $5000/(2\times29) = 86$ pairs of each half, or 29 nm.

*Is this easy to bend?* 29 nm is less than the persistence length of 50 nm. So each short piece bends only a little, and only the two ends of the coil must turn round sharply. A slim coil is cheap.
:::

The six percent are a measured value: rings from cells have shares close to $-0.06$ [@courey1983]. For a whole chromosome the numbers get large.

::: example ex:pkg-a-bacterium (A whole bacterium)
**The DNA of *E. coli* is one ring of 4.64 million pairs [@wikipediaecoli2026]. How many turns does it have at rest, and how many are missing at 6 percent?**

*At rest:* $4.64\times10^6/10.5 = 442{,}000$ turns.

*Missing:* $0.06 \times 442{,}000 = 26{,}500$.

*What does it mean?* Before the cell divides, both strands must come apart. Then $\mathrm{Lk}$ must fall from 415,000 to *zero*. Not one turn may be left, and no shaking helps. A cell that copies its ring needs somebody who cuts.
:::

## Cut, pass, close {#sec:pkg-cut-pass-close}

::: figure fig:pkg-cut-pass-close {fig=b3-03-cut-pass-close width=1}
Four frames of one strand on an enzyme. The enzyme cuts it and holds the end. The other strand goes through the gap. The gap is closed again. Both strands are whole as before, and the linking number has changed by one.
:::

::: definition def:pkg-topoisomerase (Topoisomerase) {lean="none: a definition, with nothing to prove"}
A *topoisomerase* is an enzyme that changes the linking number of DNA. It cuts one strand or both, holds the cut end, lets DNA pass or turn, and closes the cut.
:::

In 1971 James Wang found the first **topoisomerase** in *E. coli* [@wang1971; @wikipediatopoisomerase2026]. It takes away missing turns, one at a time. The name says what it does. Two rings with the same letters and different $\mathrm{Lk}$ have the same atoms and the same bonds. They are isomers all the same, for you cannot turn one into the other without breaking a bond. *Topo-* is the word for this kind of difference.

There are two families. Enzymes of *type I* cut one strand and change $\mathrm{Lk}$ by one, or let the cut strand turn a few times. Those of *type II* cut both strands, pass a whole double helix through and close again. Look at a coil where one part lies over the other. Pass the upper part through the lower one, and the crossing changes from +1 to −1. The writhe falls by two. So type II changes $\mathrm{Lk}$ in steps of *two*.

One enzyme of type II, called *gyrase*, works uphill. It takes turns out of a ring at rest and winds the spring, two turns in each round, and pays with ATP [@wikipediagyrase2026]. This is where the missing turns of a bacterium come from. The other enzymes let the spring run down.

## Why the cut needs no fuel {#sec:pkg-no-fuel}

To cut a chain of phosphates costs little: water does it with a gain. To close it again costs fuel. So you would expect that each cut must be paid when it is mended. Wang's enzyme needs no ATP at all. How can this be?

::: figure fig:pkg-tyrosine {fig=b3-03-oh-of-tyrosine width=1}
The arrows of the cut and of the closing. The oxygen of a tyrosine takes the place of an oxygen of the sugar at the phosphorus. On the way back the oxygen of the sugar takes its place again. No water takes part.
:::

Follow the arrows of @fig:pkg-tyrosine. A tyrosine of the enzyme has an $\ce{-OH}$ on its ring. Its oxygen attacks the phosphorus, and the oxygen of the sugar leaves with the electrons of its bond. *One bond from phosphorus to oxygen breaks, and one of the same kind forms.* The strand is cut, but its end hangs on the enzyme. When the DNA has passed, the oxygen of the sugar attacks and the tyrosine leaves. Such a swap is called a *transesterification*. It costs almost nothing in either direction, for the books are balanced at each step. You will meet the same trick at the splicing of RNA (@sec:rnp-first-step).

Water would have made the cut final. The enzyme keeps it away and never lets go of the end. In type I of bacteria and in type II the enzyme holds the 5′ end, and in other enzymes of type I it holds the 3′ end [@wikipediatopoisomerase2026].

::: check chk:pkg-count-lk
::: figure fig:pkg-check-lk {fig=b3-03-check-count-lk width=1}
Three pairs of closed lines. The arrows show the direction of each line.
:::

1. What is the linking number of each pair in @fig:pkg-check-lk? Give the crossings their signs first.
2. A ring has $\mathrm{Lk} = 300$ and $\mathrm{Tw} = 304$. What is its writhe?
3. The ring of question 2 warms up, and its twist falls to 303. What happens to $\mathrm{Lk}$ and to $\mathrm{Wr}$?
4. An enzyme changes $\mathrm{Lk}$ of a ring from 300 to 302. Which type may it be?
:::
