---
title: Problems
---

Unless the text says something else, the example person has 5 L of blood with 5 mmol/L of glucose, a brain that uses 120 g of glucose a day, and 10 MJ a day. These people are invented, and so are all amounts without a source. Glucose has 180.2 g/mol and gives 15.6 kJ/g. All work here is on paper.

## Short ones {#sec:bdy-short-ones}

::: exercise exr:bdy-who-am-i {level=1 kind=context}
Which of the five organs says this?

(a) "I make a fuel that I cannot burn." (b) "I take one molecule and give two back, and I use no oxygen." (c) "I hold most of the glycogen, and I give none of it away." (d) "I take from everybody and give back only $\ce{CO2}$ and water." (e) "I hold most of the energy of the body, and I let it go when insulin is low."
:::

::: exercise exr:bdy-another-spoon {level=1 kind=computation}
Another person has 4.0 L of blood with 4.4 mmol/L of glucose. How many grams of glucose are in it? How many kilojoules is this? For how many minutes would it cover the 116 W of the whole body?
:::

::: exercise exr:bdy-lactate-of-a-day {level=1 kind=computation}
The red blood cells of a person send 90 g of lactate ($\ce{C3H5O3-}$, 89.1 g/mol) into the blood in a day. The liver turns all of it into glucose. How many grams of glucose are made? How many moles of ATP or GTP does the liver pay, and how many did the red cells win? How many grams of palmitic acid (256 g/mol, 106 ATP) pay the bill of the liver?
:::

::: exercise exr:bdy-which-hour {level=1 kind=context views=true}
@fig:bdy-unknown-hour shows a map with some streets open. Which hour is it: after a meal, on a run, in the morning, or without insulin? Give two streets that decide it, and one street that is open in more than one of these hours.
:::

::: figure fig:bdy-unknown-hour {fig=b2-14-problem-unknown-hour width=1}
For @exr:bdy-which-hour. The map of the volume in an hour without a name.
:::

## Two ideas in each {#sec:bdy-two-ideas}

::: exercise exr:bdy-no-phosphatase {level=2 kind=context}
**One street less.** A person is born without glucose 6-phosphatase. Use the map and no other knowledge.

1. What happens to the glycogen of the liver over the months?
2. Can this liver help the blood by building glucose from lactate? Look at the *last* step of the way up.
3. What happens to the lactate in the blood?

This is a question about streets. The illness itself needs a doctor.
:::

::: exercise exr:bdy-in-and-out {level=2 kind=data}
**In and out.** An invented body has 4.0 L of blood. Its glucose is measured every half hour:

| Time, min | 0 | 30 | 60 | 90 | 120 |
| --- | --- | --- | --- | --- | --- |
| mmol/L | 5.0 | 6.5 | 7.5 | 7.5 | 6.0 |

From the gut comes glucose at a steady 30 g in an hour, during all two hours. The liver gives nothing in this time. How many grams leave the blood in each half hour? When is the flow out largest? Why does it not stand still although the inflow does?
:::

::: exercise exr:bdy-a-week-from-the-liver {level=2 kind=estimation}
**Can this be true?** Somebody claims that a liver holds enough glycogen to feed the brain for a week. A liver has a mass of about 1.5 kg, and each gram of glycogen holds 3 to 4 g of water. First guess, then compute the mass of this store. What do you say?
:::

::: exercise exr:bdy-ratio-in-the-morning {level=2 kind=computation}
**From the gas to the organs.** In the morning a person at rest has a respiratory quotient of 0.75. With 0.70 for fat and 1.00 for sugar, which share of the oxygen goes to sugar? The person uses 0.90 mol of $\ce{O2}$ in an hour. How many grams of glucose burn in this hour? Compare it with what the brain uses, and say what this means for the muscles. Protein is left out.
:::

::: exercise exr:bdy-alanine-round {level=2 kind=computation}
**The other circle.** A muscle turns glucose into two pyruvate, puts an amino group on each and sends off two alanine. The liver takes the amino groups off, builds glucose and makes one urea. This costs 4 phosphates for the urea and 6 for the glucose. Write the books of muscle, liver and body for ATP, NADH and nitrogen. Compare with @ex:bdy-cori: what does this circle do that the other one does not do?
:::

