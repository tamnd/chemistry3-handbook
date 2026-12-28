---
title: The hill in the tube
---

Many reactions on a catalyst give off heat. If the grains lie still, the heat has to leave through the wall. So one puts the grains into tubes and lets a coolant run around them. Does the bed then have the temperature of the coolant?

## Two sides of one account {#sec:bds-two-sides}

::: figure fig:bds-cooled-tube {fig=t6-11-cooled-tube width=1}
A tube with grains and a coolant around it, not to scale. Red shows where most of the heat is made. On the right a bundle of such tubes, seen from the end.
:::

Follow a slice of the gas through the tube of @fig:bds-cooled-tube. The reaction warms it, and the wall cools it. This is the account from @sec:wrm-cooled-wall:
$$ \frac{\mathrm{d}T}{\mathrm{d}t} = \Delta T_\mathrm{ad}\,\frac{\mathrm{d}X}{\mathrm{d}t} - b\,(T - T_\mathrm{w}) , \qquad \frac{\mathrm{d}X}{\mathrm{d}t} = k(T)\,(1-X) . $$ {#eq:bds-hill}
$\Delta T_\mathrm{ad}$ is the rise that the gas would have without any cooling (@def:wrm-adiabatic-rise). $T_\mathrm{w}$ is the temperature of the wall, and $b$ says which share of the difference the wall takes away in a second.

Look at the two terms as two people. The one who cools is fair and slow: twice the difference, twice the heat. The one who heats has a rate constant in his hands, and it grows as an exponential. *A straight line runs against an exponential.* As long as the gas is only a little warmer than the wall, the straight line wins. What happens if the gas is a little warmer than that?

Then the reaction runs faster and makes it warmer still, and that makes the reaction run faster. Only one thing ends this race: A gets used up. So the temperature climbs to a top and falls again behind it.

::: definition def:bds-hot-spot (Hot spot) {lean="none: a definition"}
A **hot spot** of a cooled bed is the place where the temperature along the bed has its highest value, when this value lies far above the temperature of the wall.
:::

It is a hot place *in the bed*, a zone of many grains. The single hot grain of @sec:coa-same-door is another matter, though both can meet. In the pictures of this section it is a hill.

## Five degrees {#sec:bds-five}

::: figure fig:bds-hill-of-heat {fig=t6-11-hill-of-heat width=1 interactive=bds-wall-on-a-slider}
The way through one tube for four temperatures of the wall. The feed is as warm as the wall. On screen you can move the wall and the cooling.
:::

::: example ex:bds-five-degrees (Five degrees at the wall)
*The question.* A model reaction has $k = \qty{0.010}{s^{-1}}$ at 350 K, an activation energy of 80 kJ/mol and $\Delta T_\mathrm{ad} = \qty{150}{K}$. The wall takes away 0.12 of the difference in each second. How high is the hill with a wall at 335, 340, 345 and 350 K? *No substance is meant, and all numbers are invented.*

*What to do.* @eq:bds-hill has no solution that one can write down, so a program walks through it in small steps.

*The answer.*

<!-- chb:allow H003 one table: the hill for four walls -->
| wall | 335 K | 340 K | 345 K | 350 K |
| :-- | --: | --: | --: | --: |
| hill above the wall | 5 K | 9 K | 23 K | 101 K |
| reacted after 100 s | 0.33 | 0.53 | 0.82 | 1.00 |

*Look back.* The first five degrees make the hill 4 K higher. The next five add 14 K to it, and the last five add 78 K. (The wall under the hill is 5 K warmer each time, so the grains at the top get warmer by 9, 19 and 83 K.) The step was the same each time, and the answer was not. And see what tempts the owner: with each step more of A reacts. The reward comes in small, even steps, and the danger does not.
:::

Can one see it coming? Yes, with a yardstick. How many degrees does it take to make the reaction $e$ times faster? From the law of Arrhenius it is about
$$ \Delta T_e = \frac{RT^2}{E_\mathrm{a}} . $$ {#eq:bds-yardstick}
For our reaction at 345 K it is $8.314\times345^2/80\,000 = \qty{12}{K}$. A hill that is lower than this makes the rate a little faster. A hill of twice this height makes it seven times faster, and the straight line has lost. So watch the hill in units of $\Delta T_e$. At 340 K it is 0.7 of them, and at 345 K nearly 2. Whoever is at 2 stands at the edge.

*This is why a plant does not try out where the edge is.* People compute it first, and then stay far away from it. For the case that something fails there are alarms and automatic stops, and nobody switches them off.

## What holds the hill down {#sec:bds-hold-down}

Four things help, and you can read them from @eq:bds-hill.

- *Less heat for each litre.* Mix the catalyst with grains that do nothing, at the inlet above all. There A is rich, and there the hill stands.
- *Less A in the feed.* $\Delta T_\mathrm{ad}$ gets smaller. With 75 K in place of 150, our tube has a hill of only 5 K at a wall of 345 K.
- *More cooling.* With $b = 0.24$ in place of 0.12, the hill at 350 K is 10 K high and not 101.
- *Thinner tubes.* This is the one that you see in every such plant.

Why thinner? The heat is made in the volume and leaves through the skin. In a tube of twice the width there is twice the volume for each square metre of wall. So $b$ falls to a half. And that is not all. The heat from the middle must first get to the wall, from grain to grain.

How hot does the middle get? Let each cubic metre make the heat $q$ in a second, everywhere the same. Through a cylinder of the radius $r$ goes all heat that is made inside it. For one metre of tube this is $q\,\pi r^2$, and it goes through the area $2\pi r$. With Fourier's law (@law:cdc-fourier) and a conductivity $\lambda$ of the bed,
$$ q\,\pi r^2 = -\lambda\,2\pi r\,\frac{\mathrm{d}T}{\mathrm{d}r} \quad\text{so}\quad \frac{\mathrm{d}T}{\mathrm{d}r} = -\frac{q\,r}{2\lambda} . $$
Add up from the middle to the wall at $r = R$:
$$ T_\text{middle} - T_\mathrm{w} = \frac{q\,R^2}{4\lambda} . $$ {#eq:bds-middle-of-a-tube}

::: figure fig:bds-thin-and-thick {fig=t6-11-thin-and-thick width=1}
The temperature across a thin tube and across one of twice the width. Each litre makes the same heat in both, an invented $\qty{1}{MW/m^3}$ in a bed with $\lambda = \qty{1}{W/(m.K)}$.
:::

There is the *square* of the radius. A tube 25 mm wide has a middle that is 39 K hotter than its wall. In a tube of 50 mm it is 156 K (@fig:bds-thin-and-thick). So a plant that needs 20 m³ of grains does not fill them into one thick tube. It takes thousands of thin ones and puts them into one shell with the coolant, a bundle like the one in @fig:bds-cooled-tube.

## A tube that makes methane {#sec:bds-methane}

::: example ex:bds-methane-tube (A published hill)
*The question.* A group computed a tube of 2.4 m in which carbon dioxide and hydrogen become methane and water on nickel [@percivale2026]. The coolant has 280 °C. How hot is the hottest place?

*The answer of the model.* 692 °C. That is 412 above the coolant.

*What the authors say to it.* They set themselves a limit of 550 °C, because above it the nickel suffers. So this case lies 142 above their own limit. They call a hot spot close to the inlet nearly unavoidable in such a bed, and they look for a way to run the tube *without* it.

*How sure is it?* They compared their model with a measured tube. The largest error was below 48 °C (@fig:bds-methane-tube). So the case is too hot, whatever the error.

*Look back.* Compare with our model tube. Its worst hill was 101 K high, and we called it steep.
:::

::: figure fig:bds-methane-tube {fig=t6-11-methane-tube width=1}
The numbers of the published tube on one line. The case of the example lies far above the limit that the authors set.
:::

Take the number as a warning. It is what a bed can do if nobody computes it before.

::: figure fig:bds-check-where-is-the-hill {fig=t6-11-check-where-is-the-hill width=1}
The tube with its wall at 345 K. Which dashed line belongs to twice the flow? For the check questions.
:::

::: check chk:bds-the-hill-in-the-tube
1. In @fig:bds-check-where-is-the-hill the flow is doubled. Which line is right? Assume that the wall cools as before.
2. A reaction has an activation energy of 40 kJ/mol and runs at 345 K. How large is $\Delta T_e$? Is a hill of 15 K a danger here?
3. A tube is made thinner by a third. By how many percent does the middle get closer to the wall, for the same heat in each litre?
4. An operator sees that the outlet has the temperature of the coolant, and says: "All cool." What do you ask?
:::
