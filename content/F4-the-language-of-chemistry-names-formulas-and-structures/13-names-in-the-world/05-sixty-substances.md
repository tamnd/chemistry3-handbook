---
title: Sixty Substances
---

A bag of powder comes from a baker in Finland. It is white, and on it stands one long word: *natriumvetykarbonaatti*. You do not speak Finnish. What is in the bag?

## From a strange word to a drawing {#sec:wor-search}

Look at the word before you look it up. The first part is *natrium*, and you know this metal from the last section. *Vety* is hydrogen. The rest sounds like *carbonate*. So the word says sodium, hydrogen, carbonate, in that order, and you have a guess.

A guess is not enough. @fig:wor-search shows the way to an answer that you can trust.

::: figure fig:wor-search {fig=f4-13-search-by-key width=1}
From a word in any language to a drawing. The word is needed only for the first step.
:::

Put the word into an open data base. It gives you a record, and in the record stand the CAS number 144-55-8 and the key UIIMBOGNXHQVGW-UHFFFAOYSA-M [@wikidatalabels2026]. Take the key to a second data base that has structures. Now you see a sodium ion and a hydrogencarbonate ion, so the bag holds baking soda.

Why take the detour over the key? You could search the second data base for the word. But a search for a word finds what somebody typed. With the key you ask for one structure, and either it is there or it is not.

## Four ways to say one thing {#sec:wor-four-ways}

In this volume you have learned four ways to hold a substance on paper: its name, its formula, its drawing and its line. Each has had its chapters. Now they come together in one row.

::: example ex:wor-row (One row, from the drawing)
*You get only the drawing in @fig:wor-row. Fill in the name, the formula and the line.*

*Solution.* Begin with the formula, because it needs nothing but counting. There are six carbons in the ring, one in $\ce{CHO}$ and one in $\ce{OCH3}$, so 8. Hydrogens: three on the ring, one on the carbon of $\ce{CHO}$, one on the oxygen, three in the $\ce{CH3}$. That makes 8 as well. With three oxygens the formula is $\ce{C8H8O3}$.

Next the name. The group of highest rank is $\ce{CHO}$, so this is a benzaldehyde, and its corner gets the number 1. Go round the ring the way that gives small numbers: $\ce{OCH3}$ on 3 and $\ce{OH}$ on 4. In the alphabet *hydroxy* comes before *methoxy*. The name is 4-hydroxy-3-methoxybenzaldehyde, and the shop calls it vanillin.

Last the line. Start at the oxygen of $\ce{CHO}$ and walk: `O=Cc1ccc(O)c(OC)c1`.

*Check.* Count the letters of the line: eight carbons and three oxygens, as in the formula. Then compare the key. A program makes MWOOGOJBHIARFG-UHFFFAOYSA-N of this line, and the record of vanillin has the same key [@pubchem2026].
:::

::: figure fig:wor-row {fig=f4-13-milestone-row width=1}
Row 39. The drawing was given, and the other three fields come from it.
:::

From a name, a drawing or a line you can reach all the others. The formula is different. The table says how each field behaves.

| You have | What it says | What is missing |
| :-- | :---- | :---- |
| the name | which atoms, and how they are joined | nothing, when it is a systematic name |
| the formula | which atoms, and how many | how they are joined |
| the drawing | which atoms, and how they are joined | nothing, when it shows wedges where they matter |
| the line | the same as the drawing | nothing, when it has the signs for left and right |

$\ce{C4H10}$ can be butane or 2-methylpropane, and nobody can tell you which one from the letters. So a formula needs a hint. *It is the fuel in a lighter* is such a hint, and a rather good one.

## The key as a judge {#sec:wor-judge}

Suppose that you wrote the line of ethyl ethanoate, and it does not look like the line in the answers. Are you wrong? Perhaps you only began at the other end. @fig:wor-cards shows how the key decides.

::: figure fig:wor-cards {fig=f4-13-milestone-cards width=1 interactive=milestone-cards}
Four lines for one drawing. Two of them are right, although they look different, and the key shows it.
:::

Try it with your own lines when you have a computer near you. Many programs and web pages make a key from a line. Without one you can do what a careful person did before there were computers: draw the molecule from your line, turn the paper, and lay the drawing on the first one.

What does the judge say about a name? Nothing directly. *Acetic acid* and *ethanoic acid* are both right, and no program is needed to see that. Draw what your name says. If the drawing is the one on the card, the name is good.

## The board {#sec:wor-board}

::: figure fig:wor-board {fig=f4-13-milestone-board width=1}
Sixty rows with four fields. The dark field is given, and you fill the others. The dash marks a line that you only read.
:::

Now it is your turn. This is the milestone of the volume. There are sixty substances from the kitchen, the bathroom, the garage, the pharmacy and the paint box. You get one field of each: 15 names, 15 formulas with a hint, 15 drawings and 15 lines. The three empty fields are yours.

Fifty rows out of sixty is the goal. Do not do them in one evening. Fifteen rows are a good portion, and a mistake that you find on Monday is worth more than a row that you copied on Sunday.

::: pitfall
Six rows need a rule of their own: iron(III) oxide, titanium dioxide and the four complexes. The first two are solids in which every ion has many neighbours. A line describes a molecule, and there is none. For complexes the programs do not agree on how to write the bonds to the metal. In open data bases Prussian blue even has two keys. So for these six give the name, the formula and a drawing of the ions or of the complex. The line from the data base stands in the answers, and you only read it.
:::

And one row needs the CAS number as well. The key of cisplatin is the key of its partner too. If you drew the two chlorides on opposite sides, the judge would not notice, but a doctor would.

::: check chk:sixty
1. A word on a Finnish bottle is *vetyperoksidi*. Which substance is it, most probably? What do you do before you believe it?
2. Your line for acetone is `O=C(C)C`, and the answers say `CC(=O)C`. Do you need a program to decide?
3. The hint for $\ce{C3H8O}$ is "in the bottle for cleaning screens". Another substance has the same formula. Draw both.
4. Two keys agree in the first 14 letters and differ in the second block. What can you say about the two molecules?
:::
