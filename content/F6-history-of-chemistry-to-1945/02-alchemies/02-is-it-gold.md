---
title: Is It Gold?
---

## Yellow is not gold {#sec:alc-yellow}

Three yellow pieces lie on a table (@fig:alc-yellow). One is gold. One is brass, the alloy of copper and zinc. The third is a shiny stone from a mine, and miners call it fool's gold. Its name is pyrite, and it is a sulfide of iron. All three shine, and two of them are cheap. How do you find the gold without harm to it?

::: figure fig:alc-yellow {fig=f6-02-yellow-is-not-gold width=1}
Three yellow things and what one can find out about them. Hardness: a higher number scratches a lower one. The values for gold and pyrite are from a handbook of minerals [@handbookgold; @handbookpyrite], the density of brass is from a list of the year 1121 [@khanikoff1860].
:::

Your eye can go wrong. The colour of gold changes with what is in it: with silver it gets paler, with copper it gets redder [@handbookgold]. People used to bite on coins, because gold is soft. But lead is soft as well, and it is a poison. The balance and the water do more. A cube of gold with a side of 1 cm has a mass of 19.3 g. The same cube of pyrite has 5.0 g, and one of brass 8.6 g. No polish and no colour changes this number.

And this brings us to the great claim.

::: definition def:alc-transmutation (Transmutation)
**Transmutation** is the change of one metal into another metal, for example of lead into gold. Today the word is used for the change of one element into another one.
:::

What did a buyer in the year 1100 have to ask when somebody put a "made" piece of gold on the table? First of all this: is it gold at all?

## The ring in the water {#sec:alc-ring}

For this question there was an instrument, and there was a book. In the year 1121 al-Khazini, who worked at the court of the Seljuk Sultan Sanjar, wrote the *Book of the Balance of Wisdom*. He describes a fine balance with five bowls, and one of them hangs in water. He names those who worked on this before him, and among them are Archimedes, al-Razi, al-Biruni and Omar Khayyam, whom you may know as a poet. And he says for whom the balance is good. It is for judges and for buyers, "on account of the counterfeitings of those who put in circulation vitiated and spoiled money, and practice adulteration in the goldsmith's art" [@khanikoff1860, page 62].

::: figure fig:alc-ring-in-water {fig=f6-02-ring-in-water width=1}
Our short form of the test. A glass of water stands on a scale, and the scale is set to zero. The ring hangs from a thread in the water and touches nothing. The scale shows the mass of the water whose place the ring has taken.
:::

Why does the scale show anything, when the ring hangs from the hand? The water pushes the ring up, and the ring pushes the water down just as hard. This push is as large as the weight of the water that would be in the place of the ring. One gram of water has a volume of 1 cm³. So the number on the scale, in grams, is the volume of the ring in cm³.

With the mass $m$ of the dry ring and the volume $V$ from the water we get the density

$$\varrho = \frac{m}{V}$$

Now to the ring of the prediction, 15.0 g/cm³. It is not pure gold, because pure gold has 19.3. Is it "not gold"? A goldsmith adds silver or copper to gold on purpose, because pure gold is too soft for a ring. So the question was too short. It should have been: how much gold is in it, *if* the rest is silver?

::: figure fig:alc-three-views {fig=f6-02-three-views-gold width=1}
One ring in three views. You see yellow metal. Inside, atoms of gold and atoms of silver share one crystal, and they have nearly the same size. The symbols make one number out of two weighings. A judge in the year 1121 had the first view and the third.
:::

::: example ex:alc-ring (The gold in the ring)
A ring has the density 15.0 g/cm³. Suppose that it is made of gold (19.3 g/cm³) and silver (10.5 g/cm³) only. Which share of its mass is gold?

*What adds up.* The volumes, at least nearly. One gram of the ring has $w$ grams of gold and $1-w$ grams of silver. Its volume is the sum of the two:

$$\frac{1}{\varrho} = \frac{w}{\varrho_\text{gold}} + \frac{1-w}{\varrho_\text{silver}}$$

