---
title: Nothing is lost
---

Look at the course of the number first. @fig:eqp-mass-against-time shows the reading against time. It falls fast while the glass foams and slowly near the end, and then it stays. So the loss belongs to the bubbles. When they stop, it stops.

::: figure fig:eqp-mass-against-time {fig=p2-01-mass-against-time width=0.8}
The reading of the scale, calculated and not measured. In our model the gas leaves quickly at first and ever more slowly. The dots are the four moments of @fig:eqp-opening. Your own glass will have its own pace.
:::

This speaks for the third answer of the vote: the bubbles hold a gas, the gas has a mass, and it leaves the glass. It is a good guess. How could you test it?

## Weigh the gas too {#sec:eqp-weigh-the-gas}

Never close your own glass, because a jar or a bag can burst. A laboratory can keep the gas in. It has a strong steel vessel that is made for pressure, with a lid that is screwed tight, and the powders fall into the water only when it is closed. @fig:eqp-with-and-without-the-gas compares it with the glass. The number of the closed vessel does not move. The same reaction ran in it, with the same foam. The only difference is that the gas could not go into the room.

::: figure fig:eqp-with-and-without-the-gas {fig=p2-01-with-and-without-the-gas width=1}
The same reaction, open and closed. The open glass gets lighter. The closed vessel does not, because all the gas is still in it. A drawing. We took 5000 g more for the steel.
:::

This is why nobody does it at home, not with a bottle, not with a jar and not with a bag. The gas of 10 g of soda would fill 3 litres. In a jar of half a litre it pushes about six times as hard as the air around you, and glass breaks into flying pieces. A closed bag swells until it bursts, and then acid foam flies into your face. In this book your glass is always open.

So who has done it? Many people, for a long time, and with great care. In Berlin, Hans Landolt weighed sealed glass vessels before and after a reaction, for 17 years. Then J. J. Manley in Oxford repeated one of the experiments with still more care [@manley1913].

::: experiment xp:eqp-sealed-vessel (A sealed vessel, weighed 135 times)
Manley let barium chloride and sodium sulfate react in water, inside a closed glass vessel. The vessel and the liquids weighed about 109 g. He weighed it 72 times before the reaction and 63 times after it. The mean changed by \qty{0.0007}{mg}, while the readings scattered by \qty{0.006}{mg} [@manley1913, p. 260].
:::

How small is that? @fig:eqp-one-in-a-hundred-million puts the numbers on one line. A single grain of table salt is ten times heavier than the scatter of his readings. The change that he found is smaller still, so he could not tell it from zero. If mass appears or vanishes in this reaction, it is less than about one part in ten million.

::: figure fig:eqp-one-in-a-hundred-million {fig=p2-01-one-in-a-hundred-million width=1}
Masses in the experiment of [@manley1913, p. 260]. Each step of the line is ten times the last one. The grain of salt is a cube with an edge of 0.3 mm.
:::

::: law law:eqp-conservation (Atoms and charge are conserved) {evidence=xp:eqp-sealed-vessel lean="none: a law of nature; its evidence is an experiment, and the count of atoms that follows from it comes later in the chapter"}
In a chemical reaction no atom appears, vanishes or turns into an atom of another element. The total electric charge does not change either. So the mass of everything that goes in equals the mass of everything that comes out.
:::

Manley weighed, so his vessel supports only the last sentence of the law, the one about the mass. That each atom stays what it is, and that the charge does not change, rests on other experiments.

Is a law of nature ever exact? This one has a small print. A reaction that gives off heat also loses the mass that belongs to this heat, by Einstein's $E = mc^2$. When 12 g of carbon burn, this is about 4 billionths of a gram. That is far too little for a balance, so in chemistry we leave it out. In a nuclear reactor atoms do turn into other atoms, and there the law of atoms fails. That is physics, and not a glass of soda.

## The same atoms, in new groups {#sec:eqp-same-atoms}

Why should the mass stay the same? Go down to the particles. In water, baking soda is sodium ions and hydrogencarbonate ions, $\ce{HCO3-}$. Citric acid gives away hydrogen ions, $\ce{H+}$. When the two meet, they make carbon dioxide and water:

::: reaction rxn:eqp-fizz (What makes the bubbles)
$$
\ce{H+(aq) + HCO3-(aq) -> CO2(g) + H2O(l)}
$$
:::

Now count, with @fig:eqp-before-after-count. In the left box there are four ions of each kind. In the right box there are four molecules of $\ce{CO2}$ and four of $\ce{H2O}$. All the names have changed. Under the boxes we sorted the atoms, and the rows are the same.

