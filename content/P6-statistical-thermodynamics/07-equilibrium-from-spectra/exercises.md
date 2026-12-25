---
title: Problems
---

Use $R = 8.314$ J/(mol K). The constants of nature are in the front of the volume. Floors count from the separate atoms, and $\Delta E_0$ is always the heat at 0 K. All gases in these problems exist on paper only.

## First steps

::: exercise exr:keq-unequal-heaps {level=1 kind=computation}
**Count it first.** Two cards HH and one card DD are cut. You have four halves with H and two with D.

*(a)* In how many ways can you glue six halves in pairs?

*(b)* In how many of them do the two D find each other?

*(c)* How many cards HD are there in the mean?

*(d)* Now take 60 cards HH and 40 cards DD. How many cards of each kind do you expect, and what is the constant? Does it matter that the heaps are unequal?
:::

::: exercise exr:keq-chlorine {level=1 kind=context views=true}
Of 100 chlorine atoms 76 have the mass 35 and 24 have the mass 37 [@nistisotopes2015]. Chlorine gas is $\ce{Cl2}$. A mass spectrometer sorts its molecules by their mass (@fig:keq-chlorine).

*(a)* Call it three of four and one of four. Draw a square with a left and a right atom, and find the shares of the masses 70, 72 and 74.

*(b)* Compute the constant of $\ce{^35Cl2 + ^37Cl2 <=> 2 ^35Cl^37Cl}$ from your shares.

*(c)* The sums give 3.9999 at 300 K. Why is it so near to the cards, and why is HD not?
:::

::: figure fig:keq-chlorine {fig=p6-07-problem-chlorine-isotopes width=1}
Three kinds of chlorine molecules, and an empty drawing for the shares of the three masses.
:::

::: exercise exr:keq-heavy-nitrogen {level=1 kind=computation}
$\ce{^14N2 + ^15N2 <=> 2 ^14N^15N}$. The masses of the atoms are 14.0031 and 15.0001 [@nistisotopes2015].

*(a)* Compute the factor of the masses with six digits.

*(b)* The turning gives 3.99528, and the floor of the products lies 4.10 J/mol higher. What is $K$ at 300 K?

*(c)* And at 77.4 K? The turning stays the same.

*(d)* HD misses the 4 by 0.74 at room temperature. By how much does nitrogen miss it?
:::

::: exercise exr:keq-one-kilojoule {level=1 kind=computation}
Somebody computes a constant, and the floor is wrong by 1.0 kJ/mol.

*(a)* By which factor is $K$ wrong at 298 K, at 1000 K and at 2000 K?

*(b)* How well must you know the floor to get $K$ within 10 % at 298 K? And at 1000 K?

*(c)* A bond of 400 kJ/mol breaks. Which part of it is your answer to (b) at 298 K?
:::

## Two ideas at once

::: exercise exr:keq-hd-fifty {level=2 kind=computation}
HD at 50 K. Use the numbers of @lab:keq-hd-on-one-card.

*(a)* Compute the terms of the three sums. How many do you need?

*(b)* What is $K$?

*(c)* Which share of the molecules is $\ce{HD}$, when there are as many atoms H as D?

*(d)* At 10 K only $J = 0$ is left in all three sums. What is $K$ now? What happens at 0 K?
:::

::: exercise exr:keq-iodine-thin {level=2 kind=computation}
Iodine at 1000 K has $K = 3.10\times10^{-3}$.

*(a)* Which share of the molecules is split at 0.1 bar, and which at 0.01 bar?

*(b)* At which pressure is just one half split?

*(c)* What are the pressures of $\ce{I}$ and $\ce{I2}$ in the case of (b)? Put them into $K$.

*(d)* You add argon and keep the volume. What happens to the share?
:::

::: exercise exr:keq-heat-of-splitting {level=2 kind=computation}
The heat of $\ce{I2 <=> 2 I}$ at a high temperature. At 0 K it is 148.82 kJ/mol.

*(a)* Use @eq:keq-vant-hoff. How much energy above its floor does a mole of atoms have at $T$, and a mole of molecules? Take the turning as warm, and $\theta_\mathrm{v} = 307$ K.

