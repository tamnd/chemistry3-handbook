---
title: Neighbours, and a missing row
---

Each halogen makes pairs with itself. What happens if two different ones meet? And what is a gap in a table worth: a warning that something cannot exist, or an invitation?

## Two halogens in one molecule {#sec:hal-interhalogens}

::: definition def:hal-interhalogen (Interhalogen) {lean="none: a definition, with nothing to prove"}
An **interhalogen** is a compound of two different halogens and nothing else. Its molecules have the form $\ce{XY_n}$. The larger atom X is in the middle, and $n$ is 1, 3, 5 or 7.
:::

Why are there only odd numbers? Count the outer electrons. The atom in the middle brings 7, and each neighbour brings 7, so $\ce{XY_n}$ has $7 + 7n$. For an even number of electrons, $n$ must be odd. A molecule $\ce{ClF2}$ or $\ce{ClF4}$ would have one electron without a partner.

**These substances are dangerous, and this book stops at their shapes.** The shapes are worth it. They are the best test for the counting of P1.

::: example ex:hal-count-domains (Two shapes from a count)
Use the domains of @def:sha-domain. Count the electrons of the middle atom, add one for each single bond, and add one more for a negative charge.

*Chlorine trifluoride*, $\ce{ClF3}$: $7 + 3 = 10$, five pairs. Three are bonds, so two lone pairs are left. Five domains point to the corners of two pyramids on a common triangle. The lone pairs need the most room and take two places of the triangle. The three atoms that are left form a T.

*The ion* $\ce{ICl4-}$: $7 + 4 + 1 = 12$, six pairs. Four are bonds, two are lone pairs. They go to opposite sides, as far from each other as they can. The four chlorines lie in one plane, at the corners of a square.
:::

::: figure fig:hal-shapes {fig=i1-11-shapes-of-two-halogens width=1 interactive=halogen-shapes}
Four shapes from one rule: $\ce{ClF}$, $\ce{ClF3}$, $\ce{BrF5}$ and $\ce{IF7}$, with their lone pairs. On the site you turn them and take the lone pairs away.
:::

Look at the last molecule of @fig:hal-shapes. $\ce{IF7}$ has seven bonds and no lone pair. Five fluorines lie on a ring round the middle, 72° apart, one is above and one below. No other pair of halogens reaches seven [@wikipediaiodine2026]. It takes a large atom in the middle. And it takes fluorine around it, with atoms that are cheap to get and bonds that hold strongly. @exr:hal-seven-round-one shows why seven chlorines do not pay.

::: figure fig:hal-domains-in-a-row {fig=i1-11-domains-in-a-row width=1}
Five molecules, sorted by the number of pairs round the middle atom. Filled circles are bonds, open ones are lone pairs. The name of the shape comes from the filled ones only.
:::

@fig:hal-domains-in-a-row puts the counts side by side. The T is not a perfect one: in $\ce{ClF3}$ the angle is 87.5° and not 90°, because the two lone pairs push the arms (@sec:lone-pairs-take-room).

## Iodine in salt {#sec:hal-iodine-in-salt}

Iodine is the heaviest element that everybody needs. Your thyroid, a small gland in the neck, builds a hormone with four iodine atoms in each molecule. An adult needs 140 millionths of a gram a day [@nhsiodine2026]. If it is missing for a long time, the gland grows. The swelling is called a goitre. If it is missing before birth, the brain of the child is harmed.

Sea water and sea fish have iodine. Soil far from the sea may have little. Around the Great Lakes of America a hundred years ago, 26 to 70 percent of the children had a goitre that one could see. On 1 May 1924 the first salt with a trace of iodine stood in the shops of Michigan [@leung2012].

::: figure fig:hal-iodine-in-salt {fig=i1-11-iodine-in-salt width=0.95}
An invented label, and what one gram of this salt holds: 25 millionths of a gram of iodine, as part of an ion. The crystal beside it is drawn to the count: one iodine on about 87,000 pairs of sodium and chloride. Drawing it as an iodide ion in the place of a chloride is a simple choice, and shows the count and not the true place.
:::

