---
title: How much of the ring stays?
---

Nothing leaves, so nothing can be pumped away. Is this only good? In Chapter 4 the pump was a nuisance, but it was also a lever. Here the vessel holds chains and rings, and they sort it out among themselves. Some rings are always left. How many?

## The same law as for styrene {#sec:rop-same-law}

::: derivation der:rop-ring-left (What is left of the ring) {lean="none: two known equations are set equal"}
A chain with $n$ rings in it takes one more ring, and the step can go back:
$$ \text{chain}_n + \text{ring} \rightleftharpoons \text{chain}_{n+1}. $$
At equilibrium the constant is
$$ K = \frac{[\text{chain}_{n+1}]}{[\text{chain}_n]\,[\mathrm{M}]_\mathrm{eq}}. $$
For long chains there are nearly as many with $n$ rings as with $n+1$. The two cancel, and $K = 1/[\mathrm{M}]_\mathrm{eq}$, with concentrations counted in mol/L. Now put in $\ln K = -\Delta H/(RT) + \Delta S/R$, where $\Delta S$ belongs to 1 mol/L:
$$ \ln [\mathrm{M}]_\mathrm{eq} = \frac{\Delta H}{RT} - \frac{\Delta S}{R}. $$ {#eq:rop-ring-left}
This is @eq:cei-monomer-left again, counted from 1 mol/L and not from the pure liquid. The derivation never asked whether the monomer had a double bond or a ring.
:::

So the ceiling of Chapter 8 comes along without a new thought: it is the temperature at which $[\mathrm{M}]_\mathrm{eq}$ becomes equal to the concentration that you have. What differs is the size of the numbers. Double bonds give off much heat and lose much freedom. Rings give off little and lose little. The quotient can be the same.

::: figure fig:rop-ring-left {fig=m1-12-ring-left-against-heat width=1}
The ring that is left at equilibrium, for δ-valerolactone and γ-butyrolactone, computed with @eq:rop-ring-left from measured heats and entropies [@olsen2016thermodynamic] [@monomerdesign2025]. Above the dashed line for 1 mol/L no long chain forms from a solution of 1 mol/L.
:::

::: example ex:rop-valerolactone (A ring of six at two temperatures)
**What is left in the flask.** *For δ-valerolactone $\Delta H = \qty{-12.2}{kJ/mol}$ and $\Delta S = \qty{-28.6}{}\ \text{J/(mol K)}$ at 1 mol/L [@olsen2016thermodynamic]. How much ring is left at 25 °C and at 120 °C, if one starts with 1 mol/L? And with 5 mol/L at 25 °C?*

*Solution.* At 298 K
$$ \ln [\mathrm{M}]_\mathrm{eq} = \frac{-12200}{\qty{8.314}{} \times \qty{298.15}{}} + \frac{\qty{28.6}{}}{\qty{8.314}{}} = -\qty{4.92}{} + \qty{3.44}{} = -\qty{1.48}{}, $$
so $[\mathrm{M}]_\mathrm{eq} = \qty{0.23}{mol/L}$. Of 1 mol/L, 77 percent are in chains. At 393 K the sum is $-3.73 + 3.44 = -0.29$ and 0.75 mol/L are left. Only 25 percent are in chains.

With 5 mol/L at 25 °C again 0.23 mol/L are left, for the equation does not know the start. Now 95 percent are in chains.

*Check.* At 1 mol/L the ceiling is $12200/28.6 = \qty{427}{K}$, or 153 °C. The paper has 155 °C.
:::

Do the same for γ-butyrolactone, with −5.4 kJ/mol and −39.6 J/(mol K), and you get 13 mol/L at 25 °C. That is about as much as fits into the pure liquid. So this ring stands exactly at its ceiling at room temperature, even without any solvent. A measured value for the pure liquid is 22 °C [@cederholm2022lactide]. No wonder that people called it a ring that cannot be polymerized! They tried it at the wrong temperature.

## The solvent takes sides {#sec:rop-solvent}

In Chapter 8 a solvent did only one thing: it made the monomer thinner. In 2022 a group in Stockholm found the ceiling of lactide in five solvents, at the same concentration of 0.5 mol/L in each [@cederholm2022lactide]. If a solvent only took up room, all ceilings would have to be equal.

::: figure fig:rop-solvent {fig=m1-12-solvent-moves-the-ceiling width=1}
Ceilings of L-lactide at 0.5 mol/L in three solvents, from lines through measured points [@cederholm2022lactide].
:::

They lie more than 200 degrees apart.

::: example ex:rop-solvent (What the solvent pays)
**Two lines, two ceilings.** *The group kept living chains at four temperatures and measured the ring that was left. The slope of the line gives the heat, as in Chapter 8. In dimethylformamide it is −17 kJ/mol, with −43 J/(mol K) for the freedom. In chlorobenzene it is −21 kJ/mol, with −34. Both entropies belong to 0.5 mol/L. These four numbers stand in Figure 4 of the paper [@cederholm2022lactide]. Compute the two ceilings. Is it the heat or the freedom that makes the difference?*

*Solution.* $17000/43 = \qty{395}{K}$ and $21000/34 = \qty{618}{K}$, or 122 and 345 °C. The paper has 119 and 343 °C from unrounded numbers. The second ceiling is 1.56 times the first one in kelvin. The heats give a factor of $21/17 = 1.24$, and the losses of freedom give $43/34 = 1.26$. Each does a half.

*Check.* Why should the heat be smaller in dimethylformamide? It is a polar solvent with a C=O group. It holds the free ring well, better than it holds the chain. This bond must be given up when the ring goes into the chain, and the price is missing in the heat. But be careful with the share of the freedom. The authors find with a computer model that it should be nearly the same in all the solvents. And in chlorobenzene the warmest flask was at 125 °C, as the third table of the supporting file says. The ceiling lies more than 200 degrees above it, where the line was only drawn longer.
:::

The authors say it in three words: like recycles like. A solvent that is similar to the ring calls the ring back out of the chain.

::: pitfall pit:rop-ceiling-needs-three (A ceiling needs three words)
"The ceiling of polylactide is 343 °C" is half a sentence. The full one says: at 0.5 mol/L, in chlorobenzene. For the pure melt the same paper names a ceiling above 600 °C. No chain of polylactide lives to see that temperature, for it falls apart long before in other ways. So always say the monomer, the concentration and the solvent.
:::

## Back to the ring {#sec:rop-back-to-the-ring}

What do you gain from a low ceiling? A way back. The group took polylactide, in a solvent that likes the ring, above its ceiling. A catalyst was there, for without a living end nothing happens (@law:cei-needs-an-active-end). After one hour at 140 °C 96 percent of it was a ring again, and after two hours 98 percent.

::: figure fig:rop-back {fig=m1-12-back-to-the-ring width=1}
Polylactide goes back to lactide at 140 °C, measured points [@cederholm2022lactide]. The lower line is the part of the rings that has become *meso*, the ring with one wrong hand.
:::

Look at the lower line, too. The hands of the units survive nearly all of it. So the ring that comes back can again become a chain that forms crystals. And when chains with a closed OH end were taken, they stayed whole. The rings leave one by one from the OH end. It is the zip of Chapter 8 once more, only that each tooth of it is a ring.

As a plant sees it, this is a hope and not yet a habit. The waste must be sorted, the solvent must be recovered, and all of it costs energy. Chapter 14 puts this way beside the others. Nobody should try it with a cup at home: hot plastic gives off harmful vapour.

## The other way out: water {#sec:rop-water}

An ester can also go apart with water, and then the ring is not needed.

::: example ex:rop-water-against-polylactide (A quarter of the weight in water)
**Water for all links.** *How much water does one need to turn 72 g of polylactide into lactic acid?*

*Solution.* A unit has 72.06 g/mol, and each unit has one ester link. So 72 g have one mole of links, and each link takes one molecule of water. This is 18 g, a quarter of the weight. The result is 90 g of lactic acid.

*Check.* The mass is right: $72 + 18 = 90$, and lactic acid has 90.08 g/mol.
:::

There is far more water than this in each heap of leaves and in each litre of the sea. So why does the cup not disappear in the garden? Because the equilibrium says yes and the rate says no. Below its glass transition near 60 °C the plastic is stiff [@wikipediapolylacticacid2026], water enters slowly, and the links react slowly. In the laboratory it took 110 weeks at 37 °C until a sample of L-chains had lost half of its mass. With half of the units from the other hand it took 10 weeks, for such chains form no crystals [@aarsen2024designed].

::: figure fig:rop-compost {fig=m1-12-compost-needs-heat width=1}
Seven surroundings in which plastics were tested, by their temperature, from a review [@aarsen2024designed]. In the time of the tests polylactide broke down only in the two warmest.
:::

So the small word on the cup is true, but it has a small print. *Compostable* means a plant that keeps its heap near 58 °C. It does not mean your garden, and it does not mean the sea.

::: check chk:how-much-ring-stays
1. @fig:rop-check-left shows the line of a ring. A flask starts with 2 mol/L. At which temperature do chains begin to form when it cools? How much ring is left at the point P?
2. A flask starts with 1 mol/L of a ring and a second one with 4 mol/L. Both reach equilibrium at the same temperature. In which is more ring left?
3. Why does a solvent that likes the ring lower the ceiling?
4. Polylactide with closed OH ends is held above its ceiling. What happens?
:::

::: figure fig:rop-check-left {fig=m1-12-check-ring-left width=0.8}
For the check question 1. The line of a ring that we have made up. The point P lies on the line.
:::
