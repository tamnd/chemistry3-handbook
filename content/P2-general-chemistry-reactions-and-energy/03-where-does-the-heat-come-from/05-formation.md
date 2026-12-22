---
title: One station for all
---

Look at an equation again, the one of a gas flame: $\ce{CH4 + 2O2 -> CO2 + 2H2O}$. What do its two sides have in common? The molecules are different, and even their number may change. But the atoms are the same, of the same kinds and in the same numbers. That is what a balanced equation promises.

So there is a station on the route between any two sides that is never wrong. Take everything apart into the elements: carbon as graphite, hydrogen and oxygen as gases. Then put the new substances together from them. @fig:hea-formation-route does this for the flame. Nothing is left over in the middle and nothing is missing, because the equation is balanced.

::: figure fig:hea-formation-route {fig=p2-03-formation-route width=1}
Two routes from methane to what comes out of its flame. The upper route goes over the elements. The one carbon atom stands for graphite, which is a solid with no end. A bookkeeping route: no flame works like this.
:::

You need two numbers for the upper route, one for each arrow. And here comes the gain. To take methane apart into its elements is the reverse of making it from them. So you need, for each substance, only one number: the enthalpy change when it forms from its elements. Measure it once, write it into a table, and every reaction with this substance can use it.

::: definition def:hea-formation (Enthalpy of formation) {lean="none: a definition, with nothing to prove"}
The **enthalpy of formation** $\Delta_\mathrm{f}H^\circ$ of a substance is $\Delta H^\circ$ of the reaction that makes one mole of it, and nothing else, from the elements. Each substance is in its standard state, and each element is in the form that is stable at 25 °C. The unit is kJ/mol.
:::

The tables make one exception. Phosphorus gets its zero in the white form, although this is not the most stable one [@wagman1968, Introduction].

You know two of these already. Hydrogen that burns to liquid water has $-285.83$ kJ/mol, and carbon that burns to carbon dioxide has $-393.51$ kJ/mol. They are heats of burning and enthalpies of formation at the same time.

An element makes itself from itself, and nothing happens. So $\Delta_\mathrm{f}H^\circ$ of oxygen gas is zero, and so is that of graphite. This does not mean that oxygen has no energy. The elements are our sea level. We count each height from there, and as the elements drop out of every balanced equation, no result depends on this choice. Only the stable form gets the zero. Ozone is an element too, but its value is $+142.7$ kJ/mol.

## Products minus reactants {#sec:hea-products-minus-reactants}

Now we turn the route into a formula. Chapter 1 gave each substance J a number $\nu_\mathrm{J}$ in the equation: positive for what forms, negative for what is used up.

::: derivation der:hea-formation (A reaction from its table values) {lean="none: a sum in two parts, with the physics in Hess's law"}
Let the equation run once, for one mole.

*First step, down to the elements.* A reactant J has a negative $\nu_\mathrm{J}$, and $-\nu_\mathrm{J}$ moles of it come apart. To make one mole would take $\Delta_\mathrm{f}H^\circ_\mathrm{J}$. To take it apart has the other sign. So this step has
$$ \Delta H^\circ_1 = \sum_\text{reactants} (-\nu_\mathrm{J})\,(-\Delta_\mathrm{f}H^\circ_\mathrm{J}) = \sum_\text{reactants} \nu_\mathrm{J}\,\Delta_\mathrm{f}H^\circ_\mathrm{J}. $$
*Second step, up to the products.* Of each product $\nu_\mathrm{J}$ moles form, from the elements of the first step:
$$ \Delta H^\circ_2 = \sum_\text{products} \nu_\mathrm{J}\,\Delta_\mathrm{f}H^\circ_\mathrm{J}. $$
The equation is balanced, so the elements that the first step leaves are the ones that the second step needs. The two steps add up to the reaction, and by Hess's law their enthalpies add up too:
$$ \Delta H^\circ = \sum_\mathrm{J} \nu_\mathrm{J}\,\Delta_\mathrm{f}H^\circ_\mathrm{J}. $$ {#eq:hea-formation}
:::

With the signs of $\nu_\mathrm{J}$ this says: add up the products, and subtract the reactants. We used it silently in the last sections. Now try it on the flame.

::: example ex:hea-methane (A gas flame from the table)
For \ce{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)} the table has \qty{-393.51}{kJ/mol} for carbon dioxide, \qty{-285.83}{kJ/mol} for liquid water, \qty{-74.81}{kJ/mol} for methane, and zero for oxygen. How much heat comes out?
$$ \Delta H^\circ = \qty{-393.51}{kJ/mol} + 2 \times (\qty{-285.83}{kJ/mol}) - (\qty{-74.81}{kJ/mol}) = \qty{-890.36}{kJ/mol}. $$
Out come 890 kJ for each mole of methane, if the water ends as a liquid.
:::

@fig:hea-methane-ladder has the same numbers as heights. Most of the heat belongs to the two steps on the right, to carbon and hydrogen that meet oxygen. Methane begins a little lower than its elements, so it gives a little less than they would.

::: figure fig:hea-methane-ladder {fig=p2-03-methane-ladder width=0.8}
The flame of methane, straight on the left and over the elements on the right. $\Delta H^\circ$ in kJ/mol at 25 °C, to scale [@wagman1968].
:::

## What the table looks like {#sec:hea-the-table}

@fig:hea-formation-bars shows twenty rows of the table. Most compounds hang below their elements, and heat came out when they formed. A few stand above. To make nitrogen dioxide or ethyne from the elements, you must put energy in.

