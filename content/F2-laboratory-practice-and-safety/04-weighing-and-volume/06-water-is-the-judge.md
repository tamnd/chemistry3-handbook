---
title: Water is the judge
---

A market has a scale, and once in a while an inspector comes with a weight in a case. She puts it on the scale. If the display does not say what is engraved on the weight, the scale has to go. She does not argue with the scale. She has brought something that is right.

For volumes you have such a thing in the kitchen. It is water. A millilitre of water has a mass that is known better than you will ever need, and the balance is the best tool in the room. So you do not have to believe a line on a glass. You weigh what it gives.

## The test {#sec:wei-water-test}

Take a pipette of 25 mL. Does it give 25 mL? @fig:wei-water-on-the-pan shows the test.

::: figure fig:wei-water-on-the-pan {fig=f2-04-water-on-the-pan width=1}
The test of a pipette. The glass is weighed dry, the pipette runs out into it, and the glass is weighed again.
:::

The balance shows 48.20 g for the dry glass and 73.13 g with the water, so 24.93 g have come out of the pipette. For the way from grams to millilitres you need the [density]{.idx} of water, and it depends a little on the temperature. Therefore a thermometer stands in the water. @fig:wei-density shows the curve.

::: figure fig:wei-density {fig=f2-04-density-of-water width=0.8}
The density of water. It is highest at 4 °C, and in a warm room it falls by about 0.00025 g/mL for each degree. Computed from the formula in [@lembeck1974].
:::

At 22 °C a millilitre has a mass of 0.99777 g. So the volume is
$$ V = \frac{\qty{24.93}{g}}{\qty{0.99777}{g/mL}} = \qty{24.99}{mL}. $$

How much would it matter if you forgot the thermometer? Between 20 °C and 25 °C the density changes by 0.12 percent. For a jug nobody would notice. For a pipette of 25 mL it is 0.03 mL, as much as the maker allows for the whole pipette. A glass that stands open also loses water into the air while you look for a pen. So the test is done quickly, or with a lid on the glass.

## The air pushes too {#sec:wei-buoyancy}

There is one more thing, and it is a little strange. You know that a ball under water is pushed up. We live at the bottom of a sea of air, and air does the same. It pushes up everything that takes up room, and the push is as large as the weight of the air that had to make room.

How large is this for 100 g of water? It takes up 100 mL. A millilitre of air has 0.0012 g, so 0.120 g of air had to go, and the water seems lighter by this much. But the balance was set with steel weights, and steel is pushed up too. A steel weight of 100 g has only 12.5 mL, because steel has a density of about 8 g/mL. It pushes aside 0.015 g. @fig:wei-air-pushes shows both. What is left is the difference: water reads too low by 0.105 g in 100 g.

::: figure fig:wei-air-pushes {fig=f2-04-air-pushes-too width=0.8}
100 g of water and 100 g of steel in one scale, on a beam. The air lifts the water more, because the water takes up more room. The tilt is drawn much too large.
:::

So the balance feels two pushes that are not the same. A thing with the mass $m$ and the density $\rho$ presses with $m\,(1 - \rho_\text{air}/\rho)$. When the same display was set with steel, $m_\text{shown}\,(1 - \rho_\text{air}/\rho_\text{st})$ pressed on the pan. Set the two equal, and you have the law.