*Put in the numbers.* $1/15.0 = 0.0667$, $1/19.3 = 0.0518$, $1/10.5 = 0.0952$.

*Solve.* $w = \dfrac{0.0952 - 0.0667}{0.0952 - 0.0518} = 0.66$.

So about 66 percent of the mass is gold. A ring of 6.0 g has 4.0 g of gold and 2.0 g of silver.

*Check.* 66 percent lies between 50 and 75. In the table below, 75 percent gives 16.0 g/cm³ and 50 percent gives 13.6 g/cm³, and 15.0 lies between them.
:::

| Gold, percent of the mass | Density with silver, g/cm³ | Density with copper, g/cm³ |
| --- | --- | --- |
| 100 | 19.3 | 19.3 |
| 90 | 17.8 | 17.3 |
| 75 | 16.0 | 15.0 |
| 50 | 13.6 | 12.2 |
| 0 | 10.5 | 8.9 |

Look at the last column. A ring with *copper* and 75 percent gold has the density 15.0 as well. So the same number, 15.0, stands for 66 percent gold with silver and for 75 percent gold with copper. The density has not lied to us. It has answered another question than the one we asked.

::: figure fig:alc-alloy-line {fig=f6-02-alloy-line width=1 interactive=ring-slider}
The density against the share of gold, for the two metals that a goldsmith adds. Neither line is straight. They hang below the straight line, because the light metal takes up more room for each gram. On the website you can move the share of gold.
:::

The volumes of melted metals do not add up exactly, and so a real alloy can differ from the line in the third digit. For a judge who has to know whether a "gold" cup is half silver, this does not matter.

## What the balance of 1121 could do {#sec:alc-khazini}

Al-Khazini gives a list of nine metals. He tells how much water has the same volume as 100 mithqals of each metal. The instrument for this was that of al-Biruni, who had lived a century before. The gold was melted five times to make it pure. Then the water was weighed ten times, and the ten results were not equal. The smallest was 125 and the largest was 128 of the smallest weights in use. The list has 126 [@khanikoff1860, page 55]. So the book gives a value and also shows how far apart the trials were, as you do in a laboratory today. We have computed the density from the numbers of the list and set it beside the values of today in the table below.

| Metal | Density from the list of 1121, g/cm³ | Density today, g/cm³ |
| --- | --- | --- |
| gold | 19.05 | 19.3 |
| mercury | 13.56 | 13.5 |
| lead | 11.32 | 11.3 |
| silver | 10.30 | 10.5 |
| copper | 8.66 | 8.93 |
| brass | 8.57 | differs with the mixture |
| iron | 7.74 | 7.88 |
| tin | 7.32 | 7.29 |

: Densities from the *Book of the Balance of Wisdom*, computed by us from its list of water weights [@khanikoff1860, page 56], and values of today [@robie1995]. The list also has bronze, 8.82. The translator computed the weights of iron and tin back from later tables of the same book.

The largest gap in the table is that of copper, three percent. Perhaps his copper was not pure, or it had small holes inside. For gold the gap is a little more than one percent. This is good enough to find ten percent of silver in a coin, because that would change the density by eight percent.

::: check chk:alc-which-metal
@fig:alc-check-metal shows four pieces as points: A, B, C and D. Each of them is said to be "gold with silver". Which piece can be true, which one cannot, and which one would you test in another way?
:::

::: figure fig:alc-check-metal {fig=f6-02-check-which-metal width=0.9}
For @chk:alc-which-metal. The curve is that of gold with silver. Each point has the density that was measured and the share of gold that the seller claims. Invented for this page.
:::

## The test that fails {#sec:alc-fails}

A test is as good as the things that can fool it. For the density of gold there is one that al-Khazini could not know, because it was not in his world. Tungsten is a grey metal. Its density is 19.3 g/cm³ [@robie1995].

::: example ex:alc-tungsten (A bar with a grey heart)
A small bar of 100.0 g looks like gold. In the water it gives 5.18 cm³. What do you say?

*Compute.* $\varrho = 100.0/5.18 = 19.3$ g/cm³.

*First reading.* This is the density of gold.

