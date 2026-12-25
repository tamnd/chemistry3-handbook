---
title: The Dial Runs Back
---

Back to the glass on the window sill. The number falls from 112 to 53, and nobody touches it. You have all the pieces now. The ring can open. When it closes again, something may be different from before. What could it be?

## Two ways to close {#sec:sug-two-ways}

Think of the moment when the chain is open. Carbon 1 is a flat place with a face on each side. The oxygen atom of carbon 5 can come to it from the one face or from the other. If it comes from the one, the new $\ce{OH}$ ends below the ring. If it comes from the other, the $\ce{OH}$ ends above. Nothing else in the molecule is touched.

::: figure fig:sug-two-sides {fig=o2-13-two-sides-of-c1 width=1}
Two rings, one difference. In α-glucose the $\ce{OH}$ of carbon 1 is on the lower side, and in β-glucose on the upper side. At carbon atoms 2, 3, 4 and 5 the two are the same.
:::

::: definition def:sug-anomers (Anomers) {lean="none: a definition in words"}
**Anomers** are two forms of a sugar ring that differ only at the carbon atom which was C=O in the open chain. This carbon atom is called the *anomeric* carbon atom. For a D sugar in the usual flat drawing, *α* has its $\ce{OH}$ down and *β* has it up.
:::

The two letters have been used in this volume before. In Chapter 6 the α carbon was the neighbour of a C=O, and in Chapter 9 α and β were two energies. A sugar has nothing to do with either. Here the letters say down and up, and no more.

Anomers are diastereomers and not mirror images. So they may differ in everything, and they do. Both can be had as crystals. A fresh solution of α turns light by +112.2, and a fresh solution of β by +18.7 [@isbell1937]. These are specific rotations, at 20 °C and with yellow light of sodium, as always in this chapter.

## Two starts, one end {#sec:sug-one-end}

Now you can plan the experiment that solves the riddle. Take two glasses. Put α crystals in the first and β crystals in the second. Read both for a few hours.

::: figure fig:sug-dial {fig=o2-13-dial-of-the-day width=1}
The specific rotation of two solutions of glucose at 20 °C, against time. The points were measured by Isbell and Pigman in 1937, and the curves are the ones that they fitted. One falls, one climbs, and they meet.
:::

They meet. One dial runs down from 112 and the other runs up from 19, and both stop at 52.7. After five hours nobody can tell which glass was which.

::: definition def:sug-mutarotation (Mutarotation) {lean="none: a definition in words"}
**Mutarotation** is the change of the turn of light in a fresh solution of a sugar, while its anomers change into each other until their shares are constant.
:::

Think about what the same end from two sides tells you. If the first glass had only *lost* something, sugar that decays for example, the second one would not climb to the same place. Two starts and one end is the mark of an equilibrium. It is a good habit, in the lab and outside of it, to come to a result from both sides.

How does a molecule get from α to β? Three steps, and you know each of them.

::: figure fig:sug-frames {fig=o2-13-mutarotation-frames width=1}
Open, turn, close. In the middle frame the piece with carbon 1 turns about the bond to carbon 2. After this the other face of the C=O looks at the oxygen atom. The grey protons come from water and go back to it.
:::

In the first step the ring opens. That is move L, for the bond between carbon 1 and the oxygen atom of the ring breaks and its pair goes to the oxygen atom. In the second step nothing breaks. A single bond turns, as single bonds do all the time. In the third step the oxygen atom comes back, move A, now to the other face. The door has been open for a moment, and somebody has gone out by the left and come in by the right.

Is this a slow thing? For a molecule it is. Half of the way to the end takes 48 minutes at 20 °C. In ice water, at 0.2 °C, it takes nearly seven hours. Acid makes it faster, and base much faster, for both help the protons to travel [@hudson1907]. Isbell and Pigman found that even a tube of brass speeds the dial up, because traces of metal go into the water. If you ever measure this, use a tube of glass.

## How much of each? {#sec:sug-how-much}

The end is at 52.7. That is a mixture of the two, for it lies between them. How much is there of each? You do not need any new idea for it, only a line.

