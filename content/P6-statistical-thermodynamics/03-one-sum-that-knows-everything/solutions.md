---
title: Solutions
---

## Check yourself

::: answer chk:prt-count-the-doors
The ladder with the step of three $kT$ has one open door and little more: 1.05. The endless ladder with a step of one $kT$ has 1.58. The one with three states on its first step has $1 + 3\times0.368 = 2.10$. The ladder with the short steps has many open doors: 5.5. The three states bring more than a whole endless ladder, because they all lie on the first step.
:::

::: answer chk:prt-hot-limit
The lowest curve belongs to two states and ends at half a step. The middle one belongs to three states. In the heat all three are equally full, so the mean goes to $(0+1+2)/3 = 1$ step. The highest one is the endless ladder. It has no end and climbs with $kT$. In the cold all three curves are the same.
:::

::: answer chk:prt-which-gap
The top is at 0.417 of the gap. One sample has it at 10 K, so its gap is 24 K. The other has it at 40 K, so its gap is 96 K. The hump at the higher temperature has the larger gap. Both humps are equally high, because the height does not depend on the gap.
:::

::: answer chk:prt-entropy-of-three
In the great heat all three states are equally full. The entropy of a mole goes to $R\ln3 = 9.13$ J/(K mol). In the great cold only the lowest state is left, so it goes to zero. If the two upper states come down to the lowest one, there are three equal states at each temperature. Then the entropy is $R\ln3$ at both ends, and no heater notices it.
:::

::: answer chk:prt-heat-or-work
*(a)* The levels come down by the factor $1/1.1^2 = 0.826$. Each molecule stays on its level, so the shares stay. The temperature falls by the same factor, from 300 K to 248 K for example. This is work, and the box gave it away. *(b)* Now the levels stay, and the shares move up until they fit the old temperature. This is heat, and it comes from the store.
:::

## First steps

::: solution exr:prt-three-states
*(a)* Between 1 and 3. The lowest state is always open, and there are three in all.

*(b)* The factors are $\mathrm{e}^{-0.401} = 0.670$ and $\mathrm{e}^{-1.002} = 0.367$. So $q = 1 + 0.670 + 0.367 = 2.037$. The shares are 49.1, 32.9 and 18.0 %.

*(c)* $0.329\times1000 + 0.180\times2500 = 779$ J/mol.

*(d)* The lowest share only falls, and the highest one only grows. The middle one grows at first, because molecules come from below. In the endless heat all three are one third, 33.3 %. At 1000 K it is above this already. So it has a top somewhere and comes down a little.
:::

::: solution exr:prt-limits
*(a)* The curve that starts at 3 and does not move belongs to the three states with one energy. The one that goes from 1 to 2 has two states. The one that goes from 1 to 6 has one state below and five above. The one that climbs without an end is the ladder.

*(b)* Three curves start at 1: in the cold one door is open. The fourth starts at 3, because there the lowest *level* has three states.

*(c)* The three molecules with a last state end at the number of their states: 2, 3 and 6. The ladder has no last state.
:::

::: solution exr:prt-gap-from-hump
*(a)* $12/0.417 = 28.8$ K, and $28.8\times8.314 = 239$ J/mol.

*(b)* Only half of the molecules can take part. In a salt half of the metal ions might sit at places where they have two states with this gap, and the other half not. A lower hump at the same place speaks for fewer molecules, and not for another gap.

*(c)* It has three states. The list in the text has 1.02 $R$ for one state below and three above. (The top is then at another $kT$, so 0.417 may not be used.)
:::

::: solution exr:prt-co-doors
*(a)* $J = 9$ lies at $90\times2.77 = 249$ K and $J = 10$ at $110\times2.77 = 305$ K. So the levels from 0 to 9 lie below $kT$.

*(b)* $1 + 3 + 5 + \cdots + 19 = 100$ states.

*(c)* We counted each state below $kT$ in full, and that is too much. We left out each state above it, and that is too little. The two errors nearly cancel. The estimate is 8 % too small.

*(d)* $\mathrm{e}^{-3084/300} = 3\times10^{-5}$. So the second door is shut, and one state is open.
:::

## Two ideas at once

::: solution exr:prt-ladder-energy
*(a)* $\ln q = -\ln(1-\mathrm{e}^{-x})$. Its derivative with $x$ is $-\mathrm{e}^{-x}/(1-\mathrm{e}^{-x}) = -1/(\mathrm{e}^x-1)$. When $T$ changes, $x$ changes by $-x/T$ for each kelvin. So $\partial\ln q/\partial T = \frac{x}{T}\,\frac{1}{\mathrm{e}^x-1}$. Multiply by $kT^2$ and use $kTx = \varepsilon$. The result is $\varepsilon/(\mathrm{e}^x-1)$.

*(b)* $\mathrm{e}^x - 1 \approx x(1+\tfrac12x)$, so the energy is about $\frac{\varepsilon}{x}\,\frac{1}{1+x/2} \approx kT\,(1-\tfrac12x) = kT - \tfrac12\varepsilon$.

