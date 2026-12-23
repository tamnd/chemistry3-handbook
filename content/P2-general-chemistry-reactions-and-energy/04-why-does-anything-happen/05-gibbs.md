---
title: One number for two ledgers
---

Take a cold pack in your hand. To know if its salt can dissolve, you need two entropies. The first belongs to the salt and its water, and the table of @sec:why-standard-entropies has it. The second belongs to everything around the bag: your hand, the air, the table under it. No table has the entropy of your hand. In this section you see that you do not need it.

## What the surroundings notice {#sec:why-gibbs-energy}

The surroundings do not know what happens in the bag. They notice one thing, the heat that they lose or gain. By @eq:why-surroundings this heat is $-\Delta H$, and $\Delta H$ is a property of the bag. So both parts of the total can be written with quantities of the system.

::: derivation der:why-gibbs (The total entropy, seen from the system) {lean="none: algebra on one line"}
The system has the same temperature $T$ and the same pressure before and after the change, and its surroundings have them too. It exchanges heat with them and pushes the air away, and it drives no motor. Put @eq:why-surroundings into @eq:why-total:
$$ \Delta S_\mathrm{total} = \Delta S - \frac{\Delta H}{T}. $$
From here on, $\Delta S$ without an index is the entropy change of the system. Multiply by $-T$:
$$ -T\,\Delta S_\mathrm{total} = \Delta H - T\,\Delta S. $$
The right side is the change of one quantity of the system, $G = H - TS$, at constant temperature:
$$ \Delta G = \Delta H - T\,\Delta S. $$ {#eq:why-gibbs}
The temperature in kelvin is a positive number. So the total entropy goes up when $\Delta G$ is below zero.
:::

The quantity $G$ is the **Gibbs energy**. The multiplication by $-T$ changes nothing in the physics. It gives $\Delta G$ the unit of an energy, so that you can put it beside $\Delta H$, and it turns the direction around: the total entropy goes up, and $G$ goes down. At constant temperature and pressure there are three cases.

- $\Delta G < 0$: the change can run by itself.
- $\Delta G = 0$: the two directions are in balance, as ice and water are at 0 °C.
- $\Delta G > 0$: the change does not run by itself. The opposite change can.

Try it on the ice. It takes in \qty{6007}{J/mol} and gains \qty{21.99}{J/(mol K)}. At 25 °C the product $T\,\Delta S$ is 6556 J/mol. This is more than 6007, and $\Delta G$ is −550 J/mol. At −10 °C it is 5787 J/mol, which is less, and $\Delta G$ is +220 J/mol. In @fig:why-gibbs-lines you see both cases as the gap between two lines.

::: figure fig:why-gibbs-lines {fig=p2-04-gibbs-lines width=1 interactive=gibbs-lines}
One mole of ice that melts. The enthalpy change is a level line, and $T\,\Delta S$ rises with the temperature. The gap between them is $\Delta G$. Left of the crossing at 0 °C it is positive, and right of it negative. Both $\Delta H$ and $\Delta S$ are taken as constant.
:::

These are the results of @sec:why-surroundings in another unit. There the total at 25 °C was +1.84 J/(mol K). Multiply it by $-T$, and you are back at −550 J/mol. If you ever doubt a sign of $\Delta G$, go back to the two entropies.

The name can lead you to a wrong picture. $\Delta G$ is not a second heat that you could measure with a thermometer in the bag. That heat is $\Delta H$. The Gibbs energy is the entropy of everything, written in joules and with the sign turned around.

## The cold pack runs {#sec:why-cold-pack}

A small circle on $\Delta G^\circ$ has the same meaning as on $\Delta H^\circ$. Gases have a pressure of 1 bar, liquids and solids are pure, and dissolved particles have 1 mole in a litre.

::: example ex:why-cold-pack (A salt that dissolves and cools)
Ammonium nitrate dissolves in water:
$$ \ce{NH4NO3(s) -> NH4+(aq) + NO3-(aq)}. $$
The enthalpies of formation in [@wagman1968] give
$$ \Delta H^\circ = (\qty{-132.51}{} - \qty{207.36}{} + \qty{365.56}{})\ \unit{kJ/mol} = \qty{25.69}{kJ/mol}, $$
and the entropies give
$$ \Delta S^\circ = (\qty{113.4}{} + \qty{146.4}{} - \qty{151.08}{})\ \unit{J/(mol K)} = \qty{108.7}{J/(mol K)}. $$
Change the joules to kilojoules before you subtract. At 25 °C
$$ T\,\Delta S^\circ = \qty{298.15}{K} \times \qty{0.1087}{kJ/(mol K)} = \qty{32.41}{kJ/mol}, $$
$$ \Delta G^\circ = \qty{25.69}{kJ/mol} - \qty{32.41}{kJ/mol} = \qty{-6.72}{kJ/mol}. $$
The salt dissolves by itself, and it takes 25.69 kJ for each mole from the water and from your hand.
:::

@fig:why-cold-pack-ledger shows the balance. The ions of the crystal had fixed places. In the water they go everywhere, and there are far more ways to do that. This gain pays for the entropy that your hand loses.

::: figure fig:why-cold-pack-ledger {fig=p2-04-cold-pack-ledger width=0.8}
The ledger of the cold pack in kJ/mol at 25 °C. The first bar goes up by $\Delta H^\circ$. The second starts there and goes down by $T\,\Delta S^\circ$. It ends below zero, at $\Delta G^\circ$.
:::

## The formation of water {#sec:why-water-forms}

Tables also give $\Delta_\mathrm{f}G^\circ$, the Gibbs energy of formation from the elements. You use it in the same way as $\Delta_\mathrm{f}H^\circ$ in Chapter 3, and it is zero for an element in its usual form. So there are two roads to $\Delta G^\circ$, and you can check one with the other.

::: example ex:why-water-forms (Two roads to one number)
Hydrogen and oxygen form water:
$$ \ce{H2(g) + 1/2 O2(g) -> H2O(l)}. $$
First road: $\Delta H^\circ = \qty{-285.83}{kJ/mol}$, and the entropies give
$$ \Delta S^\circ = (\qty{69.91}{} - \qty{130.68}{} - \qty{102.57}{})\ \unit{J/(mol K)} = \qty{-163.34}{J/(mol K)}. $$
Gas disappears, so the system loses entropy. At 25 °C
$$ T\,\Delta S^\circ = \qty{298.15}{K} \times \qty{-0.16334}{kJ/(mol K)} = \qty{-48.70}{kJ/mol}, $$
$$ \Delta G^\circ = \qty{-285.83}{kJ/mol} + \qty{48.70}{kJ/mol} = \qty{-237.13}{kJ/mol}. $$
Second road: the table has $\Delta_\mathrm{f}G^\circ(\ce{H2O(l)}) = \qty{-237.13}{kJ/mol}$ [@wagman1968]. The two elements have zero, so this is $\Delta G^\circ$ of the reaction.
:::

The cold pack takes in heat and the hydrogen flame gives it out, and both changes run by themselves. Their $\Delta H$ have opposite signs, and so have their $\Delta S$. Only $\Delta G$ is negative in both.

Now a new question. The reaction gives 285.83 kJ. Could a motor turn all of it into work? If it did, no heat would reach the surroundings, and they would gain no entropy. But each mole of water loses 163.34 J/K, and the total would go down. The second law forbids it. So the surroundings must get at least the heat $T \times \qty{163.34}{J/(mol K)}$, which is 48.70 kJ/mol. The rest is free to do work: 237.13 kJ/mol. In general, the most work that a change can do at constant temperature and pressure, besides pushing the air away, is $-\Delta G$. @fig:why-water-ledger shows the two parts.

::: figure fig:why-water-ledger {fig=p2-04-water-ledger width=1}
What happens to the 285.83 kJ when a mole of water forms at 25 °C. In a flame all of it becomes heat. In the best possible machine 237.13 kJ become work, and 48.70 kJ still go to the surroundings as heat. No machine gets more.
:::

A flame does no work at all. A fuel cell runs the same reaction with a wire in between and gets part of the 237.13 kJ as electric work. Chapter 11 builds a cell and measures $\Delta G$ with a voltmeter.

## How a body stays in shape {#sec:why-living}

A seed becomes a tree, and a child grows. Air, water and food turn into cells. The carbon in the wood of the tree was carbon dioxide in the air before. Now its atoms are tied into large molecules that stay in one place, and that leaves them far fewer ways than a gas has. So the entropy of these atoms went down. Some say that life breaks the second law. They forget the surroundings.

Do the sum for a day of your own. Say that you eat food with 8400 kJ, that your mass stays the same, and that you sit in a room at 20 °C. Then these 8400 kJ leave you as heat in the end, and the room gains

$$ \Delta S_\mathrm{surr} = \frac{\qty{8.40e6}{J}}{\qty{293.15}{K}} = \qty{28.7}{kJ/K}. $$

Is this much? Compare it with a drastic change. A body has about 40 kg of water in it, which is 2220 mol. If all of it froze to ice, it would lose $2220 \times \qty{21.99}{J/K} = \qty{48.8}{kJ/K}$. Your room gains more than that every two days. @fig:why-living-balance has the two numbers.

A living thing is not a closed box. It takes in food and gives out heat, and the total entropy goes up all the time. When the food stops, the change runs the other way: the large molecules fall apart into small ones, which have more ways.

::: figure fig:why-living-balance {fig=p2-04-living-balance width=1}
A person who eats 8400 kJ in a day and keeps the same mass. The heat gives the room 28.7 kJ/K each day. The second bar is the entropy that 40 kg of water would lose if it froze, 48.8 kJ/K.
:::

## What the sign does not tell you {#sec:why-gibbs-limits}

Hydrogen and oxygen can stand together in a flask of a laboratory at room temperature, and nobody sees water form. The mixture still explodes with one spark, so this is not a flask for a home. A value of −237 kJ/mol does not set the gases on fire. $\Delta G$ compares the end with the start, and it says nothing about the way between them or how long it takes. That is why the list says "can run". Chapter 6 is about the time.

The second limit is the small circle. $\Delta G^\circ$ belongs to pure substances, to gases at 1 bar and to 1 mole in a litre. The water in your cold pack starts with no ions in it, and air holds much less water vapour than 1 bar of it. Then $\Delta G$ differs from $\Delta G^\circ$, and near zero even the sign can change. Chapter 5 has the correction.

::: check chk:gibbs
1. A change has $\Delta H = \qty{10}{kJ/mol}$ and $\Delta S = \qty{50}{J/(mol K)}$. Does it run by itself at 100 K? And at 300 K?
2. Water evaporates: $\Delta H^\circ = \qty{44.01}{kJ/mol}$ and $\Delta S^\circ = \qty{118.9}{J/(mol K)}$. Compute $\Delta G^\circ$ at 25 °C. The sign seems to say that a wet towel never dries. What is wrong?
3. A friend says: "Water in the freezer loses entropy when it turns into ice, so its $\Delta G$ must be positive." Which part did the friend forget?
4. A battery has $\Delta H = \qty{-180}{kJ/mol}$ and $\Delta G = \qty{-200}{kJ/mol}$. How can it do more work than the energy that the reaction gives?
:::