::: derivation der:sug-share-from-rotation (From the turn to the shares) {lean="none: a linear equation with one unknown"}
Let $x$ be the share of α by mass. Then the share of β is $1 - x$, if there is nothing else in the glass. Each form turns the light as if the other were not there, so the turns add:
$$ [\alpha] = x\,[\alpha]_\alpha + (1 - x)\,[\alpha]_\beta. $$ {#eq:sug-turn}
Collect $x$ and solve for it:
$$ x = \frac{[\alpha] - [\alpha]_\beta}{[\alpha]_\alpha - [\alpha]_\beta}. $$ {#eq:sug-share}

*Three checks.* If the solution turns like pure α, you get $x = 1$. If it turns like pure β, you get 0. In the middle between the two you get one half.

*Limits.* Only two forms may count. The open chain and the rings of five must be so rare that they do not matter. For glucose this is true to better than one percent. For fructose it is not.
:::

::: figure fig:sug-rotation-to-share {fig=o2-13-rotation-to-share width=1}
A ruler from β to α. The left end is pure β at +18.7, and the right end is pure α at +112.2. The end of the dial is at +52.7. How far along the ruler is it?
:::

::: example ex:sug-two-shares
**The shares of glucose.** *Fresh α turns by +112.2, fresh β by +18.7, and both end at +52.7. What is in the glass at the end?*

*Solution.* With @eq:sug-share,
$$ x = \frac{\qty{52.7}{} - \qty{18.7}{}}{\qty{112.2}{} - \qty{18.7}{}} = \frac{\qty{34.0}{}}{\qty{93.5}{}} = \qty{0.364}{}. $$
So 36.4 % is α and 63.6 % is β. Neither one half nor all: β leads, with nearly two thirds.

*Check.* Isbell and Pigman had a second way. Bromine in water attacks β much faster than α, so they could count the two by their speed. They found 37.4 % of α, in the cold at 0 °C [@isbell1937]. Two methods that have nothing in common agree to one percent.
:::

In another table of the same paper you find 36.2 % and 63.8 %. Is one of them wrong? No. The ruler is 93.5 long, so an error of a tenth in the turn moves the share by 0.1 %. Two careful readings differ by that much. Say "36 and 64", and you are on the safe side.

What was your guess at the beginning of the chapter? Most people expect half and half, because there are two forms. But a share is not a matter of how many forms there are. It is a matter of energy.

::: example ex:sug-small-energy
**How much lower is β?** *Turn the two shares into an energy at 20 °C.*

*Solution.* The constant for α going to β is
<!-- chb:allow N007 the constant is the measured ratio of the shares, not a value from a table of the volume -->
$$ K = \frac{\qty{63.6}{}}{\qty{36.4}{}} = \qty{1.75}{}, $$
and
<!-- chb:allow N007 the constant is the measured ratio of the shares, not a value from a table of the volume -->
$$ \Delta G^\circ = -RT \ln K = -\qty{2.437}{} \times \qty{0.560}{} = \qty{-1.36}{kJ/mol}. $$

*Check.* The sum in the other direction must give the shares back: $e^{1.36/2.437} = 1.75$. The energy is less than a tenth of what one hydrogen bond in water is worth, and still the dial moves by sixty degrees. Shares are a sharp instrument for small energies.
:::

::: figure fig:sug-turning {fig=o2-13-turning-of-glucose width=1 interactive=turning-of-glucose}
Choose how much α you put into the glass, and slide the time. The dial and the two shares run together. Is there a mixture for which the dial does not move at all?
:::

## The dial stands still, and the molecules do not {#sec:sug-still}

In the evening the dial has stopped. Have the molecules stopped as well? Let us count. The dial nears its end with the constant 0.0146 per minute. This is the sum of two constants, one for α to β and one for the way back, as for every reaction that goes both ways. Their ratio is 1.75. So
$$ k_{\alpha\to\beta} = \qty{0.636}{} \times \qty{0.0146}{} = \qty{0.0093}{min^{-1}}, \qquad k_{\beta\to\alpha} = \qty{0.364}{} \times \qty{0.0146}{} = \qty{0.0053}{min^{-1}}. $$
An α molecule stays α for 108 minutes on average, and a β molecule stays β for 189. In the evening, at midnight and next week they go on like this. There are just as many that go as come.

You can see it with a trick. An enzyme from a mould, glucose oxidase, takes only the β form. It has no use for α. If the forms were fixed, it would leave 36 % of the glucose behind. It leaves none [@wikipediaglucoseoxidase2026]. Whenever β is taken away, some α opens and closes again as β, until all is gone.

## Fructose has four rings {#sec:sug-fructose}

Glucose is a tidy case with two forms. Fructose, the sugar of many fruits, is not so tidy. Its C=O sits at carbon 2. The $\ce{OH}$ of carbon 6 can close a ring of six, and the $\ce{OH}$ of carbon 5 a ring of five. Each can close in two ways. So there are four rings, and the open chain besides.

::: figure fig:sug-fructose {fig=o2-13-fructose-has-four width=1}
What fructose is in heavy water at 20 °C, in percent. The open chain is 50 times as frequent as that of glucose, and still it is only one molecule in 200.
:::

In heavy water at 20 °C the β ring of six has 68.2 %, the β ring of five 22.4 %, the α ring of five 6.2 %, the α ring of six 2.7 %, and the open chain 0.5 % [@barclay2012]. We read only the abstract of this paper. When you see fructose in a drawing of table sugar, it is a ring of five. In a glass of water most of it is a ring of six. A drawing in a book is one form, and the substance in the bottle is a crowd that changes places (@law:trn-one-population).

::: check chk:sug-share-of-another
@fig:sug-check-share has the ruler for mannose. Fresh α turns by +29.3, fresh β by −17.0, and the end is at +14.2 [@isbell1937].

1. Is the end nearer to α or to β?
2. What is the share of α?
3. Does fresh β turn to the right or to the left? What will a dial do that starts there?
4. At which moment does the solution of β mannose not turn the light at all? Is there any sugar in the glass then?
5. Why does it not matter for the end which crystals you had?
:::

::: figure fig:sug-check-share {fig=o2-13-check-share-of-another width=1}
The ruler for mannose, from −17.0 to +29.3, with a mark at the end of the dial.
:::