::: exercise exr:bdy-winter-sleep {level=2 kind=context views=true}
**A long winter.** An invented animal sleeps for a winter. It eats nothing, drinks nothing and passes no urine, and in spring it has its muscles still. Draw the map of @fig:bdy-morning-map for this animal. Which streets must be wide? Which store pays? Where does the water come from? One street must do something that ours does not do: what must happen to the nitrogen?
:::

::: exercise exr:bdy-phosphate-at-the-wall {level=2 kind=context views=true}
**One group more.** Draw glucose and glucose 6-phosphate at the wall of a muscle cell, in three views: what one measures outside, what the molecules do, and how one writes it. Why does one of them get through a door and the other one not? What would happen to the store of the muscle, and to the runner, if the wall had a door for both?
:::

::: exercise exr:bdy-acid-twice {level=2 kind=computation}
**Open and closed.** The example blood has 24 mmol/L of $\ce{HCO3-}$ and 1.2 mmol/L of $\ce{CO2}$. 8.0 mmol/L of acid come in. Compute the pH with lungs that hold the $\ce{CO2}$, and in a closed bottle. How many times as much H⁺ is there in the second case? Then read both points in @fig:bdy-acid.
:::

## Longer ones {#sec:bdy-longer-ones}

::: exercise exr:bdy-long-walk {level=3 kind=estimation}
**A long walk.** The example person walks and turns over 300 W of chemical energy. The body holds 500 g of glycogen with 17.5 kJ/g.

1. How long would the glycogen last if nothing else burned?
2. How long if half of the energy came from fat?
3. Which mass of fat burns in the second case?
4. Give two reasons why the true time is shorter than the one of part 2.

This is a sum about stores and no plan for a walk.
:::

::: exercise exr:bdy-tap-and-drain {level=3 kind=derivation}
**A tap and a drain.** Let glucose come into the blood at a steady rate $S$, and let it leave at the rate $kG$, where $G$ is the level.

1. Write the balance as a differential equation, and find the level $G_\infty$ at which nothing changes.
2. Show that the distance from $G_\infty$ shrinks as $e^{-kt}$.
3. Take $S = 2.0$ mmol/L in an hour and $k = 0.40$ per hour. Find the level, and the time in which half of a distance is gone.
4. Insulin makes $k$ larger and $S$ smaller. Take twice the $k$ and half the $S$. What is the new level? Why must a real body not stay in this state?
:::

::: exercise exr:bdy-full-doors {level=3 kind=derivation}
**When the doors are full.** A door can pass only so many molecules in a second. So replace the drain of @exr:bdy-tap-and-drain by $U = U_\mathrm{max}\,G/(K + G)$.

1. Find the steady level as a function of $S$.
2. Take $K = 5.0$ mmol/L and $U_\mathrm{max} = 6.0$ mmol/L in an hour. Compute the level for $S = 3.0$, 4.5 and 5.4.
3. What happens when $S$ comes near to $U_\mathrm{max}$, and what when it is larger?
4. Insulin brings more doors. Which of the two constants does this change? Compute the level for $S = 4.5$ with twice as many doors.
:::

::: exercise exr:bdy-protons-of-a-day {level=3 kind=estimation}
**A day through the wall.** The example person takes up 21.7 mol of $\ce{O2}$ in a day.

1. Glucose brings 112 H⁺ over the wall for 6 $\ce{O2}$, and palmitic acid 400 for 23 (ten for each NADH and six for each QH₂). Compute H⁺ for one $\ce{O2}$ for both, and take 18.
2. How many moles of H⁺ cross the walls in a day? Each mole falls through 17.4 kJ. What part of the 10 MJ is this?
3. One ATP costs 11/3 H⁺. How many moles of ATP are made, and which mass is it, with 507 g/mol?
4. A body holds about 0.1 mol of ATP. How often is each molecule made anew in a day?
:::
