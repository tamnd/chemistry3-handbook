---
title: Two things at once
---

Water with much dissolved chlorine is pale green. It stands in a closed bottle in a laboratory, and nobody smells at it. If you count the molecules of chlorine in it, some are missing. More gas went in than there is now.

## Where the chlorine went {#sec:fro-where-it-went}

The missing part has met water:
$$ \ce{Cl2(aq) + H2O <=> H+(aq) + Cl-(aq) + HClO(aq)}. $$ {#eq:fro-chlorine-water}
On the right there are two species with chlorine. One is the chloride ion, which you know from salt. The other one is hypochlorous acid, a chlorine atom with an OH group. @fig:fro-three-views has the bottle, the particles and the equation side by side.

::: figure fig:fro-three-views {fig=i1-03-three-views-chlorine-water width=1}
Chlorine in water in three views. The particles are not to scale, and most of the water is left out. The arrow points both ways, because the reaction stops before the chlorine is used up.
:::

Now count electrons. In $\ce{Cl2}$ each atom has the oxidation number 0. In $\ce{Cl-}$ it is −1, so this atom took one electron. In $\ce{HClO}$ the pair between Cl and O belongs to oxygen, and chlorine has +1. This atom gave one. The two atoms were the same. They sat in one molecule. One went down and the other went up, as @fig:fro-up-and-down shows.

::: figure fig:fro-up-and-down {fig=i1-03-up-and-down-at-once width=0.9}
One molecule, two fates. The electron that one chlorine atom gives is the electron that the other one takes.
:::

In most redox reactions two elements share the work. One gives electrons and the other one takes them. Here a single element does both.

::: definition def:fro-disproportionation (Disproportionation) {lean="none: a definition, with nothing to prove"}
In a **disproportionation** one species of an element turns into two others. In one of them the element has a higher oxidation number than before, and in the other one a lower number.
:::

To test a reaction for it, do the bookkeeping. Write the oxidation number over the element on both sides, once for each product. @fig:fro-bookkeeping does it for the bottle of chlorine water. The electrons that go up and the electrons that come down must be the same number.

::: figure fig:fro-bookkeeping {fig=i1-03-bookkeeping-of-one-element width=0.95}
The books of chlorine, hydrogen and oxygen in @eq:fro-chlorine-water. Hydrogen and oxygen keep their numbers. Chlorine is in both columns.
:::

You have met this before without the word. In a glass of hydrogen peroxide one molecule takes electrons from the next one, and the two end as water and oxygen (@sec:ele-two-rungs). Oxygen has −1 in peroxide. It goes down to −2 and up to 0.

## How much of it? {#sec:fro-how-much}

"Some of it turns" is a poor answer. The table of Gibbs energies has a better one.

::: example ex:fro-chlorine-in-water (Chlorine in clean water)
The Gibbs energies of formation at 25 °C are, in kJ/mol: $\ce{Cl2(aq)}$ +6.94, $\ce{H2O}$ −237.129, $\ce{Cl-}$ −131.228, $\ce{HClO}$ −79.9, and zero for $\ce{H+}$ [@wagman1982]. So for @eq:fro-chlorine-water
<!-- chb:allow N007 the energies are printed in this block, from the table that it cites; the volume names no table of its own -->
$$ \Delta G^\circ = (\qty{-131.228}{} - \qty{79.9}{}) - (\qty{6.94}{} - \qty{237.129}{}) = \qty{+19.06}{kJ/mol}, $$
<!-- chb:allow N007 the energies are printed in this block, from the table that it cites; the volume names no table of its own -->
$$ K = \mathrm{e}^{-\qty{19060}{}/(\qty{8.314}{} \times \qty{298.15}{})} = \qty{4.6e-4}{}. $$
The constant is small, and still a part of the chlorine reacts, since at the start there is nothing on the right side. Let the water hold $c = \qty{0.09}{mol/L}$ before anything happens. This is about what it takes up from chlorine gas at normal pressure. If $x$ of it has turned, there are $x$ of each product:
$$ \frac{x^3}{c - x} = K. $$
Try values. With $x = 0.030$ the left side is $\qty{4.5e-4}{}$, and that is nearly right. So $x = \qty{0.030}{mol/L}$, and 33 percent of the chlorine has turned.
:::

One third. Was this your prediction? Many people expect all or nothing. A balance likes to stop in between.

Now add more and more water. The share grows, and it grows fast:

| Chlorine in the water, mol/L | Share that has turned |
| --: | --: |
| 0.09 | 33 % |
| 0.05 | 46 % |
| 0.01 | 86 % |
| 0.001 | 99.8 % |

::: figure fig:fro-share {fig=i1-03-share-that-turned width=0.9}
The share of dissolved chlorine that has turned into chloride and hypochlorous acid, in water with nothing else in it. Each step to the left on the axis has ten times less chlorine. Computed with $K = \qty{4.58e-4}{}$.
:::

Look at @fig:fro-share from the right to the left. Why does a weaker solution turn more? On the left side of the equation there is one dissolved particle, on the right there are three. When there is much room, the side with more particles wins (@sec:far-part-split). In tap water there is far less chlorine than 0.001 mol/L. So hardly a molecule of $\ce{Cl2}$ is left in it, and what the waterworks counts as "chlorine" is something else. We come back to this in @sec:the-map-tilts-with-ph.

::: remark rem:fro-both-ways (The arrow has two ends)
@eq:fro-chlorine-water also runs from right to left. Chloride and hypochlorous acid, together with $\ce{H+}$, are chlorine and water. This way round, two species of one element meet in the middle, and it has a long name too, comproportionation. In this chapter it is the more important direction. The warning on the bottle is about it.
:::

## An element on a staircase {#sec:fro-staircase}

Chlorine does not stop at +1. @fig:fro-staircase has the species that we need, each on the step of its oxidation number.

::: figure fig:fro-staircase {fig=i1-03-element-staircase width=1}
The staircase of chlorine in water. Each oxygen atom more takes one more pair of electrons from chlorine, and the number goes up by two. Where an acid and its ion are both known in water, both are on the step.
:::

| Number | In acid | In base | Name |
| --: | --- | --- | --- |
| −1 | $\ce{Cl-}$ | $\ce{Cl-}$ | chloride |
| 0 | $\ce{Cl2}$ | $\ce{Cl2}$ | chlorine |
| +1 | $\ce{HClO}$ | $\ce{ClO-}$ | hypochlorous acid, hypochlorite |
| +3 | $\ce{HClO2}$ | $\ce{ClO2-}$ | chlorous acid, chlorite |
| +5 | $\ce{ClO3-}$ | $\ce{ClO3-}$ | chlorate |
| +7 | $\ce{ClO4-}$ | $\ce{ClO4-}$ | perchlorate |

The staircase has a lowest and a highest step. A chloride ion has taken all the electrons that its shell can hold, so it can only go up. Perchlorate has given all seven outer electrons to oxygen in our books, so it can only go down. A disproportionation needs a step above and a step below. Neither end of the stairs has both.

A word about the upper steps. In this book the species from +3 to +7 are points on a map: a number, a shape, an energy. Some of them are dangerous to handle. The book gives no way that leads to them, and where a page is silent about it, the silence is on purpose.

::: check chk:two-things-at-once
Four reactions:

| | |
| --- | --- |
| A | $\ce{2 H2O2 -> 2 H2O + O2}$ |
| B | $\ce{Cl2 + 2 Br- -> 2 Cl- + Br2}$ |
| C | $\ce{CaCO3 + CO2 + H2O -> Ca^2+ + 2 HCO3-}$ |
| D | $\ce{2 Cu+ -> Cu + Cu^2+}$ |

1. In which of them does one element go up and down at once? Write the oxidation numbers.
2. A closed flask of chlorine water has 0.01 mol/L, and 86 percent has turned. In thought, take as much clean water again. Does the share go up or down?
3. Why can neither $\ce{Cl-}$ nor $\ce{ClO4-}$ disproportionate?
4. In A the oxygen of $\ce{H2O2}$ goes from −1 to −2 and to 0. How many electrons pass from one molecule to the other?
:::

Six species of one element, and any two of them can stand in one equation. Nobody wants to learn all of these by heart. In a book of 1938 a chemist put them on one line [@dutton2021].
