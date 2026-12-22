---
title: Heat that comes late
---

Until now the heat came from a plate, and there was a switch. Many reactions give off heat by themselves. For them there is no switch.

## The same heat, twice {#sec:bat-same-heat}

Go back to the two flasks from the beginning of this chapter.

::: example ex:bat-ten-kilojoules (All at once, or in half an hour)
A reaction gives 10 kJ in 100 g of water at 20 °C. In the first flask it happens in a moment. In the second it is spread over 30 minutes. How warm does the first one get, and how much heat comes out in each second in the second one?

In the first flask nothing gets away in so short a time, so all of it warms the water:
$$ \Delta T = \frac{\qty{10000}{J}}{\qty{100}{g} \times \qty{4.18}{J/(g K)}} = \qty{24}{K}. $$
The flask goes from 20 °C to 44 °C.

In the second one the same 10 kJ come in 1800 s, and this is
$$ P = \frac{\qty{10000}{J}}{\qty{1800}{s}} = \qty{5.6}{W}. $$
That is less than a small lamp. A bath with ice water takes it away easily, and 30 g of ice are enough for all of it.
:::

The heat is the same, down to the last joule. The slow addition does not make it less. It gives the bath time to carry it off. In a flask with 24 K nobody gets hurt, but take a solution that is ten times as strong, and the sum says 240 K. The water would boil long before, and most of it would leave the flask in one jump.

So a reagent that gives much heat goes in slowly, often drop by drop, and somebody watches the thermometer in the flask. It climbs a little with each portion and comes back. This is what an addition under control looks like.

## The reagent that waits {#sec:bat-waits}

Now a story that seems to end well. Somebody adds the first drops, and the thermometer does not move. A few more drops, and still nothing. The bath is far below zero, so perhaps it takes all the heat away. Or the reaction is not as strong as the book says. So the rest can go in faster. Half an hour later, the whole reagent is in the flask, and the thermometer begins to climb. It does not stop.

What went wrong? The thermometer was right: no heat came. But there are two possible reasons for this. Either the heat came and the bath took it, or the reaction did *not run yet*. In the second case the reagent is still there, all of it, with its whole heat inside.

::: definition def:bat-accumulation (Accumulation) {lean="none: a definition, with nothing to prove"}
**Accumulation** is the amount of a reagent that is already in the flask and has not reacted yet. Its heat has not come out, and it will come out later.
:::

How much waits depends on two speeds, the one at which the reagent comes in and the one at which it is used up. A simple model shows it.

::: example ex:bat-how-much-waits (Colder is not always safer)
The reagent for the 10 kJ goes in evenly for 30 minutes. In the flask it reacts so that half of what is there is used up in a time $t_{1/2}$. How much waits at the end of the addition, and how far could this rest warm the 100 g of water?

In each minute 1/30 of the reagent comes in. Of the share $w$ that waits, $w \times 0.693/t_{1/2}$ react in each minute, as with every process that has a half-life. If this goes on for long enough, both are equal, and then $w = t_{1/2}/(30 \times 0.693)$, with the time in minutes.

*Warm flask, half-life 1 minute.* The balance is reached soon, with $w = 1/20.8 = 0.048$, or 4.8 percent. These 4.8 percent can warm the water by 1.2 K.

*Cold flask, half-life 10 minutes.* The balance would be at 0.48, but 30 minutes are too short to get there, and at the end it is 0.42. So 42 percent of the reagent wait, and they can warm the water by 10 K.

*Still colder, half-life one hour.* Now 85 percent wait, with 20 K in them. The thermometer has hardly moved during the whole addition.
:::

Look at the order of the three. The coldest flask had the quietest thermometer and the most heat in it. Cold does two things at once: it carries heat off, and it slows the reaction down. The first one helps, and the second one saves up the danger. In @fig:bat-how-much-waits you see how it builds up.

::: figure fig:bat-how-much-waits {fig=f2-06-how-much-waits width=1 interactive=drip-or-pour}
The share of the whole reagent that has not reacted, for the three flasks of the example. The addition takes 30 minutes in each.
:::

There is a trap behind this. A flask with much waiting reagent gets a little warmer, for any reason, perhaps because somebody takes the bath away at the end. The reaction gets faster, so it gives more heat, so the flask gets warmer still, and the reaction faster again. The heat feeds itself. If it comes faster than the bath can carry it away, nothing on the bench can stop it. This is called a *runaway*. @fig:bat-late-heat is a computed example of such a flask.

::: figure fig:bat-late-heat {fig=f2-06-late-heat width=1}
Two flasks with 100 g of water. The same reagent goes in for 30 minutes and gives 30 kJ, three times as much as in the text. Then somebody takes the bath away. In the warm flask nearly everything has reacted, in the cold one 81 percent still waits. The curves are computed: the bath takes 1 W for each kelvin, and the half-life in the cold flask is 60 min at 0 °C and halves with every 10 K.
:::

What protects you is a question: has the reagent that is in the flask already reacted? A sign of heat after the first portion says yes. If there is none, then nobody adds the second one. A chemist waits, looks whether the bar is turning, tests a drop of the mixture (Chapter 9), and warms the flask by a few degrees while there is still little in it. "Nothing happens, so I can add more" has it the wrong way round. The thermometers in @fig:bat-quiet-is-not-finished do not answer it.

::: figure fig:bat-quiet-is-not-finished {fig=f2-06-quiet-is-not-finished width=1}
The same amount of both substances is in the two flasks, and both thermometers show the same. In (a) the pairs have formed and the bath has taken the heat. In (b) nothing has happened yet. The particles are not to scale.
:::

