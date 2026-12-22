---
title: Counting a gas
---

What does the air in your room weigh? Guess before you read on: about as much as a letter, as a bag of flour, or as a grown person?

You cannot pour the air on a kitchen scale. But this section will let you weigh it with a ruler, and count its molecules too.

## One litre of six gases

A laboratory fills a bottle of exactly one litre with one gas after another, and weighs the gas each time. Every measurement is at the same temperature, 25 °C, and at the same pressure, \qty{1}{bar}, close to the pressure of the air at the sea. @fig:mol-one-litre has the masses on the left [@webbook2026].

::: figure fig:mol-one-litre {fig=p1-02-one-litre width=1}
One litre of six gases at 25 °C and \qty{1}{bar}. Left: its mass. Right: its amount in moles, which is the mass divided by the molar mass. The masses come from equations that NIST has fitted to measurements [@webbook2026].
:::

The masses follow no simple rule. The litre of hydrogen has 0.081 g, and the litre of carbon dioxide has 1.784 g, which is 22 times as much. So do what this chapter always does, and go to moles.

::: example ex:mol-two-litres (One litre of the lightest, one litre of the heaviest)
The molar masses are 2.016 g/mol for $\ce{H2}$ and 44.009 g/mol for $\ce{CO2}$. So
$$ n(\ce{H2}) = \frac{\qty{0.0813}{g}}{\qty{2.016}{g/mol}} = \qty{0.0403}{mol}, \qquad n(\ce{CO2}) = \frac{\qty{1.784}{g}}{\qty{44.009}{g/mol}} = \qty{0.0405}{mol}. $$
The two masses differ by a factor of 22, and the two amounts by half of one part in a hundred.
:::

Try the other four. The right side of the figure shows what you will find: 0.040 mol each time. The bottle does not care what is in it. It holds the same number of molecules.

::: law law:mol-avogadro (Avogadro) {evidence=xp:mol-gay-lussac lean="none: a fact of experience, true to about one percent for the gases of the air"}
Equal volumes of two gases, at the same temperature and the same pressure, have equal numbers of molecules.
:::

@fig:mol-avogadro-boxes is the picture to keep. A gas is counted by its volume, and weighed by its volume *and* its molar mass.

::: figure fig:mol-avogadro-boxes {fig=p1-02-avogadro-boxes width=1}
Three equal boxes at one temperature and one pressure, with eight molecules in each. The molecules are drawn much too large. The masses are for boxes of one litre.
:::

## Why the size of the molecule does not matter

This should surprise you. In @fig:mol-one-mole-of-six-things one mole of sugar was a large cube and one mole of iron a small one. The molecules of a solid touch, so large ones need more room.

In a gas they do not touch. Take nitrogen, most of our air. In liquid nitrogen each molecule has a place of its own, a cube with an edge of 0.39 nm. In the gas of your room this place is a cube with an edge of 3.5 nm, nine times as long. Its volume is $9 \times 9 \times 9$ times as large, more than 700 times. The volume of a gas is almost all empty space, and the empty space is the same for a small molecule and for a large one. @fig:mol-room-for-one-molecule has both cubes.

::: figure fig:mol-room-for-one-molecule {fig=p1-02-room-for-one-molecule width=0.8}
The room of one molecule of nitrogen on the average, as a liquid and as a gas. The cubes and the molecule are drawn to one scale. In a real gas the molecules stand in no order, and some are much closer together than others.
:::

Why must it be exactly the same? The answer needs molecules that move, and Chapter 13 gives it. Here we take the law as it was found, from measurements.

## Two volumes and one volume

It was found without a table of molar masses. The first step was to let gases react, and to measure only their volumes.

::: experiment xp:mol-gay-lussac (Gases meet in whole numbers)
Joseph Louis Gay-Lussac printed these ratios in 1809. 100 parts of oxygen use up 200 parts of hydrogen. 100 parts of hydrogen chloride use up 100 parts of ammonia. 100 parts of carbon monoxide, a deadly gas without colour or smell, use up 50 parts of oxygen, and carbon dioxide takes their place, 100 parts of it. With masses the numbers are not simple: the white salt from hydrogen chloride and ammonia had 38.35 percent of ammonia [@gaylussac1809].
:::

Whole numbers come from things that you count. Two years later Amedeo Avogadro gave the reason: the volumes are counts, and one molecule meets one, or two, or three. Then he met a problem, and it is a good one. The water, as vapour, had *twice* the volume of the oxygen [@avogadro1811].

Count with six molecules in each volume. Six molecules of oxygen make twelve molecules of water. Every water needs some oxygen, so six had to become twelve. @fig:mol-gay-lussac-volumes has the answer.

::: figure fig:mol-gay-lussac-volumes {fig=p1-02-gay-lussac-volumes width=1}
Two volumes of hydrogen and one volume of oxygen make two volumes of water vapour. Each box has six molecules. Count the red balls on both sides of the arrow.
:::

Each molecule of oxygen has to split in two. So it has two atoms at least, and the gas is $\ce{O2}$ and not $\ce{O}$. Avogadro read this from volumes, long before anyone could look at a molecule. He could not exclude four atoms, or six. The volumes only say that the number is even.

## The volume of one mole

