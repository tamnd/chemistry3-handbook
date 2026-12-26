---
title: Solutions
---

## Check yourself

::: answer chk:keq-three-letters
*(a)* The left half has any letter. The right half has the same one in one of three cases. So about 100 cards have two equal letters. (Exactly it is 199 of 599, and this gives 99.7.)

*(b)* AB has two of the nine corners, and this is 67 cards of 300.

*(c)* AA, BB and AB stand like 1 to 1 to 2, so the constant is still 4. The third letter takes cards away from all three alike.
:::

::: answer chk:keq-which-side
In the cold the lower floor wins, and in the heat the closer steps. *(1)* X has the lower floor and Y the closer steps: X in the cold, Y in the heat. *(2)* Y has both. It is the favourite at each temperature. *(3)* Y has the lower floor and X the closer steps: Y in the cold, X in the heat.
:::

::: answer chk:keq-other-isotopes
Chlorine is nearest, with 3.9999. Nitrogen has 3.996 and hydrogen 3.26. What counts is the *ratio* of the two masses. It is 2 for hydrogen, 1.07 for nitrogen and 1.06 for chlorine. The bond of chlorine is also softer than that of nitrogen, so its floors lie closer together.
:::

::: answer chk:keq-largest-factor
His $K$ is 1.5 times too large. First the floor: it stands in an exponent, and 2.3 kJ/mol are enough for this fault. Then the turning of $\ce{H2}$: did he forget the weights, or the 2? A forgotten 2 would give a factor of 2, and this is too much. Last come the masses. They are known to many digits, and here only the arithmetic can fail.
:::

::: answer chk:keq-low-pressure
*(a)* It goes up. *(b)* $K$ stays. It depends on the temperature only. *(c)* The share goes from 0.028 to 0.27. So in the second picture about every fourth molecule has to be split.
:::

## First steps

::: solution exr:keq-unequal-heaps
*(a)* The first half has 5 partners. Then two pairs are left to make from four halves, in 3 ways. So there are 15 ways.

*(b)* The two D are one pair, and the four H make pairs in 3 ways: 3 of 15.

*(c)* In the other 12 ways there are two cards HD. The mean is $24/15 = 1.6$.

*(d)* There are 120 halves H and 80 halves D. HD: $120\times80/199 = 48.2$. HH: $(120 - 48.2)/2 = 35.9$. DD: 15.9. The constant is $48.24^2/(35.88\times15.88) = 4.08$. It is 4 again, up to the small heap. The shares depend on what you put in, and the constant does not. That is what makes it useful.
:::

::: solution exr:keq-chlorine
*(a)* 35 with 35: $\tfrac34\times\tfrac34 = \tfrac{9}{16}$. 35 with 37, both ways: $2\times\tfrac34\times\tfrac14 = \tfrac{6}{16}$. 37 with 37: $\tfrac{1}{16}$. The shares are 56, 38 and 6 %. The three bars stand like 9 to 6 to 1.

*(b)* $6^2/(9\times1) = 4$.

*(c)* 35 and 37 differ by 6 %, and 1 and 2 by a factor of two. So the floors of chlorine nearly cancel. Its steps of turning are also so small that the sums are long, and the short formula is true.
:::

::: solution exr:keq-heavy-nitrogen
*(a)* $29.0032^2/(28.0062\times30.0002) = 1.001183$, and this to the power 3/2 is 1.00177.

*(b)* The floor gives $\mathrm{e}^{-4.10/(8.314\times300)} = 0.99836$. So $K = 1.00177\times3.99528\times0.99836 = 3.996$.

*(c)* $\mathrm{e}^{-4.10/(8.314\times77.4)} = 0.99365$, and $K = 3.977$.

*(d)* By 0.004. This is about 180 times less than for HD.
:::

::: solution exr:keq-one-kilojoule
*(a)* $\mathrm{e}^{1000/(8.314T)}$ is 1.50, 1.13 and 1.06.

*(b)* $RT\ln1.1$ is 236 J/mol at 298 K and 792 J/mol at 1000 K.

*(c)* 0.06 %. This is why constants at room temperature are hard to compute when strong bonds break.
:::

## Two ideas at once