*(c)* The exact energy is $1/(\mathrm{e}^{0.1}-1) = 9.508$ steps. The short form gives $10 - 0.5 = 9.5$ steps.

*(d)* The slope of $kT - \tfrac12\varepsilon$ is $k$ for each molecule, so $C_V = R$ for a mole. The size of the step has gone. In the heat all ladders with equal steps take the same heat for one more kelvin.
:::

::: solution exr:prt-minus-p-ln-p
*(a)* $q = 1 + \tfrac12 + \tfrac12 = 2$. The shares are $\tfrac12$, $\tfrac14$ and $\tfrac14$.

*(b)* $k\left(\tfrac12\ln2 + \tfrac14\ln4 + \tfrac14\ln4\right) = \tfrac32\,k\ln2 = 1.04\,k$.

*(c)* The factor is one half, so $\varepsilon/(kT) = \ln2$. Half of the molecules are up, so $U/T = \tfrac12k\ln2$. With $k\ln q = k\ln2$ the sum is $\tfrac32\,k\ln2$ again.

*(d)* He gets $k\ln2$. He counted levels and not states. A molecule on the upper level still has two states to choose from. Half of the molecules have this choice, and it is worth $\tfrac12k\ln2$.
:::

::: solution exr:prt-oxygen-room
*(a)* $7.016\times4.184 = 29.35$ J/(K mol), and this is $3.5306\,R$. The rest is $0.0306\,R$.

*(b)* $x = 2239/298.15 = 7.51$, and the ladder gives $0.0309\,R$. The two differ by $0.0003\,R$, and the last digit of the table is worth $0.0005\,R$. They agree fully.

*(c)* Not before you know where the value comes from. If it was computed from the spectrum with the same formula, then we compare the formula with itself, and it must agree. You would have to look up how the tables were made, and find a measurement with a heater. In @lab:prt-oxygen-starts-to-shake we know that a heater was used, so that one is a test. We did not look up the origin of the value in the table.
:::

::: solution exr:prt-two-shapes
*(a)* The factor is $\mathrm{e}^{-3000/(8.314\times300)} = 0.300$. So $q = 1 + 2\times0.300 = 1.601$, and the share is $0.601/1.601 = 37.5$ %.

*(b)* When $2\,\mathrm{e}^{-\varepsilon/(kT)} = 1$. This gives $T = 3000/(8.314\ln2) = 521$ K.

*(c)* $U = 0.375\times3000 = 1126$ J/mol. $S = 1126/300 + 8.314\ln1.601 = 3.75 + 3.91 = 7.66$ J/(K mol).

*(d)* At 300 K it is $3000 - 300\times8.314\ln2 = 1271$ J/mol, so the bent shape is higher and holds fewer molecules. At 521 K it is zero, and both shapes hold half.
:::

::: solution exr:prt-box-one
*(a)* The force is the energy that the level gains for each metre: $-\mathrm{d}\varepsilon/\mathrm{d}L = 2h^2/(8mL^3) = 2\varepsilon/L$.

*(b)* The mass is $6.646\times10^{-27}$ kg. So $\varepsilon = 8.26\times10^{-24}$ J, and $\varepsilon/k = 0.60$ K. The force is $1.65\times10^{-14}$ N.

*(c)* The speed is $\sqrt{2\varepsilon/m} = 49.8$ m/s. The ball needs $2L/v$ for the way there and back, so it hits this wall $2.5\times10^{10}$ times in a second. Each hit gives $2mv$. The mean push is $2mv\times v/(2L) = mv^2/L = 2\varepsilon/L$, as in (a).

*(d)* The atom in its lowest state does not fly to and fro as a ball does. But the wall pushes the level up when it comes in, and this costs work. Work divided by a way is a force. The hits are one picture of it, and the level is another.
:::

::: solution exr:prt-balance
*(a)* $TS$ is higher at every temperature above zero. So $A$ is never positive. For example at 300 K $U$ is 401, $TS$ is 1680 and $A$ is $-1279$ J/mol.

*(b)* $U - TS$ shows the two that pull against each other: a low energy and many ways. $-RT\ln q$ hides them in one number, but it needs only one step. So think with the first and compute with the second.

*(c)* The slope is $-S$. In the great cold it is zero. In the great heat it is $-R\ln2$, so $A$ falls by 5.76 J for each kelvin.

*(d)* From the $T$ in $TS$. The entropy is nearly at its end, $R\ln2$, and it does not grow any more. But each packet of heat now costs the store fewer ways, so the same entropy counts for more energy.
:::

::: solution exr:prt-cold-thermometer
*(a)* At $0.417\times2.4 = 1.0$ K.

*(b)* At 0.62 K $x = 3.87$ and at 1.77 K $x = 1.36$. Both give $0.30\,R$. Warm the crystal by a little. If the heat capacity grows, you are on the cold side.

*(c)* The cold side. There the heat capacity changes fast with the temperature, so an error in it makes only a small error in $T$.

*(d)* The curve is flat there. A small change of the temperature does not change the heat capacity at all.
:::

## An evening each

