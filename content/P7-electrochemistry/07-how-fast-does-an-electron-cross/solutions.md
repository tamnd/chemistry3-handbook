---
title: Solutions
---

## Check yourself

::: answer chk:two-crowds-at-rest
1. The net current and the overpotential. The current of the oxidation has the size $j_0$, and $j_0$ itself is not zero. The potential against the hydrogen electrode is whatever the balance gives.
2. The voltages at rest are the same, because the balance is the same. The rough strip has ten times the surface behind each square centimetre that you see, so its exchange current there is ten times larger.
3. From the metal to the ions: a reduction wins. The current is negative, like $\eta$.
4. A better measurement of a balance is a better balance. It has no information on the traffic. He must move the electrode away from rest and see what current comes.
:::

::: answer chk:a-voltage-tilts-the-hill
1. A. Its left side went down, and its top went down by half of that. In B the left side went up, so there the reduction wins. In C the left side went down and the top did not move: the oxidation is not helped at all, so $\alpha$ would be 1. In D the right side moved, as if the potential of the metal acted on a thing in the water.
2. On the right the electron is no longer in the metal, and only things in the metal feel its potential.
3. The height for the oxidation falls by $0.7\times9.65 = 6.8$ kJ/mol. The height for the reduction grows by $0.3\times9.65 = 2.9$ kJ/mol. The oxidation is helped more than with $\alpha = 0.5$, where it would be 4.8.
4. With $\alpha = 0.5$, half of the change of energy turns up in the height of the hill for the reduction. The sentence is about energy and not about numbers of electrons.
:::

::: answer chk:one-equation-three-regions
1. 5 mV: the line. 40 mV: the whole equation. 200 mV: one exponential. −15 mV: the line, which is wrong by 1.4 percent there if $\alpha = 0.5$. If $\alpha$ is far from a half, take the whole equation.
2. No. Below 5 mV the current hardly depends on $\alpha$. You get $j_0$ there, and $\alpha$ only from farther out.
3. In ohm cm² they are equal, because $R_\mathrm{ct}$ belongs to one square centimetre. In ohm the small one has four times the resistance of the large one.
4. If the speaker says which current counts as "started", for example 1 mA/cm². Then it is a short way to say how large $\eta$ is at this current.
:::

::: answer chk:reading-a-logarithm
1. $RT\ln10/F$ at 60 °C is 66.1 mV, and $66.1/132 = 0.50$.
2. At the left end. Near rest $\lg|j|$ runs far to the left while $|\eta|$ hardly changes, so the points pull the line flat. It then reaches $\eta = 0$ too far left: $j_0$ comes out too small, and $\alpha$ too large.
3. The way back goes over ten powers of ten. One percent in the slope moves $\lg j_0$ by 0.1, and that is 26 percent in $j_0$. The first digit is already a guess. We would write "about 10⁻¹³ to 10⁻¹² A/cm²".
4. All rows with 118 mV, and the one with 39 mV. The recombination of two H is left, with 30 mV.
:::

::: answer chk:the-metal-matters
1. $0.35/0.118 = 3.0$ powers of ten. A has the larger one.
2. The level in the middle then lies far down. Each H that lands stays, and the step from there to H₂ is a long way up. The places are full, and nothing leaves.
3. The table does not say.
4. The grains have the potential of the lead, −0.36 V. On platinum hydrogen comes off about a thousand million times faster than on lead. The electrons come from the lead, which turns into sulfate, and they walk through the metal to the grain. So a spot that is a thousand millionth of the surface gives as much gas as all the rest.
:::

::: answer chk:wrong-about-crossings
1. "A metal on which hydrogen has a larger exchange current, so the gas comes faster." The potential of hydrogen is the same on each metal.
2. Nothing in the readings, if both hold the same balance. The slow electrode is easier to disturb: a small current through the meter moves it farther.
3. With $\alpha = 0.5$ half of the change of energy $F\eta$ helps the oxidation, and the other half burdens the reduction.
:::

## Problems

::: solution exr:btv-sixty-millivolts
$0.5\times38.9\times0.060 = 1.168$. $\mathrm{e}^{1.168} = 3.21$ and $\mathrm{e}^{-1.168} = 0.311$, so $j = 0.50\times2.90 = \qty{1.45}{mA/cm^2}$, and −1.45 at −60 mV. The way back is $0.311/3.21 = 9.7$ percent of the way out. The Tafel form leaves it out and gives 1.61, which is 11 percent too much.
:::

::: solution exr:btv-warm-slope
$b = 2.303\,RT/(0.5F)$ is 108 mV at 0 °C and 132 mV at 60 °C. With 118 mV at 60 °C, $\alpha = 66.1/118 = 0.56$. The number 118 belongs to 25 °C.
:::

::: solution exr:btv-resistance-from-exchange
$R_\mathrm{ct} = 25.7/0.20 = 128$ ohm cm². Divided by 2.0 cm² this is 64 ohm. At 5 mV the current is $5/64 = \qty{0.078}{mA}$.
:::

