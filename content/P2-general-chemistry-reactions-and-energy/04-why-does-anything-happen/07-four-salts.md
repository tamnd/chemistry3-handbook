---
title: Four salts and a thermometer
---

**Not yet tested by a person.** We planned this lab with a table of data and a small program. Nobody has stirred these cups for the book yet, so each reading that we print here is simulated.

## The question

Do substances dissolve because they give out heat? You take four white powders from the kitchen and the pharmacy, and all four dissolve in water. If heat is the reason, each cup must get warm.

Write your prediction before you start. The cup with ______ gets warmer, and the cup with ______ gets colder, because ______.

::: lab lab:why-four-salts (Four salts in water) {kind=home kit=kitchen,pharmacy,measuring materials="salt 15 g, baking-soda 9 g, washing-soda 15 g 10 %, epsom-salt 15 g, water, gloves 2 pieces, safety-glasses 2 pieces"}

You dissolve one powder at a time in 50 g of water and read the thermometer. Each powder gets three runs, so there are twelve in all.

::: safety {ghs=GHS07}

- **Wear:** safety glasses for everybody at the table, from the first powder to the last rinse. One person handles the washing soda and wears the gloves for it. Its powder and its solution irritate the eyes and the skin. That is what the exclamation mark (GHS07) on the pack says.
- **One salt in one cup, never two together.** Take pure washing soda, not a washing powder with other things in it. Nothing else from the cleaning cupboard comes near the cups.
- **No old thermometer with mercury in it.** When the glass breaks, the vapour is poisonous.
- **Do not blow or shake the powders.** Pour them from a folded paper, close to the water.
- **Not for food.** Nobody tastes a powder or a solution. Epsom salt is a medicine too. Cups and spoons of this lab do not go back to the kitchen.
- **The scale and the thermometer:** one with a display can have a button battery in it, and a small child who swallows a button battery can be badly hurt within two hours [@poisoncontrolbattery2026]. So the lid of the battery stays closed, and after the lab both go where no small child can reach them. If a child has swallowed one, call the emergency number at once, and do not make the child vomit.
- **Throw away:** pour each cup down the sink with water before you fill the next one.
- **In an eye:** rinse at once with running water, for at least 15 to 20 minutes, and take out contact lenses. Then call the poison centre [@poisoncontrol2026].
- **On the skin:** wash it off with much water. **Swallowed:** rinse the mouth, and call the poison centre [@pubchem2026].
- **Under 14 years:** an adult stays at the table.
- **If something goes wrong, call the poison centre or the emergency number of your country.** Write the number here before you start: ______

:::

**On the table.** @fig:why-lab-setup has everything. Two light paper cups, one inside the other, hold the water. The scale shows 0.01 g and the thermometer 0.1 °C.

**One run.**

1. Weigh 50.0 g of water from the jug into the inner cup.
2. Fold a paper and weigh the powder on it: 5.00 g of table salt, Epsom salt or washing soda, and 3.00 g of baking soda. Take less of the baking soda, because it dissolves slowly.
3. Stir the water for a minute, with the spoon and not with the thermometer, whose thin end breaks easily. Write down the temperature at the *start*.
4. Pour in the powder and go on stirring. Add the washing soda in small portions, because it can cake into a hard lump.
5. Read the thermometer each 15 seconds for 3 minutes. Write down the reading that is *farthest* from the start.
6. Look at the bottom. If powder is left, write that down too.
7. Rinse the cup and the spoon and dry them.

::: figure fig:why-lab-setup {fig=p2-04-lab-setup width=1}
Everything for the lab, on one scale. The powders and the jug of water stand on the table for an hour before you start, so that all of them have the temperature of the room.
:::

| Powder | Mass, g | Start and farthest, °C, simulated | Mean change, K | Your mean change, K |
| ------- | --- | ------------ | ---- | ---- |
| Table salt, $\ce{NaCl}$ | 5.00 | 21.8 to 20.6; 21.7 to 20.5; 22.6 to 21.2 | −1.3 | |
| Epsom salt, $\ce{MgSO4.7H2O}$ | 5.00 | 21.6 to 20.3; 21.7 to 20.3; 22.6 to 21.0 | −1.4 | |
| Baking soda, $\ce{NaHCO3}$ | 3.00 | 22.4 to 19.7; 22.1 to 19.3; 22.6 to 19.8 | −2.8 | |
| Washing soda, dry, $\ce{Na2CO3}$ | 5.00 | 22.1 to 27.5; 22.2 to 27.4; 22.4 to 27.7 | +5.3 | |
| or its crystals, $\ce{Na2CO3.10H2O}$ | 5.00 | 22.3 to 17.8; 22.3 to 17.8; 22.1 to 17.5 | −4.5 | |

The program took each enthalpy from a table, let 3 percent of the heat leak, and added a random scatter of 0.1 K to each reading. Two kinds of washing soda are in the shops, and your thermometer tells you which one you have. If its cup gets warm, you have the dry powder. If its cup gets cold, you have the crystals. Then use the row and the molar mass of the crystals from here on.

:::

## What you see, what the particles do, what the symbols say

**You see:** white powder that goes away in clear water. One cup may get warm. The others get cold, by one to five degrees, and nobody has put anything cold into them.

**The particles:** in the powder, ions of opposite charge sit side by side. To pull them apart costs energy. Water molecules turn to each ion and hold it, and this pays energy back. The balance can fall on either side. When the pay is too small, the rest comes out of the motion of all the particles, and the cup gets cold.

