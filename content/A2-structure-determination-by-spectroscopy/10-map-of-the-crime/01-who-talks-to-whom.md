---
title: Who Talks to Whom?
---

## A spectrum against itself {#sec:crs-square}

In Chapter 8 you found partners with a ruler. Two combs with the same distance between their teeth belong together. This works for a small molecule. Now look at linalool: the signals b and d have combs that belong to a, and that is easy. But e and h are thick bushes, and nobody can measure a tooth in a bush.

So ask in another way. Take the proton spectrum and lay it across the top of a sheet. Take the same spectrum again and lay it down the left side. Every place on the sheet now has two shifts, one across and one down. What would a machine have to write there?

Here is what it does, in short. It pushes the protons, waits a moment, pushes them a second time, and then listens. During the wait each proton turns with its own frequency. After the second push it is heard. The machine repeats this with a longer wait, and with a still longer one, more than a hundred times. From the way the signal changes with the wait it can work out which frequency each part of the signal had *before* the second push. So every signal gets two numbers: what it was before, and what it is now. How a push does this is told in volume P15.

For most protons the two numbers are the same. They turned with 5.12 ppm before, and they turn with 5.12 ppm now. Their spots lie on the line from corner to corner, the diagonal. It is as long as the spectrum, and it says nothing new.

But if two protons are coupled, the second push can hand over a part of the signal from one to the other. This part turned with the frequency of one proton before and with the frequency of its partner now. It gets a spot away from the diagonal. And because the partner hands over, too, there is a second spot on the other side of the diagonal, with the numbers changed round.

::: figure fig:crs-square {fig=a2-10-spectrum-against-itself width=1}
Two signals make four spots, and the four spots make a square. Two corners lie on the diagonal and say nothing. The other two say: we are partners. Drawn for this page.
:::

::: definition def:crs-cosy (COSY map) {lean="none: a name for a measured picture, not a statement"}
A **COSY** map has the shift of protons on both axes. A spot away from the diagonal stands where one proton is read across and another one down, and it says that the two are coupled. Most spots of this kind join protons that are two or three bonds apart.
:::

The letters stand for *correlation spectroscopy*, and people say "cosy". A spot is written with both addresses, first across and then down: 5.22/5.91 is the spot under b and beside a.

Three things follow, and they save much time.

*You need one half only.* The other half is its mirror image. If a spot has no twin on the other side, be careful with it.

*A singlet has no partner.* Its place is on the diagonal, and it owns no spot elsewhere. For the board this is a clue, too. But a tall singlet can leave false marks beside the diagonal, and you will meet two of them on this page.

*Equal protons stay silent.* The three hydrogen atoms of a $\ce{CH3}$ have the same shift. Whatever one hands to another falls on the diagonal.

## Walk along a chain {#sec:crs-chain}

Between two hydrogen atoms on neighbouring carbon atoms there are three bonds. So a spot in COSY means nearly always: these two carbon atoms are joined. And because the second carbon atom may have a next neighbour, you can walk.

Here is the answer to the question from the first page. In butan-2-one a and b sit on neighbours, and they have a spot. From b to c the way is H to C, C to C, C to C, C to H, and that is four bonds. The C=O in the middle has no hydrogen atom, so nobody can hand anything over there. There is no spot b with c, and none for a and c, which are further apart still.

::: figure fig:crs-cosy-chain {fig=a2-10-cosy-of-a-chain width=1}
The computed COSY map of butan-2-one with its only walk, from the diagonal at a to the spot, and back to the diagonal at b. The signal c has a place on the diagonal and no spot. Computed from 2.45, 2.14 and 1.06 ppm.
:::

A walk goes like this. Start on the diagonal at a signal that you know. Go straight up or down until you meet a spot. From the spot go to the side until you meet the diagonal again. There sits the partner. If it has a second spot, walk on.

The carbon atom without hydrogen is a wall. COSY walks along a chain up to the wall, and it never sees what is behind it.

::: figure fig:crs-three-views {fig=a2-10-three-views-map width=1}
One fact in three views: two protons that talk to each other over three bonds, a spot in a map, and a joint between two carbon atoms on the board. In the middle the shifts of a and b of butan-2-one.
:::