::: figure fig:eqp-before-after-count {fig=p2-01-before-after-count width=1}
Four $\ce{H+}$ and four $\ce{HCO3-}$ become four $\ce{CO2}$ and four $\ce{H2O}$. There are 24 atoms before and 24 after. The model shows flat molecules, not to scale, and leaves out the water that was there before.
:::

A reaction moves atoms from group to group. It is like a box of building bricks: you take a car apart and build a house, and the box weighs what it weighed before. Be careful with this picture in one place. Nobody pulls the atoms apart by hand first. How they get from one group to the next is a question of its own, and Chapter 6 asks it.

So the first answer of the vote is out: no matter was used up. What about the second one, "a gas makes things lighter"? A gas has a mass like everything else. One litre of carbon dioxide at 25 °C and 1 bar has \qty{1.78}{g}, and one litre of air about 1.17 g. The scale goes down because the gas left the glass, and not because it is a gas.

## The missing 5 grams {#sec:eqp-missing-grams}

You know that the 5 grams are carbon dioxide in the room. Can you compute them? For this you need the whole equation, with the solids that you weigh.

::: reaction rxn:eqp-soda-citric (Baking soda and citric acid)
$$
\ce{3NaHCO3 + C6H8O7 -> 3CO2 + 3H2O + Na3C6H5O7}
$$
:::

Citric acid, $\ce{C6H8O7}$, can give away three hydrogen ions, one for each of three soda units. What is left of it with the three sodium ions is sodium citrate, $\ce{Na3C6H5O7}$. It stays in the water, and you do not see it.

::: example ex:eqp-lost-mass (How much lighter does the glass get?)
You take $m = \qty{10.0}{g}$ of baking soda with $M = \qty{84.006}{g/mol}$. How much citric acid does it need, and how much carbon dioxide leaves?

First turn grams into moles, because the equation counts particles and not grams:
$$ n = \frac{m}{M} = \qty{0.1190}{mol}. $$

The equation says one citric acid for three units of soda. With 192.123 g/mol for the acid, its mass is
$$ \frac{1}{3} \times \qty{0.1190}{mol} \times \qty{192.123}{g/mol} = \qty{7.62}{g}. $$

It also says one $\ce{CO2}$ for each unit of soda, so $\qty{0.1190}{mol}$ of gas forms. With 44.009 g/mol the mass is
$$ \qty{0.1190}{mol} \times \qty{44.009}{g/mol} = \qty{5.24}{g}. $$

How much room does it take? At $T = \qty{298.15}{K}$ and $p = \qty{1.00}{bar}$ the gas law gives
$$ \frac{\qty{0.1190}{mol} \times \const[4]{R} \times \qty{298.15}{K}}{\qty{1.00}{bar}} = \qty{2.95}{L}. $$
That is a balloon 18 cm across, out of two teaspoons of powder.
:::

There are the 5 grams. The model of @fig:eqp-opening keeps 0.15 g of the 5.24 g back, because some of the gas stays dissolved in the water, as in a bottle of soda water. The equation speaks about all the gas that forms, and the scale sees only what leaves.

@fig:eqp-three-views-gas puts the three views of the glass side by side. Go through it from left to right. The scale shows you that something leaves. The particles show you what it is. And the symbols keep the account: add up the grams of what goes in, then of what comes out.

::: figure fig:eqp-three-views-gas {fig=p2-01-three-views-gas width=1}
One event in three views. (a) The glass after 10 s, with a calculated reading. (b) Ions in the water and molecules of $\ce{CO2}$ that rise. The water, the sodium ions and the rest of the citric acid are not drawn. Not to scale. (c) The account for 10.00 g of soda.
:::

::: check chk:nothing-is-lost
1. You burn a candle on a kitchen scale, and the number goes down. Is mass lost? What would you have to weigh to show it?
2. You leave an iron nail in the damp air, and it rusts. Does the nail with its rust weigh more, less or the same as before? Why?
3. In @fig:eqp-before-after-count, how many atoms are there on each side when ten $\ce{H+}$ and ten $\ce{HCO3-}$ react?
4. Your friend takes 5.0 g of baking soda and enough citric acid. How much carbon dioxide forms?
5. This one is for paper only, never for the kitchen. A closed bag holds a reaction that makes a gas. The bag and all that is in it have a mass of 20.0 g. The bag swells by 0.10 L and stays closed. What is its mass now? Why does a scale show a little less?
:::

The whole account hangs on the numbers 3, 1, 3, 3 and 1 in front of the formulas. We took them as given. Where do they come from?