If one litre has 0.0403 mol, how many litres does one mole need? Turn the number around: $1/0.0403 = 24.8$ L.

::: definition def:mol-molar-volume (Molar volume) {lean="none: a definition, with nothing to prove"}
The **molar volume** of a substance is its volume for each mole of it,
$$ V_\mathrm{m} = \frac{V}{n}. $$ {#eq:mol-molar-volume}
For a gas at 25 °C and \qty{1}{bar} we use $V_\mathrm{m} = \qty{24.79}{L/mol}$.
:::

It is a price again, this time in litres for each mole: $V = n\,V_\mathrm{m}$, and $n = V/V_\mathrm{m}$. The number 24.79 is that of a perfect gas, whose molecules do not feel each other at all. Chapter 13 computes it. Real gases come close: hydrogen has 24.80 L/mol, nitrogen 24.78, carbon dioxide 24.67. Ammonia has 24.53, one percent less, because its molecules pull at each other [@webbook2026].

How large is that? @fig:mol-molar-volume-cube has the cube beside a football.

::: figure fig:mol-molar-volume-cube {fig=p1-02-molar-volume-cube width=0.85}
One mole of any gas at 25 °C and \qty{1}{bar} fills a cube with an edge of 29.2 cm. The small cube is one mole of nitrogen as a liquid, 35 mL. The ball has the size that the rules of football ask for [@ifab2026]. All three are drawn to one scale.
:::

::: pitfall pit:mol-22-4 (22.4 litres)
Many books give 22.4 L for one mole of gas. The number is right for another day: 0 °C and a pressure of 1.013 bar. In a warm room a gas takes more space. So the molar volume belongs to a temperature and a pressure, and you write them beside it. What stays the same is the count.
:::

The dashed road on the map is open now. In @fig:mol-map-builder you can walk all of it.

::: figure fig:mol-map-builder {fig=p1-02-mole-map-builder width=1 interactive=mole-map-builder}
The map with numbers, for 5.00 g of carbon dioxide. Every road starts or ends at the amount. The gas is at 25 °C and \qty{1}{bar}.
:::

## The air in your room

Now the ruler. Measure your room. We take one that is 5 m long, 4 m wide and 2.5 m high.

::: example ex:mol-room (What does the air in a room weigh?)
The volume is $5 \times 4 \times 2.5 = 50$ m³, which is 50,000 L. The amount of gas is
$$ n = \frac{V}{V_\mathrm{m}} = \frac{\qty{50000}{L}}{\qty{24.79}{L/mol}} = \qty{2.0e3}{mol}. $$
Air is a mixture, mostly $\ce{N2}$ and $\ce{O2}$, and one mole of it weighs 28.97 g [@williams2024]. So
$$ m = n\,M = \frac{\qty{50000}{L}}{\qty{24.79}{L/mol}} \times \qty{28.97}{g/mol} = \qty{5.8e4}{g}. $$
:::

That is 58 kg, as much as a grown person. Was your guess near? Most people think of air as nothing, because it carries no weight on a scale that stands in it.

And how much of it is in you? A quiet breath of an adult is about half a litre. In a study with four people the mean was 0.52 L [@west1975].

::: example ex:mol-breath (One breath)
For $V = \qty{0.50}{L}$ the number of molecules is
$$ N = \frac{V}{V_\mathrm{m}}\,N_\mathrm{A} = \frac{\qty{0.50}{L}}{\qty{24.79}{L/mol}} \times \const[4]{N_A} = 1.2\times10^{22}. $$
In the lungs the air is warmer, so half a litre of it has a few percent less. That changes nothing in what follows.
:::

Compare this with all the air there is. It has a mass of $5.1\times10^{18}$ kg [@williams2024]. The same two roads give $1.8\times10^{20}$ mol, and this is $8.7\times10^{21}$ breaths. So one breath has *more molecules* than the whole air has breaths.

Follow one breath that somebody took two thousand years ago. Suppose that the winds have spread its molecules evenly through all the air. Then each of your breaths has on the average 1.4 of them, as in @fig:mol-scale-of-a-breath. This is an estimate. Plants, rocks and the sea take up oxygen and carbon dioxide and give back others, so count only the nitrogen. It is a little more than three quarters of the air, and that leaves about one molecule in each breath.

::: figure fig:mol-scale-of-a-breath {fig=p1-02-scale-of-a-breath width=1}
Forty breaths of today. Each dot is a molecule from one old breath, spread by chance through all the air, 1.4 for each breath on the average. Simulated. About a quarter of the breaths have none. The other molecules, $1.2\times10^{22}$ in each square, are not drawn.
:::

::: check chk:counting-a-gas
1. A balloon holds 5.0 L of helium at 25 °C and \qty{1}{bar}. What does the helium weigh? What does the same volume of air weigh?
2. One litre of a gas without colour or smell weighs 1.13 g at 25 °C and \qty{1}{bar}. Find its molar mass. Which gases can it be?
3. Which takes more room, one gram of hydrogen or one gram of carbon dioxide? How many times more?
4. One volume of nitrogen and three volumes of hydrogen make two volumes of ammonia. Draw boxes with four molecules in each. How many atoms does a molecule of ammonia have?
5. A friend says: "One mole of water has a volume of 24.79 L." What do you answer?
:::
