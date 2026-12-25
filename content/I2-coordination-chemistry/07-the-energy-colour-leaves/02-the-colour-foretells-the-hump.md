---
title: The Colour Foretells the Hump
---

In @sec:cfs-add-electrons you added up the energies of three electrons, and it looked like bookkeeping. Now it is going to pay.

## Even seats {#sec:hmp-even}

To say that somebody has won something, you must say against what. Our comparison is an ion that has the same six neighbours, but no shelves. Its electrons sit on five places of the same height, at the mean. We call them the *even seats*.

::: figure fig:hmp-even-seats {fig=i2-07-even-seats width=1}
Eight electrons of nickel(II). Left, five even seats. Right, the shelves that six ligands make. Six electrons go down by 0.4 gaps each, and two go up by 0.6.
:::

In @fig:hmp-even-seats six electrons win 0.4 each, and two of them pay 0.6 each. The sum is $6 \times 0.4 - 2 \times 0.6 = 1.2$ gaps to the good.

::: definition def:hmp-stabilization (Crystal field stabilization energy) {lean="none: a sum of measured gaps with counted electrons"}
The **crystal field stabilization energy** is the energy by which the d electrons of an ion lie lower on its shelves than they would on five even seats at the mean height. For an octahedron with $a$ electrons below and $b$ above it is
$$(0.4\,a - 0.6\,b)\,\Delta_\mathrm{o}.$$
:::

We count it as a positive number when the electrons lie lower. Many books give it a minus sign. Check which one a book uses before you copy a table.

::: pitfall pit:hmp-gap-and-gain (The gap is not the gain)
The gap is the distance between the shelves. The stabilization is what all d electrons together win. For nickel the gap is 102 kJ/mol and the stabilization 122. For manganese(II) the gap is 102 as well, and the stabilization is zero.
:::

## Which ions win nothing {#sec:hmp-count}

Now go through the row, from no electron to ten, always with high spin. The first three sit down below, one by one. Each brings 0.4, so the sum climbs: 0.4, 0.8, 1.2. The fourth has to go up, and so has the fifth. Each takes 0.6 away: 0.6, and then 0. With the sixth it starts again from the beginning.

::: figure fig:hmp-stabilization {fig=i2-07-stabilization-of-d0-to-d10 width=1}
The stabilization with six ligands and high spin, in gaps. Between 5 and 10 the picture of 0 to 5 comes once more.
:::

Two humps. We have not looked at a single heat for this, only at two numbers, 0.4 and 0.6, and at a rule for seats.

::: law law:hmp-zero-for-0-5-10 (Zero, five and ten) {lean="none: a sum over a filling, done by hand in the text"}
With high spin an ion with 0, 5 or 10 d electrons has no crystal field stabilization energy. This holds for six equal neighbours and for four, and for any size of the gap.
:::

Why must it be so, for any gap? With five single electrons each of the five orbitals holds exactly one. Some have gone up, some have gone down, and the mean has not moved. It is the same with ten, when each orbital holds two. And with zero there is nobody to win anything.

This is the answer to the question of the opening page. Calcium(II) has no d electron, manganese(II) has five, and zinc(II) has ten. They are the three ions of the row whose shelves are filled evenly. They have the shelves, but they win nothing from them. That is why the line goes through these three.

## Nickel, from its colour {#sec:hmp-nickel}

Up to now the heights in @fig:hmp-stabilization are in gaps. A gap is something that you can measure with light (@law:hue-which-band). So take the colour and put it in.

::: figure fig:hmp-green {fig=i2-07-green-gives-a-heat width=1}
From green to a heat in four steps. The bands of nickel(II) with water are from a table [@libretextslancashire2023].
:::

::: example ex:hmp-nickel-from-green (A heat from a colour)
*The question.* The first band of $\ce{[Ni(H2O)6]^2+}$ lies at $\qty{8500}{cm^-1}$. By how much does the ion lie lower than with even seats?

*Which band?* For eight d electrons the first band is the gap.

*Count.* Six electrons below and two above: $6 \times 0.4 - 2 \times 0.6 = 1.2$ gaps.

*Multiply.* $1.2 \times 8500 = \qty{10200}{cm^-1}$.

*Change the unit.* $\qty{1000}{cm^-1}$ are 11.96 kJ/mol, so it is $10.2 \times 11.96 = 122$ kJ/mol.

*What it says.* The thermometer says 126. The colour says 122.
:::

Stop here for a moment. The 8500 comes from an instrument that sends light through a green solution. The 126 comes from a book of heats, in which somebody measured how much heat it takes to boil nickel, to pull electrons off its atoms and to dissolve its salts. Neither of them knew of the other. And they agree within the width of a pencil line.