*Second reading.* It is also the density of tungsten, and of every mixture of the two. If half of the mass is a core of tungsten, the volume changes by less than 0.01 cm³ (@fig:alc-tungsten). A scale with steps of 0.01 g cannot see it.

*So.* The test says: "This is not silver, not lead, not copper and no alloy of them with much gold in it." It does not say: "This is gold."

*Check.* Can the core be seen in another way? Yes. Tungsten is much harder than gold, and it carries heat and sound in another way. One cut would show it. But then the bar is no longer whole.
:::

::: figure fig:alc-tungsten {fig=f6-02-tungsten-inside width=1}
A bar that was cut open, and beside it two boxes with the same density. The atoms of tungsten have less mass than the atoms of gold, but they sit closer together, and so a cube of either metal has the same mass.
:::

This is no invented story. Bars of tungsten with a coat of gold have been seen since the 1980s. Other bars were of real gold, with drilled holes and rods of tungsten in them [@wikipediatungsten2026].

So a density is good at saying *no*. It is weak at saying *yes*. Many tests in chemistry are like this, and one uses several of them, one after the other.

::: figure fig:alc-ladder {fig=f6-02-test-ladder width=1}
Four tests, from the quick one to the slow one, and what each of them can say. The assay by fire is the oldest strict test. It uses up a small part of the piece, and its result is a mass. We give only its name here.
:::

::: example ex:alc-coin (A coin on a string)
The five-cent coin of the United States has a mass of 5.00 g. The law says that it is made of three parts of copper and one part of nickel [@usc5112]. A scale that shows steps of 0.01 g gives 0.56 g for the water. Can you tell this coin from one of brass and from one of pure copper?

*The best value.* $5.00/0.56 = 8.9$ g/cm³.

*The range.* The true volume can lie between 0.555 and 0.565 cm³. So the density lies between 8.85 and 9.01 g/cm³. If the reading can be wrong by a whole step, 0.55 to 0.57, the range is 8.77 to 9.09.

*Compare.* Brass, with about 8.6, is out. Copper, with 8.93, is inside. So is nickel, with 8.91. So are all mixtures of the two.

*Check.* Your eye sees at once what the balance cannot see: the coin is not red. Colour and density *together* say more than each of them by itself.
:::

## Was the claim silly? {#sec:alc-was-it-silly}

You have learned in school that lead stays lead. So the wish to make gold out of it looks foolish. Try to forget it for a page.

You live in the year 1100. You have seen a green stone go into a furnace and red metal come out. You have seen the red metal turn yellow with a pale earth. You have seen sand and ash turn into glass. All around you matter changes, and it changes for good. A learned friend tells you that all metals are made of the same basic stuff, only more or less ripe. Gold is the ripe one. The mountain needs a long time to make it so. Why should a person with a good furnace not be able to help?

The thought was so common that al-Khazini has to complain about it. The people, he writes, hear the scholars say that gold is the most perfect of the metals, and then

> they firmly believe that it is something which has gradually come to that perfection by passing through the forms of all [other metallic] bodies, so that its gold-nature was originally lead, afterwards became tin, then brass, then silver, and finally reached the perfection of gold
>
> [@khanikoff1860, pages 62 and 63]

He does not think so. Scholars also call the human being perfect, he goes on, and nobody takes this to mean that a man was once a bull, then an ass, then a horse, then an ape. The English is a translation of 1860.

So people argued about it, with reasons on both sides. Al-Khazini had no list of elements. He had a balance and a good comparison. Nobody could *prove* in his time that he was right.

::: remark rem:alc-today-nucleus (What we know today)
What makes gold gold is the nucleus of its atoms, with 79 protons. Fire, acid and the balance only touch the electrons on the outside. No furnace is hot enough to change a nucleus. It can be done, in reactors and with fast particles, as volumes S13 and P10 tell. The amounts are tiny, and they cost far more than the gold is worth. Nobody in this chapter had any way to find this out.
:::

A buyer can test a ring. But what does he do with a *book* that says it was written by a great master, long dead, who knew how it is done? Is there a balance for books?