::: solution exr:keq-hd-fifty
*(a)* HD: 1, 0.2295, 0.0022, sum 1.2317. $\ce{H2}$: 0.2500, 0.0740, sum 0.3240. $\ce{D2}$: 0.6667, 0.1789, 0.0191, sum 0.8647. Three terms are enough.

*(b)* Mass 1.193, turning $1.2317^2/(0.3240\times0.8647) = 5.41$, floor $\mathrm{e}^{-655/(8.314\times50)} = 0.207$. So $K = 1.34$.

*(c)* $\sqrt{1.34} = 1.158$ and $x = 1.158/3.158 = 0.367$.

*(d)* The turning gives $1/(\tfrac14\times\tfrac69) = 6$, and the floor $3.8\times10^{-4}$. So $K = 0.0027$, and 2.5 % of the molecules are HD. At 0 K $K$ is 0. Only the lower floor is filled. This holds for a gas that has all the time in the world, and at 10 K no real gas has it.
:::

::: solution exr:keq-iodine-thin
*(a)* $x = \sqrt{K/(K + 4p)}$ gives 0.088 at 0.1 bar and 0.27 at 0.01 bar.

*(b)* $x^2 = \tfrac14$ means $K + 4p = 4K$, so $p = \tfrac34K = 2.3\times10^{-3}$ bar.

*(c)* For $x = \tfrac12$ there is half a mole of molecules and one mole of atoms. So $p(\ce{I2}) = p/3 = 7.8\times10^{-4}$ bar and $p(\ce{I}) = 1.55\times10^{-3}$ bar. $K = (1.55\times10^{-3})^2/(7.8\times10^{-4}) = 3.1\times10^{-3}$. It fits.

*(d)* Nothing. The pressures of $\ce{I}$ and $\ce{I2}$ stay as they were. In @eq:keq-share-split $p$ is the pressure of the iodine and not of the whole gas.
:::

::: solution exr:keq-heat-of-splitting
*(a)* Atoms: $\tfrac32RT$. Molecules: $\tfrac32RT + RT + U_\mathrm{vib}$ with $U_\mathrm{vib} = R\theta_\mathrm{v}/(\mathrm{e}^{\theta_\mathrm{v}/T} - 1)$.

*(b)* $2(\tfrac32RT + RT) - (\tfrac52RT + U_\mathrm{vib} + RT) = \tfrac32RT - U_\mathrm{vib}$. At 1273 K $RT$ is 10.58 kJ/mol and $U_\mathrm{vib} = 9.36$ kJ/mol. So $\Delta H^\circ = 148.8 + 15.9 - 9.4 = 155.3$ kJ/mol.

*(c)* $\ln(0.499/0.0480) = 2.341$ and $1/1173.15 - 1/1373.15 = 1.2415\times10^{-4}$ K⁻¹. This gives 156.8 kJ/mol.

*(d)* They differ by 1.5 kJ/mol. The ratio of the constants would have to be wrong by $1.5\times10^3\times1.24\times10^{-4}/8.314 = 0.022$. Two percent is less than one can ask of a vessel at 1100 °C.
:::

::: solution exr:keq-para-as-reaction
*(a)* The lowest level of ortho is $J = 1$: $\Delta E_0 = 2R\theta_\mathrm{r} = 1419$ J/mol.

*(b)* Mass, room and shaking. Only the turning is different.

*(c)* From its own floor ortho has $9(1 + \tfrac{7}{3}\mathrm{e}^{-10\theta_\mathrm{r}/T} + \ldots)$, which is 9.000, and para has $1 + 5\,\mathrm{e}^{-6\theta_\mathrm{r}/T} = 1.0067$. The floor gives $\mathrm{e}^{-2.2066} = 0.1101$. So $K = 0.984$, and the share of para is $1/1.984 = 50.4$ %, as in Chapter 6.

*(d)* 3. Each second level belongs to ortho, and it has three states of the spins. It is a number, and the price has gone.
:::

::: solution exr:keq-is-it-a-test
*(a)* $\Delta H^\circ = 53.00 - 62.42 = -9.42$ kJ/mol. $\Delta S^\circ = 413.180 - 391.367 = 21.813$ J/(K mol). $\Delta G^\circ = -9.42 - 6.50 = -15.92$ kJ/mol, and $K = \mathrm{e}^{6.42} = 616$.

