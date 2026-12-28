---
title: Palladium and air
---

For decades ethanal, $\ce{CH3CHO}$, was wanted for one thing above all: to make acetic acid from it [@wikipediaacetaldehyde2026]. And for a long time ethanal was made from acetylene and water, with mercury as the helper. One of the factories stood in Minamata, and its mercury went into the bay and into the fish. Volume E2 tells what happened to the people there (@sec:hgm-bay). The factory made ethanal with mercury until 1968 [@minamata2002].

By then there was another way, without mercury and without acetylene. It takes ethene and air. Its helper is dissolved palladium, and the way to it began with a disappointment.

## A metal that stops after one turn {#sec:ole-one-turn}

In a dissertation of 1893, on natural gas, Francis Clifford Phillips described that a solution of palladium chloride turns ethene into ethanal [@wikipediawacker2026]. The palladium falls out as a dark metal:

$$\ce{C2H4 + PdCl2 + H2O -> CH3CHO + Pd + 2HCl}.$$ {#eq:ole-palladium-step}

Count the charge of the palladium. On the left it is $\ce{Pd^{2+}}$. On the right it is the metal, with the charge 0. Two electrons have come to it, and they came from the ethene. So palladium took part and was used up. That is no catalyst. That is a partner, and a costly one.

::: example ex:ole-palladium-without-air (One tonne, without air)
*The question.* How much palladium does one tonne of ethanal need by @eq:ole-palladium-step, and what does it cost?

*The plan.* One palladium atom for one molecule, so the masses go as 106.42 to 44.05.

*The numbers.* $106.42/44.05 = 2.42$ t of palladium. In 2024 it cost about 980 dollars for a troy ounce of 31.1 g [@usgsplatinum2025], or 31.5 dollars for a gram. So 2.42 t cost 76 million dollars. For *one* tonne of ethanal.

*Look back.* Nobody can work like that. For sixty years the reaction stayed a curiosity. The chemistry was right, and the account was impossible.
:::

## Copper pays it back {#sec:ole-copper}

From 1956 on, chemists of the company Wacker in Germany looked for a new way from ethene and oxygen to ethylene oxide. To their surprise they smelled something else: ethanal [@wikipediawacker2026]. Then they had to find out how the palladium could go on. Two electrons sit on it at the end of each turn. Somebody has to take them away. Oxygen from the air can do it, but it takes them from palladium metal much too slowly.

Copper can stand between the two. It takes electrons from palladium quickly, and it gives them to oxygen quickly:

$$\ce{Pd + 2CuCl2 -> PdCl2 + 2CuCl},$$ {#eq:ole-copper-step}
$$\ce{2CuCl + 1/2O2 + 2HCl -> 2CuCl2 + H2O}.$$ {#eq:ole-air-step}

::: figure fig:ole-three-equations-one-sum {fig=t4-10-three-equations-one-sum width=1}
Three equations, one below the other. What stands on both sides is struck out in its own colour. What is left at the bottom is ethene, oxygen and ethanal.
:::

Add the three lines (@fig:ole-three-equations-one-sum). Palladium cancels. Copper cancels. The chloride, the acid and the water cancel too. What is left is short:

$$\ce{C2H4 + 1/2O2 -> CH3CHO}.$$ {#eq:ole-wacker-sum}

::: definition def:ole-wacker (Wacker process) {lean="none: a definition"}
The **Wacker process** makes ethanal from ethene and oxygen with dissolved palladium. Copper brings the palladium back to $\ce{Pd^{2+}}$ after each turn, and oxygen brings the copper back.
:::

You have met this trick. In Volume P4 an iron ion carried electrons from one bank to the other like a boat (@sec:hel-boat). Here are *two* boats, one behind the other. The electrons go from ethene to palladium, from palladium to copper, and from copper to oxygen.

In 1959 the group published it, with Jürgen Smidt as the first of seven names, and in 1960 plants began to work [@wikipediawacker2026]. In the 1970s this way could make more than 2 million tonnes a year [@wikipediaacetaldehyde2026].

## Round the ring {#sec:ole-ring}

What happens at the palladium itself? @fig:ole-wacker-cycle goes round in four steps. It is a simple drawing. The other partners on the metal, water and chloride, are left out.

::: figure fig:ole-wacker-cycle {fig=t4-10-wacker-cycle width=1}
The ring of palladium and the small ring of copper that touches it. The number beside each station is the charge we count for the palladium.
:::

::: figure fig:ole-step-the-cycle {fig=t4-10-step-the-cycle width=1 interactive=palladium-round}
The same ring as a row of stations, one step after the other. Below the row stands who holds the two electrons.
:::

1. *The ethene lies down on the metal.* Its cloud points at $\ce{Pd^{2+}}$. The metal pulls electrons away from the double bond, and the two carbon atoms get poorer.
2. *Water comes.* A poor carbon atom is good for a guest with a free pair of electrons. The oxygen of a water molecule binds to one carbon atom, and the other carbon atom binds to the metal. A proton leaves.
3. *A hydrogen moves.* It goes from the carbon atom with the oxygen to its neighbour. The metal helps with this. Now the molecule is ethanal, and it leaves. A second proton goes, and the two electrons of the old bond stay on the metal: $\ce{Pd^{0}}$.
4. *Copper comes twice.* Each $\ce{Cu^{2+}}$ takes one electron. The metal is $\ce{Pd^{2+}}$ again, and the next ethene can come.

How do we know that a hydrogen *moves* inside the molecule and does not come from the water? By a mark. When the water is made with heavy hydrogen, no heavy hydrogen is found in the ethanal [@wikipediawacker2026]. So all four hydrogen atoms of the ethene are still there.

Now test the ring with the three questions of P4 (@sec:hel-does-it-close). The electrons: two come from ethene, two go to copper. The metal: it begins as $\ce{Pd^{2+}}$ and ends so. The sum: @eq:ole-wacker-sum. The circle closes.

> **Count the charge.** In a cycle of a metal write its charge at each station. Where it falls by two, the metal took two electrons, and somebody must take them back before the next turn. If nobody does, you have found the place where the cycle dies.

## What is left over {#sec:ole-wacker-balance}

By @eq:ole-wacker-sum one tonne of ethanal needs 0.637 t of ethene and 0.363 t of oxygen. Do you know these two numbers? They are those of ethylene oxide. The two molecules have the same formula, $\ce{C2H4O}$. Of 100 parts of ethene about 95 become ethanal, and the rest goes into chlorinated aldehydes, carbon dioxide and a little acid [@wikipediawacker2026]. So a real tonne takes 0.67 t.

And again the product is not the end of the road down. The heat of @eq:ole-wacker-sum is −223 kJ/mol, twice that of ethylene oxide [@linstrom2026]. So ethanal lies deeper than the ring, and carbon dioxide lies far deeper than both. Oxygen and ethene are in one solution, and nothing burns. For the oxygen does not react with the ethene. It reacts only with the copper.

Today the way is shrinking. In 2013 the world made about 0.44 million tonnes of ethanal [@wikipediaacetaldehyde2026]. Nobody found a fault in the cycle. Another process took over its best customer, acetic acid, and it starts from methanol. That is a story for Chapter 12, and @sec:ole-graveyard says what it means for a good process.

::: figure fig:ole-check-who-pays-the-metal {fig=t4-10-check-who-pays-the-metal width=0.92}
Four glasses drawn for question 2. Each one contains water and what is written on it, and each one gets ethene.
:::

::: check chk:palladium-and-air
1. Who takes the two electrons from palladium, and who has them in the end?
2. In which glass of @fig:ole-check-who-pays-the-metal does the ethanal go on forming as long as ethene comes? What do you see in the others after a while?
3. Ethylene oxide and ethanal have the same formula. Which of them lies deeper, and by how much?
4. The cycle has two protons coming off, in steps 2 and 3. In which of the three equations are they used again?
:::