::: solution exr:btv-volts-for-a-current
The ratio is $5000/2.0 = 2500$, and $\lg2500 = 3.40$. Hydrogen comes from a reduction, so $\eta = -118.3\times3.40 = \qty{-402}{mV}$. With $\alpha = 0.40$ the slope is $59.16/0.40 = 147.9$ mV, and $\eta = \qty{-503}{mV}$.
:::

::: solution exr:btv-two-numbers-from-four-points
From the first to the last point: $395 - 142 = 253$ mV for $\lg64 = 1.806$. So $b = 140$ mV and $\alpha = 59.16/140 = 0.42$. The way back from the last point is $395/140 = 2.82$ powers of ten, so $j_0 = 3.2/660 = \qty{4.9e-3}{mA/cm^2}$.

At the first point the way back is $\mathrm{e}^{-38.9\times0.142} = 0.4$ percent, small enough.

If the first reading is 2 mV too high and the last 2 mV too low, or the other way round, the slope moves by 2 mV and $\lg j_0$ by 0.03. That is 7 percent. So $j_0 = (4.9 \pm 0.4)\times10^{-3}$ mA/cm², one good digit and a half.
:::

::: solution exr:btv-way-back-five
For a reduction, out is $\mathrm{e}^{\alpha F|\eta|/RT}$ and back is $\mathrm{e}^{-(1-\alpha)F|\eta|/RT}$. The ratio back over out has the exponent $-(1-\alpha)-\alpha = -1$ times $F|\eta|/RT$. For an oxidation the two change places, and the sum is the same.

Five percent: $|\eta| = (RT/F)\ln20 = 25.7\times3.00 = \qty{77}{mV}$ at 25 °C and 86 mV at 60 °C.

In words: both crowds go over the *same* top. Where it stands does not matter for the ratio. Only the difference between the two sides counts, and that is $F\eta$.
:::

::: solution exr:btv-which-part-is-slow
*The fast one:* $1.0/10 = 0.1$ of its $j_0$, so the line holds: $0.1\times25.7 = \qty{2.6}{mV}$. *The slow one:* a thousand times its $j_0$: $3\times118.3 = \qty{355}{mV}$.

Ten times the surface makes $j_0$ ten times larger for each square centimetre that you see. At the slow electrode this saves one power of ten, 118 mV. At the fast one 2.6 mV become 0.3 mV, and you save 2.3 mV. Work on the slow part.
:::

::: solution exr:btv-where-are-the-volts
(a) $1.10 - 0.35 - 0.10 = \qty{0.65}{V}$.

(b) The slow electrode saves only $118\times\lg2 = \qty{36}{mV}$ and still takes 0.314 V. The liquid halves, to 0.050 V. The meter shows 0.74 V.

(c) The liquid gave back more, 50 mV against 36, although it had taken less. It gave back a half, the electrode a tenth. The electrode has most of its loss even at a small current.
:::

::: solution exr:btv-hill-to-curve
(a) $F\eta = \qty{19.3}{kJ/mol}$. For the oxidation: $60 - 0.30\times19.3 = \qty{54.2}{kJ/mol}$. For the reduction: $60 + 0.70\times19.3 = \qty{73.5}{kJ/mol}$. In the drawing the left side goes down by 19.3, the top by 5.8, and the right side stays.

(b) $\mathrm{e}^{5.79/2.479} = 10.3$ for the oxidation, and $\mathrm{e}^{-13.5/2.479} = 0.0043$ for the reduction. The second arrow is too short to draw.

(c) It is steeper on the side of the reduction, where $\alpha = 0.70$ stands in the exponent. At −0.1 V the size of the current is about 15 times $j_0$, and at +0.1 V only 3.1 times.

(d) "The top is close to the side where the electron has already arrived, so moving the metal hardly moves the top."
:::

::: solution exr:btv-dirty-lead
(a) Both metals have the same $\eta$, so the currents for each square centimetre stand like the exchange currents: $10^{-5.2}/10^{-12.0} = 6\times10^{6}$. Nickel must bring nine times the current of the lead, so its part of the surface is $9/(6\times10^{6}) = 1.4\times10^{-6}$, about one part in 700,000.

(b) The electrons for the hydrogen come from the whole plate and walk to the spot. The lead dissolves everywhere, and the gas comes at one place.

(c) Those that are as slow as lead or slower: mercury, and with a small loss cadmium and manganese. For the poison in mercury and cadmium nobody would add them today. The statement is only about hydrogen, and manganese and cadmium could dissolve themselves.
:::

::: solution exr:btv-heat-or-volts
*Heat:* $\ln1000 = 6.91$. From $\frac{1}{T} = \frac{1}{298} - \frac{8.314\times6.91}{90{,}000}$ we get 368 K, about 95 °C. *Voltage:* three powers of ten at 118 mV are 0.35 V.

Heat makes all reactions in the glass faster, also those that you do not want, and it moves both directions. The voltage works at the surface only and helps one direction against the other. It works only if the step moves a charge: a step such as the meeting of two H on a metal has no electron in it.
:::

