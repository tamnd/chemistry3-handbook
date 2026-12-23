---
title: Equal volumes, equal numbers
---

The scale gave one fact. The second one comes from a measuring glass, and it was found with gases. Chemists shut gases in glass tubes and read their volumes in litres, always at the same temperature and the same pressure. Two results are enough for us. @fig:kar-litres-of-gay-lussac has both.

::: figure fig:kar-litres-of-gay-lussac {fig=s15-04-litres-of-gay-lussac width=1}
Two results with gases, each at one temperature and one pressure. First row: hydrogen and chlorine give hydrogen chloride. Second row: hydrogen and oxygen give steam. This picture is wrong about the cubes: a gas has no shape of its own.
:::

- One litre of hydrogen and one litre of chlorine give two litres of hydrogen chloride [@avogadro1811].
- Two litres of hydrogen and one litre of oxygen give two litres of steam [@gaylussac1809; @avogadro1811].

We do not say how such gases are brought together, because this can end in an explosion. Nobody mixes hydrogen with another gas at home. The numbers are enough here.

Look at the ratios: 1 to 1 to 2, and 2 to 1 to 2. In grams they were 7.9 to 1 and such. In litres they are whole numbers. Whole numbers come from things that somebody can count.

## Avogadro's idea {#sec:kar-avogadro}

In 1811 Amedeo Avogadro said what is counted.

::: law law:kar-avogadro (Equal volumes, equal numbers) {lean="none: a fact of experience, true to about one percent for the gases of the air"}
Equal volumes of gases at the same temperature and the same pressure have equal numbers of molecules.
:::

This is the answer to the question about the two bottles. Both have the same number. It is not easy to believe. A molecule of carbon dioxide is larger and has 22 times the mass. But in a gas the molecules are far from each other, and nearly all of the room is empty. The bottle does not feel the size of what flies in it. Chapter 2 of volume P1 has the numbers for this.

::: figure fig:kar-equal-bottles {fig=s15-04-equal-bottles width=0.95}
Two equal bottles at the same temperature and pressure. The numbers agree, and the masses do not. This picture is wrong about the molecules: there are far more of them, and each is far smaller.
:::

Take the law and look at the litres again. "Two litres" now means "twice as many molecules".

## Two steps to H₂O {#sec:kar-two-steps}

::: example ex:kar-two-halves (From litres to the formula of water)
**Step 1: hydrogen chloride.** Say that one litre of hydrogen has 6 molecules in the picture. Then two litres of hydrogen chloride have 12. Each of these 12 needs some hydrogen in it. There were 6 molecules of hydrogen, and 12 pieces came out of them. So each molecule of hydrogen went into *two* halves.

**Step 2: steam.** Two litres of hydrogen have 12 molecules, and two litres of steam have 12 as well. So each molecule of steam has one whole molecule of hydrogen in it, and this is *two* halves.

**The oxygen.** One litre of oxygen has 6 molecules, and they went into 12 molecules of steam. So each molecule of steam has one half of a molecule of oxygen.

**The formula.** Take one half as one atom. Then steam has two atoms of hydrogen and one of oxygen: H₂O. The two gases are H₂ and O₂.

**Check.** The atoms of 12 H₂ and 6 O₂ are 24 H and 12 O. In 12 H₂O there are 24 H and 12 O. Nothing is lost.
:::

@fig:kar-share-by-volume draws the two steps, and @fig:kar-hydrogen-comes-in-pairs shows the halves for one molecule of each gas.

::: figure fig:kar-share-by-volume {fig=s15-04-share-by-volume width=1}
The litres of @fig:kar-litres-of-gay-lussac, with six molecules in each litre. Count the balls of each colour on both sides.
:::

::: figure fig:kar-hydrogen-comes-in-pairs {fig=s15-04-hydrogen-comes-in-pairs width=1}
Left: one molecule of hydrogen goes into two molecules of hydrogen chloride. Right: one molecule of oxygen goes into two molecules of steam.
:::

Why do you need both steps? Try the steam without the first step. Somebody could say: hydrogen is made of single atoms H, and oxygen of molecules O₂. Then 12 H and 6 O₂ give 12 HO, and this is two litres as well. The litres of steam agree with the wrong card. The litres of hydrogen chloride do not. A single atom of hydrogen cannot go into two molecules.

One doubt stays. A half could be more than one atom, because the volumes say only that a molecule has two equal halves. @sec:the-smallest-share takes this doubt away.

## How many times as heavy? {#sec:kar-against-hydrogen}

Avogadro's idea does a second job, and it is a job for each day in the laboratory. If two equal bottles have the same number of molecules, the scale compares single molecules. Put another gas beside the hydrogen, as in @fig:kar-swap-the-gas, and see.

