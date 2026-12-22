---
title: Down to the atoms
---

A table can tell you that a flame of methane gives 890 kJ for each mole. It cannot tell you why. For that you have to look at what is held together before the flame and what is held together after it.

Volume P1 did this for one flame in @sec:breaking-costs-making-pays: breaking a bond costs, and making a bond pays. Here we do three things with that rule. We get it from Hess's law, so that it holds for every reaction. We use it to find out which substance in a fire is the special one. Then we go back to the two packs in the sports bag, where no molecule breaks at all.

Start with a gas that has the simplest account. Two molecules of hydrogen and one of oxygen turn into two molecules of water. @fig:hea-make-and-break goes from left to right over loose atoms.

::: figure fig:hea-make-and-break {fig=p2-03-make-and-break-particles width=1}
Hydrogen burns, on paper, in two steps. Three molecules are pulled apart into six atoms, and the six atoms join in a new way. The numbers are for \ce{2H2 + O2 -> 2H2O}, with all substances as gases at 25 °C, from [@wagman1968]. The middle is a step of the account. A flame does not pass through it.
:::

The way up costs $2 \times 435.94$ kJ for the hydrogen and 498.34 kJ for the oxygen, 1370.22 kJ in all. The way down pays 926.93 kJ for each mole of water, and that is 1853.86 kJ. The new bonds pay 483.64 kJ more than the old bonds cost. So this is what comes out as heat.

Compare with the table of the last section. It has $-241.82$ kJ/mol for water vapour, and twice that is $-483.64$. The two routes agree to the last figure. They have to, and the next step shows the reason.

## Another station {#sec:hea-atoms-as-station}

In @sec:formation all roads went over the elements. We put the elements at zero because that was convenient. Hess's law does not ask for it. Any station will do, if you can get there from both sides. Single atoms are such a station.

You cannot buy a bottle of carbon atoms, but their height is known. The table has $+716.68$ kJ/mol for $\ce{C(g)}$, $+217.97$ for $\ce{H(g)}$ and $+249.17$ for $\ce{O(g)}$. All are above zero, because you must pay to get single atoms out of graphite and out of the molecules $\ce{H2}$ and $\ce{O2}$. Twice 217.97 is 435.94, and this is the price of the bond in $\ce{H2}$.

