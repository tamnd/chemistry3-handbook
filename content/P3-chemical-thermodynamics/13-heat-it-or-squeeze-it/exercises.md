---
title: Problems
---

You need $R = \qty{8.314}{J/(K mol)}$, $RT = \qty{6.013}{kJ/mol}$ at 450 °C and $\qty{1}{atm} = \qty{1.01325}{bar}$. "The ammonia reaction" is $\ce{N2 + 3H2 <=> 2NH3}$, with $K = 4.90 \times 10^{-5}$ at 450 °C. Say first in which direction the answer must go. All reactions here take place on paper.

## Short ones {#sec:sqz-short-ones}

::: exercise exr:sqz-four-changes {level=1 kind=data}
Somebody has torn the equation off the map in @fig:sqz-problem-sulfur-trioxide. It shows how much of a gas X has reacted at balance. Does the reaction give off heat? Are there more or fewer gas molecules at the end? Then say what each of these four changes does to the share: the gas gets hotter; the pressure is doubled; argon goes in at constant volume; argon goes in at constant pressure.
:::

::: figure fig:sqz-problem-sulfur-trioxide {fig=p3-13-problem-sulfur-trioxide width=1}
For @exr:sqz-four-changes. The share of X that has reacted at balance, at three pressures.
:::

::: exercise exr:sqz-k-from-area {level=1 kind=computation}
For the ammonia reaction $\ln K = 13.20$ at 25 °C. The area under $\Delta H^\circ/(RT^2)$ from 298 to 723 K is −23.13. What are $\ln K$ and $K$ at 723 K? And what is $K$ for the way back, $\ce{2NH3 <=> N2 + 3H2}$?
:::

::: exercise exr:sqz-map-to-table {level=1 kind=data views=true}
Read @fig:sqz-map-of-ammonia at 100, 200 and 300 atmospheres for 350, 450 and 550 °C and write a table with nine numbers. Then turn the table into a new picture: the share against the *temperature*, with one line for each pressure. Which of the two pictures would you hang up in a works that can change only its temperature?
:::

## Two ideas in each {#sec:sqz-two-ideas}

::: exercise exr:sqz-two-argon {level=2 kind=computation}
Repeat @ex:sqz-inert-gas with two moles of argon at constant pressure. Set up the equation for $\xi$ and find it by trying, to three digits. Which share of ammonia do you get? Compute it twice, once counted on the whole gas and once on the gas without argon. Which of the two would a mixture without argon at a lower pressure have?
:::

::: exercise exr:sqz-half-equation {level=2 kind=derivation}
Larson and Dodge wrote the reaction as $\ce{1/2 N2 + 3/2 H2 <=> NH3}$. Show that $\ln K$, $\Delta H^\circ$ and the slope against $1/T$ are all half as large as ours. What is $K$ at 450 °C in their way? Then show in one line that both ways give the same share of ammonia.
:::

::: exercise exr:sqz-most-from-hydrogen {level=2 kind=derivation}
You have $h$ moles of hydrogen and may add as much nitrogen as you like, at constant temperature and pressure. @sec:sqz-nitrogen says that the amount of ammonia is largest when nitrogen is half of the gas *at balance*. Show that this happens for a feed with equal amounts of nitrogen and hydrogen, whatever $K$ and the pressure are.
:::

::: exercise exr:sqz-heat-from-yields {level=2 kind=data}
At 10 atmospheres Larson and Dodge found 3.85 percent of ammonia at 400 °C and 1.20 percent at 500 °C [@larson1923]. Treat the gas as ideal and as one part of $\ce{N2}$ to three of $\ce{H2}$. Compute the two constants and from them the heat of the reaction. Compare with −105.7 kJ/mol. How far does your heat move if the 1.20 should be 1.22?
:::

::: exercise exr:sqz-tonnes-in-a-pass {level=2 kind=estimation}
An invented works makes 1000 tonnes of ammonia a day. The gas leaves the catalyst with 15 mole percent of ammonia, and the rest is one part of $\ce{N2}$ to three of $\ce{H2}$. How many tonnes of gas go through the catalyst each day? How often does a molecule of hydrogen go round, on average, before it leaves as ammonia? Estimate first, then compute.
:::

::: exercise exr:sqz-wrong-table {level=2 kind=context}
**Be the judge.** A student hands in the table in @fig:sqz-problem-wrong-table, with $K$ of the ammonia reaction at four temperatures, computed with a constant heat of −91.8 kJ/mol. Say without a calculator why it cannot be right. Find the step that went wrong. Then compute the right numbers for 100, 200 and 300 °C, and say in which direction *they* are still wrong.
:::

