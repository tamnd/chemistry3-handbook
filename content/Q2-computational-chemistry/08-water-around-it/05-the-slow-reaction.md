---
title: The slow reaction
---

Back to the first page: one reaction, fast in the gas and slow in water. In this section you compare the two curves, and you find most of the difference with two balls and a pencil. Then you see a molecule that has one shape in the gas and another in water.

## Two curves of one reaction {#sec:sur-two-curves}

First we need one footing. For the gas the first page gave an energy, and for water a Gibbs energy. Two things lie between them. An ion and a molecule that come together lose freedom, and this costs Gibbs energy in any medium. And the start has 1 mol/L of each. Both belong to the partners and hardly to the liquid. So compare energies with energies, and ask only what the liquid adds.

A program does it like this. It takes some places on the way, from the two free partners to the pass. The other half of the way is the mirror image. At each place it keeps the shape and changes only the surroundings. So the difference between the two curves is the liquid and nothing else. Our run for seven places has not ended (@rem:sur-to-come), but you can say already what it must show.

Look at the start and not at the pass. It is easy to say "water lifts the pass". But no water molecule pushes anything up. Every curve goes down when the liquid comes. The free ion at the start goes down most, and the pass goes down less. The hill grows because the *valley* in front of it sinks.

## Two half balls {#sec:sur-half-balls}

Why does the pass gain less? You can find it with the ball of Born. At the start the whole charge sits on one chlorine atom. At the pass it is shared between two, which stand on either side of the carbon atom.

::: example ex:sur-half-balls (A hundred kilojoules with a pencil)
*Let the pass be two balls of 181 pm with half a charge each. In the pass each chlorine atom is 231.5 pm away from the carbon atom [@tiradorives2019]. What does this pair gain in water, and what is the difference to one ball with a whole charge?*

*One ball with half a charge.* The gain goes with the *square* of the charge, so half a charge has a quarter of the gain: $378.9/4 = \qty{94.7}{kJ/mol}$. Two of them have 189.5.

*The two push each other.* They are 463 pm apart. In empty space the two half charges push with $1389.4 \times 0.25 \times 100/463 = \qty{75.0}{kJ/mol}$. In water 98.7 percent of this goes away, 74.1.

*Together.* $189.5 + 74.1 = \qty{263.6}{kJ/mol}$.

*The difference.* The start gains 378.9 and the pass 263.6. So water makes the hill higher by 115 kJ/mol.
:::

The measured hill in water is 111 kJ/mol high, and you have found a step of 115 from the size of a chlorine atom and the length of a stretched bond. That is a good deal of luck again, since we took a crude ball, and one number is an energy and the other a Gibbs energy. But the *size* of the effect is no luck. Half a charge in two places gains less than a whole charge in one place, because the gain goes with the square.

This is @law:ipr-charge-types from O3, now with kilojoules in it. A charge that spreads on the way up makes a reaction slower in water. A charge that comes into being on the way up makes it faster.

What about a liquid between the gas and water? By @law:sur-half, most of the change should be there early.

::: figure fig:sur-solvents-in-a-row {fig=q2-08-solvents-in-a-row width=1}
How much higher than in the gas is the pass, in a smooth liquid? The line belongs to the two half balls of @ex:sur-half-balls, and the points are four permittivities.
:::

@fig:sur-solvents-in-a-row says yes. With $\varepsilon_\mathrm{r} = 2$ the pass is already 58 kJ/mol higher than in the gas, half of what water does. With 20 it is 111, and the whole long way from 20 to 78 brings only 4 more. So by the ball the step from the gas into a poor solvent is as large as the step from there into water. A real alcohol also gives hydrogen bonds to the ion, and the ball knows nothing of them.

## Down to a rate {#sec:sur-rate}

::: example ex:sur-slow (Forty days)
*In water the measured Gibbs energy of activation is 26.6 kcal/mol [@tiradorives2019]. How fast is the reaction at 25 °C with 1 mol/L of chloride?*

*In our units.* $26.6 \times 4.184 = \qty{111.3}{kJ/mol}$.

*The formula of Eyring* (@law:pas-eyring): $k_\mathrm{B}T/h = \qty{6.21e12}{s^{-1}}$, and
$$ k = \qty{6.21e12}{} \times \mathrm{e}^{-\qty{111.3}{}/\qty{2.479}{}} = \qty{2.0e-7}{}\ \text{L/(mol s)}. $$

