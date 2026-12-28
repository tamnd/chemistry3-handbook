---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. If nothing else is said, a tonne of hydrogen from water takes 50 MWh, and gases are ideal. All problems are paper work with numbers, and nobody needs a chemical for them.

## First steps

::: exercise exr:mtl-ladder {level=1 kind=computation}
- *(a)* How many molecules of hydrogen does one carbon dioxide need on its way to methanol, and how many on its way to methane? Count rungs first, and check with the two equations.
- *(b)* Acetic acid has two carbon atoms. What is the *mean* oxidation number of the two? Compare it with the mean of methanol and carbon monoxide.
- *(c)* Do the same for ethene and methanol. Why does @eq:mtl-to-ethene need no hydrogen and no oxygen from outside?
:::

::: exercise exr:mtl-read-share {level=1 kind=data}
Use @fig:mtl-methanol-at-equilibrium.

- *(a)* Read the share at 250 °C for all four pressures.
- *(b)* At which temperature does each curve pass 50 percent?
- *(c)* From 10 to 100 bar the pressure grows by a factor of ten. How many kelvin does this buy at 50 percent?
:::

::: exercise exr:mtl-methanol-for-acid {level=1 kind=computation}
A plant makes 1000 t of acetic acid a day from methanol and carbon monoxide. Take it that all of both reacts.

- *(a)* How many tonnes of each does it need in a day?
- *(b)* The methanol is made from carbon monoxide, too. In which ratio does the whole works need carbon monoxide and hydrogen, in moles?
- *(c)* How many megawatts of heat does the last step give?
:::

::: exercise exr:mtl-hydrogen {level=1 kind=computation}
- *(a)* How much hydrogen does a tonne of methanol need from carbon monoxide, and how much from carbon dioxide?
- *(b)* The hydrogen comes from water. How much electricity is that in each case?
- *(c)* Where does the difference end up?
:::

## Two ideas at once

::: exercise exr:mtl-recycle {level=2 kind=computation}
In a loop the share $f$ of the gas reacts on each way through the reactor. The methanol is taken out as a liquid, and the rest goes back.

- *(a)* Nothing is let out. For one part of fresh gas, how many parts come back? Compute it for $f$ = 40, 25 and 10 percent.
- *(b)* Now 2 percent of the returning gas is let out each time. Which part of the fresh gas becomes methanol, if $f$ is 25 percent?
- *(c)* One percent of the fresh gas is methane, which never reacts. How much of it goes round in the end, for one part of fresh gas?
:::

::: exercise exr:mtl-heat {level=2 kind=computation}
A plant makes 3000 t of methanol a day from carbon monoxide.

- *(a)* How many megawatts of heat does it have to take away?
- *(b)* One kilogram of water takes 1.7 MJ when it boils in the shell around the tubes. How many kilograms of steam are made in a second?
- *(c)* Somebody wants to save the water and leave the heat in the gas. The gas gets 10 K hotter for each percent that reacts. It comes in at 230 °C and 50 bar. Use @fig:mtl-methanol-at-equilibrium to find where it stops, to about 10 K.
:::

::: exercise exr:mtl-electrons {level=2 kind=derivation views=true}
Take the ring of @fig:mtl-ring-of-carbonylation.

- *Symbols:* write the six equations of @sec:mtl-ring one below the other, the two outside and the four steps. Strike out all that stands on both sides. What is left?
- *Curve:* draw the number of electrons at the metal against the steps, for two times around the ring.
- *Particles:* a third carbon monoxide sits down on the rhodium of the start, before the methyl iodide comes. How many electrons does the metal have now? What can it not do any more?
- *(d)* Rhodium stands in group 9. Would the count of step 1 also come out with iridium, or with palladium from group 10?
:::

::: exercise exr:mtl-carbon-dioxide-in {level=2 kind=computation}
A plant is to make 100,000 t of methanol a year from carbon dioxide and water.

- *(a)* How much carbon dioxide does it take in?
- *(b)* How many gigawatt hours does the hydrogen need, and how many megawatts is that if it runs all the year?
- *(c)* How much water is split for one tonne of methanol, and how much of it comes back in the reactor?
- *(d)* A wind turbine has 5 MW and gives 40 percent of it in the mean. How many of them does the hydrogen need?
:::

::: exercise exr:mtl-wax {level=2 kind=computation}
All shares are shares of the mass. Take @eq:mtl-chain-share and @fig:mtl-one-number-decides.

- *(a)* Show that the chains with *more* than $m$ carbon atoms hold the share $S_m = \left(1+m(1-\alpha)\right)\alpha^m$. (Test it with $m = 0$ and $m = 1$.)
- *(b)* How much is above 20 carbon atoms for $\alpha = 0.90$ and for 0.95?
- *(c)* A plant wants C12 to C20 for aeroplanes and diesel engines. It takes $\alpha = 0.95$ and cuts the wax. Three fifths of the wax become C12 to C20. How much does it get in all? Without cutting, the best value is 30 percent.
:::

