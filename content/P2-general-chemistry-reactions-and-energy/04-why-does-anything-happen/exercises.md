---
title: Problems
---

Use the values of the table in [@wagman1968], which are printed in the problems or in @fig:why-standard-entropies. If no temperature is given, it is 25 °C, which is 298.15 K. If you need it, the gas constant is \const[4]{R}.

## First steps

::: exercise exr:why-signs {level=1 kind=context}
Say for each change if the entropy of the system goes up, goes down or stays about the same. Give a reason in one sentence each.

1. $\ce{2 H2O2(l) -> 2 H2O(l) + O2(g)}$
2. $\ce{I2(s) -> I2(g)}$
3. $\ce{CaO(s) + CO2(g) -> CaCO3(s)}$
4. $\ce{Ag+(aq) + Cl-(aq) -> AgCl(s)}$
5. $\ce{H2(g) + Cl2(g) -> 2 HCl(g)}$
6. A gas is pressed into half its volume, at the same temperature.
:::

::: exercise exr:why-more-ways {level=1 kind=computation}
@fig:why-problem-more-ways shows three small solids, each caught at one moment. Every dot is a packet of energy, and every square is a place. Which solid has the most ways? Guess first and then count. Which wrong rule makes C look like the winner?

::: figure fig:why-problem-more-ways {fig=p2-04-problem-more-ways width=1}
Three solids with their packets of energy. A has four packets on four places, B has three on six, and C has five on three.
:::
:::

::: exercise exr:why-read-the-box {level=1 kind=context}
@fig:why-problem-read-the-box shows a box of gas before and after a reaction. The dark balls with a stripe are nitrogen and the white ones are hydrogen. Nothing else is in the box.

1. Write the equation with the smallest whole numbers.
2. Does the entropy of the system go up or down? Say what in the picture tells you.
3. The box gives out heat while this happens. Give the signs of $\Delta H$ and $\Delta S$. Does the reaction need a high or a low temperature?

::: figure fig:why-problem-read-the-box {fig=p2-04-problem-read-the-box width=1}
The same box before and after a reaction. A drawing: real molecules of a gas are much further apart.
:::
:::

::: exercise exr:why-ammonia {level=1 kind=computation}
For $\ce{N2(g) + 3 H2(g) -> 2 NH3(g)}$ the table gives $\Delta H^\circ = \qty{-92.22}{kJ/mol}$ and the entropies 191.61, 130.68 and 192.45 J/(mol K) for nitrogen, hydrogen and ammonia.

1. Compute $\Delta S^\circ$ and $\Delta G^\circ$.
2. The table also has $\Delta_\mathrm{f}G^\circ(\ce{NH3(g)}) = \qty{-16.45}{kJ/mol}$. Compare the two results. The values of the table were first rounded to 0.01 kcal, and 1 kcal is 4.184 kJ. Is your difference a mistake?
:::

::: exercise exr:why-snowflake {level=1 kind=context}
Find the mistake in this answer from a test: *"A snowflake is a highly ordered crystal. It forms from water vapour, where the molecules fly about. The entropy falls by a large amount. So a snowflake cannot form by itself, and in a cloud something else must do the work."* One sentence of the four is wrong. Which one, and what is missing? Is there one more word that you would change?
:::

::: exercise exr:why-read-lines {level=1 kind=data}
@fig:why-problem-read-lines has the lines of $\Delta G$ for three changes A, B and C.

1. Read $\Delta H$ of each change from the graph.
2. Which change has the largest $\Delta S$, and which has a $\Delta S$ below zero? Compute $\Delta S$ of A from two points of its line.
3. Which of the three can run at 300 K? Which at 700 K?
4. One is a solid that gives off a gas when it is hot. One is a gas that joins with a solid. One is a liquid that falls apart into another liquid and a gas, and gets warm. Which is which?

::: figure fig:why-problem-read-lines {fig=p2-04-problem-read-lines width=0.9}
$\Delta G$ of three changes against the temperature. The lines are made up for this problem.
:::
:::

## On your own

::: exercise exr:why-rubber-band {level=2 kind=context}
You need two people, one wide rubber band without cracks, and safety glasses for both. Leave the experiment out if latex gives one of you a rash or trouble with breathing. Hold the band low in front of you, away from both faces. Stretch it slowly to about twice its length, and not more. The other person touches it with the inside of the wrist. Wait a minute with the band still stretched, let it get short slowly, and touch it again. Never let an end go while the band is stretched.