## The measured map {#sec:crs-cosy-linalool}

Now the real thing. @fig:crs-cosy-linalool is the COSY map of linalool. It is not drawn from a list, because the record has no list of spots for this map. We took the raw file, divided by the noise, and drew lines of equal height, like the lines of a hill on a hiking map.

::: figure fig:crs-cosy-linalool {fig=a2-10-cosy-linalool width=1 interactive=walk-the-map}
The COSY map of linalool, with three walks. We kept only what stands on both sides of the diagonal. The crowd at the upper right is where the feet of the tall $\ce{CH3}$ signals cross. Measured: record 1138 of the BMRB, by M. Nesterova, L. Clos, C. Stancic, M. Anderson and J. Markley, 500 MHz, in CDCl₃; we drew the lines from the raw file. On the screen you choose a signal and see its partners.
:::

::: example ex:crs-chain (Two walks through linalool)
What do the spots of @fig:crs-cosy-linalool say about the cards?

*The walk from a.* It has two spots, 5.22/5.91 and 5.07/5.91. So a talks to b and to d. This fits the card $\ce{CH2=CH}$, and the combs of Chapter 8 said the same: a is split by 17.3 Hz and by 10.7 Hz, b has the first number and d the second. And a has no third spot. Keep this in mind.

*The walk from c.* There is a spot 2.03/5.12, so c talks to e. Then a spot 1.57/2.03, so e talks to h. After h the walk ends. Protons c, e and h sit on three carbon atoms in a row.

This gives a longer card. The one hydrogen atom of c sits on $\ce{CH=C}$, and e and h are the two $\ce{CH2}$:

$$ \ce{CH2-CH2-CH=C(CH3)2} $$

The clue strikes out every molecule in which the $\ce{CH2-CH2}$ does not hang on the CH of a double bond. Four cards have become three.

*What is left over.* There are two weak spots 1.69/5.12 and 1.61/5.12. They join c with f and g, the two $\ce{CH3}$ on the other side of the double bond. Count the bonds: H, C, C, C, H are four. Such weak spots are a hint and no more, as the end of this section shows. @sec:crs-four-bonds comes back to it.

*And i?* No walk leads to it. In the proton list i is a singlet, so the $\ce{CH3}$ at 1.28 sits on a carbon atom without hydrogen. The map has two marks beside i all the same, and we have to speak about them.
:::

Before you go on, look at the crowd at the upper right once more. Between 1.3 and 1.7 ppm stand three tall $\ce{CH3}$ signals, up to a hundred times as high as the spots that we want. They throw light around, like a street lamp in a photo of the stars. Where the light of two lamps crosses there is a spot, and it means nothing. Nobody can read a partner between f, g and h in this map.

Now be strict with our own picture. It shows marks that the walks leave out, and they have a twin on the other side, too.

| Mark | Place | Height |
| --- | --- | --- |
| i with g | 1.28/1.61 | 1488 |
| i with f | 1.28/1.69 | 1287 |
| f with e | 1.69/2.03 | 1430 |
| e with b | 2.03/5.20 | 547 |

The weak spot of c with f, which we counted as a thread over four bonds, has only 951. So three of these marks are higher than a spot that we used. In the finished molecule f and e are five bonds apart, and the other pairs are still further from each other. The marks may be places where the feet of tall lines cross. We have not proved that, and we do not use them. What tells you that i has no neighbour with hydrogen is its shape in the proton list, a singlet, and not an empty place in this map.

::: figure fig:crs-check-cosy {fig=a2-10-check-cosy width=1}
For the question below. A computed COSY map with three signals, and three ketones with the formula $\ce{C5H10O}$. The shifts are written for this page.
:::

::: check chk:crs-cosy
1. Which signals talk to each other, and which one has nobody?
2. Three suspects are on the list: pentan-2-one, pentan-3-one and 3-methylbutan-2-one. Which stay?
3. For each suspect that you strike out, name the clue.
4. The two $\ce{CH3}$ of the propan-2-yl group are coupled to nobody but the CH. Why do they show one spot and not two?
:::
