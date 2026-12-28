---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Begin each problem with one of two questions: "cloth or cake?" or "air or inside?". Water has the viscosity $1.0\times10^{-3}$ Pa s here, and sugar has 1590 kg/m³. The text says which numbers are invented.

## First steps

::: exercise exr:scd-size-from-seeds {level=1 kind=computation}
A pan makes 1000 kg of crystals. The seeds are 0.10 mm wide, and nothing new is born.

- *(a)* The seeds are 2 percent of the final mass. How wide do the crystals get?
- *(b)* The customer asks for 0.60 mm. How many kilograms of seeds do you weigh in?
- *(c)* By mistake somebody puts in eight times as much. What width comes out?
:::

::: exercise exr:scd-three-times-the-juice {level=1 kind=computation}
A filter works at a constant pressure difference, and the cloth hardly counts. The first 10 L come through in 20 minutes.

- *(a)* When have 20 L and when have 30 L come through, counted from the start?
- *(b)* How long do the *last* 10 of the 30 L take?
- *(c)* How much came through in the first five minutes?
:::

::: figure fig:scd-problem-towels {fig=t2-11-problem-towels width=0.9}
For @exr:scd-read-the-bend. The water in a load of cloth on the line. The numbers are invented.
:::

::: exercise exr:scd-read-the-bend {level=1 kind=data views=true}
A load of cloth has a dry mass of 10 kg. The table and @fig:scd-problem-towels give the water in it, in steady wind.

| Time in h | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 | 15 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Water in kg | 8.00 | 6.50 | 5.00 | 3.50 | 2.32 | 1.60 | 1.17 | 0.75 | 0.59 | 0.51 |

- *Curve:* where is the bend, in hours and as a water content $X_\mathrm{c}$? What is $X^*$, about?
- *Symbols:* how large is the speed before the bend, in kilograms an hour? How large is it between 6 and 8 hours?
- *Particles:* draw a piece of thread with its water at 1 h and at 8 h. Where does the water sit?
:::

::: exercise exr:scd-wood-in-the-year {level=1 kind=data}
Use @fig:scd-water-that-stays. Wood holds 6.2, 9.2, 12.0, 16.0 and 20.5 percent of its dry mass at 30, 50, 65, 80 and 90 percent relative humidity [@wikipediaemc2026].

- *(a)* A table has 12 kg of dry wood. It stands in a heated room with 30 percent in the winter and in a damp room with 80 percent in the summer. How much water does it take up?
- *(b)* A joiner wants boards that will neither swell nor shrink in rooms with 50 percent. To which water content does she let them dry?
- *(c)* Table salt stands open in the damp room. What happens to it, and why does it not happen to the table?
:::

::: exercise exr:scd-hundred-kilograms {level=1 kind=computation}
100 kg of water have to leave a wet solid. Compute the heat in megajoules and in kilowatt hours for these ways. Use the numbers of this chapter.

- *(a)* the dryer of @ex:scd-heat-account
- *(b)* the same dryer with its air used again, 3.3 MJ for each kilogram
- *(c)* five pans in a row, if the water could go there
- *(d)* What work does a press need for it at 5 bar?
:::

## Two ideas

::: exercise exr:scd-spoon-of-sugar {level=2 kind=estimation}
How many crystals lie on a teaspoon of sugar? Take 4 g and cubes, and guess the width with a ruler or from the bag. How much does your answer change if your guess of the width is a quarter too small?
:::

::: exercise exr:scd-thin-cakes {level=2 kind=derivation}
The small filter of @ex:scd-two-constants needs $t = aV^2 + bV$, with $a = 198$ s/L² and $b = 43$ s/L. You need 2 L. You can take them in one run or in $n$ equal runs, and each run ends with a cleaning of 120 s.

- *(a)* Show that the time for all is $aV^2/n + bV + n\,t_\mathrm{c}$, where $t_\mathrm{c}$ is the time for one cleaning.
- *(b)* Compute it for $n$ = 1, 2, 3 and 4. Which is the best?
- *(c)* Which of the three terms does not care about $n$, and why?
:::