So the second choice of the prediction is the right one: about 100 kJ/mol. How near was your number?

::: derivation der:hmp-hump-from-colour (Why the hump should be the stabilization) {lean="none: rests on a model and on measured numbers"}
*Step 1: take the heat apart.* Think of the way into water in two steps. First the ion gets its six water molecules, but its d electrons stay on even seats. Then the electrons move to the shelves.

*Step 2: the first step is smooth.* With even seats the ion is a round ball with a charge. From one metal to the next only its size changes, and it changes a little at a time. So the heat of the first step should lie on a smooth line.

*Step 3: the second step is known.* It gives $(0.4\,a - 0.6\,b)\,\Delta_\mathrm{o}$, from the filling and the gap.

*Step 4: three ions have only the first step.* For 0, 5 and 10 electrons the second step gives nothing. Their points show the smooth line.

*Step 5: subtract.* What a point lies above the line through these three is the second step.
:::

Which step of this is the weakest? Look at step 2. "Smooth" is a hope. We know the line at three places only, and we have drawn it straight between them because we have no better idea. A pencil has no theory. Keep this in mind for the data lab, where another line will give other humps.

## The other four {#sec:hmp-others}

One agreement can be luck. Here are the other four ions.

::: example ex:hmp-iron-cobalt-copper (Iron, cobalt and copper)
*The question.* The gaps with six water are 10,400, 9300 and $\qty{12400}{cm^-1}$ [@libretextscrystalfield2022; @raiguel2026]. Foretell the humps.

*Iron(II), six electrons.* Four below, two above: $4 \times 0.4 - 2 \times 0.6 = 0.4$ gaps. $0.4 \times 10{,}400 = 4160$, or 50 kJ/mol. Read from the line: 62.

*Cobalt(II), seven.* Five and two: 0.8 gaps. $0.8 \times 9300 = 7440$, or 89 kJ/mol. Read: 81. (For seven electrons the first band is not the gap. It has to be computed from two bands, and we take the 9300 as the table gives it.)

*Copper(II), nine.* Six and three: 0.6 gaps. $0.6 \times 12{,}400 = 7440$, or 89 kJ/mol. Read: 92.

*What it says.* The largest error is 12 kJ/mol. The order is right, except that cobalt and copper come out equal where the line has 11 between them.
:::

::: example ex:hmp-chromium-two (Chromium(II), from the other hump)
*The question.* The gap of $\ce{[Cr(H2O)6]^2+}$ is $\qty{13900}{cm^-1}$ [@libretextscrystalfield2022]. What does it foretell?

*Count.* Four electrons with high spin: three below and one above. $3 \times 0.4 - 0.6 = 0.6$ gaps.

*Multiply.* $0.6 \times 13{,}900 = 8340$, or 100 kJ/mol. Read: 111.

*What it says.* It fits here too. But with chromium and copper some caution is in place. Both have an octahedron with two long distances, and "the gap" is then a word for something with more than two shelves. @sec:hmp-measured comes back to it.
:::

::: figure fig:hmp-compare {fig=i2-07-foretold-and-read width=1}
Foretold from the colour, and read from the line, in kJ/mol.
:::

Five pairs of bars in @fig:hmp-compare, and nowhere are they more than 12 kJ/mol apart. That is good for a sum that fits on the edge of a newspaper. It is not perfect, and it should not be. The gap was measured in water at rest, the heat contains everything that happens when an ion goes into water, and the line is a pencil line. If all five had fitted to the last digit, we would have looked for a mistake.

::: figure fig:hmp-foretold {fig=i2-07-two-humps-foretold width=1}
The whole row, foretold from the gaps. Below each point stands the gap in $\unit{cm^-1}$. For scandium and titanium we have no gap with six water at the charge 2+.
:::

@fig:hmp-foretold has something that the table of heats does not have: a point for vanadium. Its gap with water is $\qty{12600}{cm^-1}$. It should have the tallest hump of all.

::: figure fig:hmp-check-vanadium {fig=i2-07-check-hump-of-vanadium width=1}
The left half of the row. The place of vanadium is empty.
:::

::: check chk:hmp-vanadium
Look at @fig:hmp-check-vanadium. Vanadium(II) has three d electrons.

1. How high is the pencil line at three electrons? It climbs by 54.2 kJ/mol for each electron, from 2468.7 at calcium.
2. How large is the hump that the gap foretells?
3. Where should the point be?
4. A page on the web gives 2777 kJ/mol for vanadium, and does not say where the number comes from [@lancashirecfse2026]. How far is that from your answer? What would you want to know before you say who is right?
:::