::: figure fig:hea-formation-bars {fig=p2-03-formation-table-bars width=1}
Twenty enthalpies of formation at 25 °C [@wagman1968]. Some common substances do not fit on the page: calcite, $\ce{CaCO3}$, has $-1207$ kJ/mol and aluminium oxide, $\ce{Al2O3}$, has $-1676$ kJ/mol.
:::

Ethyne is the gas of the welding torch. When it burns, its carbon and hydrogen give what they would give as elements, and the 227 kJ that somebody put in when it was made come out on top. This is one reason why its flame is so hot.

::: pitfall pit:hea-above-zero (Above zero does not mean that it falls apart)
Diamond stands above graphite, and no ring has ever turned grey. The table says how far down the elements are. It does not say how fast a substance gets there, or if it goes there at all. In the same way, a low place does not make a substance dull: ethanol stands at $-278$ kJ/mol and burns well, because carbon dioxide and water are lower still.
:::

## Where the numbers come from {#sec:hea-where-numbers-come-from}

Graphite and hydrogen do not turn into methane in a calorimeter at 25 °C. So the $-74.81$ has to be found the other way round. A laboratory burns the methane and measures the heat, and then you solve @eq:hea-formation for the one number that you do not know. So our example of the gas flame went in a circle: we took out what somebody had put in.

The gain comes with the reactions that nobody has measured. A table with 100 substances has 100 numbers, and thousands of balanced equations can be written with them. This is what the many heats since Hess have bought. Behind each row stands a chain of measurements. The makers of our table went back to the first papers and used the same helping values in all chains [@wagman1968, Introduction]. A sum then does not depend on the path that you take through the table.

But this is by their design, so it is not a test. For a test you need a number that comes from another kind of instrument. @sec:ele-two-tables compares heats with a voltmeter, and they agree.

A chain also hands on its errors. The table gives no uncertainty for a single value. It says that the total uncertainty lies in general between 2 and 20 units of the last figure. The table is printed in kilocalories, with $-17.88$ kcal/mol for methane, and one unit there is 0.01 kcal, or 0.042 kJ. So our $-74.81$ is uncertain by something between 0.08 and 0.8 kJ/mol. And do not mix rows of two tables in one sum if you need the last figure.

## Which fuel gives most? {#sec:hea-fuels}

A mole is a fair measure for a chemist. A driver or a cook pays for weight.

::: example ex:hea-ethanol (Alcohol in the burner)
Ethanol burns by \ce{C2H5OH(l) + 3O2(g) -> 2CO2(g) + 3H2O(l)}. How much heat does one gram give? The table has \qty{-277.69}{kJ/mol} for liquid ethanol, so
$$ \Delta H^\circ = 2 \times (\qty{-393.51}{kJ/mol}) + 3 \times (\qty{-285.83}{kJ/mol}) - (\qty{-277.69}{kJ/mol}) = \qty{-1366.82}{kJ/mol}. $$
One mole weighs \qty{46.069}{g}. For each gram of ethanol there come out
$$ \frac{\qty{1366.82}{kJ/mol}}{\qty{46.069}{g/mol}} = \qty{29.67}{kJ/g}. $$
:::

@fig:hea-fuels puts it beside five others. Hydrogen is far ahead, because its atoms are so light. (It is also a gas that needs a large and heavy tank, and the bar does not know this.) Among the others there is a rule. Compare octane with ethanol. Ethanol has an oxygen atom in the molecule already. That atom adds to the weight. And it is bonded to carbon and hydrogen already, so its part of the heat was given out before you bought the fuel. You can say that ethanol is a fuel that is partly burned. Wood has still more oxygen in it, and still less heat.

::: figure fig:hea-fuels {fig=p2-03-fuels-per-gram width=0.8}
Heat for each gram of fuel, with liquid water as the product. Octane stands for petrol, which is a mixture of many such liquids. The first five are computed, from [@wagman1968] and for octane from [@nistoctane2026]. Spruce wood was burned in a closed calorimeter: 18.7 ± 0.4 kJ/g [@xu2022, table 1].
:::

The oxygen of the air is not on the scale here. A flame of one gram of methane also takes in 4 g of oxygen, and without it the bar is zero.

::: check chk:formation
1. Which of these have $\Delta_\mathrm{f}H^\circ = 0$ at 25 °C: $\ce{N2(g)}$, $\ce{O3(g)}$, $\ce{Fe(s)}$, $\ce{H(g)}$, diamond, $\ce{Br2(l)}$?
2. Write the equation that belongs to $\Delta_\mathrm{f}H^\circ$ of liquid ethanol.
3. Marble turns into lime in a hot kiln: $\ce{CaCO3(s) -> CaO(s) + CO2(g)}$. The table has $-1206.92$, $-635.09$ and $-393.51$ kJ/mol. Does the kiln need heat for the reaction itself, or only to get hot?
4. Methanol, $\ce{CH3OH(l)}$, has $\Delta_\mathrm{f}H^\circ = -238.66$ kJ/mol. Guess first where its bar stands in @fig:hea-fuels, then compute it.
5. A student writes for hydrogen that burns: $\Delta H^\circ = 0 + 0 - (-285.83) = +285.83$ kJ/mol. Find the mistake. How could the student have seen it with no table?
:::

The table answers "how much" for every reaction whose substances are in it. It does not answer "why". Why do carbon dioxide and water lie so low, and methane and oxygen so high? To see that, we must go below the elements, to the atoms themselves.