::: figure fig:sqz-problem-wrong-table {fig=p3-13-problem-wrong-table width=1}
For @exr:sqz-wrong-table. A page from an invented notebook.
:::

::: exercise exr:sqz-loop {level=2 kind=context}
The gas of a works goes round in a loop. The ammonia is taken out in each round, and fresh gas with 0.30 percent of argon comes in. The loop may hold 10 percent of argon. Which part of the fresh gas must leave through the exit all the time? Which part of the hydrogen is lost with it, if the exit is behind the place where the ammonia is taken out? Somebody proposes to allow 20 percent of argon, to halve the loss. What does he pay?
:::

## Hard ones {#sec:sqz-hard-ones}

::: exercise exr:sqz-ammonia-at-300 {level=3 kind=computation}
Compute the ammonia at balance at 450 °C and 300 atmospheres, for ideal gases and for real ones. The fugacity coefficients in the mixture at balance are 1.126 for $\ce{N2}$, 1.082 for $\ce{H2}$ and 0.971 for $\ce{NH3}$. These numbers were computed for a mixture that you do not know yet. How would you go on if nobody had given them to you?
:::

::: exercise exr:sqz-constant-dcp {level=3 kind=derivation}
Suppose that $\Delta C_p$ is constant. Show that
$$ \ln\frac{K_2}{K_1} = -\frac{\Delta H^\circ_1}{R}\left(\frac1{T_2} - \frac1{T_1}\right) + \frac{\Delta C_p}{R}\left(\ln\frac{T_2}{T_1} + \frac{T_1}{T_2} - 1\right). $$
Use it for the ammonia reaction from 298.15 to 723.15 K, first with $\Delta C_p = \qty{-44.3}{J/(K mol)}$ and then with −32.8, the mean over the way. Compare with $4.90 \times 10^{-5}$ and with $1.92 \times 10^{-4}$.
:::

::: exercise exr:sqz-two-paths {level=3 kind=computation}
Find $K$ of the ammonia reaction at 400 °C by two paths. *Path 1:* the tables give $\Delta H^\circ = \qty{-104.62}{kJ/mol}$ and $\Delta S^\circ = \qty{-227.1}{J/(K mol)}$ at this temperature. *Path 2:* at 100 atmospheres 24.91 percent of ammonia were measured [@larson1923]. The $\phi$ there are 1.038 for $\ce{N2}$, 1.027 for $\ce{H2}$ and 0.980 for $\ce{NH3}$. First forget the $\phi$ in path 2, then use them. Which comparison looks better, and which one do you believe? Turn the difference into a shift of $\Delta_\mathrm{f}H^\circ$ of ammonia.
:::

::: exercise exr:sqz-line-to-map {level=3 kind=data views=true}
@fig:sqz-problem-line-to-map has $\ln K$ of an invented reaction $\ce{A <=> 2B}$ against $1000/T$. Read the heat of the reaction. Show that the share $\alpha$ of A that has reacted at the pressure $p$ is
$$ \alpha = \sqrt{\frac{K}{K + 4p/p^\circ}}. $$
Turn the line into a table with $\alpha$ at three temperatures, for 1 bar and for 10 bar, and the table into a sketch of $\alpha$ against $T$. What does the straight line hide that the sketch shows, and what does it show that the sketch hides?
:::

::: figure fig:sqz-problem-line-to-map {fig=p3-13-problem-line-to-map width=0.95}
For @exr:sqz-line-to-map. The constant of an invented reaction.
:::

::: exercise exr:sqz-a-thousandth {level=3 kind=data}
The heat of burning ammonia is 382.8 kJ/mol, and the heat of formation is computed from it (@ex:tab-ammonia-by-burning). The calorimeter is wrong by one part in a thousand. Follow this error to the end: into $\Delta_\mathrm{f}H^\circ$, into $K$ at 450 °C, and into the share of ammonia at 100 atmospheres (16.9 percent). How good must the heat of burning be, if the share is to be known to 0.1 percentage points?
:::

::: exercise exr:sqz-more-at-the-end {level=3 kind=derivation}
A reaction $\ce{A <=> B + C}$ of ideal gases has $K = 0.20$. One mole of A comes to balance at a constant pressure of 1 bar, once pure and once with $m$ moles of a gas that does not react. Show that the reacted share $\alpha$ obeys
$$ \frac{\alpha^2}{(1-\alpha)(1+\alpha+m)}\,\frac{p}{p^\circ} = K. $$
Compute $\alpha$ for $m = 0$ and $m = 4$. Where does $\alpha$ go when $m$ gets larger and larger? Could you reach the same with a pump instead of the inert gas?
:::