*(b)* Show that $\Delta H^\circ = \Delta E_0 + \tfrac32RT - U_\mathrm{vib}$. Compute it for 1273 K.

*(c)* Take the measured constants at 900 and 1100 °C from the table in @sec:keq-quartz. Which heat do you get from the two?

*(d)* Do (b) and (c) agree? By how much would the ratio of the two constants have to be wrong?
:::

::: exercise exr:keq-para-as-reaction {level=2 kind=context}
Look at para and ortho hydrogen as two substances: $\text{para} \rightleftharpoons \text{ortho}$, with $\theta_\mathrm{r} = 85.35$ K.

*(a)* What is $\Delta E_0$?

*(b)* Which parts of @eq:keq-ratio are the same for both?

*(c)* Compute $K$ at 77.36 K. Compare it with @law:oph-equilibrium-share.

*(d)* What is $K$ in the hot limit? Is this a price or a number?
:::

::: exercise exr:keq-is-it-a-test {level=2 kind=data}
**Is this a test?** A table of heats [@cox1989] has for 298.15 K:

| | heat of formation, kJ/mol | entropy, J/(K mol) |
| ------------ | -----: | -----: |
| $\ce{HI}$ | 26.50 | 206.590 |
| $\ce{I2}$ gas | 62.42 | 260.687 |
| $\ce{H2}$ | 0 | 130.680 |

*(a)* Compute $\Delta G^\circ$ and $K$ of $\ce{H2 + I2 <=> 2 HI}$.

*(b)* Our sums give 617. How good is the agreement?

*(c)* Somebody writes: "The theory is confirmed within one percent." What do you ask him?

*(d)* Which numbers of this chapter would you show him?
:::

::: exercise exr:keq-hot-nitrogen {level=2 kind=computation}
Air is heated to 3000 K. Do its nitrogen molecules fall apart? $\ce{N2 <=> 2 N}$ has $\Delta E_0 = 941.6$ kJ/mol. The lowest level of the atom has four states. A molecule has 524 open turns and 1.49 open shakings.

*(a)* Compute the open states of one atom and of one molecule at 1 bar.

*(b)* What is $K$?

*(c)* The nitrogen has a pressure of 0.8 bar. Which share is split?

*(d)* At 6000 K $K$ is 0.054. By which factor has it grown? Which of its two parts has done this?
:::

::: exercise exr:keq-stiff-and-loose {level=2 kind=context views=true}
A molecule has a stiff shape X and a loose shape Y. Y lies 2.0 kJ/mol higher. One motion is different: its steps are 200 cm⁻¹ in X and 50 cm⁻¹ in Y, and both are springs. (The numbers are invented.)

*(a)* Draw the two ladders on one floor, up to 800 cm⁻¹.

*(b)* Compute the share of Y at 100 K and at 300 K. One cm⁻¹ is 1.4388 K.

*(c)* What is the share in the hot limit?

*(d)* Draw a hundred molecules at 100 K and at 300 K as dots of two colours.
:::

## An evening each

::: exercise exr:keq-four {level=3 kind=derivation}
Why the hot limit is a 4. Take molecules AB with the bond length $r$ and the force constant $k_\mathrm{f}$. Both are the same for all isotopes.

*(a)* Write the hot limits of flying, turning and shaking, and keep only what depends on the masses $m_\mathrm{A}$ and $m_\mathrm{B}$. The total mass is $M = m_\mathrm{A} + m_\mathrm{B}$, and the mass of the pair is $\mu = m_\mathrm{A}m_\mathrm{B}/M$.

*(b)* Multiply. Show that $q$ grows as $(m_\mathrm{A}m_\mathrm{B})^{3/2}/s$.

*(c)* Put this into $K$ for $\ce{A2 + B2 <=> 2 AB}$. What is left?

*(d)* Which part of @eq:keq-ratio did you not use, and why?

*(e)* The laws of Newton say that the masses do not matter for the *places* of the atoms. Where do you see it here?
:::

::: exercise exr:keq-three-hydrogens {level=3 kind=derivation}
Larger molecules on cards.