::: figure fig:mtl-problem-claim-of-a-firm {fig=t4-12-problem-claim-of-a-firm width=1}
A page from a brochure. The firm and all its numbers are invented.
:::

::: exercise exr:mtl-claim {level=2 kind=context}
Read the brochure of @fig:mtl-problem-claim-of-a-firm. A litre of methanol weighs 0.791 kg and gives 4.4 kWh when it burns.

- *(a)* Is the number for the carbon dioxide right?
- *(b)* Is the number for the electricity possible? Compare it with what is in the fuel.
- *(c)* How much electricity does the hydrogen need for 1000 litres?
- *(d)* "Our methanol takes carbon dioxide out of the air." Write one honest sentence in its place.
:::

## An evening each

::: exercise exr:mtl-derive-chain {level=3 kind=derivation views=true}
- *Symbols:* show that the shares of @eq:mtl-chain-share add up to 1. Then find for which $n$ the share $w_n$ is largest, and compute this $n$ for $\alpha$ = 0.85.
- *Curve:* a chemist has measured 5.5 percent of the mass at $n = 4$, 5.8 at 8, 4.5 at 12 and 3.1 at 16. (The numbers are invented.) Draw $\ln(w_n/n)$ against $n$. Why must it be a straight line, and what is $\alpha$?
- *Particles:* the point at $n = 1$ lies above the line, and the one at $n = 2$ below it. Tell a story of what happens on the metal that fits both.
:::

::: exercise exr:mtl-best-alpha {level=3 kind=derivation}
Use $S_m$ from @exr:mtl-wax. The chains from $a+1$ to $b$ carbon atoms hold $S_a - S_b$.

- *(a)* Show that $\mathrm{d}S_m/\mathrm{d}\alpha = m(m+1)(1-\alpha)\,\alpha^{m-1}$.
- *(b)* Find the $\alpha$ that gives the most C5 to C11, and how much it is (@fig:mtl-forty-eight-percent).
- *(c)* Do the same for C2 to C4 and for C12 to C20.
- *(d)* The three best values are about 57, 48 and 30 percent. Why does the group of nine lengths get the least?
:::

::: figure fig:mtl-problem-two-feeds {fig=t4-12-problem-two-feeds width=1}
Where the carbon is at equilibrium at 250 °C and 50 bar, for four mixtures of the two carbon oxides. Each has the hydrogen that its equations ask for. Computed with both reactions.
:::

::: exercise exr:mtl-tenth-of-dioxide {level=3 kind=computation}
In a real gas a part of the carbon is dioxide. Two reactions run then, @eq:mtl-from-monoxide and $\ce{CO2 + H2 <=> CO + H2O}$. @fig:mtl-problem-two-feeds and the table show the end, for 100 carbon atoms that went in.

| Dioxide in the feed | Methanol | Monoxide | Water |
| --: | --: | --: | --: |
| 0 | 51.9 | 48.1 | 0 |
| 10 | 49.8 | 40.5 | 0.3 |
| 70 | 26.4 | 13.9 | 10.3 |
| 100 | 16.5 | 8.5 | 24.9 |

- *(a)* How many of the 100 carbon atoms are dioxide at the end? Do it for each row.
- *(b)* Show that the water counts the dioxide that has reacted. Why must it be so?
- *(c)* What did the ten molecules of dioxide in the second row do?
- *(d)* How many molecules of water leave the reactor for each molecule of methanol, in the second row and in the last one? What does this mean for the catalyst (@sec:mtl-from-dioxide)?
- *(e)* The methanol and the water are taken out, and the rest goes round. How much water leaves for each methanol in the end, if the feed is all dioxide and nothing is lost?
:::

::: exercise exr:mtl-ethene-route {level=3 kind=context}
Before the ring of rhodium much acetic acid was made from ethene and oxygen, by way of another molecule [@wikipediaaceticacid2026]. In sum it is $\ce{C2H4 + O2 -> CH3COOH}$. Take invented prices for one tonne: ethene 900 coins, oxygen 60, methanol 360, carbon monoxide 250.

- *(a)* What do the materials for one tonne of acid cost on each way?
- *(b)* At which price of ethene would the two be the same?
- *(c)* In a year of crisis methanol costs 1450 coins and carbon monoxide 800, and ethene stays. What now?
- *(d)* On both ways the acid has a bond between two carbon atoms. Who made it on the way with ethene, and when? Use this to say why the way through methanol can start from coal, wood or gas, and the other one not so easily.
:::

::: exercise exr:mtl-ship {level=3 kind=estimation}
A large ship burns 30,000 t of methanol a year. The methanol is made from carbon dioxide, and the electricity comes from solar cells.

- *(a)* How much electricity does the hydrogen need in a year?
- *(b)* In a sunny country 2000 kWh of light fall on a square metre in a year, and a cell turns a fifth of it into electricity. How large is the area of the cells? The field needs about twice as much land.
- *(c)* How many tonnes of oil would do the same work, if a tonne of oil gives 40 GJ and one of methanol 19.9?
- *(d)* Name three things that your estimate leaves out. Which of them makes the field larger?
:::