::: exercise exr:scd-cracked-cake {level=2 kind=context}
A cake holds 10 L of salt water in its ways. You wash it with clean water. In a good cake the first 10 L push the salt water out like a plug. But this cake has cracks like the one in @fig:scd-channels-in-a-cake, and three quarters of the wash water run through them and touch nothing.

- *(a)* You pour 10 L. How much of the salt water has left?
- *(b)* How much do you have to pour until the plug is out?
- *(c)* Somebody stops the filter, stirs the cake up in 10 L of clean water and filters again. What part of the salt stays, if the cake again keeps 10 L? Compare with (a), and say when you would do this.
:::

::: exercise exr:scd-a-wetter-day {level=2 kind=computation}
2 kg of dry cotton hang on the line with 3 m² of wet surface. They start with $X_0 = 0.60$, and they may go into the cupboard at $X = 0.15$. The bend stands at $X_\mathrm{c} = 0.25$. All numbers are invented, but they are like those of two real days of 20 °C.

| | Relative humidity | $w_0$ in kg/(m² h) | $X^*$ |
| --- | ---: | ---: | ---: |
| dry day | 50 % | 0.100 | 0.06 |
| wet day | 80 % | 0.040 | 0.12 |

- *(a)* Compute both times with @thm:scd-drying-time.
- *(b)* How much of the longer time comes from the smaller $w_0$, and how much from the larger $X^*$? Compute the wet day once more with $X^* = 0.06$.
- *(c)* A strict person asks for $X = 0.10$. What do you say to her on the wet day?
:::

::: figure fig:scd-problem-two-curves {fig=t2-11-problem-two-curves width=1}
For @exr:scd-wind-or-patience. Two solids, each as a thin and as a thick slab. The numbers are invented.
:::

::: exercise exr:scd-wind-or-patience {level=2 kind=data views=true}
*Which resistance?* In @fig:scd-problem-two-curves each solid was dried twice, once as a slab of 1 cm and once as a slab of 2 cm, in the same air. The curves show the share of the water that is still there.

- *Curve:* read for each solid when half of the water was gone, in the thin and in the thick slab. By which factor do the times differ?
- *Symbols:* which of the two factors belongs to $m_\mathrm{s}/(A w_0)$, and which one to $L^2/2D$?
- *Particles:* draw the water inside a slab of each solid when half of it is gone.
- You own a stronger fan and a sharper knife. Which one do you use for K, and which one for M?
:::

::: exercise exr:scd-press-first {level=2 kind=computation}
A mill gets 100 kg of dry fibre with 150 kg of water. It has to go to $X = 0.05$. The dryer needs 4.29 MJ for each kilogram of water.

- *(a)* How much heat does it take to do all of it in the dryer?
- *(b)* A press first brings it to $X = 0.60$. How much heat is needed now?
- *(c)* The press works with 5 bar. Estimate its work, and compare it with the heat that it saves.
- *(d)* Why does nobody press down to $X = 0.05$?
:::

::: exercise exr:scd-a-cake-that-packs {level=2 kind=data}
*Break it.* Two slurries went through the same filter, always 10 L. The cloth hardly counts. The numbers are invented.

| Pressure difference in kPa | 50 | 100 | 200 | 400 |
| --- | ---: | ---: | ---: | ---: |
| slurry F, time in min | 40 | 20 | 10 | 5.0 |
| slurry G, time in min | 40 | 35 | 30 | 26 |

- *(a)* Which slurry follows @eq:scd-filtration with a constant $r_\mathrm{c}$?
- *(b)* For the other one the resistance goes with $\Delta p^{\,n}$. Find $n$.
- *(c)* What would $n = 1$ mean for somebody who buys a stronger pump?
- *(d)* Name two things that help slurry G more than pressure does.
:::

## Long ways

::: exercise exr:scd-how-to-cool {level=3 kind=derivation}
Seeds of the width $L_\mathrm{s}$ grow to the width $L_\mathrm{f}$ in the time $t_\mathrm{f}$. They shall grow at one *constant* speed the whole time, and nothing new is born.

