---
title: "When One Step Is Missing"
---

## The level before the step {#sec:ure-level-rises}

A path is a row of enzymes. Now one of them works slowly, or it is missing from birth. What happens to the molecules in the row?

Think of a road with a narrow place. Cars gather *before* it. After it there are few. In a path the crowd is not a harm by itself. It does something useful: the more molecules there are before an enzyme, the faster it works, until all its places are taken (@eq:mmk-law).

::: figure fig:ure-closed-step {fig=b2-09-closed-step width=1}
Four levels in a row, invented for this page. On the left all enzymes work well. On the right the third one has a fifth of its strength. The flow through the row is the same in both pictures.
:::

Let us compute how far the level goes.

::: derivation der:ure-level (The level before a slow step) {lean="none: algebra with the rate law of an enzyme"}
Molecules arrive at an enzyme with the flow $J$. The enzyme works with the rate $v = fV_\mathrm{max}[\mathrm{S}]/(K_\mathrm{m} + [\mathrm{S}])$. Here $f$ is the share of its strength that is left: 1 for a healthy enzyme, 0 for a missing one.

The level stands still when as many go as come: $v = J$. Then

$$ fV_\mathrm{max}[\mathrm{S}] = J\,(K_\mathrm{m} + [\mathrm{S}]) . $$

Bring $[\mathrm{S}]$ to one side:

$$ [\mathrm{S}] = \frac{J\,K_\mathrm{m}}{f\,V_\mathrm{max} - J} . $$ {#eq:ure-level}

This has a meaning only for $fV_\mathrm{max} > J$. For a smaller $f$ there is no level at which the flow comes through. The level rises, hour after hour, until something else gives way.
:::

Put numbers in. Let the flow be a tenth of $V_\mathrm{max}$.

| Strength that is left, $f$ | 1 | 0.5 | 0.2 | 0.12 | 0.11 | 0.10 or less |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| level before the step, in $K_\mathrm{m}$ | 0.11 | 0.25 | 1.0 | 5.0 | 10 | no end |

Read the table from left to right. Half of the enzyme is gone, and the level only doubles. Nobody would see it. At a fifth it is nine times as high, and the flow is still the same. Then it runs away within a few percent.

This is one reason why many inherited faults do not show in the parents. We have two copies of most genes. A parent with one good copy has about half of the enzyme, and half is enough. A child with two faulty copies may have hardly any.

And *after* the step? While the flow comes through, the levels there stay as they were. When the step is closed, nothing arrives, and they fall.

::: figure fig:ure-check-which-rises {fig=b2-09-check-which-rises width=1}
For the question below. The levels of three molecules in the urea cycle, invented. The dashed line is the healthy level.
:::

::: check chk:ure-rises
@fig:ure-check-which-rises shows levels of a cycle with one missing enzyme.

1. Which molecule is high, and which ones are low?
2. Which step is missing: citrulline to argininosuccinate, argininosuccinate to arginine, or arginine to ornithine?
3. In a circle the molecule after the step is also the one before it, some steps later. Why does ammonia rise too?
4. Would the picture be different if the enzyme had half of its strength?
:::

## Not one level, but a row of levels {#sec:ure-row}

For the urea cycle this rule is a tool. If the step from citrulline is missing, citrulline is high in the blood [@wikipediacitrullinemia2026]. If the next one is missing, it is argininosuccinate. Each closed door has its own crowd before it. And behind all of them stands ammonium, because all doors are on its way out.

The same rule holds in other paths of amino acids. Phenylalanine becomes tyrosine by one enzyme. If it is missing, phenylalanine rises [@wikipediaphenylketonuria2026]. This was the first fault for which many newborn children were tested, in the 1960s [@wikipedianewbornscreening2026].

## A drop of blood on paper {#sec:ure-drop}

A newborn child with such a fault often looks healthy at first, and the test can find the fault before the illness shows [@medlineplusnewborn2026]. You can see why there is time: the level before the closed step has to rise first.

So in many countries a nurse takes a few drops of blood from the heel of each newborn child, on a card of filter paper. The card dries and goes to a laboratory. There an instrument weighs the molecules, and one drop tells the levels of many amino acids at once [@wikipedianewbornscreening2026].

::: figure fig:ure-drop-of-blood-on-paper {fig=b2-09-drop-of-blood-on-paper width=1}
A card to look at. A few dried drops tell the levels of many small molecules, and each level points to a step. The numbers and the names on such a card belong to one child and are secret.
:::

The test has a limit that you now can explain. It finds faults of the later steps, because there an amino acid gathers that is easy to see. If one of the first two steps is missing, no special amino acid stands before it, only ammonium and glutamine. These faults are not found reliably on the card [@wikipedianewbornscreening2026].

> **This page is chemistry and not medicine.** A test of a newborn child belongs to the doctors and nurses who do it. It is no diagnosis: it shows which children need more tests [@medlineplusnewborn2026]. Faults of the urea cycle are rare, about one in 30,000 newborn children, and doctors find and treat them [@medlineplusureacycle2026]. If you worry about a child, ask a doctor at once. No reader changes food or medicine because of this page.

::: figure fig:ure-map-nitrogen {fig=b2-09-map-nitrogen width=1}
The map of this volume with the streets of this chapter. Nitrogen goes one way to urea, and the carbon parts of the amino acids go to pyruvate and to the acetyl group. Some enter the citric acid cycle directly, and the map leaves these ways out.
:::
