---
title: A Ring in a Gene
---

Two double bonds, parallel, about 3.4 Å apart and held in place. We said that a crystal does this. Something in your cells is built like such a crystal, but it is thin as a thread. In nearly each cell there are 46 pieces of it, and end to end they would be two metres long. *What does light do there?*

## Neighbours in a stack {#sec:rcl-neighbours}

In DNA the flat letters lie on each other like coins in a roll. Two of the four letters, T and C, have a double bond between the atoms C5 and C6 that behaves much like the one of an alkene. If two T are neighbours on one strand, their double bonds lie one above the other.

They do not lie well. The helix turns from letter to letter, so the double bonds are not parallel but twisted. And the thread swings all the time. For a short moment now and then two neighbours lie so that the ends fit.

::: figure fig:rcl-thymine {fig=p9-11-thymine-on-thymine width=1}
Two T that are neighbours, before and after. Left, their double bonds lie one above the other. Right, two new bonds tie them, C5 to C5 and C6 to C6, and there is a ring of four carbon atoms. R is the sugar with the rest of the strand.
:::

Now one of them takes a photon. This lifts an electron, and in the excited pair the signs agree at both ends (@sec:rcl-one-end-fails). The two T become one block. It is a *pyrimidine dimer* (@def:dmg-pyrimidine-dimer), and the reaction is a photocycloaddition.

How fast is it? One group sent a flash of 272 nm, far shorter than a picosecond, into short strands of T and looked at them with infrared light. The ring was complete about one picosecond after the flash [@schreier2007]. In a picosecond a letter hardly moves. So there is no time to look for a partner. Only those pairs react that lie right *at the moment when the photon comes*. The same authors take this as the reason why the reaction is rare.

## Count the fates {#sec:rcl-fates}

::: example ex:rcl-thousand-photons (A thousand photons in DNA)
*Question.* In a strand that has only T, five of a hundred absorbed photons make such a ring. In DNA from cells it is about one of a thousand [@wikipediapyrimidinedimer2026]. Of a thousand absorbed photons, how many do something else in each case?

*Plan.* The shares of all ways out add up to one.

*Work.* Only T: $1000 \times 0.05 = 50$ rings, and 950 other endings. DNA from cells: about 1 ring, and about 999 other endings.

*Result.* The quantum yield $\Phi$ of the ring is 0.05 in the strand of T and about 0.001 in DNA. Almost all of the rest becomes warmth within picoseconds.

*Check.* DNA has fewer places with two such neighbours than a strand of only T, and they are held more tightly. A smaller yield fits this. But the numbers belong to ultraviolet light of the main band, and for another wavelength they can be others.
:::

This is good news. The letters of life lose the energy of a photon as warmth. The ring is the rare accident.

What harm is in one ring? The text can no longer be read there. The machine that copies DNA takes one letter at a time, and here are two that cannot part.

::: figure fig:rcl-error-in-text {fig=p9-11-error-in-the-text width=1}
How a ring stops the copying. Above, a sound strand, and each letter gets its partner. Below, two T are tied, and the machine stands still in front of them.
:::

Volume B3 tells what the cell does then, and how a wrong letter can come into the text (@sec:dmg-two-become-one).

## Cut with blue {#sec:rcl-cut-with-blue}

Many bacteria, plants and animals have an enzyme that opens this ring again. It is called photolyase, and it needs light, violet or blue [@wikipediaphotolyase2026]. Is this not odd? Light has made the ring, and light with a *smaller* photon opens it.

::: example ex:rcl-repair (Two photons and two jobs)
*Question.* Compare a mole of photons of 260 nm, which can make the ring, with one of 380 nm, which helps to open it. How can the smaller one be enough?

*Plan.* Use @eq:mea-mole-of-photons. Then ask who takes the photon.

*Work.* $119\,627/260 = 460$ kJ/mol, and $119\,627/380 = 315$ kJ/mol. The letters of DNA do not take light of 380 nm, or hardly any. The enzyme holds a dye that does. The photon lifts an electron of the *dye*, and the dye hands this electron to the ring.

*Result.* The photon does not break the two bonds. It pays for lending one electron. With this electron in it the ring opens on its own, and then the electron goes back to the dye.

*Check.* At the end no electron is missing and none is left over. The dye is as before and can take the next photon. The enzyme is a catalyst that needs a photon for each turn.
:::

::: figure fig:rcl-cut {fig=p9-11-cut-with-blue width=1}
One electron, there and back. The dye takes a blue photon and lends an electron to the ring. The two bonds open one after the other. The electron goes home.
:::

Why does one electron open a ring? It must go into an empty orbital, and the lowest empty orbital near the ring of four keeps its bonds apart. A bond with one such guest is weaker. First one bond opens and then the other, both within 90 ps in the enzyme that one group followed. The whole round took 700 ps [@liu2011].

So the two reactions are not a reaction and its way back on one road. *Make:* two neighbours, one photon, both bonds at once, as the signs allow. *Mend:* one dye, one photon, one electron, one bond after the other. The start and the end are the same two states, and the roads are different.

You do not have this enzyme. Mammals with a placenta have lost it on their long way, and they cut out such places and fill them in again [@wikipediaphotolyase2026] (@sec:dmg-mended-by-light).

::: check chk:rcl-make-or-mend
::: figure fig:rcl-check-make {fig=p9-11-check-make-or-mend width=1}
A table with two columns, one for making the ring and one for mending. The five lines at the side are to be put into the right column.
:::

1. Put the five lines of @fig:rcl-check-make into the right columns.
2. Two T are neighbours in DNA, but at the moment of the photon they lie crosswise. What happens most probably?
3. Why does a ring in a strand of DNA not open again when the cell is warm, at 37 °C?
4. "Blue light has less energy than ultraviolet light. So it can only mend and never harm." What is wrong here?
:::

*A look back.* The stack of letters holds double bonds side by side, and now and then a photon ties two of them. Another photon, a dye and one lent electron open the ring again. The next ring is a ring that light *opens*, and this time the body needs it.
