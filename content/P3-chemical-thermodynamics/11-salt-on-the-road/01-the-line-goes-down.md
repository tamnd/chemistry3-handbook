---
title: The Line Goes Down
---

Look at the wet road again. There are three things on it: ice, salt, and a film of salt water. Two of them hold water, the ice and the film. Which one does the salt change?

## On which side does the salt stand? {#sec:osm-which-side}

A crystal of ice is a frame of water molecules, and each molecule holds four others at fixed places. A sodium ion does not fit into such a place, and a chloride ion does not fit either (@fig:osm-pure-ice). So when salt water freezes slowly, the ice grows out of nothing but water. The ions stay behind in the liquid.

::: figure fig:osm-pure-ice {fig=p3-11-why-ice-is-pure width=0.9}
Ice that grows in salt water, a flat picture and not to scale. In the frame each place takes one molecule of water. The ions find no place and stay in the liquid.
:::

This one fact decides everything. The ice in salt water is the same pure ice as the ice in a freezer, and it has the same $\mu$. The water in the liquid is no longer pure. By @eq:osm-activity-of-water its $\mu$ is lower than before, by $RT\ln a_\mathrm{w}$.

Now draw the two lines of Chapter 9 near 0 °C. @fig:osm-two-mu has them, seen from the line of ice. For pure water the crossing is at 0 °C. Below it the water lies higher, by 22 J/mol for each degree. Salt pushes the line of the water down. Ice stays where it is, so the crossing moves to the left.

::: figure fig:osm-two-mu {fig=p3-11-mu-of-ice-and-brine width=0.95}
The chemical potential of water in three places, counted from that of ice. Pure water meets the ice at 0 °C. Salt water lies lower and meets it at −5 °C. Between −5 and 0 °C ice is the higher one of the two, and it melts.
:::

Go to −3 °C in the picture. Pure water lies above the ice there, so it would freeze. The salt water lies *below* the ice. So the ice goes into the salt water, a molecule at a time, and that is what you call melting. Nobody warmed it. At −3 °C the liquid was only a bad place for water as long as it was pure.

How much salt is needed at −5 °C? The line must come down by 108 J/mol. For this the water must hold 86 g of salt in each kilogram. The next pages derive such numbers.

## How strong is a solution? {#sec:osm-strength}

A litre of salt water shrinks when it gets cold, and its strength in moles per litre changes with it. Masses do not change. So for freezing points we count by mass.

