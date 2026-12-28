---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the answers. Unless a problem says otherwise, the gas is oxygen from air at 25 °C: $c_\mathrm{s}$ = 8.3 mg/L = 0.26 mol/m³ and $D$ = 2.0 × 10⁻⁹ m²/s in water. All tanks and all rate constants are invented. These are problems for paper.

## First steps

::: exercise exr:bub-two-millimetres {level=1 kind=computation}
A model tank holds 150 L of a bubbling mixture. One tenth of it is gas, in round bubbles of 2.0 mm.

- *(a)* How large is $a$?
- *(b)* How many square metres of surface are in the tank?
- *(c)* About how many bubbles are that?
- *(d)* A finer stone makes bubbles of 1.2 mm, and the share of gas stays. How large is $a$ now?
:::

::: exercise exr:bub-time-to-fill {level=1 kind=computation}
Water without oxygen is filled with air bubbles. $k_\mathrm{m}a$ is 0.025 1/s.

- *(a)* After what time has the water half of what it can hold?
- *(b)* After what time does it have 95 percent, and after what time 99 percent?
- *(c)* A second stone doubles $k_\mathrm{m}a$. What happens to these times, and what to the value at the end?
:::

::: exercise exr:bub-fish-at-night {level=1 kind=context}
In a tank with fish and green plants somebody measures the oxygen. At noon the probe reads 9.5 mg/L, and before sunrise 5.0 mg/L. The water has 25 °C all the time.

- *(a)* In which direction does oxygen go through the skin of the bubbles at noon? How can there be more than 8.3 mg/L in the water?
- *(b)* And before sunrise?
- *(c)* $k_\mathrm{m}a$ is 0.00050 1/s, bubbles and top together. Before sunrise the reading stands still. How much oxygen do fish and plants use in each litre in an hour?
- *(d)* A clock can switch the air pump. When is it needed most?
:::

::: exercise exr:bub-read-a-factor {level=1 kind=data views=true}
Use @fig:bub-enhancement.

- *(a)* Read the enhancement factor at Ha = 1 and at Ha = 5.
- *(b)* At which Ha does the reaction double the uptake?
- *(c)* A rate constant gets 100 times larger. What does this bring if Ha was 0.1 before, and what if it was 1?
- *(d)* Draw the curve of the concentration in the film for Ha = 0.1 and for Ha = 10.
- *(e)* Compute (a) from the formula, and compare the three views.
:::

## Two ideas

::: exercise exr:bub-crowd-and-tank {level=2 kind=computation}
A tank has $k_\mathrm{m}a$ = 0.030 1/s. Yeast in it uses 0.256 g of oxygen in an hour for each gram [@kirk2013]. Take this as fixed until the oxygen is nearly gone. @fig:bub-take-up-and-need shows the kind of line that you need.

- *(a)* How many grams of yeast in each litre can the tank supply at most?
- *(b)* Now there are 2.0 g in each litre. How much oxygen stays in the water?
- *(c)* The air fails. How long does the oxygen last?
- *(d)* With 5.0 g in each litre, 2.0 mg/L of oxygen must remain. How large must $k_\mathrm{m}a$ be?
:::

::: exercise exr:bub-deep-tank {level=2 kind=estimation}
A pump gives 1.0 L of air in each minute, in bubbles of 2.0 mm. They rise with about 0.2 m/s. One tank is 0.4 m deep, the other 1.6 m (@fig:bub-problem-deep-tank).

- *(a)* Guess first: how many bubbles leave the stone in a second?
- *(b)* Compute it. How many are in the water at one time, in each tank?
- *(c)* How much surface is that? Compare it with the top of a tank of 60 cm by 30 cm.
- *(d)* The pump has to push the air against the water. The power is at least the flow of the air times the pressure $\rho g h$. How much is it for each tank, and what does each square metre of surface cost?
:::

::: figure fig:bub-problem-deep-tank {fig=t6-12-problem-deep-tank width=1}
The same air in a shallow and in a deep tank. In the deep one each bubble stays four times as long.
:::

::: exercise exr:bub-fifty-micrometres {level=2 kind=computation}
In a calm liquid the film is 50 µm thick. The surface is 200 m²/m³.

- *(a)* How large is $k_\mathrm{m}$, and what part of the mixture is film?
- *(b)* From which rate constant on is Ha larger than 1, and from which on larger than 3?
- *(c)* A reaction has $k$ = 0.080 1/s. Compute Ha and $k/k_\mathrm{m}a$. Where does it take place, and how full is the bulk?
:::

::: exercise exr:bub-ha-from-data {level=2 kind=data}
A vessel with a flat surface between gas and liquid is stirred at three speeds. First the liquid only takes up the gas, and then it has a partner in it. The bulk stays empty in all six runs. The fluxes are in µmol/(m² s).

| $k_\mathrm{m}$, m/s | 2.0 × 10⁻⁵ | 4.0 × 10⁻⁵ | 8.0 × 10⁻⁵ |
| :--- | ---: | ---: | ---: |
| without partner | 5.2 | 10.4 | 20.8 |
| with partner | 52 | 52 | 53 |

- *(a)* How large is the enhancement factor in each case?
- *(b)* Why does the second row hardly change?
- *(c)* Find $k$ from the first column.
- *(d)* What flux do you expect with the partner at $k_\mathrm{m}$ = 4.0 × 10⁻⁴ m/s?
:::

::: figure fig:bub-problem-ha-line {fig=t6-12-problem-ha-line width=1}
The six runs as points. Without a partner the flux grows with $k_\mathrm{m}$. With it, stirring brings nothing. The numbers are invented.
:::