## Ten times larger {#sec:bat-larger}

An experiment has gone well a dozen times with a small flask. Now more of the product is needed, so somebody takes ten times of everything, in a flask that is ten times as large, with the same bath and the same time. This step is called **scale-up**. Why should it not go well?

The heat is made in the *whole* liquid. It gets out through the *surface*. If you make a thing larger, the two do not grow in the same way. Take a cube of 1 cm and one of 2 cm. The larger one has 8 times the content, and only 4 times the skin. Cut the larger one into small ones, as in @fig:bat-cube-and-eight-cubes, and there is twice as much skin.

::: figure fig:bat-cube-and-eight-cubes {fig=f2-06-cube-and-eight-cubes width=1}
The same 8 cm³ as one cube and as eight.
:::

::: law law:bat-surface-and-size (Surface and size) {lean="none: school geometry, with its derivation in the text"}
Two flasks have the same shape, and the second one holds $n$ times as much. Then its surface is $n^{2/3}$ times as large, and for each litre it has
$$ \frac{n^{2/3}}{n} = \frac{1}{\sqrt[3]{n}} $$ {#eq:bat-surface-and-size}
of the surface that the first one has.
:::

::: derivation der:bat-surface-and-size (Why the third root) {lean="none: school geometry"}
Make each length of the first flask $s$ times as long. Every small square on its surface gets $s$ times as long and $s$ times as wide, so the surface grows by $s^2$. Every small cube of the content grows by $s^3$. We called this last factor $n$, so $s = \sqrt[3]{n}$. The surface for each litre changes by $s^2/s^3 = 1/s$, and that is $1/\sqrt[3]{n}$. The shape did not matter. It only had to stay the same.
:::

::: example ex:bat-larger (Ten times of everything)
What is left of the surface for each litre at 2, 10 and 100 times the size? The addition at the small size took 30 minutes. How long should it take at ten times the size, if the bath is the same and the liquid may not get warmer?

From @eq:bat-surface-and-size: $1/\sqrt[3]{2} = 0.79$, $1/\sqrt[3]{10} = 0.46$ and $1/\sqrt[3]{100} = 0.22$.

At ten times the size there is ten times the heat, and 4.6 times the surface. Each square centimetre can pass on as much in a minute as before, no more. So the heat must come $10/4.6 = 2.15$ times more slowly. In place of 30 minutes the addition needs 65.
:::

In a real vessel this is not the whole truth, because the stirring is different and the wall is thicker, and both make it worse. The sum is the best case. You know the good side of the same law, too: a large pot of soup stays warm for hours, and a cup of it is cold in minutes. @fig:bat-scale-and-skin has the curve for the flask.

::: figure fig:bat-scale-and-skin {fig=f2-06-scale-and-skin width=1}
The surface for each litre, compared with that of the small flask. The scale below goes in steps of times two and times five.
:::

## Twelve percent more {#sec:bat-twelve-percent}

On 31 January 2006 a reactor exploded in a small factory in Morganton, North Carolina. One worker died, and fourteen people were injured. The Chemical Safety Board of the United States looked into it and published a report [@csb2007]. Everything that this chapter has told you is in it, at the size of a house.

A customer wanted a little more of a product than the factory made in one batch. Two small batches would have taken more time, so the batch was made larger, by 12 percent. This sounds like next to nothing. But the product was made in two steps, a first charge and then a slow addition, and nearly all of the extra went into the first charge. With that and a change of the solvent, the vessel held 45 percent more of the reacting substance than usual at the start, and it was 27 percent stronger. The reaction gave off heat at least 2.3 times as fast as in the normal recipe. @fig:bat-twelve-percent puts these numbers together.

::: figure fig:bat-twelve-percent {fig=f2-06-twelve-percent width=1}
The last batch at Morganton, compared with a normal one [@csb2007]. The report gives the heat as at least 2.3 times.
:::

How did the vessel lose its heat? By reflux. The solvent boiled, a condenser on top turned the vapour back into liquid, and the workers watched the stream in a window of glass. This is a good method, as you know. But a condenser can only do so much. Nobody at the factory had a number for it, and in 30 years its pipes had collected a crust that took away at least a quarter of what it once could do.

That morning the reaction began less strongly than the worker at the vessel expected. Then the stream in the window grew, and looked normal. A few minutes later vapour hissed out at the lid. It found a flame or a spark, and the building was gone.

The report does not look for one careless person. The people at the vessel had never been told how close to the edge the normal batch was already. There was no alarm and no second way to cool. Nobody had sat down in advance with the question of what can go wrong. The report also names what the text above calls accumulation, among the things that have to be measured before a reaction is made larger, with a small sample in an instrument that measures heat.

::: check chk:heat-that-comes-late
1. In a cold flask the thermometer has not moved after a fifth of the reagent. Give two explanations. What would you do to tell them apart?
2. The half-life in the flask is 1 minute, and the addition takes 30 minutes. Suddenly the addition stops. How long is it until nearly all of the waiting reagent is used up?
3. A batch is made 8 times as large, in a vessel of the same shape. By which factors do the heat, the surface and the surface for each litre change?
4. In Morganton the batch was 12 percent larger. Which other number of the report is the important one, and why is it so much larger than 12 percent?
:::

Heat goes from the warm place to the cold one by itself. It needs a way out with enough surface, and it needs time. A reaction that gives much heat can then be a quiet afternoon with a dropping funnel.
