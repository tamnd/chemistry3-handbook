---
title: Half of It Is Below You
---

## A pile of slices {#sec:atm-slices}

Where does the air end?

Ask how the pressure falls, and you will see that the question has no good answer. Take a pile of ten heavy blankets. The lowest one carries nine others, and it is pressed flat. The top one carries nothing, and it is thick and loose. Air is such a pile. What lies below carries everything above, so it is pressed together. A litre of air at the sea holds more molecules than a litre of air on a mountain.

Cut the column into slices, each one kilometre thick (@fig:atm-slices). How much lighter does the load get when you go up by one slice? By the weight of that slice. And how heavy is a slice? That depends on how much it is pressed together, so on the load above it. *A slice under twice the load has twice the mass.* So each slice takes the same *share* of the pressure away. With the temperature that the lower air has as a mean, this share is about 13 percent for one kilometre.

::: figure fig:atm-slices {fig=e2-03-thin-layers width=1}
The column of air in slices of one kilometre. The colour is as strong as the slice is dense, and the number on each border is the pressure there, computed with a loss of 1/7.5 for each slice. Each slice carries all those above it.
:::

Now go up step by step. Start with 1000 hPa. Each step leaves 86.7 percent of what was there.

| Height in km | Pressure in hPa, step by step | Lost in the next kilometre |
| ---: | ---: | ---: |
| 0 | 1000 | 133 |
| 1 | 867 | 116 |
| 2 | 751 | 100 |
| 3 | 651 | 87 |
| 4 | 564 | 75 |
| 5 | 489 | 65 |

The first kilometre takes 133 hPa away, and the sixth one takes only half as much. It never reaches zero, because a share of something is less than all of it. That is why the air has no upper edge. It gets thinner and thinner, and somewhere you stop counting.

You know this kind of table. It is the decay of first order, with the height in the place of the time (@sec:wdg-same-door).

## The scale height {#sec:atm-scale-height}

Where does the share of 13 percent come from? And a slice of a whole kilometre is too thick. It takes its share from the pressure at its lower side, and higher up in the slice there is less to take. So the numbers of the table are a little too small. Take thinner and thinner slices, and use the ideal gas law.