*The half-life.* With much chloride the molecules disappear by $k \times \qty{1}{mol/L}$, so
$$ t_{1/2} = \frac{\qty{0.693}{}}{\qty{2.0e-7}{s^{-1}}} = \qty{3.5e6}{s}, $$
which is 40 days. And at the end you find what you had at the start. Only a marked atom shows it.
:::

An error of 5.7 kJ/mol in the hill makes 4 days or 400 out of this. How good is the hill of a calculation? @sec:sur-trust has an answer that surprised the authors.

## A shape for each place {#sec:sur-alanine}

So far the shape has been the same in the gas and in water. For small stiff molecules that is no bad idea. Now take alanine, the amino acid with a methyl group. In B1 you read that in water it is a pair of charges: the proton of the $\ce{COOH}$ group sits on the nitrogen atom (@def:ami-zwitterion).

What holds the two charges? In empty space only each other. The proton is a short step away from the $\ce{COO-}$ group, and when it goes back, both charges are gone. In water each of the two has its own answer from the liquid. For glycine, the smallest amino acid, the form with two charges lies 30.4 kJ/mol *below* the other one in water [@zwitterion2005]. For alanine our run will give the numbers, in both media (@rem:sur-to-come).

Now think of the search for the best shape. A program that follows the slope in empty space feels only the pull between the two charges. It may bring the proton back, and then it reports a molecule without charges, although you began with the other form. Nothing in the output is wrong. The question was.

::: law law:sur-shape-too (A shape in water is found in water) {lean="none: a rule of care with examples"}
If a molecule can bend, or if a proton can change its place, search the shape in the medium that you ask about. A shape from the gas may be a poor one in water, or may not exist there. The reverse holds too.
:::

This costs little today. A program can follow the slope of the energy with the body around the molecule, and then all of Chapter 4 works as before. What it does cost is a second search over all shapes (Chapter 7), because the order of the valleys can change as well.

## How far to trust it {#sec:sur-trust}

Sum up what the chapter has found, with an error bar on each kind of answer.

::: figure fig:sur-how-far {fig=q2-08-how-far-to-trust width=1}
Error bars of a smooth body for four kinds of question, in kJ/mol. Below, on the same scale: what a factor of ten in an equilibrium constant is worth.
:::

- **A small neutral molecule in water:** 2.5 to 4 kJ/mol by the authors of SMD. The parameters were fitted to molecules like these. For a molecule of another kind nobody has promised you anything.
- **A single ion:** about 17 kJ/mol. The measured values themselves differ by up to 36 kJ/mol between two collections.
- **A difference between two similar ions, or two similar molecules:** much better, because the same error stands on both sides.
- **A reaction in which the charge moves:** ask more than one method.

The last line has a story. The reaction of this chapter has been computed again and again with a box of water, since 1984. The measured hill is 26.6 kcal/mol. The first calculation, with a small basis and water of balls and springs, gave 26.3 ± 0.5. In 2019 the same group took a better quantum method, a billion calculations, and got 38.3 ± 0.4 [@tiradorives2019]. The better method gave the worse answer, by 49 kJ/mol. Why? It put −0.57 elementary charges on each chlorine atom at the pass, and an older recipe had −0.75. Less charge at the ends means weaker hydrogen bonds from the water, and that difference is worth 44 kJ/mol. The authors write that to improve one part of such a method does not guarantee a better result. And see what the error bar ± 0.4 says. It tells how much the answer moves if you run the same box again. It does not tell how far the box is from the glass.

::: figure fig:sur-check-faster-or-slower {fig=q2-08-check-faster-or-slower width=1}
Three reactions, each with its start and its pass. The clouds show where the charge sits.
:::

::: check chk:the-slow-reaction
1. For each reaction in @fig:sur-check-faster-or-slower: does water make it faster or slower than in the gas, and why?
2. In @ex:sur-half-balls the two half charges push each other. Why does this push *help* the pass in water?
3. A run in water uses the shape from the gas and finds that alanine with two charges lies above the form without. What do you ask first?
4. Two programs give 105 ± 1 and 125 ± 1 kJ/mol for the same hill. Can both error bars be honest?
:::