Why salt? Everybody eats some of it, nobody eats much more of it on one day than on another, and it was cheap to add. In the salt of @fig:hal-iodine-in-salt the iodine is not the violet element. It is iodide or iodate, and you see and taste nothing of it. Nobody should change the amount or take iodine without a doctor. Too much also harms the gland [@nhsiodine2026].

## The missing row {#sec:hal-missing-row}

Now make a table of the ions that halogens form with three and with four oxygens. In the 1960s it looked like this:

| | three oxygens | four oxygens |
| --- | --- | --- |
| chlorine | chlorate, $\ce{ClO3-}$ | perchlorate, $\ce{ClO4-}$ |
| bromine | bromate, $\ce{BrO3-}$ | ? |
| iodine | iodate, $\ce{IO3-}$ | periodate, $\ce{IO4-}$ |

The place above it was filled, and so was the place below it. Bromine makes everything else that its neighbours make. All attempts to get perbromate had failed [@wikipediaperbromate2026]. Does it not exist, or had nobody found the way? In 1963 a journal for teachers printed a paper with the title "Non-existent compounds" [@dasent1963]. A list of this kind is a brave thing to write.

::: figure fig:hal-the-missing-row {fig=i1-11-the-missing-row width=0.9}
How hard is the step from three oxygens to four? The higher the potential, the higher the price. The place in the middle is the highest. Computed from [@wagman1982].
:::

::: example ex:hal-missing-potential (What the empty place would cost)
The tables of 1982 have Gibbs energies for all six ions, so we can compute what nobody could compute in 1960. The step is $\ce{XO4- + 2H+ + 2e- -> XO3- + H2O}$. For bromine
$$ E^\circ = \frac{\qty{118.1}{} - \qty{18.60}{} + \qty{237.13}{}}{2 \times \qty{96.485}{}} = \qty{1.744}{V}. $$
For chlorine the same sum gives 1.226 V, and for iodine 1.589 V. So perbromate is not impossible. It is the dearest of the three.
:::

In 1968 Evan Appelman reported perbromate [@appelman1968]. Its crystal was measured a year later: four oxygens round bromine, at the corners of a tetrahedron, as in perchlorate [@siegel1969].

::: figure fig:hal-hole-filled {fig=i1-11-hole-filled width=0.9}
The place is filled. The ion $\ce{BrO4-}$ between its two neighbours, with four equal oxygens each. Drawn, with one size for all oxygens.
:::

Five years later he wrote an account with the title "Nonexistent compounds. Two case histories" [@appelman1973]. What does this story teach? A gap in a row can mean two things. The substance may be too high in energy, as $\ce{NaCl2}$ is. Or the road to it has not been found. The sum tells you which of the two, if somebody has the numbers. An empty place in a table is no number.

::: figure fig:hal-check-t-shape {fig=i1-11-check-t-shape width=0.95}
For the check: three drawings of one molecule, $\ce{BrF3}$, with lone pairs.
:::

::: check chk:neighbours-and-a-missing-row
1. Count the domains of $\ce{BrF3}$. Which drawing of @fig:hal-check-t-shape has the lone pairs in the right places?
2. Why is there no molecule $\ce{BrF4}$, although there are $\ce{BrF3}$ and $\ce{BrF5}$? The ion $\ce{BrF4-}$ is known. What shape do you expect?
3. A label says "25 mg iodine in 1 kg of salt". How much is in 5 g? Compare it with the 140 millionths of a gram that an adult needs.
4. For $\ce{HFO3}$ there is an empty place as well. Is this a gap like the one of bromine? Look at what fluorine never does (@sec:hal-hf-harm).
:::

Four bulbs hung on the wall at the start. By now you know what makes their colours, why the palest one is the wildest, and what the green one has done for cities. The two labs of this chapter need no bulbs. They need a pencil.