Rubber gets warm when you stretch it, and cool when it gets short. At twice the length the change is small, and you may feel nothing. A wide band helps, because more rubber holds more heat. A faster or longer stretch would show more, but a band can snap, so do not do that. The questions need only the first sentence of this paragraph.

1. Now let the band get short slowly, so that it keeps the temperature of the room. It takes in heat from the air. Is its entropy larger when it is long or when it is short? Use @eq:why-heat-over-t.
2. @fig:why-problem-rubber-band shows a model: a chain of ten links, and each link points to the left or to the right. In how many ways can the chain be ten links long to the right? In how many ways can its ends meet? Where have you seen this count before?
3. This part is for paper only. A small weight hangs from a rubber band, and the air around the band gets warmer. The model says that something unexpected happens. What?

::: figure fig:why-problem-rubber-band {fig=p2-04-problem-rubber-band width=1}
A rubber band, and a chain of ten links as a model of one of its molecules. The links of the short chain are drawn a little above each other so that you can see them.
:::
:::

::: exercise exr:why-air-in-half {level=2 kind=estimation}
Estimate the chance that at this moment all the air of your room is in the left half of it.

1. Guess the volume of the room. One mole of gas fills 24.8 L at 25 °C and 1 bar. How many molecules is that?
2. Write the chance as a power of ten.
3. How small must a box be, so that you find all its air in the left half once in about a thousand looks? Give the edge of the box in nanometres.
:::

::: exercise exr:why-boiling-water {level=2 kind=data}
When water boils, liquid and vapour are in balance. Use $\Delta H^\circ = \qty{44.01}{kJ/mol}$ and $\Delta S^\circ = \qty{118.91}{J/(mol K)}$ at 25 °C.

1. At which temperature does $\Delta G^\circ$ turn? At a pressure of 1 bar water boils at 372.76 K [@iapws1992]. By how much is the estimate off?
2. The heat capacity of the vapour is 33.58 J/(mol K) and that of the liquid is 75.29. Does $\Delta H$ get larger or smaller on the way from 25 °C to 100 °C? Compute $\Delta H$ and $\Delta S$ at 373.15 K.
3. Compute the turning temperature again with these two values. What did the first estimate leave out?
:::

::: exercise exr:why-boudouard {level=2 kind=computation source=berthelot1879}
Glowing carbon turns carbon dioxide into carbon monoxide:
$$ \ce{C(s) + CO2(g) -> 2 CO(g)}. $$
Berthelot found in 1879 that this is easy to carry out and that it takes in heat, and that did not fit his principle. The table has $\Delta_\mathrm{f}H^\circ = \qty{-393.51}{kJ/mol}$ for $\ce{CO2}$ and \qty{-110.52}{kJ/mol} for $\ce{CO}$, and the entropies 5.74, 213.74 and 197.67 J/(mol K) for graphite, $\ce{CO2}$ and $\ce{CO}$.

1. Compute $\Delta H^\circ$, $\Delta S^\circ$ and $\Delta G^\circ$ at 25 °C.
2. Where does the answer turn? Steel glows red at about 1000 K. Does your result fit with the word "glowing"?
3. A stove burns coal with little air. Why is it dangerous to close it down while the coal still glows? Which gas forms, and which warning do you know about it?
:::

::: exercise exr:why-hand-warmer {level=2 kind=computation}
In a hand warmer iron powder rusts in the air. Take the equation $\ce{4 Fe(s) + 3 O2(g) -> 2 Fe2O3(s)}$ with $\Delta_\mathrm{f}H^\circ = \qty{-824.2}{kJ/mol}$ for the oxide and the entropies 27.28, 205.14 and 87.40 J/(mol K) for iron, oxygen and the oxide.

1. Compute $\Delta H^\circ$, $T\,\Delta S^\circ$ and $\Delta G^\circ$ at 25 °C.
2. Draw the ledger, in the style of @fig:why-cold-pack-ledger. In which two ways does it differ from the ledger of the cold pack?
3. The real product has water in it, and the pack contains salt and charcoal too. Which of your statements are safe all the same?
:::

::: exercise exr:why-fridge {level=2 kind=context}
A fridge takes heat out of its cold inside and gives it to the warm kitchen, as in @fig:why-problem-fridge. A neighbour says that this breaks the second law.