*(b)* Within 0.2 %.

*(c)* Where do the entropies come from? For these three small gases they were computed from the ladders with the same sums. And we took the floor from the heats of the same table. So the two numbers are the *same* number, and the agreement tests only our arithmetic.

*(d)* The bulbs of 1899, and still better the quartz of 1910, because there the floor came from light, too.
:::

::: solution exr:keq-hot-nitrogen
*(a)* The room is $kT/p^\circ = 4.142\times10^{-25}$ m³. Atom: $\Lambda = 8.517$ pm, and $4\times6.705\times10^8 = 2.68\times10^9$. Molecule: $\Lambda = 6.022$ pm, and $1.896\times10^9\times524\times1.49 = 1.48\times10^{12}$.

*(b)* Ratio $4.86\times10^6$, floor $\mathrm{e}^{-37.75} = 4.0\times10^{-17}$, so $K = 2.0\times10^{-10}$.

*(c)* For a small share $x = \sqrt{K/(4p)} = 7.8\times10^{-6}$. Eight molecules of a million.

*(d)* By nearly $3\times10^8$. The floor did it: $37.75$ in the exponent has become 18.9, and this by itself gives $1.6\times10^8$. The ratio of the states has not even doubled.
:::

::: solution exr:keq-stiff-and-loose
*(a)* X: 0, 200, 400, 600, 800 cm⁻¹. Y begins at 2.0 kJ/mol, or 167 cm⁻¹, and has a level each 50 cm⁻¹ from there on.

*(b)* The steps are 287.8 and 71.9 K. At 100 K $q_\mathrm{X} = 1.060$ and $q_\mathrm{Y} = 1.950$. The floor gives 0.0902, the ratio is 0.166, and the share is 14 %. At 300 K the sums are 1.621 and 4.690, the floor gives 0.449, the ratio is 1.30, and the share is 56 %.

*(c)* The sums go as $T$ divided by the step. So their ratio goes to 4, and the share goes to 80 %.

*(d)* 14 dots of 100, and 56 dots of 100. The dots of the two colours are mixed. They are one gas.
:::

## An evening each

::: hint exr:keq-four
$1/\Lambda^3$ goes as $M^{3/2}$. The moment of inertia is $\mu r^2$, and $\theta_\mathrm{v}$ goes as $\sqrt{k_\mathrm{f}/\mu}$.
:::

::: answer exr:keq-four
*(a)* Flying: $M^{3/2}$. Turning: $T/(s\,\theta_\mathrm{r})$ goes as $\mu/s$. Shaking: $T/\theta_\mathrm{v}$ goes as $\mu^{1/2}$.

*(b)* $M^{3/2}\mu^{3/2}/s = (M\mu)^{3/2}/s = (m_\mathrm{A}m_\mathrm{B})^{3/2}/s$.

*(c)* Above the line $(m_\mathrm{A}m_\mathrm{B})^3$, and below it $m_\mathrm{A}^3m_\mathrm{B}^3/(2\times2)$. All masses cancel, and 4 is left.

*(d)* The floor. $\Delta E_0$ is a fixed number of J/mol, and $RT$ grows without end. So the factor goes to 1.

*(e)* The masses of the *atoms* came out one by one, $m_\mathrm{A}^{3/2}$ for each atom A, wherever it sits. Such a factor belongs to the atom and not to the molecule. Both sides of the reaction have the same atoms.
:::

::: hint exr:keq-three-hydrogens
For ammonia put three letters in a row. HHD, HDH and DHH are the same molecule.
:::

::: answer exr:keq-three-hydrogens
*(a)* $\ce{H2O}$ and $\ce{D2O}$ have the symmetry number 2, and HDO has 1. So $K = 2\times2 = 4$. The cards say the same, because the oxygen stays where it is.

*(b)* Of eight rows one is HHH, three are HHD, three are HDD, and one is DDD. So $K = 3\times3/(1\times1) = 9$. With symmetry numbers: 3 for $\ce{NH3}$ and $\ce{ND3}$, and 1 for the two others.

*(c)* Of nine corners AB has two, AC two, AA one and BC two. So $K = 1\times2/(2\times2) = \tfrac12$.