::: hint exr:prt-spread
The derivative of $\mathrm{e}^{-\varepsilon_i/(kT)}$ with $T$ brings down $\varepsilon_i/(kT^2)$. The sum in the numerator changes, and the sum below the line changes too.
:::

::: answer exr:prt-spread
*(a)* $\langle\varepsilon\rangle = \frac{\sum\varepsilon_i\,\mathrm{e}^{-\varepsilon_i/(kT)}}{\sum\mathrm{e}^{-\varepsilon_i/(kT)}}$. The numerator gives $\langle\varepsilon^2\rangle/(kT^2)$. The denominator gives $-\langle\varepsilon\rangle\times\langle\varepsilon\rangle/(kT^2)$. Together this is $\sigma^2/(kT^2)$.

*(b)* $\langle\varepsilon\rangle = p\,\varepsilon$ and $\langle\varepsilon^2\rangle = p\,\varepsilon^2$. So $\sigma^2 = p(1-p)\,\varepsilon^2$.

*(c)* $p = 0.4011$ and $\varepsilon/(kT) = 0.4009$. In $k$ the heat capacity is $0.4009^2\times0.4011\times0.5989 = 0.0386$.

*(d)* In the cold all molecules are below, and nothing is spread. In the heat the spread is as large as it can be, $\varepsilon/2$, but it is divided by a large $T^2$. Between the two there is a top. A sample takes heat when its molecules have different energies. Chapter 12 uses this for a whole sample.
:::

::: hint exr:prt-two-humps
Each top gives one gap. Look at 2.5 K and at 25 K. For (c) you need the entropy of two states at one temperature, from $U/T + R\ln q$.
:::

::: answer exr:prt-two-humps
*(a)* The tops are near 2.5 K and 25 K. The gaps are $2.5/0.417 = 6$ K and 60 K.

*(b)* At 25 K the first hump has not gone yet. It still gives $0.014\,R$. At 2.5 K the second one gives nothing at all, so the first top has the right height.

*(c)* He misses the entropy that the first kind already has at 5 K. With $x = 6/5 = 1.2$ it is $\frac{1.2}{\mathrm{e}^{1.2}+1} + \ln(1+\mathrm{e}^{-1.2}) = 0.278 + 0.263 = 0.541$ in $R$. This is 78 % of $R\ln2$. So he sees only a fifth of the first hump and might not even notice that it is there.

*(d)* One hump, twice as high: $0.88\,R$ for the two moles.
:::

::: hint exr:prt-gap-and-pressure
1 bar is $10^5$ Pa, and 1 cm³ is $10^{-6}$ m³. So 1 bar times 1 cm³ is 0.1 J.
:::

::: answer exr:prt-gap-and-pressure
*(a)* $\mathrm{e}^{-(\Delta E_0 + p\,\Delta V)/(RT)}$.

*(b)* The logarithm is $-(\Delta E_0 + p\,\Delta V)/(RT)$, and its slope with $p$ is $-\Delta V/(RT)$. It is the rule of P3 for each balance: the slope of $G$ with the pressure is the volume (@eq:gib-slopes). Here it came out of levels that move.

*(c)* 1000 bar times 5 cm³/mol is 500 J/mol, so the gap becomes 3.5 kJ/mol. The factor goes from 0.300 to 0.246, and the share goes from 23.1 to 19.7 %.

*(d)* It pushes towards the state that needs less room.
:::

::: hint exr:prt-hidden-hump
Take the third root. Then use that the top is at 0.417 of the gap.
:::

::: answer exr:prt-hidden-hump
*(a)* $(3.65/1944)^{1/3} = 0.123$.

*(b)* Up to $0.123\times150 = 18.5$ K.

*(c)* $18.5/0.417 = 44$ K, or 0.37 kJ/mol. This is small for a molecule. A bond has thousands of kelvins, and its hump would lie at a temperature where the crystal has long melted. So humps of two states are found in the cold and with small gaps.

*(d)* $1944\times(2/150)^3 = 0.0046$ J/(K mol). The hump is about 800 times as high, so nothing hides it.
:::

::: hint exr:prt-wrong-row
For two states $q - 1$ is a Boltzmann factor. What is its logarithm?
:::

::: answer exr:prt-wrong-row
*(a)* $T\ln(q-1)$ must be the same for all, for it is the gap in kelvin with a minus.

*(b)* The six values are $-200$, $-200$, $-152$, $-200$, $-200$ and $-200$ K. The row of 150 K is wrong. The gap is 200 K, so the number is $1 + \mathrm{e}^{-200/150} = 1.2636$, and two digits were exchanged.

*(c)* From 100 to 150 K he finds $8.314\times125^2\times\frac{\ln1.3636 - \ln1.1353}{50} = 476$ J/mol. From 150 to 200 K he finds 16 J/mol. The energy would fall in the heat, and it never does. A slope makes a small error in a table large, so test the table first.

*(d)* $T\ln(q-1)$ would no longer be the same for all. It would stay at $-200$ K in the cold and climb in the heat, when the third door opens.
:::
