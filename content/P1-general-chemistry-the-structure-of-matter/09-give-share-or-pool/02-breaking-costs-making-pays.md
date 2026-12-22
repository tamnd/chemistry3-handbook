---
title: Breaking costs, making pays
---

A gas flame on the stove heats a pot of water in a few minutes. Where does the heat come from? Many people have an answer ready: it was stored in the bonds of the gas, and it comes out when the bonds break.

In the last section you walked out of a valley with two atoms in your hands. You know what the way out does. It goes up, all of it, and somebody has to pay. A thing that costs energy cannot heat a pot. So where does the heat come from?

@fig:bon-stick-in-the-mud lets you check the first half with your own hands. Take two magnets from the door of a fridge that hold each other, and pull them apart. Your arms do the work, and the magnets give you nothing. Now let them go. They fly together with a click, and the click is the energy that comes out.

::: figure fig:bon-stick-in-the-mud {fig=p1-09-stick-in-the-mud width=1}
Two magnets as a model of a bond. To part them, the hands do work. When they come together, energy comes out as motion, sound and heat. The model shows who pays. It does not show why atoms hold each other.
:::

## The account of a flame {#sec:bon-account-of-a-flame}

When one mole of methane burns, the main part of natural gas, this happens:
$$ \ce{CH4(g) + 2 O2(g) -> CO2(g) + 2 H2O(g)}. $$

Do it in two steps, on paper. First take each molecule apart into single atoms. Then build the new molecules from the same atoms. A real flame does not work in this way, and later you will see its steps. For the account it makes no difference, because the energy at the end depends only on where you start and where you arrive. @fig:bon-three-views-flame shows the way over the loose atoms.

::: figure fig:bon-three-views-flame {fig=p1-09-three-views-flame width=1}
A gas flame in three views. In the kitchen you see only the heat that is left at the end. The atoms in the middle row stand for the first step of the account, and not for a moment that you could photograph in a flame.
:::

The first step costs. The four bonds of methane need 1663.4 kJ and the bonds in two moles of $\ce{O2}$ need 996.7 kJ. Together this is 2660.1 kJ, and so far nobody got warm.

The second step pays. When $\ce{CO2}$ forms from its atoms, 1608.5 kJ come out, and the two moles of water give 1853.9 kJ. Together this is 3462.4 kJ. @fig:bon-flame-ledger has both steps to scale.

::: figure fig:bon-flame-ledger {fig=p1-09-flame-ledger width=1}
The account of one mole of methane in a flame. Up on the left: what the old bonds cost. Down on the right: what the new bonds pay. The small step that is left over at the end heats the pot. From the heats of formation in [@wagman1968]. The newer key values for the atoms [@cox1989] change the two large sums by less than 0.2 kJ and leave the heat as it is.
:::

The difference is $3462.4 - 2660.1 = 802.3$ kJ for each mole of methane. This is the heat of the flame. It is the small rest of two large numbers, and it is there because the bonds in $\ce{CO2}$ and $\ce{H2O}$ are stronger than the bonds in $\ce{CH4}$ and $\ce{O2}$.

::: model mod:bon-ledger (The account of the bonds) {lean="none: a rule of bookkeeping with measured energies"}
Breaking a bond always costs energy. Making a bond always pays. A reaction between gases gives heat when the new bonds pay more than the old bonds cost:
$$ \text{heat that comes out} = \text{sum of } D \text{ of the new bonds} - \text{sum of } D \text{ of the old bonds}. $$
:::

Go through the account again and ask where the methane "had" its energy. The bonds of methane are on the side of the costs. If they were stronger, you would get *less* heat. And with no oxygen there is no flame at all, although every bond of the methane is there. The heat belongs to the pair, fuel and oxygen, and to what they can become together.

::: example ex:bon-hydrogen-chloride (Hydrogen burns in chlorine)
How much heat comes out when one mole of $\ce{HCl}$ forms from its elements?
$$ \ce{1/2 H2(g) + 1/2 Cl2(g) -> HCl(g)} $$

The bond energies are 436.0 kJ/mol for $\ce{H2}$, 242.6 kJ/mol for $\ce{Cl2}$ and 431.6 kJ/mol for HCl [@cox1989]. Half a mole of each old bond costs
$$ \tfrac12 \times \qty{436.0}{kJ/mol} + \tfrac12 \times \qty{242.6}{kJ/mol} = \qty{339.3}{kJ/mol}. $$
The new bond pays more:
$$ \qty{431.6}{kJ/mol} - \qty{339.3}{kJ/mol} = \qty{92.3}{kJ/mol}. $$

So 92.3 kJ come out for each mole of HCl. Notice that the new bond is a little *weaker* than the one in $\ce{H2}$. It wins because the bond in $\ce{Cl2}$ was cheap. You must always look at the whole account, and never at one bond.
:::

