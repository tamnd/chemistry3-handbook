---
title: The cup
---

Two paper cups, one inside the other. The inner one is half full, and a thermometer goes through a hole in the lid, as in @fig:hea-cup-setup. This is a machine that measures enthalpy. How can so cheap a thing measure energy? (You can build one like it in @lab:hea-two-cups. Read its safety box first.)

::: figure fig:hea-cup-setup {fig=p2-03-cup-setup width=1}
A calorimeter from the kitchen, in section. The air between the cups holds the heat back. The second hole lets a gas out, so the pressure inside is that of the room.
:::

The trick is to let almost no heat cross the border. Draw the border around the liquid and the inner cup. For a minute or so we take the heat that crosses it as zero, as in the thermos bottle of the first section. The pressure is constant, so @eq:hea-q-is-dh says that the enthalpy of everything inside stays the same.

But two things happen inside. The reaction changes the substances, and the temperature changes. Think of them one after the other. First the reaction runs at the starting temperature, and the enthalpy changes by $\Delta H_\mathrm{sys} = \xi\,\Delta H$. Then the finished mixture warms by $\Delta T$, and this needs $C_p\,\Delta T$. The two together are zero:
$$ \xi\,\Delta H + C_p\,\Delta T = 0. $$
Solve this for the one thing that you want:
$$ \Delta H = -\frac{C_p\,\Delta T}{\xi}. $$ {#eq:hea-cup}

The minus sign is right. When the cup gets warm, $\Delta T$ is positive, and the reaction is exothermic. The method has the name **calorimetry**, and a vessel for it is a [calorimeter]{.idx}.

## Two, twenty or two hundred? {#sec:hea-two-twenty}

At the start of the chapter you guessed how warm a cup with 3 percent peroxide gets. Now we can work it out. Each hydrogen peroxide falls apart into water and oxygen, and the yeast makes this fast.

::: example ex:hea-peroxide (A cup of peroxide)
You have \qty{100}{g} of a solution with 3.00 percent of \ce{H2O2}, whose molar mass is \qty{34.01}{g/mol}. How much does it warm up?

The table has $-191.17$ kJ/mol for \ce{H2O2} in water and $-285.83$ for liquid water. Oxygen is an element and has zero. So for \ce{H2O2(aq) -> H2O(l) + 1/2 O2(g)}
$$ \Delta H^\circ = \qty{-94.66}{kJ/mol}. $$
The extent, when all the peroxide has reacted, is
$$ \xi = \frac{\qty{3.00}{g}}{\qty{34.01}{g/mol}} = \qty{0.0882}{mol}. $$
The liquid takes heat almost as water does, and its heat capacity is
$$ C_p = \qty{100}{g} \times \qty{4.18}{J/(g K)} = \qty{418}{J/K}. $$
Turn @eq:hea-cup around for the rise:
$$ \Delta T = \frac{\xi \times \qty{94.66}{kJ/mol}}{C_p} = \qty{20.0}{K}. $$
:::

Twenty it is. We used the table before we said where such a table comes from. That is the subject of @sec:hea-where-numbers-come-from.

Two hundred is impossible here for a reason that needs no table. Long before that the water would boil, and a calm bottle from the pharmacy would be a boiler. Two would be right for a solution of 0.3 percent.

::: pitfall pit:hea-which-mass (Which mass?)
The heat of 3 g of peroxide warms all 100 g of the liquid. So the 100 g belong into $C_p$, and the 3 g into $\xi$. If you put the 3 g into both places, you get a rise of more than 600 K.
:::

## The cup leaks {#sec:hea-leak}

Now look at real life, or close to it. We gave the program `coffee-cup` a cup that takes a little heat itself and loses some to the room.

::: simulation sim:hea-coffee-cup (A cup with a leak) {sim=coffee-cup}
The cup holds the 100 g of @ex:hea-peroxide, and the program knows $\Delta H = -94.66$ kJ/mol. In each second 3 percent of the peroxide that is left falls apart. The cup and the thermometer take \qty{15}{J/K}, so $C_p$ is \qty{433}{J/K}. For each kelvin above the room the cup loses 0.15 J in a second. These last three numbers are our choice, for a light cup with a lid. The program then reads its thermometer each 10 s, with a scatter of 0.1 K.
:::

@fig:hea-cup-curve has its readings.

::: figure fig:hea-cup-curve {fig=p2-03-cup-curve width=0.8}
The temperature in the peroxide cup. **Simulated** with `coffee-cup`: no person has mixed this cup for the book yet. The dashed line at 39.3 °C is where a cup with no leak would end.
:::

The highest reading is 38.4 °C. A rise of 18.4 K gives $\Delta H = -90.3$ kJ/mol, and the program started from $-94.66$. The error of 5 percent has one direction. While the reaction was still running, heat was already on its way out. Of 8.35 kJ, only a part is in the liquid at the end, as @fig:hea-cup-balance shows.

::: figure fig:hea-cup-balance {fig=p2-03-cup-balance width=0.8}
Where the heat is after six minutes, from the same simulation. The width of each stream is its energy.
:::

You can make the leak smaller with a better lid, but never zero. Can you find out what the cup would have shown with no leak? The answer is in the readings, in the part that looks boring.

::: derivation der:hea-loss-correction (The line drawn back) {lean="none: a balance of energy with an estimate, no exact statement"}
We assume that the cup loses heat in proportion to $T - T_\mathrm{room}$, that is, to how much warmer it is than the room. This is Newton's law of cooling.

Wait until the reaction is over. Then the loss is all that happens, and the temperature falls. In our cup $T - T_\mathrm{room}$ goes only from 18 K to 17 K while we watch. So the loss in each second hardly changes, and the readings lie almost on a straight line.

Now think of a second cup, with the same leak and a reaction that takes no time. At the moment of mixing, $t = 0$, it jumps to the temperature that we look for. From there it cools along the line. Later the two cups show almost the same, since both have the same liquid and the same leak.

So draw the line through the late readings, and follow it back to $t = 0$. The temperature there is that of a cup with no leak.
:::

@fig:hea-drawn-back-line does it with the 19 readings from 180 s on. The line falls by 0.38 K in each minute and meets the axis at 39.5 °C, with a standard error of 0.1 K. This is a rise of 19.5 K, and @eq:hea-cup gives $\Delta H = -95.5$ kJ/mol. The error is now 1 percent, and most of it is chance, from the scatter of the thermometer. The method also has small errors of its own, and @exr:hea-slow-reaction finds them.

::: figure fig:hea-drawn-back-line {fig=p2-03-drawn-back-line width=1}
The upper part of @fig:hea-cup-curve, and the line through the readings from 180 s to 360 s. The highest reading is 1.1 K too low. **Simulated.**
:::

This does not test the table. The program put $-94.66$ in, and we got it out again. It tests the method, and that is what a simulation is good for: you know the true answer.

## What the line does not repair {#sec:hea-line-limits}

- **A slow reaction.** The line needs readings from after the end of the reaction. Let only 1 percent react in each second, and at 180 s one sixth of the peroxide is still there. The same line then gives $-71$ kJ/mol. The sign of this trouble is a curve that is still rising or bends where you want a straight line. Then you wait longer.
- **The cup itself.** Its 15 J/K are part of $C_p$. Without them the result is 3.5 percent too small. You can measure them. Pour \qty{100}{g} of water of 40.0 °C into the empty cup at 20.0 °C. If the water comes to 39.3 °C, it has given \qty{293}{J} to a cup that warmed by 19.3 K, and this is about 15 J/K.
- **The wet gas.** The oxygen leaves with water vapour in it, and to make this vapour took heat. For the 1.1 L of oxygen from our cup we estimate about 0.1 kJ, or one percent. The simulation has no such term, and the late readings do not show it.

With a kitchen thermometer and scale you can hope for an error of 5 to 15 percent. This is our estimate from the parts above. The home lab of this chapter (@lab:hea-two-cups) puts it to the test.

## Cold, warm and closed {#sec:hea-three-uses}

The same equation works for a cup that gets cold. You can also use it to plan.

::: example ex:hea-cold-pack (How much salt is in a cold pack?)
A pack holds 200 g in all and goes from 20 °C to 5 °C. How much ammonium nitrate must be in it? This is a sum on paper and not a thing to build. The packs come from a factory, and they stay closed.

For \ce{NH4NO3(s) -> NH4+(aq) + NO3-(aq)} the table gives $\Delta H^\circ = \qty{25.69}{kJ/mol}$. The energy that the salt must take from the motion of the particles is
$$ \qty{200}{g} \times \qty{4.18}{J/(g K)} \times \qty{15}{K} = \qty{12.5}{kJ}. $$
This needs the extent $\xi = \qty{12.5}{kJ} / \qty{25.69}{kJ/mol} = \qty{0.487}{mol}$. With \qty{80.04}{g/mol} the mass is
$$ m = \xi \times \qty{80.04}{g/mol} = \qty{39}{g}. $$
That is a fifth of the pack. The table value is for a solution with much water, and so is the 4.18. For so strong a solution the answer is a first guess, and a maker would test it.
:::

The next one holds a surprise. It belongs in a school laboratory, with glasses on, because both liquids harm the eyes.

::: example ex:hea-neutral (One reaction in many bottles)
A teacher mixes \qty{50.0}{mL} of hydrochloric acid with \qty{50.0}{mL} of sodium hydroxide, both \qty{0.500}{mol/L}. How much warmer does it get? What reacts is \ce{H+(aq) + OH-(aq) -> H2O(l)}, with $\Delta H^\circ = \qty{-55.84}{kJ/mol}$. The extent is
$$ \xi = \qty{50.0}{mL} \times \qty{0.500}{mol/L} = \qty{0.0250}{mol}. $$
All 100 g warm up, with $C_p = \qty{418}{J/K}$:
$$ \Delta T = \frac{\xi \times \qty{55.84}{kJ/mol}}{C_p} = \qty{3.3}{K}. $$
:::

What about nitric acid, or potassium hydroxide? The table predicts the same 3.3 K for all strong acids and strong bases in much water. But it has no choice. It gives each ion one value of its own, so the ions that only watch drop out of the sum. This is no evidence. A measurement would be: if the thermometer shows the same rise in all these cups, that is a strong sign that one and the same reaction runs in them.

And a candle, or a slice of bread? They need oxygen and a flame, so no paper cup will do. For them there is a vessel of thick steel, filled with oxygen under pressure, that stands in water. It is called a [bomb calorimeter]{.idx}, and the point of the thick steel is that it does not burst. @fig:hea-calorimeter-bomb has its parts.

::: figure fig:hea-calorimeter-bomb {fig=p2-03-calorimeter-bomb width=1}
A bomb calorimeter in section, with the parts that Jessup names in a paper of 1942 [@jessup1942]. A drawing for the idea, not to scale and not a plan: such a vessel is for trained people only.
:::

It is the cup again, made as well as people can make it. The jacket has a constant temperature, so the leak is small and follows the rule of our derivation. Jessup too corrected his temperatures with Newton's law of cooling. The heat capacity of the whole thing was not added up from its parts. He put in a known amount of electric energy and read the thermometer. In one series 13 runs lay between 13,730.8 and 13,733.6 joules for each kelvin, in the joule of that time. They differ by one part in five thousand. Then he burned about 1.5 g of benzoic acid, which gives 26.43 kJ for each gram, and the calorimeter warmed by about 3 K. Your cup is wrong by one part in ten or twenty. The idea is the same.

One difference is left. The bomb has a fixed volume, so its heat is $\Delta U$ and not $\Delta H$. You know from the last section how to get from one to the other.

::: check chk:the-cup
1. A powder dissolves in 150 g of water, and the thermometer falls by 2.0 K. Is $\Delta H$ positive or negative? How large is the heat that would bring the cup back to the start?
2. A sum on paper: suppose that the cup held \qty{200}{g} of the peroxide solution in place of 100 g. How large is $\Delta T$ now, with no leak?
3. A friend draws the line through the readings from 60 s to 150 s. Why is that wrong?
4. Someone forgets the lid. Which of the three changes: $\Delta H$ of the reaction, the slope of the line at the end, the place where the line meets the axis?
5. In @ex:hea-neutral you use 100 mL of each solution. Does the mixture get warmer than before?
:::

A cup works when a reaction is quick and runs near the temperature of the room, and when nothing else happens beside it. Many reactions fail this test. Carbon that burns in too little air gives two gases at once, carbon monoxide and carbon dioxide, and no thermometer can tell the two heats apart. How do you measure a reaction that you cannot run?