::: definition def:osm-molality (Molality) {lean="none: a definition, with nothing to prove"}
The **molality** $b_\mathrm{B}$ of a solute B is its amount divided by the mass of the *solvent*:
$$ b_\mathrm{B} = \frac{n_\mathrm{B}}{m_\text{solvent}}. $$ {#eq:osm-molality}
Its unit is mol/kg.
:::

Mind the word *solvent*. To make sugar water of 1 mol/kg you take 342 g of sugar and 1000 g of water, and you get 1342 g of solution. In a thin solution the number is nearly the same as in moles per litre. In a strong one it is not: this sugar water has only 0.83 mol in a litre.

## How far does the freezing point fall? {#sec:osm-how-far}

::: derivation der:osm-freezing (The lowering of the freezing point) {lean="none: a balance of two potentials, then a series that is cut"}
*What we look for:* the temperature $T$ at which pure ice stands in balance with a solution. We call the freezing point of pure water $T_\mathrm{f}$ and the lowering $\Delta T = T_\mathrm{f} - T$.

*Step 1. Balance.* The potential of water is the same in the ice and in the solution (@eq:ice-equal):
$$ \mu_\text{ice}(T) = \mu_\mathrm{w}^*(T) + RT\ln a_\mathrm{w}. $$ {#eq:osm-balance}

*Step 2. The gap between pure water and ice.* One mole of ice that melts at $T$ gains $\mu_\mathrm{w}^* - \mu_\text{ice} = \Delta_\mathrm{fus}H - T\,\Delta_\mathrm{fus}S$. At $T_\mathrm{f}$ this gap is zero, so $\Delta_\mathrm{fus}S = \Delta_\mathrm{fus}H/T_\mathrm{f}$. Take both as constant. Then
$$ \mu_\mathrm{w}^*(T) - \mu_\text{ice}(T) = \Delta_\mathrm{fus}H\left(1 - \frac{T}{T_\mathrm{f}}\right) = \Delta_\mathrm{fus}H\,\frac{\Delta T}{T_\mathrm{f}}. $$

*Step 3. Put it into step 1.*
$$ -\ln a_\mathrm{w} = \frac{\Delta_\mathrm{fus}H\,\Delta T}{R\,T\,T_\mathrm{f}}. $$ {#eq:osm-freezing-exact}

*Step 4. Make it thin.* In a thin solution $a_\mathrm{w}$ is the mole fraction of the water, $1 - x$. With $x$ small, $-\ln(1 - x) \approx x$, and $x$ is the amount of the dissolved particles divided by the amount of water. In 1 kg of water there are $1/M_\mathrm{w}$ moles, so $x \approx M_\mathrm{w}\,b$, where $b$ counts *all* dissolved particles. The temperature hardly moves, so $T \approx T_\mathrm{f}$. This gives
$$ \Delta T = K_\mathrm{f}\,b, \qquad K_\mathrm{f} = \frac{R\,T_\mathrm{f}^2\,M_\mathrm{w}}{\Delta_\mathrm{fus}H}. $$ {#eq:osm-freezing}
:::

What went in? Step 1 is exact, and it holds as long as the ice is pure. Step 2 takes the heat of melting as constant. This costs under 2 percent at −5 °C and 7 percent at −20 °C, because water takes more heat for a degree than ice does. Step 4 needs a thin solution of particles that do not notice each other. It is the weak step, and @sec:osm-not-quite-two is about it.

::: example ex:osm-one-point-eight-six (A number that you can remember)
Water freezes at \qty{273.15}{K}, and one mole of ice takes 6.01 kJ to melt [@osborne1939]. How far does one mole of particles in one kilogram of water lower the freezing point?

$$ K_\mathrm{f} = \frac{\const[4]{R} \times (\qty{273.15}{K})^2 \times \qty{0.018015}{kg/mol}}{\qty{6010}{J/mol}} = \qty{1.86}{K.kg/mol}. $$

One mole in a kilogram, 1.86 K. *Is it right?* In the tables glucose, glycerol and urea in thin solutions give 1.86, 1.86 and 1.85 [@hall1928]. The three have nothing in common except that each molecule stays in one piece. And nothing in the formula knows them: $K_\mathrm{f}$ holds only numbers of water.
:::

So the name of the solute does not matter, only the count of its particles. A property of this kind has a name of its own. A **colligative property** of a solution depends on how many particles are dissolved in it, and not on what they are. In a thin solution there are four of them, and all four come from the same lower $\mu$: a lower vapour pressure (@eq:mix-lowering), a lower freezing point, a higher boiling point, and the osmotic pressure of @sec:osm-wall.

@fig:osm-freeze has the whole of this section in one picture. In the moving figure you pour salt and see where the lines cross.

::: figure fig:osm-freeze {fig=p3-11-freeze-the-brine width=1 interactive=p3-freeze-the-brine}
Ice and salt water of three strengths. Each line of water has its own crossing with the line of ice, and the crossing is the freezing point. The lines are computed from measured freezing points [@hall1928].
:::

*But wait.* The air is a solute too. Water that stands in the open holds a little nitrogen and oxygen, and it freezes 0.0024 K lower than water without air [@ioc2010]. The pressure of the air lowers the melting point by another 0.0075 K (@sec:ice-which-way). Together that is 0.01 K. It is the small step between the ice point at 0 °C and the triple point at 0.01 °C.

## And the steam? {#sec:osm-boiling}

Salt stays out of the steam as well. So the line of the steam does not move, and the line of the water comes down. @fig:osm-boil has the result: at the hot end the crossing goes to the *right*. Salt water boils at a higher temperature.

::: figure fig:osm-boil {fig=p3-11-boiling-goes-up width=1}
One lower line, two crossings. The lines of ice and steam stay. The line of the water goes down, so the liquid gains ground on both sides. The shift of the line is drawn much too large.
:::

The same four steps give $\Delta T = K_\mathrm{b}\,b$ with the boiling point and the heat of boiling in place of the others. For water $K_\mathrm{b} = 0.51$ K kg/mol, less than a third of $K_\mathrm{f}$ (@fig:osm-two-shifts). The line of steam is so steep that it cuts the two lines of water at nearly the same place. @exr:osm-why-less asks you to do it in formulas.

::: figure fig:osm-two-shifts {fig=p3-11-small-and-large-shift width=0.8}
What 1 mol of particles in 1 kg of water does to the two ends of the liquid.
:::

Cooks salt the water for pasta, with about 10 g for a litre. This is 0.17 mol of salt, or 0.34 mol of ions, and the water boils 0.17 K higher. The salt is there for the taste.

## Why does the salted cup get colder? {#sec:osm-cold-cup}

Now the two cups. In both there is ice with a wet surface, in a warm room.

In the plain cup ice and water have equal $\mu$ at 0 °C. Heat comes in from the room and melts a little ice, and the temperature stays.

In the salted cup ice and brine are at 0 °C too, for a moment. But the brine lies lower there. So the ice melts, and it does not wait for heat from the room. Melting takes 334 J for each gram, wherever that comes from. Here it comes from the cup itself, from the ice and the brine. They get colder. This goes on until the two lines meet, and they meet far below 0 °C (@fig:osm-cold).

::: figure fig:osm-cold {fig=p3-11-cold-while-it-melts width=1}
Why the melting cup is the colder one. At 0 °C the ice stands above the strong brine, and it melts. The heat for this comes out of the cup. The cup gets colder until the two are level.
:::

How cold can it get? Say that 100 g of ice stand at 0 °C, that 10 g of them melt, and that no heat comes in. This takes 3.3 kJ. To cool the rest by one degree you must take out about 0.2 kJ, so the cup falls by about 15 K. A tenth of the ice is enough for a hard frost. The salt has done what no warm thing could: it let the ice melt *and* made it colder.

The road does the same. The film under the grains gets colder than −5 °C, and then the ground and the air bring heat, and more ice melts. The salt decides that the ice melts. The heat still has to come from somewhere.

::: check chk:osm-crossing
@fig:osm-check-crossing shows the potentials of ice and of three liquids, A, B and C. All three are water with something in it, or without.

1. Which of the three is pure water?
2. At which temperatures do B and C freeze?
3. A lump of ice falls into liquid C, which has −4 °C. What happens to the ice? What happens in liquid B at the same temperature?
4. B holds 1 mol of particles in 1 kg. How many are in C?
:::

::: figure fig:osm-check-crossing {fig=p3-11-check-crossing width=0.85}
For @chk:osm-crossing. The line of ice is the zero line.
:::