::: exercise exr:bub-two-vessels {level=2 kind=computation views=true}
Use the two models of @fig:bub-much-liquid-much-surface. Both have $k_\mathrm{m}$ = 1.0 × 10⁻⁴ m/s. Task 1 has $k$ = 0.010 1/s, and task 2 has $k$ = 200 1/s.

- *(a)* Compute Ha for each task.
- *(b)* For each task compute the rate in one cubic metre of both vessels. For the slow one put the resistances $1/(k_\mathrm{m}a)$ and $1/(k\varepsilon_\mathrm{l})$ in a row, where $\varepsilon_\mathrm{l}$ is the share of the liquid.
- *(c)* Each task must change 1.0 mol of oxygen in a second. How large must each vessel be?
- *(d)* Draw a small piece of each vessel for each task, and colour the place where the reaction goes on. Does the picture agree with your choice?
:::

::: exercise exr:bub-check-a-sentence {level=2 kind=context}
An invented report says: "Our new catalyst makes the reaction in the liquid ten times faster, so the tank will give ten times more."

- *(a)* Name three situations of a gas in a liquid, and say for each what the tank will give.
- *(b)* In which one is the sentence right?
- *(c)* Which one measurement would you ask for before you believe it?
- *(d)* Write a sentence that is true in all cases.
:::

## An evening each

::: exercise exr:bub-solve-the-film {level=3 kind=derivation views=true}
A gas reacts in a film with first order, and the bulk is empty.

- *(a)* Check that the $c(x)$ of @der:bub-film-with-reaction fulfils the balance and both ends.
- *(b)* Find the flux that leaves the film into the bulk. Show that the part $1 - 1/\cosh\mathrm{Ha}$ of the gas has reacted in the film.
- *(c)* Compute this part for Ha = 0.3, 1 and 3.
- *(d)* Draw the curve for Ha = 1, and show (b) as the difference of two slopes.
- *(e)* For a small Ha show that the part is about $\mathrm{Ha}^2/2$, while the uptake grows only by $\mathrm{Ha}^2/3$. Where does the rest come from?
:::

::: exercise exr:bub-mean-for-the-surface {level=3 kind=derivation}
A mixture has bubbles of many sizes, $n_i$ of the diameter $d_i$. The lab has counted such a one (@fig:bub-lab-size-histogram).

- *(a)* Show that $a = 6\varepsilon_\mathrm{g}/d$ holds with $d = \sum n_id_i^3/\sum n_id_i^2$.
- *(b)* Ten bubbles have 1.0 mm and one has 4.0 mm. Compute the plain mean and this mean. How much of the air and how much of the surface has the large one?
- *(c)* Show that this mean is never smaller than the plain one. When are they equal?
- *(d)* A stone has a small crack and makes one large bubble for every ten small ones. What does the repair bring, if the flow of the air stays?
:::

::: exercise exr:bub-partner-runs-out {level=3 kind=derivation}
A and R react one to one, and so fast that they are nowhere together. A comes from the skin with $c_\mathrm{s}$, R from the bulk with $c_\mathrm{R}$. They meet in a plane at the distance $x$ from the skin.

- *(a)* Both fluxes to the plane are equal. Find $\delta/x$, and from it @eq:bub-limit.
- *(b)* Take $c_\mathrm{R}$ = 1.04 mol/m³ and equal diffusivities. Where is the plane in a film of 20 µm?
- *(c)* What does harder stirring do to the flux?
- *(d)* How does the limit change when each A uses up two R?
- *(e)* The air is replaced by a gas with half as much oxygen. How much smaller is the flux in the case of (b)? Compare with a film with Ha = 10 and plenty of partner.
:::

::: exercise exr:bub-slow-probe {level=3 kind=data}
A probe needs time. When the concentration $c$ around it changes, its reading $m$ follows with $\mathrm dm/\mathrm dt = (c - m)/\tau$, and $\tau$ is 5.0 s. With this probe two tanks are filled with air, X and Y. The readings are in mg/L, and they are invented.

| time, s | 10 | 20 | 30 | 40 | 60 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| X | 1.96 | 4.28 | 5.84 | 6.80 | 7.75 |

| time, s | 2 | 4 | 6 | 8 | 10 | 15 | 20 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Y | 1.06 | 2.83 | 4.41 | 5.61 | 6.47 | 7.61 | 8.05 |

- *(a)* Plot the logarithm of the gap, $\ln(8.3 - m)$, against the time. Find the slope of the late part for X and for Y.
- *(b)* What is suspicious about the slope of Y?
- *(c)* The true curve is $c = c_\mathrm{s}(1 - \mathrm e^{-Kt})$ with $K = k_\mathrm{m}a$. Show that the gap of the probe is a sum of two exponentials, and say which one is left at the end.
- *(d)* The equation of the probe can be turned round: $c = m + \tau\,\mathrm dm/\mathrm dt$. Use it for Y at 6 s, and find the true $k_\mathrm{m}a$.
- *(e)* Which tanks can you measure with this probe without any correction?
:::

::: exercise exr:bub-wash-question {level=3 kind=context}
Three firms offer a liquid that washes carbon dioxide out of a gas. All three are invented. Firm A writes: "Our reaction is the fastest." Firm B writes: "Our liquid takes up the most in each litre." Firm C writes: "Our liquid is the easiest to empty."

- *(a)* Which of the numbers $k$, $c_\mathrm{R}$ and the heat of the release stands behind each sentence?
- *(b)* What does each number set: the height of the first tower, the flow of the liquid, or the running costs?
- *(c)* Firm A has a $k$ that is four times that of firm C, at the same $c_\mathrm{R}$. How much less surface does its tower need, if both have a large Ha and enough partner?
- *(d)* Which number would you ask for first, and why? What else would you want to know before you sign?
:::
