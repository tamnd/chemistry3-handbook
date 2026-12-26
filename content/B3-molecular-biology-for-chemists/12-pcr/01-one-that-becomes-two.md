---
title: One that becomes two
---

Take one double strand and pull its two strands apart. Each of them says everything. Give each one a new partner, letter by letter, and you have two double strands with the same text. Nothing in this needs a living cell. It needs a way to pull, a place to begin and somebody who writes.

## Apart, find, copy {#sec:pcr-apart-find-copy}

*Apart.* Heat pulls the strands apart. It breaks the hydrogen bonds between the letters and the hold of the stack. The bonds along each strand are covalent, and they stay (@sec:dna-melt). So the text is safe. Only the pairs are gone.

*Find.* Let the glass cool. Now two short strands come into play, each about twenty letters long. They are called *primers*. We draw them as arrows, for each has a direction. One primer fits on the upper strand, the other on the lower strand, and they point *towards each other*. There are many more primers than long strands, so a primer finds its place before the old partner comes back.

*Copy.* An enzyme writes the new strand. It is a DNA polymerase, and it has two habits. It cannot begin from nothing, and it adds letters only at a 3′ end. So the primer is its place to begin. The letters come as triphosphates. Each brings the energy for its own bond, just as in the cell.

::: figure fig:pcr-three-things {fig=b3-12-three-things-in-a-cycle width=1}
One cycle. The pairs open, two primers sit down, and the enzyme writes from each 3′ end. The half arrowhead marks the 3′ end.
:::

These three moves are one *cycle*. At the end of it there are two double strands where one was. Then the same three moves begin again. And here is the whole trick: *the new strands are as good a pattern as the old ones.*

::: definition def:pcr-polymerase-chain-reaction (Polymerase chain reaction) {lean="none: a definition, with nothing to prove"}
The **polymerase chain reaction**, PCR, copies the text between two primers again and again. In each cycle the strands are parted, the primers bind, and a DNA polymerase writes a new strand from the 3′ end of each primer. The copies of one cycle are patterns in the next one.
:::

The name says *chain reaction* for the same reason as in a flask of hydrogen and chlorine: a product of one step starts the next step. The difference is that here nothing runs away. Each round waits for the heat.

::: figure fig:pcr-wave {fig=b3-12-temperature-as-a-wave width=1}
The temperature is a wave with three heights: high for "apart", low for "find", between them for "copy". The heights differ from text to text, and so the axis has no numbers.
:::

## What is used up? {#sec:pcr-what-is-used-up}

Keep the books as you would for any reaction. What is in the glass at the start, and what is missing at the end?

| Part | What it does | Used up? |
| --- | --- | --- |
| the double strand that you look for | the first pattern | no, it is still there at the end |
| the two primers | they begin each new strand | yes, one for each new strand |
| the four letters | they become the new strand | yes |
| the polymerase | writes | no, it is a catalyst |
| magnesium ions | hold the phosphates in the enzyme | no |
| heat | parts the strands | it flows in and out again |

Look at the second line once more. The primer is not a tool that comes back. It stays in the new strand as its first twenty letters. So the ends of the copies are *made of* the primers. Keep this in mind, for it solves the riddle of the next section.

::: figure fig:pcr-check-missing {fig=b3-12-check-what-is-missing width=1}
Four glasses. In each of them one part is missing.
:::

::: check chk:pcr-what-is-missing
In each glass of @fig:pcr-check-missing one thing was forgotten. All four run for thirty cycles.

1. In glass A there is no polymerase. What do you find at the end?
2. In glass B there are no letters. What happens to the primers?
3. In glass C there is only *one* of the two primers. Something is still copied. How much, compared with a full glass?
4. In glass D there is no pattern at all. What would you like to see there, and why does a good laboratory run such a glass each time?
:::

## Why an enzyme from a hot spring mattered {#sec:pcr-hot-spring}

The heat of the first move has a price. It parts the strands, and it also unfolds most enzymes for good. In the first trials the polymerase was dead after each round, and somebody had to add new enzyme *after every cycle* [@mullislecture1993].

There are bacteria that live in hot springs. Their enzymes must hold where ours fall apart. A polymerase from such a bacterium was isolated in 1976, years before anybody needed it for this [@wikipediataqpolymerase2026]. In 1988 it went into the method. Now one portion of enzyme lasted for all rounds, and the tube could stay closed.

::: figure fig:pcr-stands-heat {fig=b3-12-enzyme-that-stands-heat width=1}
Two enzymes in the same wave of heat. One is gone after the first cycle, the other loses a little each time. Drawn for the idea; the numbers are invented.
:::

It did more than save work. All moves could now be done at a higher temperature. Then a primer that fits badly does not hold on, and wrong places are not copied. The abstract of 1988 says that the copies were more often the right ones, and that yield and length grew too. One molecule in 100,000 cells could be found, and a text that stands once in a genome was copied more than ten million times [@saiki1988].

::: figure fig:pcr-hot-enzyme {fig=b3-12-turn-the-hot-enzyme interactive=turn-the-hot-enzyme width=1}
The enzyme from the hot spring at work, from the entry 3KTQ. Primer and pattern lie in a groove. The next letter, with its three phosphates, waits at the 3′ end, and two metal ions sit beside it.
:::

@fig:pcr-hot-enzyme shows the moment before a bond is made. The primer in the crystal has twelve letters. Its last one is a C without the OH group at carbon 3′, so the bond cannot form, and the enzyme stands still for its picture. A second C has come in and pairs with a G of the pattern: three hydrogen bonds, 2.8 to 3.1 Å long. From carbon 3′ of the primer to the first phosphorus of the letter it is 3.4 Å. Two magnesium ions, 3.8 Å apart, hold the phosphates between two aspartates of the enzyme [@pdb3ktq; @li1998polymerase].

Nothing in this picture looks like heat. The enzyme does what other polymerases do: it takes a letter that fits and makes one bond. What is special is that it still has its shape after the next wave. This one property made the method easy enough for every laboratory.
