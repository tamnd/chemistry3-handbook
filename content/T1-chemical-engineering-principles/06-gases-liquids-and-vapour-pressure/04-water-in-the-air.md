---
title: Water in the air
---

The radio says: "Humidity 60 percent." Sixty percent of *what*? If 60 percent of the air were water, it would have more water than nitrogen and oxygen together, and you could not live in it. In Chapter 2 a percentage was worth nothing without its whole (@sec:ucf-wet-and-dry). Here the whole is a strange one. It is something that is not there. It is what *could* be there.

::: definition def:vap-relative-humidity (Relative humidity) {lean="none: a definition, with nothing to prove"}
Air of the temperature $T$ has water vapour with the partial pressure $p_\mathrm{w}$. Its **relative humidity** is
$$ \varphi = \frac{p_\mathrm{w}}{p^*(T)} . $$ {#eq:vap-relative-humidity}
Here $p^*(T)$ is the vapour pressure of water at the temperature of the air. At $\varphi = 1$, or 100 percent, the air is *saturated*.
:::

Think of a bar that is half full. The filled part is the water that is there. The whole bar is the water that could be there, and its length depends on the temperature (@fig:vap-two-bars-of-humidity).

::: figure fig:vap-two-bars-of-humidity {fig=t1-06-two-bars-of-humidity width=1}
There and possible. All three rooms have the same water, 1.90 kPa of vapour. The frame around it grows with the temperature, and so the percentage falls.
:::

This is the reason why the percentage makes trouble. It changes when the water changes, and it also changes when *nobody touches the water*. Take air of 25 °C and 60 percent. Its water has $0.60 \times 3.17 = 1.90$ kPa. Warm the room to 35 °C: there are still 1.90 kPa, but now of 5.63, and that is 34 percent. Cool it to 17 °C, and it is 98 percent. Slide it yourself in @fig:vap-same-water-other-percent.

::: figure fig:vap-same-water-other-percent {fig=t1-06-same-water-other-percent width=1 interactive=vap-same-water}
Change the temperature of the air. The water stays, the frame grows and shrinks, and the percentage does what the frame wants. Go down slowly and watch what happens below 17 °C.
:::

## A number that stays {#sec:vap-number-that-stays}

For an account you need a number that stays while the air is warmed, cooled or pressed together. In Chapter 2 the trick was to compare with the part that stays (@eq:ucf-dry-basis). In air it is the *dry air*: nitrogen, oxygen and argon. They go through a heater or over a wet cheese, and nothing happens to them. So count the water for each kilogram of dry air.

::: definition def:vap-humidity-ratio (Humidity ratio) {lean="none: a definition, with nothing to prove"}
The **humidity ratio** $\omega$ of moist air is the mass of its water vapour divided by the mass of its dry air. With the whole pressure $p$ it is
$$ \omega = \frac{m_\mathrm{w}}{m_\mathrm{dry}} = \qty{0.622}{} \cdot \frac{p_\mathrm{w}}{p - p_\mathrm{w}} . $$ {#eq:vap-humidity-ratio}
:::

*Where the 0.622 comes from.* In one volume the amounts are as the partial pressures: $n_\mathrm{w}/n_\mathrm{dry} = p_\mathrm{w}/(p - p_\mathrm{w})$. To come to the masses, multiply above by the molar mass of water and below by the one of dry air, and $18.02/28.97 = 0.622$.

The ratio is small, so people give it in grams for each kilogram of dry air. In a living room it is between 5 and 12 g/kg. Other books call it $w$, $x$ or $Y$. We take $\omega$, because $w$ is a mass fraction in this volume and $Y$ is a yield.

::: example ex:vap-summer-air (A summer day in numbers)
*The question.* The air has 25 °C and 60 percent, at 101.3 kPa. How much water is in it for each kilogram of dry air, and how much in each cubic metre?

*The pressure of the water:* $p_\mathrm{w} = 0.60 \times \qty{3.17}{kPa} = \qty{1.90}{kPa}$.

*For each kilogram of dry air:*
$$ \omega = \qty{0.622}{} \times \frac{\qty{1.90}{}}{\qty{101.3}{} - \qty{1.90}{}} = \qty{0.0119}{} = \qty{11.9}{g/kg} . $$

*In each cubic metre,* with the gas law for the water by itself:
$$ \frac{p_\mathrm{w} M_\mathrm{w}}{RT} = \frac{1900 \times \qty{18.02}{}}{\qty{8.314}{} \times \qty{298.15}{}} = \qty{13.8}{g/m^3} . $$

*Look back.* A cubic metre of this air has a mass of 1.18 kg, so 11.9 g for a kilogram and 13.8 g for a cubic metre fit together. A living room of 50 m³ has $50 \times 13.8 = 690$ g of water in its air. You could fill a bottle with it.
:::

::: figure fig:vap-grams-in-a-room {fig=t1-06-grams-in-a-room width=1}
The water vapour in 50 m³ of air, poured into glasses of 200 mL. A bathroom after a hot shower with 25 °C and 95 percent, a living room with 20 °C and 50 percent, a street in winter with 0 °C and 80 percent.
:::

Now back to your prediction from the first page.

::: example ex:vap-winter-room (Why the air is dry in winter)
*The question.* Air of 0 °C and 80 percent comes into a room and is warmed to 20 °C. What is its humidity now?

*What stays?* The water and the dry air, and the whole pressure. So $p_\mathrm{w}$ stays, too.
$$ p_\mathrm{w} = \qty{0.80}{} \times \qty{0.611}{kPa} = \qty{0.489}{kPa}, \qquad \varphi = \frac{\qty{0.489}{}}{\qty{2.34}{}} = \qty{0.21}{} . $$

*The answer is 21 percent.* For each kilogram of dry air there are 3.0 g of water, before and after.

*Look back.* The heating has not "burned" the water, and it has not dried the air. The grams are the same. What grew is the frame. That is also why it helps to open a window for a short time in winter: the damp air of the room goes out, and air with 3.0 g/kg comes in, even when it rains.
:::

::: example ex:vap-laundry (Wet clothes in a closed room)
*The question.* You hang up laundry with 2.0 kg of water in a closed room of 50 m³ at 20 °C. Will it get dry?

*What the water needs:* $2000/50 = 40$ g in each cubic metre, if all of it goes into the air of the room.

*What can be there:* at 20 °C the vapour has at most 2.34 kPa, and that is 17.3 g in each cubic metre.

*The answer is no.* Not half of the water finds a place, even in air that was dry before. With 50 percent at the start only $17.3 - 8.6 = 8.7$ g for each cubic metre are free, or 430 g in the whole room. After that the clothes stay wet, and the walls get wet, too.

*Look back.* A window that stands open changes the air again and again, and each room full carries its part away. Warmth without fresh air does not dry clothes. The water needs a *way out*.
:::

## A day in one room {#sec:vap-day-in-a-room}

@fig:vap-day-in-a-room shows both numbers over a day. In the night the room cools, and the percentage climbs, although nobody adds any water. At noon the sun comes in, and it falls. In the evening somebody cooks: now the grams climb as well. Then the window opens, and both fall. If you had only the percentage, you would see one curve going up and down and could not say which rise was water and which was cold.

::: figure fig:vap-day-in-a-room {fig=t1-06-day-in-a-room width=1}
A day in a room, with numbers that we invented and computed. At the top the temperature, in the middle the grams of water for each kilogram of dry air, at the bottom the relative humidity.
:::

Water vapour also takes a place that belongs to others. In saturated air of 30 °C it has 4.2 percent of the molecules, and oxygen goes from 20.95 to 20.1 percent. You do not notice it. With another gas that streams into a room it can be a matter of life, because nobody smells or sees that oxygen is missing: @ex:air-nitrogen-in-a-room has the sum for nitrogen.

::: figure fig:vap-check-which-is-wetter {fig=t1-06-check-which-is-wetter width=1}
For question 1 below. A desert at noon with 35 °C and 20 percent, and a field in winter with fog, 0 °C and 100 percent.
:::

::: check chk:vap-water-in-air
1. Which air in @fig:vap-check-which-is-wetter has more water vapour for each kilogram of dry air? Guess first, then compute.
2. Air has 20 °C and 50 percent. What is the partial pressure of its water? What is $\omega$?
3. You heat a closed room from 20 to 25 °C. Which of these change: $p^*$, $\varphi$, $\omega$? (Leave the small change of the whole pressure out.)
4. Someone says: "Yesterday it was 80 percent and today it is 40, so half of the water has gone." What question do you ask?
:::