::: hint exr:btv-exchange-and-concentration
For (a) set the sizes equal and take the logarithm. For (b) put the result into either of the two currents, and use $\mathrm{e}^{-\alpha\ln x} = x^{-\alpha}$.
:::

::: solution exr:btv-exchange-and-concentration
(a) $c_\text{red}\,\mathrm{e}^{(1-\alpha)f(E-E^\circ)} = c_\text{ox}\,\mathrm{e}^{-\alpha f(E-E^\circ)}$. Divide: $\mathrm{e}^{f(E-E^\circ)} = c_\text{ox}/c_\text{red}$, so $E_\mathrm{eq} = E^\circ + \frac{RT}{F}\ln\frac{c_\text{ox}}{c_\text{red}}$. This is the law of Nernst. $\alpha$ dropped out, as it must: a balance knows nothing of the hill.

(b) At $E_\mathrm{eq}$ the size of the reduction is $Fk\,c_\text{ox}(c_\text{ox}/c_\text{red})^{-\alpha} = Fk\,c_\text{ox}^{1-\alpha}c_\text{red}^{\alpha}$. The oxidation gives the same.

(c) $E_\mathrm{eq}$ falls by 59 mV. $j_0$ falls by a factor of $10^{0.5} = 3.2$, not by ten, because the balance has moved and gives the reduction some help.

(d) Measure $j_0$ close to rest at several $c_\text{ox}$ with a fixed $c_\text{red}$. The slope of $\lg j_0$ against $\lg c_\text{ox}$ is $1-\alpha$.
:::

::: hint exr:btv-rectifier
In (b), $\mathrm{e}^x$ for a small $x$ is $1 + x + x^2/2$. The parts with $x$ cancel in the mean. What about the squares?
:::

::: solution exr:btv-rectifier
(a) At +100 mV: $\mathrm{e}^{2.72} - \mathrm{e}^{-1.17} = 15.25 - 0.31 = 14.9$. At −100 mV: $\mathrm{e}^{-2.72} - \mathrm{e}^{1.17} = 0.066 - 3.21 = -3.15$. The factor is 4.7.

(b) At +10 mV: 0.423, at −10 mV: −0.362. The mean is +0.031, so about 3 percent of $j_0$ flows as an oxidation. The electrode lets one direction pass more easily, like a valve.

(c) With $\alpha = 0.50$ the curve is the same on both sides, and the mean is zero.

(d) Four times: 0.125 for 20 mV. The mean comes from the squares: $\frac{1}{2}(F\eta/RT)^2\left[(1-\alpha)^2 - \alpha^2\right] = \frac{1}{2}(0.389)^2\times0.40 = 0.030$ for 10 mV. People call this Faraday rectification.
:::

::: hint exr:btv-forty-millivolts
The second step needs an H on the metal. How many are there when the first step is in balance, and what happens when the places are full?
:::

::: solution exr:btv-forty-millivolts
(a) $59.16/40 = 1.48$ and $59.16/119 = 0.50$.

(b) Both rows with 118 mV. Also the row with 30 mV, if the reading is good to a few millivolts.

(c) The second step (@eq:btv-heyrovsky) is slow all the time. At a small push few places are taken, and their number grows by ten for each 59 mV: the slope is 39 mV. When nearly all places are taken, their number cannot grow, and only the hill of the slow step reacts to the push: 118 mV. Between 80 and 200 mV the metal fills with H.

(d) Two stories give 119 mV. Ask him to measure how much H is on the metal, or how the current depends on it. On lead it should be little if the first step is slow, and much if the second step is slow and the places are full. Looking for a bend at a smaller push helps, too, if the current is still large enough to see there.
:::

::: hint exr:btv-hidden-resistance
For (c): the steps from 0.10 to 1.0 and from 1.0 to 10 are both one power of ten. Without a resistance they would be equal.
:::

::: solution exr:btv-hidden-resistance
(a) $(770-553)/\lg3 = 455$ mV, and $1-\alpha = 59.16/455 = 0.13$. This is nonsense for one electron, and it warns you.

(b) The right end. Against $\lg j$ the points bend up there. Against $j$ the same points become *straighter* at the right, because the resistance takes over.

(c) The first step is $126 = b + 0.90R$, the second $190 = b + 9.0R$, with $R$ in ohm cm² and the currents in mA/cm². The difference is $64 = 8.1R$. So $R = 7.9$ ohm cm² and $b = \qty{119}{mV}$.

(d) Corrected: 236, 293, 355, 411, 474 and 533 mV. The last two are now 59 mV apart for $\lg3$, a slope of 124 mV, close to the 119. $1-\alpha = 0.50$. From 355 mV at 1.0 mA/cm²: $355/118.9 = 2.99$, so $j_0 = \qty{1.0e-3}{mA/cm^2}$.

(e) The numbers do not say. Move the electrode that measures the voltage closer to the surface, or put more salt into the liquid. If $R$ falls, it belonged to the liquid.
:::