::: derivation der:atm-barometer (From the slices to the law) {lean="none: thin slices and the law of a gas, with the steps in the text"}
1. A slice with the thickness $\Delta z$ and the density $\rho$ has the mass $\rho\,\Delta z$ on each square metre. So the pressure above it is lower than the pressure below it by $\rho g\,\Delta z$.
2. The ideal gas law gives the density. One mole has the mass $M$ and the volume $RT/p$, so $\rho = pM/(RT)$.
3. Put this in. The pressure changes by
$$ \Delta p = -p\,\frac{Mg}{RT}\,\Delta z = -p\,\frac{\Delta z}{H}, \qquad\text{with}\quad H = \frac{RT}{Mg}. $$ {#eq:atm-slice}
4. If the temperature is the same at all heights, $H$ is one fixed number. Then each thin slice takes the same share $\Delta z/H$ away, and the pressure falls as $\mathrm{e}^{-z/H}$.
:::

::: law law:atm-barometer (The barometric law) {evidence=lab:atm-stairs lean="none: it rests on the law of a gas, which is a law of nature; the way to it is @der:atm-barometer"}
In still air with one temperature $T$ at all heights, the pressure at the height $z$ is
$$ p = p_0\,\mathrm{e}^{-z/H}, \qquad H = \frac{RT}{Mg}. $$ {#eq:atm-barometer}
Here $p_0$ is the pressure at the ground and $M$ is the mean molar mass of the air, 0.02897 kg/mol.
:::

::: definition def:atm-scale-height (Scale height) {lean="none: a definition"}
The **scale height** $H$ is the way up on which the pressure falls to $1/\mathrm{e}$, which is 37 percent.
:::

Read the fraction $H = RT/(Mg)$ slowly, because it tells a story. Above the line stands $RT$, the motion of the molecules, which spreads them out. Below the line stands $Mg$, the weight of a mole, which pulls them down. Warm air reaches higher. Heavy gas stays lower. And if the molecules did not move at all, $H$ would be zero, and all the air would lie on the ground as a frozen crust.

::: example ex:atm-scale-height (How high is the air?)
What is $H$ for our air, and how much of the air is below a mountain or an aeroplane?

A guess first: aeroplanes fly at ten kilometres, and people inside need a cabin with pressure. So at ten kilometres most of the air must be gone, and $H$ is less than ten.

The sum: at the ground, with 288 K,
$$ H = \frac{\qty{8.314}{} \times 288}{\qty{0.02897}{} \times \qty{9.81}{}} = 8430\ \text{m}. $$
Ten kilometres up it is about 223 K. The middle of the two is 255 K, and with it $H = 7.5$ km. We use this one for the whole lower air.

One half is left where $\mathrm{e}^{-z/H} = \tfrac12$, at $z = 0.693 \times 7.5 = 5.2$ km. At ten kilometres $\mathrm{e}^{-10/7.5} = 0.26$ is left.

*What this means:* half of all the air is below 5.2 km. In an aeroplane at ten kilometres you have three quarters of it under your feet. If you could walk straight up, you would be in the middle of the air after an hour or two.
:::

::: figure fig:atm-pressure-height {fig=e2-03-pressure-with-height width=1}
Pressure against height. The line is @eq:atm-barometer with $H = 7.5$ km, computed. The small crosses are the standard atmosphere, a model of a mean day in which the air gets colder on the way up [@noaa1976]. Up to 12 km the two differ by 6 percent at most.
:::

*How good is it?* The law has one temperature, and the real air has many. The standard atmosphere takes the cooling into account, and puts the half at 5.5 km and not at 5.2 (@fig:atm-pressure-height). On 30 June 2026 a balloon went up at Hilo in Hawaii, where the air is warm. It met half of the pressure of the ground at 5.8 km [@igra2026]. So the law with one number is right within about ten percent there, and you can do it in your head.

::: figure fig:atm-half-and-half {fig=e2-03-half-and-half width=1}
One hundred molecules on their places by height. Fifty are below 5.2 km, and fifty are above it, spread over a much larger room. The heights are drawn by chance from the barometric law with $H = 7.5$ km. Computed.
:::

## Climb {#sec:atm-climb}

Back to the stairs. Do you have your prediction?

::: example ex:atm-stairs (Ten flights with a phone)
Each flight is 3 m high, and the air has 15 °C. How much does the pressure fall over ten flights?

A guess first: 30 m are a small part of 8.4 km, between a three-hundredth and a two-hundredth. So it should be some thousandths of 1013 hPa, a few hPa.

The sum: one metre of this air weighs as much on each square metre as $p/H = 101{,}325/8430 = 12.0$ Pa. One flight is 36 Pa. Ten flights are 360 Pa, or 3.6 hPa.

*What this means:* the middle answer, 4 hPa, was the right one. A passing storm changes the pressure by five times as much. So a phone can tell you on which floor you are, if it compares with the ground floor of the same quarter of an hour.
:::

And at the top of a high mountain? The share for each metre is nearly the same, but it is a share of less. At 5.5 km the pressure is 505 hPa and the air has 252 K, so $H = 7.4$ km. One metre takes away 6.8 Pa, and ten flights take 2.1 hPa. The hut up there has the same stairs, and hardly more than half of the change.

In @fig:atm-climb you can set the height and the temperature yourself. Try this first: go to 5 km, then make the air warmer. Does the pressure up there rise or fall? Many people expect that it falls.

::: figure fig:atm-climb {fig=e2-03-climb width=1 interactive=climb-the-air}
Set a height and a temperature, and read the pressure. The picture at rest shows two columns with 220 K and 300 K, and the same mass in each. In warm air the molecules reach higher, so more of them are above you. Computed with @eq:atm-barometer.
:::

::: check chk:atm-mountain
Use @fig:atm-check-mountain. It shows the law with $H = 7.5$ km and 1000 hPa at the ground.

1. On a mountain the barometer shows 450 hPa. How high is the mountain?
2. At which height is it one half of that, 225 hPa? How far is this from your first answer?
3. You take a deep breath up there. How many molecules do you get, compared with a breath at the sea? (The temperature is nearly the same.)
:::

::: figure fig:atm-check-mountain {fig=e2-03-check-mountain width=1}
For @chk:atm-mountain. Pressure against height, computed with $H = 7.5$ km. The lines of the paper are 1 km and 50 hPa apart.
:::
