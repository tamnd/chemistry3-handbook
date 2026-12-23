---
title: How large it is
---

Nobody can picture 6.02 × 10²³. But you can give it something to do, and then look at the result. The first job is the stack of paper from the start of the chapter.

::: example ex:doz-stack-of-paper (A mole of sheets)
**In words.** The height is the number of sheets times the thickness of one sheet.

**With units.** A sheet is about 0.1 mm thick. This is 10⁻⁴ m, or 10⁻⁷ km.
$$ \qty{6.02e23}{} \times 10^{-7}\ \unit{km} = \qty{6.0e16}{km}. $$

**Compare.** The Sun is 1.50 × 10⁸ km away [@nasaearth2024].
$$ \frac{\qty{6.0e16}{km}}{\qty{1.50e8}{km}} = \qty{4.0e8}{}. $$

**Check by estimate.** 24 steps minus 7 steps is 17 steps, and we are a little under 10¹⁷ km.
:::

The stack goes past the Moon and past the Sun. It is four hundred million times as long as the way to the Sun. If you chose "further than the Moon", you were right. Did you think of *so much* further? In @fig:doz-stack-to-the-sun the way to the Sun is one step of a long line.

::: figure fig:doz-stack-to-the-sun {fig=s15-02-stack-to-the-sun width=1}
How high a stack of sheets is, for more and more sheets. Each mark, long or short, is ten times as high as the one before. The Moon is 385,000 km away [@nasamoon2026].
:::

A mole of sheets is absurd. A mole of atoms is not. It lies in your hand. The number is large because the atoms are small, and the two fit together. In @fig:doz-atom-to-mole you go from one atom to one mole, a few steps at a time. Look at what you can see at each step.

::: figure fig:doz-atom-to-mole {fig=s15-02-atom-to-mole width=1 interactive=atom-to-mole}
From one atom of gold to one mole of gold atoms. In the printed picture each step has 1000 times as many atoms as the one before, and the last step is shorter. The cubes are drawn at one size, and the number under each one is its true edge. The edges come from the density of gold, 19.3 g/cm³ [@pubchem2026].
:::

Up to 10¹⁵ atoms no eye can see the cube. With 10¹⁸ atoms it is as large as a grain of sand. The last step is a cube that is as wide as a finger, and it is as heavy as an apple.

## The sum in both directions {#sec:doz-the-sum}

With eggs you do this without thinking. Three dozen eggs are 3 × 12 = 36 eggs. And 60 eggs are 60 divided by 12, which is 5 dozen. With moles the sum is the same. Only the number in the middle is another one.

::: figure fig:doz-sum-two-ways {fig=s15-02-sum-two-ways width=1}
Times the number of one mole to the right, divided by it to the left. The first row has the dozen, so that you can check the direction.
:::

- *From moles to things:* multiply by 6.02 × 10²³.
- *From things to moles:* divide by 6.02 × 10²³.

Now the signs. How many moles you have is $n$. Its official name is *amount of substance*, and we say "how many moles". The number of things is $N$. The number of things in each mole has a sign of its own, $N_\mathrm{A}$, and it is called the *Avogadro constant*. It is 6.02 × 10²³ for each mole.

::: law law:doz-number (How many things are in n moles) {lean="none: a product that follows from what the word mole means"}
The number of things is the number of moles times the number in each mole:
$$ N = n\,N_\mathrm{A}. $$ {#eq:doz-number}
:::

You do not need to learn three formulas for this. You need the word "each". If each mole has 6.02 × 10²³ things, then two moles have twice as many.

::: example ex:doz-quarter-mole (A quarter of a mole)
How many molecules are in 0.25 mol of water?

**In words.** A quarter of a mole has a quarter of the number.

**With units.**
$$ N = \qty{0.25}{mol} \times \qty{6.02e23}{}\ \frac{\text{molecules}}{\text{mol}} = \qty{1.51e23}{}\ \text{molecules}. $$
The unit mol is above the line and under it, so it cancels.

**Check by estimate.** A quarter of 6 is 1.5. The power of ten stays.

**And back.** Somebody tells you 3.01 × 10²² molecules. How many moles is this?
$$ n = \frac{\qty{3.01e22}{}\ \text{molecules}}{\qty{6.02e23}{}\ \text{molecules}/\unit{mol}} = \qty{0.0500}{mol}. $$
The answer has to be much smaller than 1, because 10²² is smaller than 10²³. It is.
:::

::: figure fig:doz-quarter-mole {fig=s15-02-quarter-mole width=0.95}
One mole, half a mole and a quarter of a mole as bars. The number shrinks in the same way.
:::

## Small amounts have small words {#sec:doz-small-amounts}

A chemist often works with a thousandth of a mole. This is a *millimole*, 1 mmol. A thousandth of that is a *micromole*, 1 µmol. You know the beginnings of these words from the millimetre and the micrometre.

::: figure fig:doz-small-amounts {fig=s15-02-small-amounts width=0.95}
Three words for amounts, and the ball that so much water makes. This picture is wrong about the sizes: the balls are more than twice as wide as they are drawn, and the smallest one is drawn too large for the row.
:::

Even a micromole is 6.02 × 10¹⁷ things. That is about the number of pairs of ions in the grain of salt of @sec:doz-why-large.

::: check chk:how-large-it-is
1. How many molecules are in 2.0 mol of water?
2. @fig:doz-check-number shows two amounts. Which one has more things in it? Decide without a calculator.
3. A sum gives you "0.5 mol = 8.3 × 10⁻²⁵ molecules". How do you see at once that this is wrong, and what was done?
:::

::: figure fig:doz-check-number {fig=s15-02-check-number width=0.9}
Two amounts for the second question.
:::