::: figure fig:kar-swap-the-gas {fig=s15-04-swap-the-gas width=1 interactive=swap-the-gas}
Bottles of one litre at 25 °C and 1 bar. The first one always has hydrogen. The scale shows the mass of the gas, without the bottle. The last line says how many times a gas is as heavy as the hydrogen. The masses are from a table of measured gases [@webbook2026].
:::

::: definition def:kar-relative-gas-density (Relative gas density) {lean="none: a definition, with nothing to prove"}
The **relative gas density** $d$ says how many times a gas is as heavy as the same volume of another gas, at the same temperature and pressure. The other gas is hydrogen or air, and you must say which.
:::

One molecule of a gas is $d$ times as heavy as one molecule of hydrogen. So one mole of it is $d$ times as heavy as one mole of hydrogen, and that is 2.016 g.

$$ M = \qty{2.016}{g/mol} \times d \quad\text{(against } \mathrm{H_2}\text{)} $$ {#eq:kar-against-hydrogen}

With air the sum is the same, and the number in front is the mean molar mass of air, 28.97 g/mol [@williams2024]. @fig:kar-against-hydrogen has $d$ for eight gases.

::: figure fig:kar-against-hydrogen {fig=s15-04-against-hydrogen width=1}
Eight gases against hydrogen, at 25 °C and 1 bar. Computed from the measured densities [@webbook2026].
:::

::: example ex:kar-against-hydrogen (The molar mass of carbon dioxide)
**What was weighed.** One litre at 25 °C and 1 bar: 0.0813 g of hydrogen, and 1.784 g of carbon dioxide [@webbook2026].

**In words.** How many times as heavy is it? Then times the mass of a mole of H₂.

**With units.**
$$ d = \frac{\qty{1.784}{g}}{\qty{0.0813}{g}} = 21.9, \qquad M = \qty{2.016}{g/mol} \times 21.9 = \qty{44.2}{g/mol}. $$

**In your head.** 2 × 22 = 44.

**Compare.** The tiles give 12.01 + 2 × 16.00 = 44.01 g/mol. The difference is less than half of one percent. Molecules of carbon dioxide pull at each other a little, so slightly more of them fit into the litre.
:::

::: figure fig:kar-from-ratio-to-molar-mass {fig=s15-04-from-ratio-to-molar-mass width=0.95}
From "how many times as heavy" to grams for each mole, for three gases.
:::

::: example ex:kar-fourteen-times (An example with a mistake)
A gas is 14 times as heavy as hydrogen. A student writes: "Hydrogen has the number 1, so the gas has $M$ = 14 g/mol. It must be nitrogen, N."

**Where is the slip?** The number 1 belongs to one *atom* of hydrogen. In the bottle there are *molecules*, H₂, and their number is 2.

**Repaired.** $M$ = 2.016 g/mol × 14 = 28.2 g/mol. This fits nitrogen gas, N₂, with 28.02 g/mol. It also fits carbon monoxide, CO, with 28.01 g/mol, and ethylene, C₂H₄, with 28.05 g/mol. So the ratio gives the mass of the molecule, and it does not give its name.
:::

::: misconception mis:kar-heavier-has-more (A heavier gas has more molecules in it)
*"The bottle of carbon dioxide is heavier, so more molecules are in it."* For one and the same gas this is right. For two gases it is not: compare @fig:kar-equal-bottles. Each molecule is heavier there, and the number is the same, as @sec:kar-avogadro says. We expect this mistake, but we have found no study that counts it.
:::

::: misconception mis:kar-one-and-one-is-one (One litre and one litre give one litre)
*"One H₂ and one Cl₂ join, so one litre of hydrogen and one litre of chlorine give one litre."* Count in @fig:kar-misconception-half-the-litres. Two molecules go in, and two come out. They have changed partners, as in @sec:kar-two-steps. We have found no study on this one either.
:::

::: figure fig:kar-misconception-half-the-litres {fig=s15-04-misconception-half-the-litres width=0.95}
First row: what the sentence says, H₂Cl₂ in one litre. Second row: what the litres show, HCl in two litres. This picture is wrong about the first row, because hydrogen chloride is not made of such molecules.
:::

@fig:kar-three-views-two-bottles puts the section into the three views of this shelf.

::: figure fig:kar-three-views-two-bottles {fig=s15-04-three-views-two-bottles width=1}
Two equal bottles in three views. The scale on the left sees grams. The middle has the reason, and the right has the sum.
:::

::: check chk:equal-volumes-equal-numbers
1. @fig:kar-check-unknown-gas shows a litre of an unknown gas. What is its molar mass? Which gas of @fig:kar-against-hydrogen is it?
2. Two bottles have the same volume, but one of them is hot and open. Can you use @law:kar-avogadro for them?
3. One litre of nitrogen and one litre of oxygen would give two litres of a new gas. What does this say about a molecule of nitrogen?
:::

::: figure fig:kar-check-unknown-gas {fig=s15-04-check-unknown-gas width=0.85}
Equal bottles, equal temperature, equal pressure. The numbers are the masses of the gases.
:::
