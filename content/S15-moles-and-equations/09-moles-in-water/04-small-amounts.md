---
title: Small amounts
---

"There is lead in the water." Is this news bad? It depends on a number, and the number will be small. Percent is a poor word for small numbers. Nobody can feel what 0.0000015 % is. So people chose a smaller part.

## One part in a million {#sec:mlr-one-in-a-million}

::: definition def:mlr-ppm (Parts per million) {lean="none: a definition, with nothing to prove"}
One percent is one part in a hundred. In the same way we count in **parts per million**, ppm. One of them, 1 ppm, is one part in a million. One gram in a million grams is 1 ppm. So 1 ppm is also 1 mg in each kilogram.
:::

A litre of clean water has a mass of about 1 kg. So for water you may read it in a third way: 1 ppm is nearly the same as 1 mg in each litre. This holds for drinking water, and not for syrup.

How small is a millionth? You need a large picture for it. Let one drop of colour fall into a glass, a bucket, a tub and a pool.

::: figure fig:mlr-drop-in-the-bath {fig=s15-09-drop-in-the-bath width=1 interactive=drop-in-the-bath}
One drop of 0.05 mL in four amounts of water. In the tub with 50 L it is one part in a million. On the web you choose the vessel and the number of drops.
:::

::: example ex:mlr-drop-in-a-bath (One drop in a small bath)
A drop has a volume of about 0.05 mL [@wikipediadrop2026]. It falls into a tub with 50 L of water. Which part is it?

*Guess.* Is it nearer to a thousandth or to a millionth?

*Solve.* Bring both to the same unit. 50 L are 50,000 mL. Then
$$ \frac{\qty{0.05}{}\ \text{mL}}{\qty{50000}{}\ \text{mL}} = \qty{0.000001}{} = \frac{1}{\qty{1000000}{}}. $$
This is 1 ppm.

*Look back.* A millilitre has 20 drops, so the tub has $20 \times 50{,}000 = 1{,}000{,}000$ drops. One of them is your drop. (Here we compare volumes and not masses. For a colour in water both give nearly the same.)
:::

There are more words of this kind. @fig:mlr-ladder-of-parts puts them on a ladder. From percent to ppm you go down by a factor of 10,000. From ppm to ppb, parts per billion, you go down by 1000 once more. Take care with the last word, because a "billion" is a million millions in some languages. In this book it is a thousand millions.

::: figure fig:mlr-ladder-of-parts {fig=s15-09-ladder-of-parts width=1}
A ladder of parts. Each mark is ten times as small as the mark to its left. The words below it are examples.
:::

## Limits for drinking water {#sec:mlr-limits}

A laboratory finds small amounts of many things in tap water. Which amounts are allowed? Each country writes its own list. @fig:mlr-limits-for-water shows five numbers from the list of the United States [@epadrinking2026].

::: figure fig:mlr-limits-for-water {fig=s15-09-limits-for-water width=1}
Five numbers for drinking water in the United States, in milligrams for each litre. The number for lead and the number for copper are action levels and no limits.
:::

Read the line slowly. One step to the left is ten times less. Nitrate stands nearly three steps to the right of lead, so nearly a thousand times as much is allowed.

The number for lead needs a sentence of its own. It is an *action level*. When more than one in ten samples from the taps of a town has more than 0.015 mg/L, the water supplier must do something. It does not mean that less lead is harmless. The goal of the same agency for lead is zero. The action level goes down to 0.010 mg/L in 2027 [@wikipedialeadcopper2026].

What a number means for your health is a question for your water supplier or your health office. This page teaches you to read the number.

## One step further: small is not zero {#sec:mlr-not-zero}

How many atoms of lead are in one litre at the action level?

::: example ex:mlr-lead (From mg in a litre to atoms)
*Guess.* A hundred? A million? More?

*Grams to moles.* 0.015 mg is $1.5 \times 10^{-5}$ g, and lead has 207.2 g/mol:
$$ n = \frac{\qty{1.5e-5}{}\ \text{g}}{\qty{207.2}{}\ \text{g/mol}} = \qty{7.24e-8}{}\ \text{mol}. $$
So the concentration is $7.24 \times 10^{-8}$ mol/L. For such numbers people take a smaller unit. One millionth of a mole is 1 µmol, and this is 0.0724 µmol/L.

*Moles to atoms.*
$$ \qty{7.24e-8}{} \times \qty{6.02e23}{} = \qty{4.4e16}{}. $$
Each litre has about 40 million billion atoms of lead.

*Look back.* A small mass is still a huge number of particles, because one particle is so light. @fig:mlr-small-is-not-zero shows it for one glass.
:::

::: figure fig:mlr-small-is-not-zero {fig=s15-09-small-is-not-zero width=1}
One glass of water at the action level for lead. The mass is three millionths of a gram, and the number of atoms has sixteen digits.
:::

So "no lead" on a paper from a laboratory never means that there is not one atom. It means that there was less than the instrument can see. A good report says this limit: "lead: less than 0.001 mg/L".

::: check chk:small-amounts
1. @fig:mlr-check-ppm has three labels. Which water has the most fluoride?
2. The sea has 1.3 mg of fluoride in each kilogram. Say it in ppm.
3. How many ppm are 0.02 %?
4. A laboratory writes "arsenic: less than 0.002 mg/L". A neighbour reads: "There is no arsenic in it." What do you say?
:::

::: figure fig:mlr-check-ppm {fig=s15-09-check-ppm width=1}
For question 1. Three labels that we invented, with three units.
:::
