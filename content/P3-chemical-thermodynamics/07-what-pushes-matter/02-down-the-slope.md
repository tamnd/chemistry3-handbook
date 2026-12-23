---
title: Down the slope
---

Everybody learns a rule about matter at school: it goes from much to little. A drop of ink spreads in a glass. The smell of coffee fills a flat. The rule works so often that it is taken for a law of nature.

Now look at the sea. It is full of salt, 35 g in each litre, and the air above it has next to none. From much to little, the salt should climb into the air. The wind can throw drops of sea water up, but by itself the salt stays in the water. It does not evaporate. Or look at the grass on a clear morning. A litre of the cold air holds about 0.01 g of water vapour, and a litre of dew holds nearly a kilogram. Yet the water went *into* the dew. The rich side got richer.

So "much" and "little" are the wrong words. @sec:pot-same-price-in-u gave us a candidate for the right ones.

## Two rooms with a door {#sec:pot-downhill}

::: derivation der:pot-downhill (Matter goes to the lower chemical potential) {lean="none: physics, the second law applied to a step between two parts"}
The system has two parts, left and right, at the same temperature $T$ and the same pressure $p$. The parts may be two solutions, or a liquid and the air, or a crystal and a melt. A door joins them. It lets the substance B pass and nothing else. The border runs around both parts together, and no matter crosses it. No work comes from outside, except that the air pushes on the walls.

