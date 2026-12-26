---
title: Burn It in a Box
---

## A closed box and some water {#sec:nut-box}

How do you measure the heat of a fire? You cannot put a thermometer into it. A flame of a candle and a burning house may have the same temperature, and they do not give the same heat. In P2 you met the way out: let the heat go into water, and look at the water (@eq:hea-cup). A cup of foam was enough there. For a fire one needs a better cup, because the smoke must not get away with a part of the heat.

@fig:nut-bomb shows the machine that is used. Its name is bomb calorimeter, and the name is worse than the thing. The "bomb" is a small vessel of thick steel with a lid. In it lies a weighed piece of the substance, and there is more oxygen than it needs. All around the vessel is water, a stirrer keeps it moving, and a good thermometer reads it. A thick coat keeps the room out.

::: figure fig:nut-bomb {fig=b2-01-field-bomb width=1}
A bomb calorimeter, cut open. What is inside the steel stays there, and only heat comes out. A drawing to look at: it is a machine of a laboratory, and this book does not say how to run one.
:::

The substance burns, and nothing leaves the steel. Neither the carbon dioxide nor the water gets out. Only heat passes through the wall. The box with its water warms up by $\Delta T$, and if its heat capacity is $C$, the heat is $C\,\Delta T$. *How does one know $C$?* One burns a substance whose heat is known, or one heats the box with an electric current and counts the joules.

Suppose that a machine has $C = 10.0$ kJ/K, a round number of ours. One gram of glucose burns in it, and the thermometer goes up by 1.56 K. So one gram gave 15.6 kJ. Look at how little the thermometer moves. This is why the people who do this work read a thousandth of a degree.

One small point for careful readers. The vessel is closed, so the gas inside cannot push anything back. A nut in the open air burns at constant pressure. The two heats differ a little if the reaction changes the number of gas molecules (@sec:hea-constant-pressure). For glucose, six molecules of gas go in and six come out, and there is no difference. For the fat of this chapter the difference is less than 0.2 percent. The tables have corrected for it already.

## From the mole to the gram {#sec:nut-mole-to-gram}

A chemist counts in moles, and a packet counts in grams. To go from one to the other, divide by the molar mass $M$:

$$ h = \frac{|\Delta_\mathrm{c} H|}{M} . $$ {#eq:nut-per-gram}

Here $\Delta_\mathrm{c} H$ is the enthalpy of combustion of one mole. It is negative, because heat goes out. On a packet nobody writes a minus sign, so $h$ is the plain size, in kJ/g.

::: example ex:nut-per-gram (Sugar and fat, for a mole and for a gram)
One mole of solid glucose gives 2805 kJ [@nistglucose2026] and has 180.16 g. One mole of palmitic acid, a piece of most fats, gives 9978 kJ [@nistpalmitic2026] and has 256.42 g. In both cases the water ends as a liquid.

- Glucose: $2805/180.16 = 15.6$ kJ/g.
- Palmitic acid: $9978/256.42 = 38.9$ kJ/g.

*Is it sensible?* For a mole, palmitic acid gives 3.6 times as much as glucose. For a gram it is 2.5 times as much. A part of the lead was only size: the molecule is larger. The rest is real, and we have to explain it.
:::

::: figure fig:nut-mole-gram {fig=b2-01-per-mole-per-gram width=1}
Four substances, for one mole and for one gram. The order is not the same on the two sides. Data: NIST Chemistry WebBook [@nistglucose2026; @nistpalmitic2026; @nistethanol2026; @nistalanine2026]. The values for a gram are computed with @eq:nut-per-gram.
:::

@fig:nut-mole-gram has two more substances. Ethanol is the alcohol of wine. Alanine is one of the amino acids, and it will stand for protein in this chapter. For a mole, alanine beats ethanol. For a gram it loses by far. *So which number tells you what a fuel is worth?* This depends on the question. If you count molecules, take the mole. If you carry the fuel on your back, take the gram.

## The oxygen counts too {#sec:nut-oxygen-counts}

Why does a gram of fat give 2.5 times as much as a gram of sugar? A common answer is that fat has more energy in it. This is no answer. It only says the same thing again, and besides it is not right. In P2 you have seen that the heat of a fire belongs to the *pair*, fuel and oxygen (@sec:hea-cheap-bond). The electron pairs of the $\ce{O2}$ are the weak ones. After the fire they are strong ones, in carbon dioxide and in water.

So count the oxygen. Look at the two formulas:

- glucose, $\ce{C6H12O6}$, needs 6 molecules of $\ce{O2}$, because it brings six oxygen atoms of its own;
- palmitic acid, $\ce{C16H32O2}$, needs 23, because it brings only two.

::: figure fig:nut-oxygen {fig=b2-01-where-the-oxygen-counts width=1}
One gram of glucose and one gram of palmitic acid before the fire. The oxygen that the substance has already is inside its box, and the oxygen that it needs from the air stands beside it. The areas are in proportion to the masses.
:::

In a gram of glucose more than half of the mass is oxygen, 53 percent. This oxygen has already formed its strong bonds, with carbon and with hydrogen. One can say that sugar is half burned before you light it. In palmitic acid 12 percent is oxygen, and nearly everything is still to do. A gram of it takes 90 thousandths of a mole of $\ce{O2}$ from the air, and a gram of glucose takes 33.

::: example ex:nut-heat-of-oxygen (Not for a gram of fuel, but for a mole of oxygen)
Divide the heat by the number of moles of $\ce{O2}$ that are used.

- Glucose: $2805/6 = 468$ kJ for each mole of $\ce{O2}$.
- Palmitic acid: $9978/23 = 434$ kJ.
- Ethanol: $1368/3 = 456$ kJ.
- Alanine, with 3.75 $\ce{O2}$: $1621/3.75 = 432$ kJ.

For a gram, the best and the worst of these four differ by a factor of 2.5. For a mole of oxygen they differ by 8 percent. *Is it sensible?* P2 found a slope of 418 kJ for each mole of $\ce{O2}$ with ten fuels, with water as vapour (@fig:hea-heat-per-oxygen). Here the water is a liquid, and so there is a little more.
:::

This little sum is the most useful one of the chapter. It says: *if you know how much oxygen is gone, you nearly know the heat, and you do not have to know the fuel.* Keep it in mind until @sec:nut-gas-and-heat. For a mixture of foods we shall use 460 kJ for one mole of $\ce{O2}$.

::: check chk:nut-which-fuel
@fig:nut-check-fuel has three substances with two carbon atoms each: ethane, ethanol and acetic acid. You need no table.

1. How many molecules of $\ce{O2}$ does one molecule of each need to burn?
2. Which one gives the most heat for a gram, and which one the least?
3. Take 440 kJ for one mole of $\ce{O2}$ and estimate the three heats for a gram. The molar masses are 30.07, 46.07 and 60.05 g/mol.
:::

::: figure fig:nut-check-fuel {fig=b2-01-check-which-fuel width=0.9}
For @chk:nut-which-fuel. Three substances with two carbon atoms. From left to right they bring no, one and two atoms of oxygen.
:::
