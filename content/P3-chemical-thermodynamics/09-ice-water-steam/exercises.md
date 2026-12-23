---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. A pencil and a pocket calculator are enough for all of them. No problem asks you to heat, to press or to cool anything.

These values serve for the whole page. Water: heat of melting 6.01 kJ/mol, heat of boiling 40.65 kJ/mol at 100 °C and 44.0 kJ/mol at 25 °C. It boils at 373.12 K at 1.013 bar. $R = 8.314$ J/(mol K). One mole of water is 18.0 g.

## First steps

::: exercise exr:ice-unknown-map {level=1 kind=data}
@fig:ice-problem-unknown has the map of an invented substance with three marked places.

1. Which phase is at each place?
2. At which temperature does the substance boil at 1 bar? Read it from the picture.
3. Is the solid denser than the liquid? How do you see it?
4. You start at place 1 and warm the solid at 0.05 bar. Which phase comes next?
:::

::: figure fig:ice-problem-unknown {fig=p3-09-problem-map-of-an-unknown width=0.9}
For @exr:ice-unknown-map. An invented substance. The pressure axis is logarithmic.
:::

::: exercise exr:ice-mexico {level=1 kind=computation}
A large city lies 2250 m above the sea. The formula behind @fig:ice-height gives a pressure of 0.783 bar there. How hot is boiling water in this city? By how many degrees is it colder than at the sea?
:::

::: exercise exr:ice-bottle {level=1 kind=context}
A bottle comes out of the fridge at 5 °C and stands in a room at 28 °C. The vapour pressure of water is 0.0087 bar at 5 °C and 0.0378 bar at 28 °C.

1. From which relative humidity on does the bottle get wet on the outside?
2. The room has 40 percent. Does it get wet?
3. A neighbour says that the water comes through the glass. Name one simple observation that speaks against this.
:::

::: exercise exr:ice-room-air {level=1 kind=estimation}
How much water is in the air of a room? Take 50 m³ at 25 °C with a humidity of 60 percent. Guess first: is it a spoon, a glass, or a bucket? Then compute it with the numbers of @fig:ice-dew.
:::

## Two ideas

::: exercise exr:ice-sulfur-melts {level=2 kind=computation}
Monoclinic sulfur melts at 120 °C at 1 atm. Its melting line ends in the high corner of @fig:ice-sulfur, at 151 °C and 1288 atm. Melting one mole of atoms takes 1.72 kJ.

1. Take the line as straight. By how much do 100 atm raise the melting point?
2. By how much does one mole of atoms grow when it melts?
3. Compare the lean of this line with that of ice. Which volume change is larger, and which entropy change?
:::

::: exercise exr:ice-two-readings {level=2 kind=data}
Ethanol has a vapour pressure of 0.0585 bar at 20 °C, and it boils at 78.3 °C at 1.013 bar.

1. Find the heat of vaporization from these two readings.
2. Water has 0.0234 bar at 20 °C and 0.474 bar at 80 °C. Do the same for water.
3. The heats of the two liquids are nearly equal. Why does ethanol still boil 22 K lower? Each of your two straight lines reaches 1 atm at $T = \Delta H/\Delta S$. Find $\Delta S$ for both lines.
:::

::: exercise exr:ice-brine {level=2 kind=computation}
Use the phase rule and @fig:ice-count.

1. Salt water, ice and vapour stand together in a closed vessel. How many freedoms are there? Name one quantity that you could choose, and name two that follow from it.
2. Now solid salt lies on the bottom too. How many are left?
3. Could a second kind of solid, a crystal of salt with water in it, be there as a fifth phase in balance?
4. Somebody adds more ice to the vessel of part 1. Which of the three quantities temperature, pressure and strength of the salt water have changed when there is balance again, at the temperature that you chose?
:::

