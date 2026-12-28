---
title: When a Glow Lies
---

Twice the quinine, twice the glow. This sounds so natural that nobody asks. In the drop of tonic water in a litre it is right. In pure tonic water it is wrong, and badly so: there the detector sees *less* after you have doubled the quinine.

## Why a little is easy {#sec:glw-little}

First the good news. Why should the glow grow with the concentration at all?

::: law law:glw-little (The glow of a little) {evidence=xp:glw-five-lines lean="none: a rule with limits; its mathematics is der:glw-from-share"}
When the absorbance is small, about 0.02 or less, the glow is proportional to the concentration:
$$ F = \qty{2.303}{}\,k\,\Phi\,P_0\,\varepsilon c l . $$ {#eq:glw-little}
Here $k$ is the share of the glow that reaches the detector.
:::

::: derivation der:glw-from-share (From the missing share to the glow) {lean="none: the first term of an exponential, used with numbers"}
1. The cup takes the share $1 - 10^{-A}$ of the light (@eq:glw-share).
2. Of the photons taken, the share $\Phi$ comes back as light, and the share $k$ of this reaches the detector. So
$$ F = k\,\Phi\,P_0\,\bigl(1 - 10^{-A}\bigr) . $$ {#eq:glw-full}
3. For a small $A$ we have $1 - 10^{-A} \approx 2.303\,A$, and $A = \varepsilon c l$ (@law:bee-beer-lambert).
:::

Look at $P_0$ in the formula. *A lamp of twice the strength gives twice the glow.* An absorbance does not do this, for it is a ratio. So more light always gives more glow to count. For a colour more light helps only until the lamp trembles more than the count (@fig:glw-noise-two-ways). But there is a price. The number on the display depends on this lamp, this cell and this detector. A glow has no scale of its own. Without standards of the same day it says nothing.

How long is "a little"? The straight line promises $2.303\,A$, and the cup gives $1 - 10^{-A}$. The next term of the series tells the difference. The glow falls short of the line by nearly
$$ \frac{\text{line} - \text{glow}}{\text{line}} \approx \frac{\qty{2.303}{}\,A}{2} = \qty{1.15}{}\,A . $$ {#eq:glw-short}

::: example ex:glw-falls-short (By how much does the line promise too much?)
By how much does the glow fall short at the absorbances 0.02, 0.05 and 0.1?

*Think.* We compute both sides and compare. Then we try the short formula.

*Work.* At 0.02 the cup takes $1 - 10^{-0.02} = 0.0450$, and the line says 0.0461. That is 2.3 % too much. At 0.05 it is 0.1087 against 0.1151, or 5.5 %. At 0.1 it is 0.2057 against 0.2303, or 10.7 %.

*Look back.* The short formula gives 2.3 %, 5.8 % and 11.5 %. It is good enough to decide where to stop. For an error of 5 % one stops at an absorbance of 0.045. For quinine in a cell of 1 cm this is 2.7 mg/L.
:::

## The dark end of the cup {#sec:glw-too-much}

@eq:glw-full never falls. It bends and becomes flat, when all light is taken. So why does the detector see less with more quinine? Because it does not look at the whole cup. It looks through a slit at the *middle* (@fig:glw-deep-cup).

::: figure fig:glw-deep-cup {fig=a3-05-deep-cup-dark-end width=1 interactive=load-the-cup}
The cup from above, with the lamp at the left. Each shade is computed. With 1 mg/L the light goes through nearly unharmed, and the whole way glows alike. With 65 mg/L the light is eaten near the first wall. The detector looks only at the field between the two lines. You can load the cup yourself.
:::

Each layer takes its share of what the layers before it have left. So the first layers glow most. When there is much quinine, they leave nothing for the middle. The cup shines more than ever, but in the wrong place.

::: example ex:glw-too-much (Pure tonic water in the cell)
A tonic water has 65 mg of quinine in a litre. It stands in a cell of 1 cm, and light of 347.5 nm goes in. How much light arrives at the middle?

*Think.* We need the concentration in mol/L, then the absorbance. One mole of quinine has 324.4 g. At this wavelength $\varepsilon$ is about 5,400 L/(mol cm) [@velapoldi1980].

*Work.* $c = 0.065/324.4 = 2.00 \times 10^{-4}$ mol/L. $A = 5{,}400 \times 2.00 \times 10^{-4} \times 1 = 1.08$. Behind the cell $10^{-1.08} = 0.083$ of the light is left. In the middle, after 0.5 cm, it is $10^{-0.54} = 0.29$.

*Look back.* 92 % of the light is gone before the far wall, and most of it before the middle. This number for $\varepsilon$ belongs to the strong acid of the laboratory. In the bottle the acid is weaker, so the true number is another one. The dark end is there all the same.
:::

@fig:glw-bends has the glow that three detectors would see. The line is the promise of @law:glw-little. The curve that becomes flat is the whole cup. The third one is the middle fifth. It has its top at an absorbance of 0.88, for quinine at 53 mg/L. *After that, more gives less.*

::: figure fig:glw-bends {fig=a3-05-glow-bends-down width=1}
The glow against the concentration of quinine, computed for a cell of 1 cm. The dashed line is what you would like. Two amounts can give the same glow.
:::

Here is the answer to our prediction. In the drop in a litre, the quinine is far to the left. Twice the quinine is twice the glow. In pure tonic water, 65 mg/L is already behind the top. Twice the quinine would make the glow in the middle 41 % *weaker*. And nothing on the display tells you. One reading can belong to two amounts, a small one and a large one.

::: definition def:glw-inner-filter (Inner filter effect) {lean="none: a definition, with nothing to prove"}
The **inner filter effect** is the loss of glow because the liquid itself takes light away. It takes the light of the lamp before it comes to the place where the detector looks, or it takes the glow on its way out.
:::

It need not be the quinine that does it. A yellow syrup in the same cup would do the same.

Stokes saw this in 1852, with his eyes. Near the end of the violet, where quinine takes little, the blue gleam went right across the tube. Far beyond the violet it was "confined to an excessively thin stratum of fluid adjacent to the surface by which the light entered" [@stokes1852, page 468]. Herschel's blue at the surface, and the blue edge of your bottle at the window, are nothing else. *The shimmer sits at the edge because the ultraviolet light does not come any further.*

## A partner that puts it out {#sec:glw-partner}

Stokes also added common salt to his solution, and the blue went away. With hydrochloric acid it was the same. The quinine had not come apart, for he could get it back, and it shone again [@stokes1852, pages 541 and 542]. What had the salt done? He thought of a new salt of quinine. Today we know that the partner needs no bond at all.

::: figure fig:glw-partner {fig=a3-05-partner-puts-it-out width=1}
Two molecules of quinine after they took a photon. The upper one meets nobody and gives its light. The lower one is hit by a chloride ion in time, and its energy goes away as heat. The ion goes on, unchanged, to the next one.
:::

The loan runs for about 19 nanoseconds. In this time a chloride ion of the salt may bump into the molecule. Then the energy goes off as heat, and no photon comes. How fast this goes was measured with flashes of a laser [@gutow2005].

::: definition def:glw-quenching (Quenching) {lean="none: a definition, with nothing to prove"}
**Quenching** is the loss of glow because another particle takes the energy from the excited molecule before it can shine. The substance that is measured is not used up.
:::

How much salt does it need? The glow that is left is $1/(1 + K\,[\mathrm{Cl^-}])$. From the measured speed of these bumps, $5.2 \times 10^{9}$ L/(mol s) [@gutow2005], and the lifetime we get $K = 5.2 \times 10^{9} \times 19.3 \times 10^{-9} = 100$ L/mol. So with 10 mmol/L of chloride half of the glow is left. With 100 mg of chloride in a litre, 2.8 mmol/L, it is still 78 %. A drinking water can have that much. Somebody who makes the standards with pure water and dilutes the sample with tap water loses a fifth, and does not notice.

## One question to the sample {#sec:glw-dilute}

A glow can lie in three ways. Something can eat the light. A partner can put the glow out. And light can come that is not from the substance, from the water or from dirt. *How can you tell, without knowing the truth?*

Ask the sample one question. **Dilute it to the half, and look if the glow is halved.**

::: figure fig:glw-three-ways {fig=a3-05-three-ways-to-lose-light width=1}
Three ways in which a glow lies, and what a dilution to the half does to each.
:::

If the glow is halved, you are on the line, and there is no sign of a partner. If it falls, but not as far as the half, something is wrong, and @fig:glw-three-ways tells you how to go on. If it even *rises*, something in the cup eats the light: too much of the substance, or of another one that absorbs. Dilute until halving halves.

For the partner there is a second question: the known addition. Add a known amount of quinine to the sample. If a partner is at work, the added quinine glows weaker as well, and by the same factor. So the standard addition of A1 puts it right (@law:cal-additions-meet-the-axis). It does not help against too much substance, because then the points do not lie on a line. And it does not help against light from elsewhere, for this adds to each point (@def:cal-matrix-effect).

Dirt that shines like the substance, at both wavelengths, is the worst case. No dilution shows it, since it is diluted too. Then you need another map place, or a method that first separates. This is Chapter 9.

::: check chk:glw-brighter
1. A sample gives a glow of 40. Somebody dilutes it to the half and reads 52 (@fig:glw-check-brighter). What has happened? What should he do next?
2. The glow goes from 40 to 26 when the sample is diluted to the half, and the absorbance is 0.01. What do you think of?
3. A red wine takes away light of 350 nm. Will it dim the glow of a little quinine in it? Which name has this?
:::

::: figure fig:glw-check-brighter {fig=a3-05-check-diluted-and-brighter width=0.9}
For the first question. A model. The two readings on the curve of the middle of the cup.
:::