::: misconception mis:bon-stored-energy (Breaking a bond gives energy)
*"Food and fuel have energy in their bonds, and it comes out when the bonds break."* If you wrote this at the start of the chapter, you are in large company. After their lessons about half of the students still believe it, and so do some doctoral students and even some researchers, says a review of such studies [@cooper2013]. The authors blame the language of school: the packet says how many kilojoules a food "has", and so it seems that the energy must sit in the food.

@fig:bon-broken-bond-pays-not puts the wrong account beside the right one for the simplest case, $\ce{H2}$. If the break gave 436 kJ, then the forming would have to cost 436 kJ. Two hydrogen atoms would not hold each other, and there would be no hydrogen gas. @sec:bon-two-numbers has the curve on which you can check this.
:::

::: figure fig:bon-broken-bond-pays-not {fig=p1-09-broken-bond-pays-not width=1}
One mole of $\ce{H2}$ and its two moles of atoms. Left, the wrong account: the atoms lie lower than the molecule, so each molecule would fall apart by itself. Right, the measured account.
:::

One question may still trouble you. If a flame gives so much heat, why does the gas not burn before you light it? Look at the order of the payments. The first old bonds must break before the first new bonds can pay. The match or the spark makes the first payment. After that, the flame pays for its own next steps. P2 has a whole chapter on this first payment and what it does to the speed of a reaction.

## What does a bond cost in general? {#sec:bon-mean-energies}

The four bonds of methane cost 1663.4 kJ/mol together. You may divide by four, and say that one C-H bond costs 416 kJ/mol. This is a [mean bond energy]{.idx}. It is not what the first bond costs, because $\ce{CH3}$ is not three quarters of a $\ce{CH4}$. After each break the rest of the molecule settles anew.

The mean is still useful, because a C-H bond costs nearly the same in each molecule that has one. The table below has some of these numbers.

| Bond | Taken from | Mean bond energy (kJ/mol) |
| --- | --- | --- |
| O-H | water | 463.5 |
| C-H | methane | 415.8 |
| N-H | ammonia | 390.9 |
| C-C | ethane, less six C-H | 330.8 |
| C-O | methanol, less three C-H and one O-H | 327.4 |
| C=O | carbon dioxide | 804.3 |

Table: Mean bond energies in gases at 25 °C, computed from the heats of formation in [@wagman1968].

How good is a price list of this kind? Test it on a molecule that is not in it. Ethanol, the alcohol of a spirit burner, is $\ce{CH3CH2OH}$. It has one C-C bond, five C-H, one C-O and one O-H. In @fig:bon-ethanol-prices each bond has its price.

::: figure fig:bon-ethanol-prices {fig=p1-09-ethanol-prices width=0.8}
The molecule of ethanol with the mean energy of each bond, in kJ/mol, from the table above. The drawing shows which atoms are joined, and not the true angles.
:::

::: example ex:bon-ethanol (The price list against the measured value)
The list gives for all the bonds of one mole of ethanol gas
$$ \qty{330.8}{kJ/mol} + 5 \times \qty{415.8}{kJ/mol} + \qty{327.4}{kJ/mol} + \qty{463.5}{kJ/mol} = \qty{3200.7}{kJ/mol}. $$
From its measured heat of formation it is 3225.5 kJ/mol. The list is wrong by less than one percent.

This looks like a triumph. Now use both numbers for the flame, $\ce{C2H5OH(g) + 3 O2(g) -> 2 CO2(g) + 3 H2O(g)}$. The new bonds pay 5997.9 kJ/mol, and the oxygen costs 1495.0 kJ/mol. With the list, the heat is
$$ \qty{5997.9}{kJ/mol} - \qty{1495.0}{kJ/mol} - \qty{3200.7}{kJ/mol} = \qty{1302.2}{kJ/mol}. $$
With the measured value it is 1277.4 kJ/mol. The same error of 25 kJ/mol is now two percent, because the heat is a small rest of large numbers.
:::

So the price list is good for a first estimate, and it tells you at once if a reaction gives much heat, little heat or none. When you need the heat to one percent, take measured heats of formation. They come in Chapter 3 of P2.

The account has one more limit. It holds for gases. In a liquid or a solid the molecules also hold each other, and that has its own price. For water it is 44.0 kJ/mol, the energy to turn the liquid into the gas. Chapter 14 is about this second kind of holding.

::: check chk:breaking-costs-making-pays
1. A reaction breaks bonds that cost 800 kJ and makes bonds that pay 650 kJ. Does it heat its surroundings or cool them? By how much?
2. $\ce{H2}$ and $\ce{F2}$ give 2 HF. The bond energies are 436.0, 158.8 and 570.7 kJ/mol. How much heat comes out for one mole of $\ce{H2}$?
3. Someone writes: "Petrol is rich in energy because its bonds are strong." Correct the sentence.
4. Why does the mean energy of a C-H bond differ a little from one molecule to the next?
5. In which step of the account does the pot get warm?
:::