::: exercise exr:ice-cooling-curve {level=2 kind=data views=true}
@fig:ice-problem-cooling has two walks on the map of water, both from right to left. One mole of steam is cooled, and it loses the same heat in each minute.

1. Draw the temperature against the lost heat for walk A, at 1 atm from 120 °C to −20 °C. How long is each piece, in kJ? Steam has 37 J/(mol K), water 75.3 and ice 37.6.
2. Draw it for walk B, at 0.003 bar. How many flat pieces has it?
3. The map shows both walks as straight lines at the same speed. What does the curve tell you that the map does not?
:::

::: figure fig:ice-problem-cooling {fig=p3-09-problem-cooling-curve width=1}
For @exr:ice-cooling-curve. Left: two walks on the map of water. Right: empty axes for your curves.
:::

::: exercise exr:ice-minus-two {level=2 kind=estimation}
At which depth under a sheet of ice does the ice melt at −2 °C? Ice has 917 kg/m³. First estimate it in your head from @fig:ice-glacier. Then use the slope of @eq:ice-minus-13. The measured melting line reaches −2 °C at 25.7 MPa. How far is your value from that?
:::

::: exercise exr:ice-bent-line {level=2 kind=derivation}
The heat of vaporization of water falls with the temperature. A better picture than a constant is a line, $\Delta_\mathrm{vap}H = a - bT$, with $a = 57.07$ kJ/mol and $b = 0.044$ kJ/(mol K).

1. Test the line at 0 °C and at 100 °C against the values of @sec:ice-not-straight.
2. Put it into @eq:ice-cc-slope and integrate. Show each step.
3. Compute the vapour pressure at 0 °C from the boiling point, once with your formula and once with a constant heat. The table has 0.0061 bar.
4. Which of the three assumptions of @der:ice-clausius-clapeyron does your formula still make?
:::

::: exercise exr:ice-box {level=2 kind=data}
Take the row for −20 °C from the table in @sec:ice-cold-water.

1. Compute $\mu_\text{water} - \mu_\text{ice}$ from the two pressures.
2. From the heat of melting and the heat capacities one gets 412 J/mol. By how many percent do the two values differ?
3. Findlay's table is not better than 0.02 mmHg. Change the pressure of ice by this much, up and down. Does the gap still say anything?
4. Which of the two ways would you trust more, and why?
:::

::: exercise exr:ice-freeze-dry {level=2 kind=context views=true}
A factory makes coffee powder without boiling. The coffee is frozen first. Then the air is pumped out, and the frozen block is warmed a little. The vapour goes to a colder plate and settles there as ice (@fig:ice-problem-dry).

1. Draw the walk of the water in the coffee on a map with its triple point. Treat the coffee as pure water. Name the change at each border that you cross.
2. Which pressure must the chamber never pass, if no liquid may appear?
3. The block has −20 °C and the plate −50 °C. Ice has 103 Pa at −20 °C. Why does the vapour go to the plate? Estimate its pressure there with 51.1 kJ/mol for the heat of sublimation.
4. How much heat does 1 kg of ice need to go off as vapour? Why must the factory heat a block that has to stay cold?
:::

::: figure fig:ice-problem-dry {fig=p3-09-problem-freeze-dry width=0.95}
For @exr:ice-freeze-dry. A chamber for drying in the cold, cut open and not to scale.
:::

## Three stars

::: exercise exr:ice-engine {level=3 kind=derivation}
Clapeyron had no entropy and no chemical potential. He had Carnot's engine. Derive his equation in his way, with the small cycle of @fig:ice-problem-engine.

A cylinder holds a liquid and its vapour. One mole boils at the temperature $T$ and the pressure $p$. Then the cylinder gets colder by a tiny step $\mathrm{d}T$, and the pressure falls by $\mathrm{d}p$. One mole turns back into liquid at the lower pressure. A last tiny step closes the circle.

