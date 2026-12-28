---
title: When Two Dances Meet
---

Two radio stations on nearly the same frequency disturb each other. Two dances with nearly the same energy do the same. They mix, and after this neither of the two stands where it stood before.

## Two levels that push each other {#sec:nmd-two-that-push}

In F1 you had two states, each with its own level, and a coupling between them (@eq:eig-levels). The result is short enough to know by heart, and it is good for dances as well.

::: law law:nmd-two-that-meet (Two that meet) {evidence=lab:nmd-foretell-light-water lean="none: recalled from F1, the eigenvalues of a matrix of two rows"}
Two levels stand at the distance $\Delta$, and the coupling between them is $w$. Then the levels that you find stand at the distance
$$ d = \sqrt{\Delta^2 + 4w^2}, $$ {#eq:nmd-push}
and their middle has not moved.

*Limits:* there are only these two. A third level near them pushes, too.

*Evidence:* the two lines of water become the two lines of half heavy water when $\Delta$ is made large (@sec:nmd-hod).
:::

::: figure fig:nmd-push {fig=p5-06-two-levels-that-push width=1}
Two levels come close to each other. Without a coupling they would cross (dashed). With a coupling they push each other away, and the smallest distance is $2w$. The coupling of this drawing is that of @ex:nmd-one-line-too-many.
:::

Look at two ends of this formula. When $\Delta$ is zero, the distance is $2w$, and each of the two dances is half of the one and half of the other. When $\Delta$ is much larger than $w$, the levels hardly move, and each dance keeps its own form. So the important question is always the same: *is the coupling larger or smaller than the distance?*

The two sides of water are the first case. The two bonds have the same tone, $\Delta$ is zero, and $2w$ is 99 cm⁻¹. Half heavy water is the second case. The coupling is about as large as before, but $\Delta$ is 1000 cm⁻¹. The formula says $\sqrt{1000^2 + 99^2} = 1005$, so both lines move by less than three units.

## One line too many {#sec:nmd-fermi}

Carbon dioxide has *one* dance in which both bonds get longer together. We have put it at 1337 cm⁻¹. It is dark in infrared light, but there is another kind of light that shows it (Chapter 7). And there one sees *two* strong lines, at 1285 and at 1388 cm⁻¹ [@nistco2vib2026]. No line stands at 1337.

Has somebody counted wrong? No. Look at the bend. One step of it takes 667.4 cm⁻¹. *Two* steps take 1334.8. By pure chance this is almost the same energy as one step of the stretching. So two states stand at nearly one level: one step of the stretching, and two steps of the bend. They push each other.

::: figure fig:nmd-fermi {fig=p5-06-fermi-pair-of-co2 width=1}
Left: what you expect, a single line. Right: the two lines that were measured [@nistco2vib2026]. The grey line is their middle, and the dashed line is twice the bend.
:::

::: definition def:nmd-fermi-pair (Fermi resonance) {lean="none: a definition"}
A **Fermi resonance** is the coupling of a single step of one dance with a state in which another dance has made two steps, or two others have made one step each, at nearly the same energy. The two lines that come out are called a *Fermi pair*.
:::

Enrico Fermi found this explanation in 1931 for just this gas [@fermi1931] [@wikipediafermiresonance2026]. For the coupling, springs that pull in proportion are not enough. They keep each dance to itself for ever. But when a molecule of carbon dioxide bends far, its bonds feel it, and this small part of the forces joins the two states.

::: example ex:nmd-one-line-too-many (How strong is the push?)
The lines stand at 1285.40 and 1388.15 cm⁻¹. What can you learn from these two numbers?

A guess first. Where must the middle of the two be, if the story is true?

The sum. The middle is $(1285.40 + 1388.15)/2 = 1336.8$. One of the two states without a coupling is known: twice the bend, 1334.8. The other one, the stretching, must stand near it, or the two would not mix. The distance of the lines is 102.75, and $\Delta$ is small. So $w \approx 102.75/2 = 51$ cm⁻¹.

*Look back.* Is the story more than a story? Here is a test. Exchange the carbon atom for carbon-13. In the stretching in step the carbon does not move, so this level stays. The bend moves the carbon most of all, and it falls to 648.91 [@shimanouchi1972]. Twice the bend falls by 36.9. The middle of the pair must fall by half of this, 18.5 cm⁻¹. The measured pair is at 1266.03 and 1369.90 [@shimanouchi1972]. Its middle is 1318.0. It has fallen by 18.8.
:::

This is why we took 1337 for the stretching in @ex:nmd-carbon-dioxide. It was a good choice, but not a perfect one. We do not know exactly where the stretching would stand if nobody pushed it.

How do you find a pair in an unknown spectrum? Look for two lines where you expect one. Then look for a line lower down that stands at half of their middle. And ask F7 if the two states may mix at all: only states of the same row of the table do (@prop:see-same-row-may-mix).

## An umbrella that turns inside out {#sec:nmd-umbrella}

Ammonia has the form of a flat umbrella, with the nitrogen atom on the top. In one of its six dances the umbrella opens and closes. If it opens too far, it turns inside out. The gas is poisonous and burns the eyes and the lungs [@njammonia2016], and here it is only a row of numbers.

There are two equal places for the nitrogen atom, one on each side of the three H atoms. Between them is a hill. The particle can go through the hill, as you know from Q1. So we have two equal states, "up" and "down", with $\Delta$ = 0, and a small coupling through the hill. @law:nmd-two-that-meet says what must happen: each level becomes a pair, and its distance is $2w$.

::: figure fig:nmd-umbrella {fig=p5-06-umbrella-of-ammonia width=1}
The valley of the umbrella with its hill in the middle, drawn by hand and not to scale. The four levels are measured, and their distances are written beside them [@nistvibtables2026] [@wikipediaammonia2026]. The arrows are the two lines in infrared light.
:::

In the lowest state the pair is only 0.79 cm⁻¹ wide. One step higher it is 36 cm⁻¹ wide, since there the hill is thinner. Light takes the molecule from the lower half of one pair to the upper half of the other, or from the upper half to the lower one. So there are two lines:
$$ \qty{968.3}{} - 0 = \qty{968.3}{}, \qquad \qty{932.5}{} - \qty{0.8}{} = \qty{931.7}{}\ \text{cm}^{-1}. $$

A dance that should give one line gives two. You see both without any calculation. They are the two broad, deep places in a forest of thin lines (@fig:nmd-needles). With less gas in the way of the light they would be two sharp needles, and we call them so.

::: figure fig:nmd-needles {fig=p5-06-ammonia-has-two-needles width=1}
The band of the umbrella in the gas ammonia. Read by us from the printed curve of a report of 1960 [@plyler1960], so the places are good to about 2 cm⁻¹. The two needles stand near 931 and 965 cm⁻¹. So much light was taken there that the curve is flat at its lowest place.
:::

The needles stand a little to the right of the two numbers that we have just computed, the upper one by 3 cm⁻¹. Each needle is a crowd of lines from molecules that turn at different speeds. The number 968.3 is for a molecule that does not turn. It is the edge of the crowd, and not its top.

So "one line too many" can have two reasons, a pair of different dances or a pair of equal places. In both cases two levels have met.

::: figure fig:nmd-check-too-many {fig=p5-06-check-too-many-lines width=1}
For the check: an invented gas with four dances, and five lines.
:::

::: check chk:nmd-too-many (Check yourself)
1. The gas in @fig:nmd-check-too-many has four dances. Which two lines belong together, and which other line tells you so?
2. Two levels stand 30 cm⁻¹ apart without a coupling, and the coupling is 20 cm⁻¹. How far apart do you find them?
3. In a molecule the pair of the umbrella is 0.001 cm⁻¹ wide and not 0.79. Is its hill higher or lower than the one of ammonia?
:::