**The symbols:** all four changes run by themselves, so $\Delta G$ is below zero in each cup. A cup that gets cold has $\Delta H > 0$. Then

$$ \Delta G = \Delta H - T\,\Delta S < 0 \qquad \text{gives} \qquad \Delta S > \frac{\Delta H}{T}. $$ {#eq:why-lab-bound}

You read a thermometer, and you learn how much the entropy must have grown, at the least.

## The analysis

@fig:why-lab-four-salts has the twelve simulated runs, and three more for the crystals.

::: figure fig:why-lab-four-salts {fig=p2-04-lab-four-salts width=1}
The change of the temperature in three runs for each powder. **Simulated.** Put your own points beside them.
:::

1. **The answer to the question.** For each powder compute the mean of the three changes. One reading is good to about 0.1 K, so a change is good to 0.14 K and the mean of three to 0.08 K. Is one cup colder by more than its uncertainty? One such cup is enough to say no.
2. **The heat for one mole.** The cup itself takes 15 J/K, by the estimate of Chapter 3. So for 5 g in 50 g of water $C_p = 55\ \text{g} \times 4.18\ \text{J/(g K)} + 15\ \text{J/K} = 245\ \text{J/K}$. For the 3 g of baking soda it is 237 J/K. The molar masses in g/mol: table salt 58.44, Epsom salt 246.47, baking soda 84.01, dry washing soda 105.99, its crystals 286.14. Use $\Delta H = -C_p\,\Delta T/n$.
3. **The least entropy.** Divide each $\Delta H$ by 298 K. By @eq:why-lab-bound, $\Delta S$ is larger than the result.

| Powder | $\Delta H$ of the simulated set, kJ/mol | $\Delta H$ from the table, kJ/mol | $\Delta S$ is more than, J/(mol K) | Your $\Delta H$, kJ/mol |
| ----- | --- | --- | --- | --- |
| Table salt | 3.6 ± 0.2 | 3.3 | 12 | |
| Epsom salt | 17.3 ± 1.0 | 17.0 | 58 | |
| Baking soda | 18.3 ± 0.5 | 18.5 | 61 | |
| Washing soda, dry | −27.5 ± 0.4 | −28.3 | −92 | |
| or its crystals | 63.5 ± 1.1 | 66.7 | 213 | |

The third column holds for the strength of *your* solution [@wagman1968, parts 6 and 8]. With much more water Epsom salt has 11.8 kJ/mol, and in your cup it has 17.0. In a strong solution the ions still feel each other, and ions with two charges feel each other most. A good cup can see this difference, as @fig:why-lab-enthalpy-compare shows.

::: figure fig:why-lab-enthalpy-compare {fig=p2-04-lab-enthalpy-compare width=0.8}
The enthalpy from the cup against the one from the table. On the line the two agree. The filled points take the table for the strength of the solution in the cup. The open circle is Epsom salt with the value for much water, and it misses the line. **Simulated**; the bars for one standard error are hardly larger than the points.
:::

**What your data rule out.** Cold cups rule out the idea that things dissolve because they give out heat. They do not say what the reason is. They only say that something else must count, and how much it must count at the least.

**Errors that a repeat does not show.** Heat leaks in each run in the same direction, so all the simulated values for large changes come out too near to zero. A cup that takes 25 J/K and not 15 moves each result by 4 percent. Powder that stays at the bottom makes the change too small.

## Two surprises in the table {#sec:why-lab-surprises}

**The dry soda.** The table gives $\Delta S^\circ = 2 \times 59.0 - 56.9 - 134.98 = -73.9$ J/(mol K). A crystal goes to pieces, its ions swim in all directions, and the entropy goes *down*. Small ions with much charge hold the water around them in place, and this costs more ways than the ions win. The soda dissolves because its heat gives the room more entropy than the solution loses. A person who thinks of entropy as a mess gets the sign wrong here.

**The Epsom salt.** With the values of the table, $\Delta G^\circ$ is about $+12$ kJ/mol. That is above zero, and still the salt dissolves in front of you. Remember the small circle. It stands for a solution with 1 mol/L of each ion, computed as if the ions did not feel each other. In your cup there is less salt than that, and the ions do feel each other. Both make $\Delta G$ smaller than $\Delta G^\circ$. Chapter 5 shows how to count the first of the two.

## It did not work?

No reader has sent a result yet. These are the causes that we expect.

- **The washing soda gives a small change, or none.** It may be neither dry nor full of water. Crystals that lie open lose water, and dry powder takes some up. Somewhere between the two, warm and cold cancel.
- **The temperature creeps and does not stop.** The powder dissolves too slowly. Stir more. Baking soda, table salt and Epsom salt can be crushed between two spoons before you weigh them. Do not crush the washing soda, because its dust irritates.
- **The three runs differ by more than 0.4 K.** The water or the powder was not at the temperature of the room. Wait longer before the next one.

## Change one thing

- Take 2.50 g and then 7.50 g of table salt. Is the change proportional to the mass?
- Take citric acid, 5.00 g in 50 g of water. The report behind our table has no value for it, so you find it with your cup. The powder irritates the eyes, so everybody at the table keeps the glasses on. It foams with baking soda and washing soda, so it gets a clean cup of its own.
- Crush the Epsom salt to a fine powder. What changes: the lowest temperature, or the time until you see it?
