---
title: How Much Faster?
---

Dried longan, a sweet fruit from Asia, turns brown in its bag. In a study of 2025 fifty people gave marks from 1 to 9 for its colour, month after month. In bags with nitrogen the mark fell by 0.076 a week at 25 °C and by 0.15 a week at 35 °C [@le2025longan]. Ten degrees more, and the fruit got old twice as fast. *Is it always twice? And can one use it for an oven?*

## A factor for ten degrees {#sec:mad-the-factor}

First look at how brown comes. It does not rise in a straight line from the start.

::: figure fig:mad-colour-time {fig=e3-05-colour-against-time width=1}
Brown against time at three temperatures. This is a model with an activation energy of 110 kJ/mol and with times that we chose. The brown is counted in steps of a grey scale. At first nothing is to be seen: the white stage has to run first. Then the colour comes at a steady pace.
:::

The lag at the start is the first stage of @fig:mad-three-stages. Now go along the dashed line at three steps of brown. The slice at 160 °C is there after 6 minutes, the one at 150 °C after 12, and the one at 140 °C after 25. Each time the same colour, and each time about half of the time for ten degrees more. So we compare *times to equal brown*. We need no unit for the brown, and we do not need to know what the brown is made of.

For one step of a reaction the equation of Arrhenius says how the rate constant grows (@law:fas-arrhenius). Write it for two temperatures that are 10 K apart, and divide.

::: law law:mad-ten-degrees (The factor for ten degrees) {evidence=lab:fas-n2o5 lean="none: it is the equation of Arrhenius for two temperatures"}
When a reaction with the activation energy $E_\mathrm{a}$ goes from the temperature $T_1$ to $T_2 = T_1 + 10\ \mathrm{K}$, its rate constant grows by the factor
$$Q_{10} = \exp\left(\frac{E_\mathrm{a} \cdot 10\ \mathrm{K}}{R\,T_1\,T_2}\right).$$
Both temperatures are in kelvin. $Q_{10}$ is a number without a unit. The time to the same point gets shorter by the same factor.
:::

You find the way to this form in @der:fas-arrhenius-two-point, and @exr:mad-derive-q10 asks you to walk it by yourself. Look at the lower line of the fraction. $T_1 T_2$ gets larger when it is warmer, so *the same activation energy gives a smaller factor in the oven than in the cupboard.*

::: example ex:mad-factor (One energy, two factors)
*Question.* A browning has an activation energy of 100 kJ/mol. What is the factor for 10 °C on a shelf, from 20 to 30 °C, and what is it in an oven, from 150 to 160 °C?

*Plan.* Change to kelvin, put both pairs into the law, and use $R = 8.314\ \mathrm{J/(mol\,K)}$.

*Work.* On the shelf: $T_1 T_2 = 293.15 \times 303.15 = 88\,868\ \mathrm{K^2}$. The exponent is $100\,000 \times 10 / (8.314 \times 88\,868) = 1.353$, and $\mathrm{e}^{1.353} = 3.9$. In the oven: $T_1 T_2 = 423.15 \times 433.15 = 183\,287\ \mathrm{K^2}$. The exponent is 0.656, and $\mathrm{e}^{0.656} = 1.9$.

*Check.* The product of the temperatures is about twice as large in the oven, and the exponent is about half. This fits.

*What it means.* The rule "twice as fast for ten degrees" is good near 150 °C for such an energy. On a shelf the same reaction makes a jump of nearly four. A store for milk powder gains much from ten degrees less.
:::

::: example ex:mad-back (Back from the factor to the energy)
*Question.* A powder turns brown 2.25 times as fast at 30 °C as at 20 °C. Which activation energy belongs to this?

*Plan.* Take the logarithm of the law and solve for $E_\mathrm{a}$.

*Work.*
$$E_\mathrm{a} = \frac{R\,T_1\,T_2\,\ln Q_{10}}{10\ \mathrm{K}} = \frac{\qty{8.314}{} \times 88\,868 \times \qty{0.811}{}}{10}\ \mathrm{J/mol} = 59\,900\ \mathrm{J/mol}.$$
This is 60 kJ/mol.

*Check.* 100 kJ/mol gave a factor of 3.9. The factor here is smaller, so the energy must be smaller.

*What it means.* Two times on a clock and a thermometer are enough for an activation energy. But the number holds for this powder and for this range. It says nothing about the powder at 150 °C.
:::

::: figure fig:mad-factor {fig=e3-05-factor-for-ten-degrees width=1}
The factor for ten degrees against the temperature, computed from the law for three activation energies. All three curves fall. The dashed line is the rule of thumb, a factor of two.
:::