- *(a)* Show that after the share $\tau = t/t_\mathrm{f}$ of the time the solution must have given up the share
$$ \frac{L^3 - L_\mathrm{s}^3}{L_\mathrm{f}^3 - L_\mathrm{s}^3} , \qquad L = L_\mathrm{s} + \tau\,(L_\mathrm{f} - L_\mathrm{s}) , $$
of all the solid.
- *(b)* Compute it for seeds of 0.1 mm that grow to 0.5 mm, at a quarter, at half and at three quarters of the time.
- *(c)* The solubility falls in a straight line with the temperature, and the pan goes from 70 to 30 °C. What is the temperature at these three times? Sketch it.
- *(d)* Compare with @ex:scd-cooling, where the seeds were counted as nothing. Which of the two begins faster?
:::

::: exercise exr:scd-when-to-stop {level=3 kind=derivation}
A filter needs $t = aV^2 + bV$ for the volume $V$, and then a cleaning that takes $t_\mathrm{c}$. You run it all day. When do you stop each run?

- *(a)* Write down the volume for each hour, cleaning included. Show that it is largest when $aV^2 = t_\mathrm{c}$.
- *(b)* Say the rule in words, for somebody who has only a clock. What happened to $b$?
- *(c)* Take $a = 198$ s/L², $b = 43$ s/L and $t_\mathrm{c} = 600$ s. How large are the best volume and the litres an hour?
- *(d)* How much do you lose if you stop at half or at twice the best volume?
:::

::: exercise exr:scd-half-lives-of-a-towel {level=3 kind=derivation}
The second part of a drying is an exponential in the model of @thm:scd-drying-time. So it has a half-life.

- *(a)* Show that the water above $X^*$ halves in the time $t_{1/2} = \ln 2\; m_\mathrm{s}(X_\mathrm{c} - X^*)/(A\,w_0)$.
- *(b)* Compute it for the tray of @ex:scd-dryer. How many half-lives are needed from 0.15 to 0.05?
- *(c)* Test the model on the table of @exr:scd-read-the-bend. Take $X^* = 0.05$, and plot the logarithm of the water above it against the time. What do you see before 3 h, and what after it?
- *(d)* What would the plot look like if you took $X^* = 0.055$ by mistake?
:::

::: exercise exr:scd-air-used-again {level=3 kind=computation}
In @fig:scd-problem-air-again fresh air of 20 °C with $Y = 0.0073$ meets used air. The mixture is heated to 80 °C and passes the wet solid. It leaves with 45 °C and $Y = 0.040$. A part of it goes round again.

- *(a)* Draw a box around the whole machine. How many kilograms of fresh air does it need for 1 kg of water?
- *(b)* The energy of moist air, counted from 0 °C and liquid water, is $h = 1.006\,t + Y(2501 + 1.86\,t)$ in kJ for each kilogram of dry air, with $t$ in °C. The wet solid brings its water with 20 °C, which counts 84 kJ/kg. How much heat does the heater give for 1 kg of water?
- *(c)* At which $Y$ does the air enter the solid, if the fresh air is 45 percent of the mixture?
- *(d)* The solid is wood, and it has to get to 10 percent. The air at the outlet has a relative humidity of 64 percent. Look at @fig:scd-water-that-stays for a rough answer: should the *finished* wood lie at the outlet of the air, or where it enters?
:::

::: figure fig:scd-problem-air-again {fig=t2-11-problem-air-again width=1}
For @exr:scd-air-used-again. The path of the air, with the numbers of the problem.
:::

::: exercise exr:scd-ten-minutes {level=3 kind=context}
*Can it be true?* A page sells a dryer: "Dries your laundry in ten minutes, gently, at 20 °C. Plugs into any socket." A load holds 2 kg of water.

- *(a)* What heat does it take to evaporate 2 kg at 20 °C, at 2.45 MJ for each kilogram? What power is that, over ten minutes?
- *(b)* A socket at home gives about 2 to 3.5 kW. How long does the load take at least, if nothing else is lost?
- *(c)* Suppose the heat comes from the air of the room, and not from the socket. Air of 20 °C and 50 percent can take up about 2.5 g of water for each kilogram before it is full. How many cubic metres have to pass in ten minutes? The air has 1.2 kg/m³.
- *(d)* Write two sentences to the seller. Say what you would have to see before you believe it.
:::
