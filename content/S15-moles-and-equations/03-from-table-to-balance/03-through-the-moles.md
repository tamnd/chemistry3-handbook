---
title: The map
---

A scale gives grams. A chemist thinks in numbers of particles. Between the two lies the mole. In this section the three get a map, and all sums of this book are walks on it.

## Three places and two roads {#sec:tbl-places}

::: figure fig:tbl-map-empty {fig=s15-03-map-empty width=1}
The map. Three places and two roads. Both roads end in the middle.
:::

- **On the left:** the mass $m$ in grams. The scale tells it.
- **In the middle:** the number of moles $n$. No machine shows it. You work it out.
- **On the right:** the number of particles $N$. Nobody can count it.

The left road has the molar mass $M$ on it. One mole has $M$ grams. So ask: how many times does $M$ go into the mass on the scale? This is a division.

$$ n = \frac{m}{M} $$ {#eq:tbl-amount}

The right road has the large number on it, 6.02 × 10²³ for each mole. Chapter 2 walked on it: $N = n\,N_\mathrm{A}$.

You go back on the same roads. Then a division becomes a multiplication, and a multiplication becomes a division.

Do you see that no road goes from the left place to the right one? That is on purpose.

::: law law:tbl-map (Go through the moles) {lean="none: a way to order a sum, with nothing to prove"}
To get from grams to particles, or back, go through the moles. First one road, then the other. In the middle, stop and say aloud: "this is ... mol of ...".
:::

::: figure fig:tbl-cross-the-map {fig=s15-03-cross-the-map width=1 interactive=cross-the-map}
A walk on the map: from 4.0 g of sugar to its number of molecules. The way goes through the middle.
:::

::: example ex:tbl-spoon-of-sugar (How many molecules are in a spoon of sugar?)
A level teaspoon holds about 4.0 g of sugar, C₁₂H₂₂O₁₁. Its molar mass is 342.3 g/mol.

**In words.** First ask how many moles 4.0 g are. Then ask how many molecules these moles are.

**First road.**
$$ n = \frac{\qty{4.0}{g}}{\qty{342.3}{g/mol}} = \qty{0.0117}{mol}\ \text{of sugar molecules}. $$

**Second road.**
$$ N = \qty{0.0117}{mol} \times \qty{6.02}{} \times 10^{23}\ \text{for each mole} = \qty{7.0}{} \times 10^{21}. $$

**Check by estimate.** 4 g is about a hundredth of 342 g, so it is about a hundredth of a mole. A hundredth of 6 × 10²³ is 6 × 10²¹. That fits.
:::

Seven thousand billion billion molecules lie in one teaspoon. @fig:tbl-three-views-spoon shows the spoon in the three views: what you see, what the particles are, and what the symbols say.

::: figure fig:tbl-three-views-spoon {fig=s15-03-three-views-spoon width=1}
A spoon of sugar in three views. This picture is wrong about the middle: it shows 6 molecules as blocks, and the spoon has 7.0 × 10²¹ of them.
:::

::: example ex:tbl-glass-of-water (How many moles do you drink?)
A glass that is half full holds 90 g of water.

**In words.** How many times does 18.0 g go into 90 g?

**With units.**
$$ n = \frac{\qty{90}{g}}{\qty{18.0}{g/mol}} = \qty{5.0}{mol}\ \text{of water molecules}. $$

**Check by estimate.** Five sips of 18 mL are 90 mL. Yes.
:::

## Let the units check you {#sec:tbl-units}

Must you divide here or multiply? You need no trick for it. Write the units, and cross out what stands on both sides of the line. @fig:tbl-units-cancel shows it. When the unit that is left is the one you want, the sum was the right way up.

::: figure fig:tbl-units-cancel {fig=s15-03-units-cancel width=1}
The same two numbers, once divided and once multiplied. Only one of the results has the unit mol.
:::

In July 1983 an airliner ran out of fuel high over Canada. There were several reasons, and one of them was a unit. The fuel had been measured in litres, and the new plane counted in kilograms. The number that they used, 1.77, is the pounds in a litre, and a pound is less than half a kilogram. So the tanks had less than half of the fuel that the paper said. The pilots glided to an old air base near Gimli. There were 69 people in the plane, and nobody was badly hurt [@lockwood1985].

There is a second check, and it takes no pencil. Grams are many, moles are few. Even the lightest atoms, those of hydrogen, have 1.008 g in a mole. So the number of moles is always smaller than the number of grams.

::: figure fig:tbl-which-way-to-divide {fig=s15-03-which-way-to-divide width=1}
A check by size. Each sum starts with 10 g of salt. The upper one ends in a pinch of a mole. The lower one ends in more salt than you can carry.
:::

::: example ex:tbl-times-or-divided (An example with a mistake)
A student has 10 g of salt and writes:
$$ n = 10 \times \qty{58.44}{} = \qty{584}{mol}. $$

**Where does it lead?** Turn it round. One mole of salt has 58.44 g. So 584 mol would have 584 × 58.44 g = 34,000 g. That is 34 kg, a sack of salt. But there are 10 g on the scale.

**What went wrong?** The units show it. "g times g/mol" is not mol.

**Repaired.**
$$ n = \frac{\qty{10}{g}}{\qty{58.4}{g/mol}} = \qty{0.17}{mol}\ \text{of NaCl}. $$

**Check by estimate.** 10 g is about a sixth of 58 g, and a sixth of a mole is 0.17 mol.
:::

::: misconception mis:tbl-triangle (Cover it with a finger)
Many school books have a triangle with $m$, $n$ and $M$ in it. You cover one letter with a finger, and the triangle tells what to do with the other two. It gives the right key on the calculator. But it needs a new triangle for each new sum, and it cannot tell you *why* you divide. The units can (@sec:tbl-units). @fig:tbl-misconception-triangle asks both the same question. We found no study that compares the two ways, so this is our choice: this book draws a map.
:::

::: figure fig:tbl-misconception-triangle {fig=s15-03-misconception-triangle width=1}
Two helpers and one question. A map shows the way through the middle.
:::

## Ten grams of each {#sec:tbl-ten-grams}

Now you can answer the question from the start of the chapter. Three piles have 10 g each. Which one has the most particles?

::: figure fig:tbl-pick-a-gram {fig=s15-03-pick-a-gram width=1 interactive=pick-a-gram}
Water, salt and sugar with 10 g each. The bars show the moles. The numbers of particles are in the same ratio.
:::

Water has 10/18.0 = 0.56 mol, salt has 0.17 mol, and sugar has 0.029 mol. So water is first, then salt, then sugar. One molecule of sugar is 19 times as heavy as one of water. For the same mass you need fewer of the heavy ones.

::: misconception mis:tbl-heavier-is-more (More grams, more particles)
*"Both have 10 g, so both have the same number of molecules."* This is right only when the particles are equally heavy. Think of 1 kg of peas and 1 kg of melons, and go back to the three piles of @sec:tbl-ten-grams. @fig:tbl-misconception-heavier-is-more shows it with sugar and water.

It is an easy slip. In 1983 an examination in Singapore asked 342 candidates which gas has the most molecules: 2 g of hydrogen, 2 g of helium, 14 g of nitrogen, 20 g of oxygen or 50 g of chlorine. About half of them were right: it is the hydrogen, H₂, with 1 mol. But 28 in 100 took the chlorine, the largest mass [@goh1987]. Work it out: 50 g of Cl₂, with 70.9 g/mol, are only 0.71 mol.
:::

::: figure fig:tbl-misconception-heavier-is-more {fig=s15-03-misconception-heavier-is-more width=1}
Equal masses and unequal numbers. For one molecule of sugar there are 19 molecules of water. This picture is wrong about the sizes: the sugar molecule is drawn as one block.
:::

::: check chk:through-the-moles
1. In @fig:tbl-check-map one road has lost its sign, and one place is empty. Fill in both.
2. How many moles are 8.4 g of baking soda, NaHCO₃, with 84.0 g/mol?
3. You know the number of molecules in a drop and want its mass. Say the two steps aloud, with the word for the place in the middle.
:::

::: figure fig:tbl-check-map {fig=s15-03-check-map width=1}
A walk from grams to particles for water, with two gaps.
:::