*(a)* Water and heavy water: $\ce{H2O + D2O <=> 2 HDO}$. Find the hot limit with @eq:keq-hot-limit, and then once more with cards.

*(b)* Ammonia has three places: $\ce{NH3 + ND3 <=> NH2D + NHD2}$. Cut and shuffle letters. How often does HHD come, against HHH? What is the hot limit?

*(c)* Three letters A, B and C, two places for each molecule: $\text{AB} + \text{AC} \rightleftharpoons \text{AA} + \text{BC}$. What is the constant of the cards?

*(d)* Somebody says: "A symmetric molecule is rarer, because nature does not like symmetry." Correct the sentence.
:::

::: exercise exr:keq-floor-from-bulbs {level=3 kind=data}
Use Bodenstein's bulbs to find the floor of hydrogen iodide. Our sums give the ratio of the open states of $\ce{H2 + I2 <=> 2 HI}$ with the masses, and without the floor:

| °C | 283 | 328 | 356 | 393 | 427 | 443 | 508 |
| --------------- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $K$ measured | 84.5 | 74.1 | 68.5 | 59.6 | 52.9 | 50.4 | 39.8 |
| ratio of states | 15.73 | 14.91 | 14.44 | 13.88 | 13.41 | 13.20 | 12.45 |

*(a)* Each temperature gives a $\Delta E_0$ of its own. Compute the seven values.

*(b)* What should they do if both the theory and the measurement were perfect? What do they do?

*(c)* Give a value with an honest error, and compare with −8.15 kJ/mol from the table of heats.

*(d)* You could also draw $\ln K$ against $1/T$ and take the slope. Which way uses more of what you know?
:::

::: exercise exr:keq-left-of-the-atoms {level=3 kind=derivation}
In the hot limit the masses drop out also when *new* bonds form. Then the lengths $r$ and the force constants $k_\mathrm{f}$ stay.

*(a)* Go on from @exr:keq-four and show that for $\ce{H2 + I2 <=> 2 HI}$
$$ K_\text{hot} = 4\;\frac{r_\mathrm{HI}^4}{r_\mathrm{H_2}^2\,r_\mathrm{I_2}^2}\;\frac{\sqrt{k_\mathrm{H_2}k_\mathrm{I_2}}}{k_\mathrm{HI}}. $$ {#eq:keq-left}

*(b)* From the spectra come 74.1, 266.6 and 160.9 pm for the lengths and 575, 172 and 314 N/m for the springs, in the order $\ce{H2}$, $\ce{I2}$, $\ce{HI}$. What is $K_\text{hot}$?

*(c)* Which part of your number makes it larger than 4?

*(d)* At 700 K $K$ is 54. Where does the rest come from? Name two reasons.

*(e)* Would you find this number in a vessel at 20,000 K?
:::

::: exercise exr:keq-sodium-star {level=3 kind=estimation}
In the gas of a hot star a sodium atom can lose its electron: $\ce{Na <=> Na+ + e-}$. The price is 5.139 eV [@linstrom2026]. Treat the electrons as one more gas. An electron has the mass $5.486\times10^{-4}$ u and two states of its spin. The lowest level of the atom has two states, and that of the ion has one.

*(a)* Which parts cancel in @eq:keq-ratio? What is left?

*(b)* Compute $K$ at 5000 K and at 6000 K.

*(c)* The electrons in a layer of the star have a pressure of $1\times10^{-5}$ bar. (The number is invented.) How many ions are there for each atom, at 5000 K and at 6000 K?

*(d)* $kT$ at 6000 K is one tenth of the price. Why are nearly all atoms ions?
:::

::: exercise exr:keq-frozen-gas {level=3 kind=estimation}
A flask on paper comes from an unknown place. It holds as many atoms H as D, and 45.9 % of its molecules are HD. (The number is invented.)

*(a)* What is $K$, and at which temperature did this gas come to rest? Use the table in @sec:keq-cold-and-hot.

*(b)* The share is known to $\pm0.5$ %. How well do you know the temperature?

*(c)* Another flask has 49.8 %. What can you say?

*(d)* Which three things must be true for this thermometer to work?

*(e)* Between which temperatures would you use it?
:::