What do real mixtures have? One review gives 109 kJ/mol for glucose and glycine in water at pH 5.5, 145 kJ/mol for glucose and phenylalanine at pH 7, and 125 kJ/mol for a powder of milk protein and lactose [@elhosry2025]. The longan comes to only about 40 kJ/mol when one draws a line through all four of its temperatures, from 4 to 45 °C.

*Which one is the true one?* None. The law is about one step. Browning is a sum of many steps, and each of them has its own energy. What comes out of a colour is a mean over them, and it can change with the temperature, the sugar, the amine, the water and the acid. So use such a number between temperatures at which somebody has measured, and not far outside.

## A wet surface stays pale {#sec:mad-wet-stays-pale}

Now back to the three slices. All three lie in the same hot air. Do they have the same temperature?

::: figure fig:mad-wet-100 {fig=e3-05-wet-stays-at-100 width=1}
The temperature of a dry and of a wet surface on a plate of 180 °C. It is a model: 3 g of water on 100 cm², and round numbers for the flow of heat. The wet surface climbs to 100 °C and stays there until its water is gone. Only then does it get hotter.
:::

Water that boils away takes heat with it, 2,257 J for each gram (at 100 °C). As long as there is liquid water on the surface, all the heat goes into this, and the temperature stays at 100 °C or below. In hot air it is even lower, because the air takes the vapour away. So the wet slice gets the slowest browning, although its oven is as hot as the others.

This is the answer to the prediction. *The wet slice is the palest, the dry one is browner, and the dry one with sugar and protein is the brownest.* The most smell comes from the third one, right over its surface, because there the partners are close together, dry and hot. The soft inside of the slice stays pale too. It is wet, and it never gets above 100 °C.

A potato in boiling water is the same case with no end. Put 110 kJ/mol into the equation of Arrhenius: at 100 °C the browning runs 66 times as slowly as at 150 °C. What takes 12 minutes there takes 13 hours in the pot. And the water makes it slower still, as you will see now. That is why a boiled potato stays pale.

::: figure fig:mad-pan {fig=e3-05-pan-with-sliders width=1 interactive=brown-in-a-pan}
Brown against time for a surface in three pans, from the model of this section. The curve waits at zero until the water has gone. On the screen you can choose the temperature of the pan, the water on the surface and the pH. There each step of pH makes the browning twice as fast, a number chosen for the model. A real pan has more variables: the thickness, the fat, the sugar, the air above.
:::

Compare the first and the second curve of @fig:mad-pan. The pan of 180 °C is hotter by 30 °C. Still, with much water on the surface, it starts no earlier, and the slice is pale for the first four minutes. Then compare the second and the third. The pan is the same, and the slice with less water is ahead by about 1.6 minutes. This is the reason for a habit of many cooks, who dry a surface before it goes into a hot pan.

## A hill in the middle {#sec:mad-water-hill}

Does drier always mean faster? For a warm plate, yes, because the surface gets hotter. But keep the *temperature* the same and change only the water. Then you find a hill.

::: figure fig:mad-water-hill {fig=e3-05-water-and-browning width=1}
How fast browning runs at different water activities, at one and the same temperature. The place of the hill, from 0.5 to 0.8, is from a review [@elhosry2025]. The height of the curve is drawn as an idea.
:::

On the left, below a water activity of about 0.4, the partners cannot move. Sugar and protein lie side by side like stones. On the right, above about 0.9, there is so much water that they are far apart. And there is the reason that was promised in @sec:mad-four-needs: water is a *product* of the first station. The more water there is, the more often the imine opens again.

Milk powder shows what this is good for. Dry, it stands at the left foot of the hill. When damp air gets in, it climbs the hill and turns yellow sooner. The map of @fig:jam-map has a curve of this shape too, and now you have a reason for both of its sides.

::: check chk:mad-how-much-faster
::: figure fig:mad-two-pans {fig=e3-05-check-two-pans width=1}
Two pans, two slices, two curves from the model. One slice was wet.
:::

1. In @fig:mad-two-pans, which curve belongs to the hotter pan? Look at the slopes after the start. Which slice was wet?
2. A browning takes 40 minutes at 130 °C and 19 minutes at 140 °C. Compute the factor for 10 °C and the activation energy.
3. The same powder stands in a room of 20 °C for 12 months until it is yellow. Its factor for 10 °C is 3. How long would it take at 30 °C, and how long at 10 °C with the same factor? Why is the second answer a guess?
4. A friend puts a lid on a pan so that it gets hotter. The slices stay pale. What did the lid keep in?
:::