::: law law:wei-buoyancy (The push of the air) {lean="none: a law of mechanics, with its derivation in the text"}
A balance that was set with steel weights shows too little for a thing that is less dense than steel. If the thing has the density $\rho$, the steel $\rho_\text{st}$ and the air $\rho_\text{air}$, the true mass is
$$ m = m_\text{shown}\,\frac{1 - \rho_\text{air}/\rho_\text{st}}{1 - \rho_\text{air}/\rho}. $$ {#eq:wei-buoyancy}
This is the **buoyancy correction**.
:::

| density of the thing, g/mL | example | reads too low by |
|---|---|---|
| 0.8 | a light solvent | 0.135 % |
| 1.0 | water | 0.105 % |
| 2.0 | many salts | 0.045 % |
| 8.0 | steel | 0 |

A balance with steps of 0.1 g will not show you this. A balance with steps of 0.1 mg shows it each time. And for the test of a good pipette it belongs to the sum.

::: example ex:wei-pipette-check (Is this pipette good?)
The pipette gave 24.93 g of water at 22 °C. The water is heavier than the display says, by 0.105 percent, so its mass is $1.00105 \times \qty{24.93}{g} = \qty{24.956}{g}$. The volume is
$$ V = \frac{\qty{24.956}{g}}{\qty{0.99777}{g/mL}} = \qty{25.01}{mL}. $$
The ring says 25.00 mL, and the list of 1959 allows 0.03 mL [@hughes1959]. The pipette has passed. One run is not a verdict yet, so do it three times. The spread of the three also tells you how steady your own hand is.
:::

Is the sum itself right? We tried it on a case that somebody else had solved. The national laboratory in the United States describes a test of a burette: 9.966 g of water at 23.4 °C, and its tables give 10.001 mL [@hughes1959]. With @eq:wei-buoyancy and the density at 23.4 °C you get 10.002 mL. The last digit differs, because we left out that glass, too, gets a little larger when it gets warm.

@fig:wei-three-views puts the test into three views. Why can a mass judge a volume at all? Because all molecules of water have nearly the same mass, and at one temperature they stand equally close, in your glass as in the glass of the inspector.

::: figure fig:wei-three-views {fig=f2-04-three-views-water width=1}
One test in three views. The balance counts the molecules, and the density tells how closely they stand.
:::

## The three suspects {#sec:wei-three-suspects}

Now you can finish the case of the ten pours. The list had two faults. It was spread, from 93 to 101 g, and its middle was almost 3 g too low. You suspected the jug, the eye and the hand. How do you find out who did it? You take one of them out, and look at what changes. @fig:wei-suspects shows four rows of ten pours. They are simulated, like the first list.

::: figure fig:wei-suspects {fig=f2-04-three-suspects width=1}
Four rows of ten simulated pours. In each row one more suspect has been taken out. The triangles mark the middles.
:::

First the eye. In the second row the person kneels until the eye is level, with a card behind the jug. The dots move together. The typical distance from the middle falls from 2.7 g to 1.6 g. So the eye had made most of the spread. But the middle has not moved: 97.2 g before, 97.4 g now.

Then the hand. In the third row the jug is filled almost to the line, and the last drops come from a dropper. The spread falls to 1.0 g. The middle still stands at 97.4 g.

What is left is the jug. In the last row a volumetric flask takes its place, and all ten dots stand at 100. The line of the jug is in the wrong place, and a few drops have stayed behind each time. No care of the eye and no steady hand could repair that. And ten pours could not either, nor a hundred. The mean of many pours gets steadier and steadier, at the wrong number.

So this is the verdict. The eye and the hand made the spread, and the jug made the lean. The two faults need two cures. Against a spread you take more care or more readings. Against a lean you need a judge from outside. F3, Chapter 4, is about nothing else.

And should the jug go into the bin? No. You know now what it does, so write it on the jug: "100 is 97.6". A fault that you know is only a number in a sum. The faults that hurt are the ones that nobody has looked for.

::: simulation sim:wei-pour (A thousand people with one jug) {sim=pour}
In the program a thousand people test the same jug with ten pours each. Its line is 2.4 mL too low, and one pour scatters by 2.7 mL. Each person takes the mean, and accuses the jug if the mean is three or more of its own errors $s/\sqrt{N}$ away from 100 mL.

- How many of the thousand accuse the jug? Guess first. Then run it with a level eye, `-slip 1.6`, and compare.
- Which numbers change with `-n 100`, and which one stays?
- Now the jug is right: `-line 0`. Does anybody accuse it all the same?
- A syringe of 10 mL needs ten strokes. Each one slips by 0.1 mL, and its line is 0.1 mL too high: `-strokes 10 -slip 0.1 -line 0.1`. How large are the two faults of a whole pour, and why did one of them grow so much more than the other?
:::

::: check chk:water-is-the-judge
1. A pipette of 10 mL gives 9.94 g of water at 25 °C. Its density is 0.9970 g/mL. Which volume is that, with the push of the air?
2. You weigh 5 g of a salt on a scale with steps of 0.01 g. Its density is 2.0 g/mL. Do you have to think about the push of the air?
3. A friend tests a cylinder ten times and finds a mean of 49.1 mL with a small spread, where the line says 50 mL. He says: "I will do a hundred, then it will be right." What do you tell him?
4. In the last row of @fig:wei-suspects all ten dots stand at 100. Does this prove that all ten volumes were the same?
:::