Now give each substance J a price: the enthalpy that you need to take one mole of it apart into single atoms in the gas. It is called the [enthalpy of atomization]{.idx}, $\Delta_\mathrm{at}H^\circ_\mathrm{J}$. It goes up from the substance to its atoms, so it is the height of the atoms less the height of the substance:
$$ \Delta_\mathrm{at}H^\circ_\mathrm{J} = \sum_\mathrm{E} a_{\mathrm{EJ}}\,\Delta_\mathrm{f}H^\circ_\mathrm{E(g)} - \Delta_\mathrm{f}H^\circ_\mathrm{J}. $$ {#eq:hea-atomization}
Here $a_{\mathrm{EJ}}$ is the number of atoms of the element E in one particle of J, as in @sec:balancing-is-linear.

::: derivation der:hea-atoms-route (Old bonds cost, new bonds pay)
Solve @eq:hea-atomization for $\Delta_\mathrm{f}H^\circ_\mathrm{J}$ and put it into @eq:hea-formation, the sum over the table:
$$ \Delta H^\circ = \sum_\mathrm{J} \nu_\mathrm{J}\,\Delta_\mathrm{f}H^\circ_\mathrm{J} = \sum_\mathrm{J} \nu_\mathrm{J} \sum_\mathrm{E} a_{\mathrm{EJ}}\,\Delta_\mathrm{f}H^\circ_\mathrm{E(g)} - \sum_\mathrm{J} \nu_\mathrm{J}\,\Delta_\mathrm{at}H^\circ_\mathrm{J}. $$
Look at the double sum, and add up over the substances first. For the element E we get $\Delta_\mathrm{f}H^\circ_\mathrm{E(g)}$ times $\sum_\mathrm{J} a_{\mathrm{EJ}}\,\nu_\mathrm{J}$. In a balanced equation this last sum is zero, by @eq:eqp-kernel, because each atom that goes in also comes out. So the heights of the atoms drop out, whatever they are:
$$ \Delta H^\circ = -\sum_\mathrm{J} \nu_\mathrm{J}\,\Delta_\mathrm{at}H^\circ_\mathrm{J}. $$ {#eq:hea-atoms-route}
The stoichiometric numbers of the reactants are negative. With the minus sign in front, they count as costs, and the products count as pay:
$$ \Delta H^\circ = \text{(price of all reactants)} - \text{(price of all products)}. $$
Nothing in these lines is special to a flame, or to a gas.
:::

::: lean der:hea-atoms-route
**A computer checked this.** Lean took any balanced equation, with any number of substances and elements, and checked that the heights of the atoms drop out. So @eq:hea-atoms-route needs no value for a free atom. It took as given that the enthalpy of a reaction is the sum over the table, and that is the law of Hess. No proof can give us that law. Measurements did.
:::

Where are the bonds in this? In a gas the molecules are far from each other. All that holds an atom of the substance is then the bonds of its own molecule, and the price of the substance is the price of its bonds. In a liquid or in a crystal the neighbours hold too, and @eq:hea-atomization counts that with the rest.

::: example ex:hea-bonds (The flame of methane, over the atoms)
Methane burns to carbon dioxide and water vapour: \ce{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(g)}. What do the old bonds cost, and what do the new ones pay?

Methane has one C and four H and stands at $-74.81$, so its price is
$$ \qty{716.68}{kJ/mol} + 4 \times \qty{217.97}{kJ/mol} + \qty{74.81}{kJ/mol} = \qty{1663.37}{kJ/mol}. $$
Two moles of oxygen cost $2 \times 498.34 = 996.68$ kJ. In the same way \ce{CO2} has the price 1608.53 kJ/mol and water vapour 926.93 kJ/mol. The equation says how many of each we need:
$$ \Delta H^\circ = \qty{1663.37}{kJ/mol} + \qty{996.68}{kJ/mol} - \qty{1608.53}{kJ/mol} - 2 \times \qty{926.93}{kJ/mol} = \qty{-802.34}{kJ/mol}. $$
The sum over the elements gives $-393.51 - 2 \times 241.82 + 74.81 = -802.34$. The same.
:::

Up 2660.05 and down 3462.39: the heat of the flame is what is left of two numbers that are three and four times as large. @fig:hea-atoms-route has them to scale. (In volume P1 the last figures differ a little, because it took the atoms from a newer table.) And why did @sec:formation get 890 for the same flame? There the water was liquid. When the molecules of the vapour come together as a liquid, they hold each other, and that pays another 44.01 kJ for each mole of water.

::: figure fig:hea-atoms-route {fig=p2-03-atoms-route-methane width=1 interactive=atoms-route-methane}
Methane burns, over the atoms, to scale. Left the price of the old bonds, right the pay of the new ones. All substances are gases at 25 °C [@wagman1968]. On the site you choose one of six gases that burn and go through the account step by step.
:::

## Which bond is the cheap one? {#sec:hea-cheap-bond}

A cook would say that the gas is the fuel, so the gas has the energy. The account can test this. Count the electron pairs that hold atoms together. A single bond has one pair, a double bond has two.

Before the flame there are four pairs in the methane and two in each oxygen, eight together. After it there are four pairs in \ce{CO2} and two in each water, again eight. So one mole of flame trades eight moles of pairs for eight others. What did each one cost? @fig:hea-price-per-pair draws the four molecules and puts a price under each.

::: figure fig:hea-price-per-pair {fig=p2-03-methane-3d width=1 interactive=methane-3d}
The four molecules of the flame. The bars give the price for each electron pair, in kJ/mol: the price of the substance over its number of shared pairs, from [@wagman1968]. The shapes are measured ones, from tables of NIST [@cccbdb2022; @nistoxygen2026]. The balls are too small, so that you can see the bonds.
:::

A pair in a C-H bond costs 415.8 kJ/mol. That is about as much as a pair in the products, where the mean of all eight is 432.8. The pair in \ce{O2} costs only 249.2. It is the odd one out.

Split the heat by this. Four pairs from oxygen gain $432.80 - 249.17 = 183.63$ kJ each, 734.5 kJ in all. The four pairs of methane gain $432.80 - 415.84 = 16.96$ kJ each, 67.8 kJ in all. Together they are the 802.3 kJ of the flame, and more than nine tenths of it belongs to the cheap pairs of the oxygen. (How you split it is a choice. We compared each old pair with the mean of the new ones.)

If this is right, then the heat of a fire should follow the oxygen that it uses, and the kind of fuel should not matter much. That can be tested with the table. @fig:hea-heat-per-oxygen puts ten fuels on one graph.

::: figure fig:hea-heat-per-oxygen {fig=p2-03-heat-per-oxygen width=0.85}
Heat of burning against the oxygen that is used, both for one mole of fuel, with water as vapour. Computed from [@wagman1968]. The line has the slope 418 kJ for each mole of oxygen, a rule for organic substances [@schmidtrohr2020]. It was not fitted to these points. The full points are the six ordinary carbon compounds of the text.
:::

Six of the fuels are ordinary carbon compounds: methane, ethane, ethene, methanol, ethanol and ethanoic acid. They give between 393 and 441 kJ for each mole of \ce{O2}, although their heats for one mole of fuel go from 638 to 1428 kJ. Graphite lies at 394. A chemist who worked it out from bond energies found $418 \pm 12$ kJ for each mole of \ce{O2} in the burning of organic molecules. The title of his paper says that oxygen is the high-energy molecule [@schmidtrohr2020].

Three points lie well above the line, and the bonds say why. Ethyne has a triple bond, and its three pairs cost only 270 kJ/mol each, so this fuel brings cheap pairs of its own. Carbon monoxide has a triple bond too, with 359 kJ/mol for each pair. Hydrogen is different. Its pair is not cheap, but all the pairs that it gets are in O-H bonds, and those pay the most.

So "energy-rich fuel" is a loose way to speak. The heat belongs to the pair, fuel and oxygen. The oxygen is all around us and costs nothing, so we forget it.

## The packs have no bonds to break {#sec:hea-packs-again}

Now to the question that opened the chapter. The hot pack gives 81.35 kJ for each mole of calcium chloride that dissolves. Which bonds broke there, and which formed?

No molecule was changed. The crystal was a block of ions, and the solution has the same ions. But the rule of this section does not need the word bond. It needs only that things which attract each other cost energy when they part, and pay when they come together. In a crystal the ions of unlike charge hold each other. In water each ion is held by the water molecules that turn an end to it (@sec:sol-salt-comes-apart). So there are two terms again: the crystal has to be paid for, and the grip of the water pays.

You can see the grip of the water without the crystal in the way. Some salts can take water into the crystal. Epsom salt from the pharmacy is $\ce{MgSO4.7H2O}$, with seven molecules of water built in for each magnesium ion. Heat drives the water out, and a dry powder $\ce{MgSO4}$ is left. The table has both, and @fig:hea-dry-and-wet shows what each does in water.

::: figure fig:hea-dry-and-wet {fig=p2-03-dry-and-wet width=1}
Three salts, each dry, as a crystal with water in it, and dissolved in much water. The dry salt with its water stands at zero. The dry salts go down on the way to the solution, and the crystals with water go up. Computed from [@wagman1968].
:::

Dry magnesium sulfate gives 91.22 kJ for each mole that dissolves. Epsom salt takes in 11.78 kJ. The solution is the same in the end, with the same ions. What makes the difference is where the water was. In Epsom salt the ions hold water already, so that pay has been collected before, when the crystal grew. In the dry salt it is still to come.

::: example ex:hea-dry-salt (Ten grams of the dry salt)
You put \qty{10.0}{g} of dry magnesium sulfate, \qty{120.36}{g/mol}, into water, \qty{100}{g} together. How much warmer does it get, if no heat is lost?

The amount is $n = \qty{10.0}{g} / \qty{120.36}{g/mol} = \qty{0.0831}{mol}$. It gives
$$ \qty{0.0831}{mol} \times \qty{91.22}{kJ/mol} = \qty{7.58}{kJ}. $$
With \qty{4.18}{J/(g K)}, as for water, the rise is
$$ \frac{\qty{7580}{J}}{\qty{100}{g} \times \qty{4.18}{J/(g K)}} = \qty{18.1}{K}. $$
This is about as much as the hot pack of the opening. With ten grams of Epsom salt the same sum gives a fall of 1.1 K. (The table is for much more water than we have here, so take both as estimates.)
:::

Back to the vote. The first answer said that the dry salt had the heat in it. But it feels like the room, as Epsom salt does. The second blamed the squeeze, but your hand did a little work on the seam and no more. The third is right. The ions of the dry salt and the water had not yet met. They attract each other, and before they meet they have energy because of their places, as a stone has on a shelf. When they come together, that energy turns into motion of all the particles, and the pack gets warm.

And the cold pack? There the ions hold each other well, and the water grips them less than it costs to part them. The missing 25.69 kJ/mol comes from the motion of the particles. The heat did not go away. It paid for the parting.

## A bond that is said to hold energy {#sec:hea-atp}

One molecule in your cells needs the same care. ATP has three phosphate groups in a row. When water takes off the last one, heat comes out: $-20.5 \pm 0.4$ kJ/mol at 25 °C for the reaction
$$ \mathrm{ATP^{4-}(aq) + H_2O(l) \rightarrow ADP^{3-}(aq) + HPO_4^{2-}(aq) + H^+(aq)}. $$
It was measured with an enzyme in a sensitive calorimeter [@gajewski1986]. You may meet the words "energy-rich bond" for the one that breaks. They sound as if the 20.5 kJ had been in it.

Go through the account. A bond between phosphorus and oxygen breaks, and that costs. The oxygen of the water makes a new bond to the same phosphorus, and that pays. The hydrogen atoms of the water also change their partners, and the water around the ions takes new places. @fig:hea-atp shows what is measured and what is not.

::: figure fig:hea-atp {fig=p2-03-atp-note width=0.8}
Water splits ATP. Only the small step between the two solid levels was measured [@gajewski1986], and it is to scale. The height of the dashed level is not known here, so the two long arrows are cut.
:::

The whole step down is small, less than one twentieth of what a C-H bond costs. It is a difference, as in the flame, between what is broken and what is made. No bond gave energy by breaking. Heat is also not the reason why a cell can use ATP, because heat inside a body of one temperature can do no work. Chapter 4 has the number that decides about that.

::: check chk:bonds
1. Chlorine and hydrogen make hydrogen chloride: $\ce{H2(g) + Cl2(g) -> 2HCl(g)}$. The table has $+121.68$ kJ/mol for $\ce{Cl(g)}$ and $-92.31$ for $\ce{HCl(g)}$. Find the price of each bond, and then $\Delta H^\circ$ over the atoms.
2. A friend says: "The bonds in \ce{CO2} are strong, so there is much energy in \ce{CO2}." What do strong bonds say about its place on the ladder?
3. Take the rule of 418 kJ for each mole of \ce{O2}. Estimate the heat of burning of one mole of liquid octane, $\ce{C8H18}$, with water as vapour. Then compute it with $\Delta_\mathrm{f}H^\circ = -250.0$ kJ/mol for octane. How far off is the rule?
4. Washing soda is $\ce{Na2CO3.10H2O}$. Look at @fig:hea-dry-and-wet: does a handful of it make the water in a bucket warmer or colder? And dry soda, $\ce{Na2CO3}$?
5. The double sum in @der:hea-atoms-route is zero only for a balanced equation. What would go wrong if you left out one of the two waters of the flame?
:::

One thing in this section should disturb you. If everything ran to the place where it is held best, the cold pack could not work. Its salt dissolves without being asked, and it goes uphill. So energy is not all that decides what happens. Chapter 4 looks for the rest of the answer, and @sec:why-cold-pack comes back to this pack.
