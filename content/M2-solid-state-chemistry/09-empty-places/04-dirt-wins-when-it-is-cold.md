---
title: Dirt wins when it is cold
---

A pure crystal of salt at room temperature should have 3 empty sodium places in $10^{17}$. Now take a grain from the salt on your table. How many empty places are in it? Far more, and none of them has anything to do with heat.

## An ion with one charge too many {#sec:vac-calcium}

Sea water contains calcium, and a little of it stays in the salt. When a calcium ion takes a place in the crystal, it sits where a sodium ion should be. It has the charge $+2$, and the place has room for $+1$. The crystal may not become positive. So a *second* sodium ion has to go, and its place stays empty (@fig:vac-calcium). You have met the equation as @eq:vac-calcium.

::: figure fig:vac-calcium {fig=m2-09-calcium-brings-a-gap width=1}
One calcium ion takes the place of two sodium ions, and only one of the two places is filled. The two faults have opposite charges in the sense of @eq:vac-charge.
:::

This empty place is not a matter of temperature. It is there because the calcium is there. Cool the crystal, and it stays.

So a real crystal has two sources of empty places. Heat makes some in pairs, and each foreign ion with two charges brings one more. Call the share of these ions $c$. The charges in the crystal have to add up to zero:
$$ [\mathrm{V_{Na}^{\prime}}] = c + [\mathrm{V_{Cl}^{\bullet}}] . $$ {#eq:vac-neutral}
And the product of the two shares is still $K_\mathrm{S}$ (@eq:vac-product). Two equations with two unknowns give
$$ [\mathrm{V_{Na}^{\prime}}] = \frac{c}{2} + \sqrt{\frac{c^2}{4} + K_\mathrm{S}} . $$ {#eq:vac-with-dirt}
Look at the two ends. Without foreign ions this is $\sqrt{K_\mathrm{S}}$, as before. If $K_\mathrm{S}$ is tiny beside $c^2$, it is simply $c$.

::: example ex:vac-calcium (One calcium ion in a million)
*From which temperature on does pure heat make as many empty places as one foreign ion in a million?*

We need $x_\mathrm{v} = 10^{-6}$ in @eq:vac-share. Take the logarithm and solve for the temperature:
$$ T = \frac{\Delta H_\mathrm{S}}{\Delta S - 2R\ln x_\mathrm{v}} = \frac{\qty{2.12}{eV}}{(\qty{6.2}{} + \qty{27.6}{})\,k_\mathrm{B}} = \qty{727}{K} . $$
Without the entropy of the neighbours it would be 890 K.

Below 727 K the foreign ions win, and above it the heat does. With 10 foreign ions in a million the border is at 842 K, and with 100 at 999 K.

*Look back.* One in a million is a purity of 99.9999 percent. Even such a salt owes its empty places to dirt when it is 400 °C hot.
:::

What about the salt on your table? A group in Italy measured the minerals in table salts, and found between 1.9 and 3.8 g of calcium in a kilogram of most of its samples. It quotes other studies with as little as 0.09 g [@disalvo2023]. If all of this were in the crystal, 130 to 5500 places in a million would have a calcium ion. In truth a large part of it lies beside the crystals, as salts of its own. But even one percent of the smallest value is fifty thousand million times more than the 3 in $10^{17}$ of the heat. At room temperature dirt wins, always.

The other kind of place notices it too. At 800 K a pure crystal has 4.7 empty places in a million of each kind. With 10 foreign ions in a million there are 11.8 for sodium, by @eq:vac-with-dirt. The product must not change, and so only 1.8 are left for chloride. In a solubility product this is the effect of a common ion. Here the "common ion" is an empty place.

## Two slopes in one line {#sec:vac-two-slopes}

How can you *see* this? Not by counting. But an empty place is a door for the neighbours. A sodium ion beside it can jump in, and then its own place is empty. With an electric field along the crystal the jumps in one direction win, and a current flows. Chapter 11 treats it in full. Here you need only one thing: the conductivity is the share of empty places times the chance of a jump, and the chance contains a Boltzmann factor $\mathrm{e}^{-E_\mathrm{jump}/k_\mathrm{B}T}$ with 0.80 eV [@dreyfus1962].

::: example ex:vac-slopes (One line, two energies)
*Draw the logarithm of the conductivity against $1/T$. Which energies belong to the slopes?*

*In the cold* the foreign ions fix the number of empty places. Only the jump depends on the temperature. The slope belongs to 0.80 eV.

*In the heat* the crystal makes its own empty places, with half the cost of a pair for each: $2.12/2 = \qty{1.06}{eV}$. Each jump costs 0.80 eV besides. Two exponential functions are multiplied, and the exponents add up. The slope belongs to $1.06 + 0.80 = \qty{1.86}{eV}$.

*Look back.* So one line gives both numbers. The cold part gives the jump, and the difference between the slopes is half of a pair.
:::

::: figure fig:vac-two-slopes {fig=m2-09-two-slopes width=1 interactive=two-slopes}
The conductivity of salt in the model, times $T$ (Chapter 11 says why). Dashed: a pure crystal. In the moving figure you choose the foreign ions, and the bend walks.
:::

This is how such numbers are found. In 1950 two physicists measured salt with and without foreign ions. For their "pure" crystal they computed $1.0 \times 10^{17}$ empty places in a cubic centimetre, and the number did not change below 550 °C [@etzel1950]. A cubic centimetre of salt has $2.2 \times 10^{22}$ places for sodium. So their crystal had 4.5 foreign ions in a million, and it was not as pure as its name. Now test our numbers. For 4.5 in a million the bend should lie at 798 K, which is 525 °C. The two physicists saw it at 550 °C.

Real lines have still more bends. In the cold a calcium ion and an empty place attract each other, for one counts as plus and the other as minus. They sit down side by side, and such a pair does not carry a current. Still colder, the foreign ions leave the crystal and build small grains of their own [@dreyfus1962b]. Our model with two slopes knows nothing of this.

## A balance tells which defect it is {#sec:vac-density}

One thing is still open from Section 9.2. The three balances allow two equations for calcium chloride in salt. In one of them a sodium place stays empty. In the other one the second chloride ion squeezes in between the places. Which one is true?

Weigh it. In the first case a heavy calcium ion comes, and *two* sodium ions go. In the second case there is a chloride ion on top of everything. The cells are nearly the same, but their mass is not.

::: example ex:vac-density (One percent of calcium)
*One of 100 sodium places has a calcium ion. How large is the density with each of the two defects?* The cell is that of pure salt, 564.01 pm, with four formula units (Chapter 1).

*Empty places.* For each formula unit there is 0.98 Na, 0.01 Ca and 1 Cl. This is $0.98 \times 22.99 + 0.01 \times 40.08 + 35.45 = \qty{58.38}{g/mol}$.

*Chloride between the places.* Now it is 0.99 Na, 0.01 Ca and 1.01 Cl, and $\qty{58.97}{g/mol}$.

*Density.* Pure salt with 58.44 g/mol has 2.164 g/cm³. In the same cell the density goes with the mass:
$$ \qty{2.164}{} \times \frac{\qty{58.38}{}}{\qty{58.44}{}} = \qty{2.161}{g/cm^3}, \qquad \qty{2.164}{} \times \frac{\qty{58.97}{}}{\qty{58.44}{}} = \qty{2.183}{g/cm^3} . $$

*Look back.* The second density is larger by one percent, and a good balance sees this at once. The first one is smaller by one in a thousand. Such a small difference can also come from the cell, which changes a little with the calcium. So one measures the edge with X-rays as well.
:::

::: figure fig:vac-density {fig=m2-09-density-tells width=1}
Density of salt with calcium, computed for the two defects.
:::

In salt it is the empty places. The conductivity says so too, for it counts one empty place for each foreign ion [@dreyfus1962b]. There is little room between the ions of salt, and a chloride ion is large. In calcium fluoride the pattern has empty rooms, and there it is the negative ion that moves aside [@jacobs1976]. With foreign ions of charge three you should expect the other defect in such a crystal. But a guess is not enough, and so people weigh.

::: figure fig:vac-check-density {fig=m2-09-check-which-defect width=0.75}
Potassium chloride with calcium. The lines are computed, and the point is invented for this page.
:::

::: check chk:vac-which-defect
1. To which defect does line A in @fig:vac-check-density belong, and to which line B?
2. What does the point say?
3. Why do the lines run apart more evenly here than in @fig:vac-density? Compare the masses of the ions.
4. Somebody has a crystal of salt with a bend at 727 K. How many foreign ions with two charges does it have, about?
:::
