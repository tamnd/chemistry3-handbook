---
title: Notes
---

## History

::: note {for=history}
The experiment on lengths, places and areas in @sec:plt-four-ways is from 2010 [@heer2010]. It repeats one that William Cleveland and Robert McGill printed in 1984, and it says so on its first page. We read the paper of 2010 and not the older one. The new study asked people over the internet. Its authors report the same order of the ways as the old one, and no result that is exactly the same.

Which steps are good for ticks is old knowledge of the makers of rulers and balances. We did not look for the first person who wrote the ladder 1, 2, 5 into a program, and so we name nobody. The same is true for the advice to draw a line at about 45 degrees.
:::

## For teachers

::: note {for=teachers}
Begin with @fig:plt-opening and cover the axis. Let the class vote: how many times better is the new catalyst? Uncover the axis, and vote again. The first idea to look for is that a plot with right numbers cannot mislead (@mis:plt-neutral).

A short game for two needs only squared paper. One person writes ten numbers and plots them. The other gets the plot without the numbers and writes down what he or she reads. Compare the two lists. Look for the largest difference, and ask which of the two plots of the class would have made it smaller.

@lab:plt-repair-a-plot works on paper as well as with a computer, and it is not yet tested by a person. In a class let half of the pupils make the bad plot worse. The faults that they invent are good questions for the others.

A class without programming can leave out all listings. For a short lesson take @sec:plt-bar and @sec:plt-few. When you come to colours, remember that somebody in the room may see them in another way, and may not wish to say so.
:::

## Where the numbers come from

- *Outputs.* All outputs come from runs of the files in `examples/F5`, with Go 1.26.5 on Linux. The program that draws is `examples/F5/plot`.
- *A second time.* The places, ticks, lengths and lightness values in the text and in the solutions were computed once more with a second program in another language.
- *Oxygen.* The yearly means are those of the Scripps O2 Program for Mauna Loa, in the files of 12 May 2026, under the licence CC BY 4.0 [@scripps2026]. The source gives no uncertainty. The single months scatter by 3 to 7 per meg around its smooth curve in most years.
- *Papers with bars.* The shares in @sec:plt-few and @sec:plt-three-bars are from one count of 703 papers, all from physiology and all from early 2014 [@weissgerber2015]. For chemistry we found no such count.
- *Eyes.* How many people see colours in another way, and what a rainbow does, is from a paper on colour in science [@crameri2020]. The colours in @fig:plt-eyes are computed with the tables that Machado, Oliveira and Fernandes offer on their page [@machado2009]. We read the page and not the paper.
- *Lightness.* The three steps are from two pages of Wikipedia, on the colours of screens and on the CIELAB space [@wikipediasrgb2026; @wikipediacielab2026].
- *What we did not open.* The paper of Cleveland and McGill from 1984; the two standards behind the colours of screens and behind CIELAB; the paper of Machado, Oliveira and Fernandes, of which we read only the authors' page. No number and no rule of this chapter rests on the paper of 1984. The lightness rests on the two pages of Wikipedia, and the other eyes rest on the tables of the authors' page.
- *Invented.* The firm and its catalyst, the readings of the dye, the groups in mg, the temperature of the room, the quantities M and N, the five shares, the weekly yields, the newspaper with its river, the paper with two bars, and all friends.

## Where it goes

In Chapter 5 a computed curve goes through measured points, and you will plot what is left between them. In Chapter 6 the ticks help to find a peak, and in Chapter 7 a spectrum has more points than the page can hold. Which mean and which interval you should choose is the subject of the volume on measurement (@sec:rep-bars).

## Talk about it

1. A firm shows bars on an axis that begins at 98, and the axis says so in small print. Is this a lie?
2. A program chooses the window, the ticks and the colours for you. Who has made the plot?
3. Is there a plot that has no point of view?