A small amount $\mathrm{d}n$ of B goes from left to right. The left part loses it and the right part gains it:
$$ \mathrm{d}n_\mathrm{left} = -\mathrm{d}n, \qquad \mathrm{d}n_\mathrm{right} = +\mathrm{d}n. $$
Write @eq:pot-dg for each part. The temperature and the pressure do not change, so only the terms with $\mu$ stay. The Gibbs energy of the whole system is the sum of the two, and its change is
$$ \mathrm{d}G = \mu_\mathrm{left}\,(-\mathrm{d}n) + \mu_\mathrm{right}\,\mathrm{d}n = (\mu_\mathrm{right} - \mu_\mathrm{left})\,\mathrm{d}n. $$ {#eq:pot-two-rooms}
Chapter 6 derived from the second law that $G$ of a closed system at constant $T$ and $p$ can only fall. So for a step that happens by itself
$$ (\mu_\mathrm{right} - \mu_\mathrm{left})\,\mathrm{d}n < 0. $$
If B goes to the right, $\mathrm{d}n$ is positive, and then $\mu_\mathrm{right}$ must be smaller than $\mu_\mathrm{left}$. If B goes to the left, $\mathrm{d}n$ is negative, and $\mu_\mathrm{left}$ must be the smaller one. When the two are equal, no step in either direction lowers $G$. The two parts are in balance.
:::

::: experiment xp:pot-air-over-salt (The air over salt water)
In a closed box with pure water the air fills up to a humidity of 100 percent. If the water holds as much table salt as it can, with some solid salt left over, the humidity stops at 75.3 percent at 25 °C. Lewis Greenspan compared 21 separate investigations with 1106 measurements on 28 such solutions, from about 3 to 98 percent [@greenspan1977]. If the box has a small leak that brings water in or takes it out, the solution takes up or gives off water, and the humidity stays. So water goes into the solution from air that is moister than this value and out of it into air that is drier. Laboratories test their instruments with such boxes.
:::

Damp air holds far less water in a litre than the solution does, and yet water goes from the air into the solution.

::: law law:pot-downhill (Which way matter goes) {lean="none: a law of nature; the derivation starts from the second law" evidence=xp:pot-air-over-salt}
At constant temperature and pressure and without work from outside, a substance goes from the place where its chemical potential is higher to the place where it is lower. It does so until the chemical potential is the same in all places that it can reach.
:::

This is the rule for the third pair of @fig:pot-three-pushes. Compare it with the sentence for heat: heat goes from the higher temperature to the lower one, until both are the same. The two sentences have one shape, because they have one reason.

Look once more at what the law does *not* say. It says nothing about time. A diamond has a higher $\mu$ than graphite at room temperature, and it stays a diamond. Nor does it say that nothing moves at the end. Molecules go on crossing in both directions, as many one way as the other. And it speaks about one substance at a time. In a mixture each substance has its own $\mu$ and its own direction, and two of them can cross in opposite ways.

The words "by itself" mean "without work from outside". A pump can push a substance up the slope, and @sec:pot-ions has a pump that does it in your body all day.

@fig:pot-downhill-to-equal shows a case that every fish lives on.

::: figure fig:pot-downhill-to-equal {fig=p3-07-downhill-to-equal width=1 interactive=downhill-to-equal}
Oxygen in a litre of air above a litre of water with hardly any oxygen, at 25 °C, computed from the Gibbs energies of the tables [@wagman1968]. On the left the concentrations. On the right the chemical potentials, with an arrow that shows the direction. At the end the levels on the right are equal, and the air still has 30 times as much oxygen in each litre.
:::

Air has 8.5 mmol of oxygen in a litre. Water that has stood in the open air holds 0.28 mmol in a litre, and then it takes no more. (The figure has one closed litre of air. It loses a little oxygen to the water, so both numbers end lower there.) By the rule of the school, the oxygen should go on until both have the same. It stops far earlier. A mole of oxygen has a higher price in water than in air, at the same concentration. So the water must have less of it before the two prices agree.

## Four times the wrong way {#sec:pot-four-times}

@fig:pot-much-to-little-fails collects four cases in which matter goes from little to much, or stays put when it has a large difference in front of it.

::: figure fig:pot-much-to-little-fails {fig=p3-07-much-to-little-fails width=1}
In each row the first rule points the wrong way. The chemical potential points the right way in all four.
:::

Take the old honey, in the second row. The syrup around a crystal has less sugar in each litre than the crystal has, and sugar still leaves the syrup and joins the crystal. The crystal grows until the sugar in the syrup has the same $\mu$ as the sugar in the crystal. The concentrations are then as different as before, and nothing more happens.

Why does the school rule work at all? Because for one substance in one kind of surroundings, $\mu$ rises with the concentration. That was the shape of @fig:pot-price-of-one-more. The ink in the glass has water on every side, so more ink means a higher price, and "from much to little" and "from high $\mu$ to low $\mu$" are the same thing. The rule is a child of the law, and it holds as long as the surroundings are the same everywhere. A wall, a surface or a second liquid ends it.

## A drop, a crystal, a freezing puddle {#sec:pot-three-doors}

Now use the law on things that you can see.

*A drop in the air.* The system is a small drop with the air around it at 25 °C, and the border runs far out in the air. The substance is water, and the door is the surface of the drop. The $\mu$ of water in the drop is that of pure water, and it is a fixed number. The $\mu$ of water in the air depends on how much vapour is there. In dry air it is low, and the drop shrinks. In air that is full, with a humidity of 100 percent, it is equal to that of the drop, and the drop stays. (For a tiny drop this is no longer true, as @exr:pot-curved-drop shows.) Above 100 percent it is higher, and the drop grows (@fig:pot-drop-in-the-air). You met these three cases with the wet towel in volume P2 (@sec:far-towel). There it was one number for one reaction. Now it is a comparison of two places.

::: figure fig:pot-drop-in-the-air {fig=p3-07-drop-in-the-air width=1}
A drop of water in dry air, in full air and in air with more vapour than it can hold. Only the water is shown. The arrow is the net direction; single molecules cross both ways all the time.
:::

*A crystal of sugar in tea.* The price of a sugar molecule in the crystal is fixed, because each crystal is pure sugar. In the tea the price rises with each spoon. While it is lower than in the crystal, sugar dissolves. When the two are equal, the tea is saturated, and the next spoon stays at the bottom (@fig:pot-sugar-dissolves). So "saturated" means that $\mu$ is equal in the crystal and in the solution. Notice that the size of the crystal does not appear. A kilogram of sugar at the bottom makes the tea no sweeter than a spoon does.

::: figure fig:pot-sugar-dissolves {fig=p3-07-sugar-dissolves width=1}
Sugar in water, shortly after the start and at the end. On the left more molecules leave the crystal than come back. On the right as many come back as leave, and the two levels are the same.
:::

*A puddle in the frost.* At −10 °C the $\mu$ of ice is 0.22 kJ/mol lower than that of liquid water (@sec:pot-plain-sum). So the water goes into the ice. At 0 °C both are equal, and ice and water can stand side by side. Above 0 °C the order is turned around. Chapter 9 draws the lines of ice, water and steam over the whole range of temperatures and makes a map from them.

::: example ex:pot-how-far-down (How much is gained)
A puddle of 1.0 L freezes at −10 °C. The system is the water, and heat crosses its border into the cold air. How much does its Gibbs energy fall?

One litre of water is about $\qty{1000}{g}/(\qty{18.015}{g/mol}) = \qty{55.5}{mol}$. Each mole goes down by 0.22 kJ:
$$ \Delta G = \qty{55.5}{mol} \times (\qty{-0.22}{kJ/mol}) = \qty{-12}{kJ}. $$
Here the plain product is right although a whole litre moves, because neither price changes on the way. The ice is pure from the first gram to the last, and so is the water. For sugar in tea the product would be wrong, because each gram changes the price of the next one.
:::

::: check chk:down-the-slope
1. The three levels in @fig:pot-check-direction are the chemical potentials of water in three places of one cloud. Between which places does water move, and in which direction? Which of the three can vanish?
2. Salt lies on the bottom of a glass of salt water, and nothing seems to change for days. What do you know about $\mu$ of the salt in the two places? Is any ion moving?
3. A litre of lake water has less oxygen in it than a litre of air. Someone says: "So oxygen is going into the lake." Is this a good reason? What would you have to compare?
:::

::: figure fig:pot-check-direction {fig=p3-07-check-direction width=0.8}
For question 1. The chemical potential of water in a cloud at −5 °C: in a drop that has not frozen, in the air, and in a crystal of snow.
:::