1. Pull out the plug, and suppose that 100 kJ still went from the inside at 4 °C to the kitchen at 20 °C. Compute the total entropy change.
2. Now the motor runs. All its work ends up as heat in the kitchen. How much work must it do at least for these 100 kJ, so that the total does not go down?
3. A real fridge needs a few times more. Where could the rest go?

::: figure fig:why-problem-fridge {fig=p2-04-problem-fridge width=0.8}
The heat flows of a fridge. The widths of the arrows are to scale for the best possible machine.
:::
:::

::: exercise exr:why-two-waters {level=2 kind=computation}
One kilogram of water at 80 °C flows into one kilogram at 20 °C, and no heat gets out. Each of them takes 4.18 kJ to warm by one kelvin.

1. What is the temperature at the end? How much does the entropy of the hot water change, and how much that of the cold water?
2. Show with the numbers that the two kilograms do not go back to 80 °C and 20 °C.
3. No heat went to the surroundings. Which number of ways has grown?
:::

::: exercise exr:why-vapour {level=2 kind=data}
Water at 25 °C has $\Delta G^\circ = \qty{8.56}{kJ/mol}$ for its change to vapour at 1 bar. Still, puddles dry.

1. Vapour that spreads out from 1 bar to a smaller pressure $p$ gains the entropy $R\ln(\qty{1}{bar}/p)$ for each mole, as in @ex:why-water-from-above. Its energy stays the same. By how much does $\Delta G$ change?
2. At which pressure $p$ are water and vapour in balance? Compare your result with the measured 3.170 kPa [@iapws1992].
3. In a room the vapour has a pressure of 1.5 kPa. What does the puddle do? What would make it stop?
:::

## For the long evening

::: exercise exr:why-mixing {level=3 kind=derivation}
A crystal has $N$ places. A part $x$ of them has blue atoms, and the rest has red ones. All atoms are of the same size, and it makes no difference for the energy who sits beside whom.

1. Show that the atoms can be placed in $W = N!/[(xN)!\,((1-x)N)!]$ ways.
2. For a large number $n$ you may use $\ln n! \approx n \ln n - n$. Derive the entropy of mixing for one mole of places:
$$ \Delta S_\mathrm{mix} = -R\,[\,x\ln x + (1-x)\ln(1-x)\,]. $$
3. For which $x$ is it largest? Compare the value there with @ex:why-two-flasks, and explain why the two agree.
4. Dry air is nearly a mixture of 21 parts of oxygen and 79 parts of nitrogen, and the formula holds for gases too. How much work do you need at least to separate one mole of air at 25 °C?
:::

::: exercise exr:why-narrow-peak {level=3 kind=computation}
@sec:why-narrow-peak used a rule and did not derive it: the number of heads differs from $N/2$ by about $\tfrac12\sqrt N$.

1. Compute the chance of exactly $N/2$ heads for $N = 4$, 16 and 64, with the numbers of ways. What happens to this chance each time that $N$ gets four times as large?
2. The height of the peak falls like $1/\sqrt N$, and the sum over all splits stays 1. What does this say about the width of the peak? And about the width divided by $N$?
3. About 95 of 100 throws lie within twice the distance $\tfrac12\sqrt N$. How many coins must you throw, so that 95 of 100 throws have between 49.5 and 50.5 percent heads?
4. Check question 3 with a spreadsheet or a short program that adds the ways. Work with logarithms, because the numbers get too large.
:::

::: exercise exr:why-ice-sheet {level=3 kind=computation source=lieb1967}
@der:why-residual says that ice has $(3/2)^N$ patterns, and it treats the molecules as if they did not depend on each other. Test this on a flat sheet of ice, as in @fig:why-residual-entropy (a). To have no edges, let a line that leaves the sheet on the right come in again on the left, and the same for top and bottom.

1. Take two rows with two molecules each. How many lines are there, and how many patterns without the rule?
2. Count the patterns in which each molecule has two hydrogen atoms near and two far. Take pencil and paper, or a short program. Compare with $(3/2)^4$.
3. Do the same for four rows of four with a program. Compute $W^{1/N}$ for both sheets, where $N$ is the number of molecules.
4. Elliott Lieb found the exact value for an endless flat sheet in 1967: $W^{1/N} = (4/3)^{3/2}$. How far off is the estimate 3/2, in J/(mol K)?
:::