*(d)* Better: "A symmetric molecule can be put together in fewer ways, so in the hot limit there are fewer of them." Nobody dislikes anything.
:::

::: hint exr:keq-floor-from-bulbs
$\Delta E_0 = -RT\ln(K/\text{ratio})$.
:::

::: answer exr:keq-floor-from-bulbs
*(a)* −7.77, −8.02, −8.14, −8.07, −7.99, −7.98 and −7.54 kJ/mol.

*(b)* They should all be the same. Five of the seven lie between −7.98 and −8.14. The two ends lie higher, and no single floor can repair both.

*(c)* The mean of the five is −8.04 kJ/mol. With all seven it is −7.93. So $-8.0\pm0.2$ kJ/mol is honest. The table has $-8.15$ with an error of about 0.2. The two agree.

*(d)* The way of (a). It uses the masses and all the ladders, and it needs one temperature. A slope must find the heat *and* the states from the same points, and it takes all errors of the ends. But a slope that agrees with (a) is a good sign.
:::

::: hint exr:keq-left-of-the-atoms
Now keep $r^2$ in the turning and $1/\sqrt{k_\mathrm{f}}$ in the shaking.
:::

::: answer exr:keq-left-of-the-atoms
*(a)* Each $q$ goes as $(m_\mathrm{A}m_\mathrm{B})^{3/2}\,r^2/(s\sqrt{k_\mathrm{f}})$. The masses cancel as before. What is left is @eq:keq-left.

*(b)* $4\times1.717\times1.002 = 6.9$.

*(c)* The lengths. The square of 160.9 is larger than $74.1\times266.6$ by the factor 1.31. The springs give 1.00, by chance.

*(d)* The floor gives 4.06. And at 700 K $\ce{HI}$ and $\ce{H2}$ hardly shake yet: their sums are 1.01 and 1.00, while the hot formula would give much smaller numbers for them, 0.22 and 0.12. For two HI, one $\ce{H2}$ and one $\ce{I2}$ together this makes a factor of 2.

*(e)* No. At 20,000 K nearly all molecules have fallen apart, and the short formulas for springs fail long before. It is a number for thinking.
:::

::: hint exr:keq-sodium-star
Atom and ion have nearly the same mass, so their flying cancels. What stays is one electron in its room.
:::

::: answer exr:keq-sodium-star
*(a)* The flying of the atom and of the ion cancel. The spins give $2\times1/2 = 1$. So $K = \frac{kT}{p^\circ\Lambda_\mathrm{e}^3}\,\mathrm{e}^{-I/(kT)}$, with the thermal wavelength of the electron and the price $I$.

*(b)* 5000 K: $\Lambda_\mathrm{e} = 1.054$ nm, 589 states of flight, factor $6.6\times10^{-6}$, $K = 3.9\times10^{-3}$. 6000 K: 0.962 nm, 930 states, $4.8\times10^{-5}$, $K = 0.045$.

*(c)* The ions stand to the atoms like $K$ to $10^{-5}$: 390 at 5000 K and 4500 at 6000 K.

*(d)* The number. In the thin gas each electron has 930 states at 1 bar, and $10^5$ times as many at $10^{-5}$ bar. This is $9\times10^7$ against a price of 21,000.
:::

::: hint exr:keq-frozen-gas
Turn @eq:keq-share-hd around: $K = \left(\frac{2x}{1-x}\right)^2$.
:::

::: answer exr:keq-frozen-gas
*(a)* $K = (0.918/0.541)^2 = 2.88$. This is the constant at about 195 K.

*(b)* 45.4 % gives $K = 2.77$ and 174 K. 46.4 % gives 3.00 and 222 K. So it is some 25 K up or down.

*(c)* 49.8 % is reached above 1000 K (49.7 %) and below 2000 K (49.95 %). But with an error of 0.5 % the flask could have rested anywhere above some 700 K. You can only say: it was hot.

*(d)* The gas had time to reach equilibrium in the place that you ask about. It was cooled so fast that nothing changed on the way. And nothing was added or lost later.

*(e)* From about 50 to 400 K. Below, no real gas keeps up, and above, the curve is too flat. For hotter places you need another pair or better instruments.
:::