1. Which area is the work of one round, if the two short sides are tiny?
2. How much heat does the engine take in at $T$?
3. What does Carnot's law say about the ratio of the two?
4. Put it together. Where in your steps did you need that the round is reversible?
:::

::: figure fig:ice-problem-engine {fig=p3-09-problem-tiny-engine width=0.9}
For @exr:ice-engine. One mole of liquid boils at the upper line and turns back at the lower one. The step in the pressure is drawn far too large.
:::

::: exercise exr:ice-own-corner {level=3 kind=computation}
Find the triple point of carbon dioxide without going there. You have two readings on each line.

| Line | $T$, K | $p$, bar |
| --- | --- | --- |
| solid and vapour | 185.0 | 0.4373 |
| solid and vapour | 195.0 | 1.0357 |
| liquid and vapour | 224.6 | 7.234 |
| liquid and vapour | 240.6 | 13.093 |

1. Compute the crossing of the two lines.
2. Compare it with the values in @sec:ice-three-maps. Which of the two numbers is worse, and why?
3. What does the difference of the two slopes tell you about the melting?
:::

::: exercise exr:ice-two-paths {level=3 kind=computation}
*Two paths.* How much heat turns one mole of ice into vapour near 0 °C?

- *Path 1.* Go over the liquid. The heat of melting is 6.01 kJ/mol, and the heat of vaporization at 0 °C is 45.05 kJ/mol.
- *Path 2.* Use the pressures of the vapour of ice, 259.9 Pa at −10 °C and 611.2 Pa at 0 °C.

1. Do the two paths agree?
2. Take Findlay's old pressures for path 2, 1.999 and 4.602 mmHg. What do you get?
3. Which error of the pressure at −10 °C would explain the gap in part 2?
4. In the map of water near the triple point the line of ice is steeper than the line of the liquid. Show that this must be so for each substance.
:::

::: exercise exr:ice-hidden-corner {level=3 kind=data views=true}
Rhombic sulfur, heated fast, melts at a point where another solid is lower. Find this point without heating anything.

For one mole of atoms you know two facts. Rhombic turns into monoclinic at 368.3 K, with $\Delta S = 1.09$ J/(mol K). Monoclinic melts at 393.15 K, with 1.72 kJ. Take both entropies as constant.

1. Draw $\mu$ of the three phases from 350 to 400 K on squared paper. Use $\mu$ of monoclinic sulfur as the zero line, as @fig:ice-moved-crossing does with water.
2. Read the temperature at which the lines of rhombic and liquid sulfur cross. Then compute it.
3. How high above the monoclinic line is the crossing?
4. Compare with Findlay's value of 114.5 °C.
:::

::: exercise exr:ice-hundred-bar {level=3 kind=derivation}
Does the air change the vapour pressure of water? Take water at 25 °C with an inert gas over it that presses with $p$ on the liquid. The gas does not dissolve, and the vapour is ideal.

1. The pressure on the liquid rises by $\mathrm{d}p$. By how much does its $\mu$ rise?
2. The vapour must follow. By how much does its own pressure $p_\mathrm{w}$ rise?
3. Integrate and compute $p_\mathrm{w}/p^*$ for 1 bar and for 100 bar of gas. One mole of the liquid takes 18.07 cm³.
4. Real air has another effect that works in the opposite direction. Which one?
:::

::: exercise exr:ice-kitchen-report {level=3 kind=context}
*Where is the border?* A report on the internet says: "In our kitchen we made water boil at 30 °C. We stirred a powder into a glass of water, and at once it bubbled strongly. The pressure in the room was 1.0 bar. So the vapour pressure of water depends on what you put into it, and tables are wrong."

1. What does the table say on water at 30 °C? The value is 0.0425 bar.
2. Draw a border around the thing that the report calls "water". What could cross the border or be made inside it?
3. Name a test that tells vapour of water from another gas. Think of what happens when the bubbles meet cold water.
4. Is there a sentence in the report that you accept? Judge each of the four sentences.
:::
