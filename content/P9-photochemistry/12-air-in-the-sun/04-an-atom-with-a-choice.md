---
title: An Atom with a Choice
---

Ozone breaks into $\ce{O2}$ and an oxygen atom. That sounds like one event, but there are two of them. In one the atom is plain, and in the other it carries a load of energy and has a bit more than a billionth of a second to spend it. The whole cleaning of the lower air hangs on what it meets in this time.

## Two ways to break {#sec:chp-two-ways}

An oxygen atom has eight electrons, and two of them sit unpaired in two different orbitals. In the lowest state these two point the same way. That is the cheapest arrangement, and it is a triplet (@def:spi-singlet-triplet). If the two are paired instead, the atom is a singlet, and it has 190 kJ/mol more [@demore1997].

::: definition def:chp-excited-oxygen (Excited oxygen atom) {lean="none: a definition"}
An **excited oxygen atom** is an oxygen atom in its lowest singlet state, 190 kJ/mol above the ground state. We write $\ce{O}^*$. The papers write $\ce{O}(^1\mathrm{D})$ for it and $\ce{O}(^3\mathrm{P})$ for an atom in the ground state.
:::

::: figure fig:chp-two-ways {fig=p9-12-two-ways-to-break-ozone width=1}
Two ways to break ozone, drawn as an energy map. The steps are heights of energy for one mole, and the map has no axis to the right. The straight arrows are photons. The lower way needs 107 kJ/mol, the upper one 390.
:::

What does each way cost? Add up heats of formation at 25 °C [@demore1997].

| The pieces | Price in kJ/mol | One photon can pay up to |
| :--- | ---: | ---: |
| $\ce{O}$ and $\ce{O2}$, both in their ground states | 107 | 1122 nm |
| $\ce{O}^*$ and $\ce{O2}$, one of them excited | 296 | 404 nm |
| $\ce{O}^*$ and $\ce{O2}^*$, both excited | 390 | 306 nm |

The second row should make you wonder. The price is only 296 kJ/mol, so why does violet light of 400 nm not make a mass of excited atoms? Here is a rule that is not about energy. *The total spin does not like to change in a jump.* Ozone has all its electrons in pairs, so it is a singlet. An excited atom is a singlet, and ordinary $\ce{O2}$ is a triplet. A singlet and a triplet together cannot make a singlet. So this row is nearly forbidden. In the first row two triplets can balance each other, and in the last row there are two singlets, so both are allowed.

That is where the cliff at 306 nm comes from, which you saw in the yields:

| Wavelength in nm | 300 | 305 | 308 | 310 | 315 | 320 | 325 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Yield of $\ce{O}^*$ at 298 K | 0.95 | 0.94 | 0.74 | 0.48 | 0.27 | 0.10 | 0.01 |
| Yield of $\ce{O}^*$ at 230 K | 0.95 | 0.94 | 0.66 | 0.33 | 0.08 | 0.02 | 0.00 |

: From the formula of the report of 1997 [@demore1997].

*Why does the yield not drop to zero at 306 nm?* Because the molecules are warm. A few of them vibrate before the photon comes, and they bring the energy that the photon lacks. The report says so for the part from 306 to about 318 nm. The second row supports it: in the cold the tail is shorter. This is the same slope that you met at 242 nm.

::: figure fig:chp-atom-choice {fig=p9-12-atom-with-a-choice width=1}
Where a hundred excited atoms go in air at 25 °C with half the vapour that it can hold. The width of each stream is its share. The three streams add up to the one that enters.
:::

## What it meets first {#sec:chp-meets-first}

The excited atom could shine. It would send out red light of 630 nm, but for this it needs about two minutes, since this jump, too, has to change the spin. High in the aurora, where the air is extremely thin, it has the time, and the red upper edge of the aurora is its light [@wikipediaaurora2026]. At the ground it is hit after a tenth of a billionth of a second.

So the race is run by collisions. Three partners matter.

| Partner | Rate constant at 298 K in cm³ per molecule and second | What happens |
| :--- | ---: | :--- |
| $\ce{N2}$ | $2.60\times 10^{-11}$ | the energy goes into warmth, and the atom is plain |
| $\ce{O2}$ | $4.05\times 10^{-11}$ | the energy goes over, and the atom is plain |
| $\ce{H2O}$ | $2.2\times 10^{-10}$ | $\ce{O^* + H2O -> 2 ^{.}OH}$ |

: From the formulas of the report, which rest on measurements [@demore1997].

The last constant is large. An excited atom that hits a water molecule reacts nearly each time. A plain atom would need 70 kJ/mol to do the same, and it bounces off. For the excited one the step runs downhill by 119. The 190 kJ/mol make the difference.

::: example ex:chp-choice (A hundred excited atoms on a summer day)
The air has 25 °C, and it holds half of the water vapour that it can hold. The pressure is 1 atm. How many of a hundred excited atoms meet water first?

*A guess first.* Water makes up 1.6 percent of this air. So perhaps one or two atoms?

*The crowd.* Water at 25 °C has a vapour pressure of 3.17 kPa [@iapws1992]. Half of it is 1.58 kPa of 101.3, a share of 0.0156. The rest is dry air with 78.1 percent nitrogen and 20.9 percent oxygen.

*The rates.* For each partner take the constant times its share.
$$ \ce{N2}{:}\ \qty{2.60}{} \times \qty{0.769}{} = \qty{2.00}{}, \qquad \ce{O2}{:}\ \qty{4.05}{} \times \qty{0.206}{} = \qty{0.83}{}, \qquad \ce{H2O}{:}\ 22 \times \qty{0.0156}{} = \qty{0.34}{}. $$
The sum is 3.17. (All in units of $10^{-11}$, before the number of molecules comes in.)

*The shares.* Nitrogen 63 percent, oxygen 26 percent, water 10.8 percent.

*What this means.* Eleven atoms of a hundred meet water, and they make 22 hydroxyl radicals. Water is a rare guest in this air, but it grabs eight times as well as nitrogen. The time for all this: with $2.46\times 10^{19}$ molecules in a cubic centimetre the lifetime of the atom is $1/(3.17\times 10^{-11}\times 2.46\times 10^{19}) = 1.3\times 10^{-9}$ s.
:::

In dry air no hydroxyl comes out at all. With all the vapour the air can hold it is 20 atoms of a hundred. At 10 km, where one molecule of water stands among 20,000 others, it is 3 atoms of 10,000. So the same light, the same ozone and the same atom do something different on each floor. *The photon makes the atom, and the crowd decides what becomes of it.*

::: check chk:chp-choice
@fig:chp-check-follow shows five excited atoms and what each one meets.

1. Which atoms end as plain atoms? Which give hydroxyl?
2. What will the plain ones do next? (Look at the crowd: one molecule of five is $\ce{O2}$.)
3. One of the five is drawn far up, with nobody near. What does it do?
4. How many ozone molecules were lost for good in the whole picture?

::: figure fig:chp-check-follow {fig=p9-12-check-follow-the-atom width=1}
Five atoms with a star. A drawing.
:::
:::

## Of a hundred photons {#sec:chp-of-a-hundred}

Now ask the question of this volume. Of a hundred photons of 305 nm that ozone takes near the ground, how many did it, if "it" is a hydroxyl radical?

Follow the chain. A hundred photons give 94 excited atoms. Of these 10 meet water in our summer air. Each makes two radicals, so there are 20. *The yield of hydroxyl is 0.20 at 305 nm.* For 315 nm the same sum begins with 27 atoms and ends with 6 radicals. In dry air it is zero for both.

You see what a yield is made of: a chain of shares, one after the other, and each of them can be asked for by itself. And you see why a yield without its wavelength *and its air* is not a full answer.

::: figure fig:chp-cleans {fig=p9-12-radical-that-cleans width=1}
From light to a clean air, in four steps. The numbers are for 305 nm, at the ground, at 25 °C and with half of the possible vapour. The last step is for air with 100 ppb of carbon monoxide and 1.9 ppm of methane.
:::

And then? The radical takes a hydrogen atom from methane, or it gives its oxygen to carbon monoxide. E2 calls it the gas that cleans (@sec:atm-one-missing). We can test one of its numbers. Take air with 100 ppb of carbon monoxide, which is our choice, and with 1.9 ppm of methane, the value of E2. With the measured constants $2.4\times 10^{-13}$ and $6.3\times 10^{-15}$ [@demore1997] the radical is lost by
$$ \qty{2.4e-13}{} \times \qty{2.46e12}{} + \qty{6.3e-15}{} \times \qty{4.7e13}{} = \qty{0.59}{} + \qty{0.29}{} = \qty{0.88}{} $$
in each second. So it lasts about one second. That is the "about a second" of E2, which came by another road. Two of three radicals go to carbon monoxide, and one to methane.

How many are born in a second? With 40 ppb of ozone, $J = 3.3\times 10^{-5}$ s⁻¹ and the 10.8 percent it is seven million in each cubic centimetre, at noon with the Sun straight above. Seven million born in each second, and each one lives for a second: so some millions are there at noon. The mean over the globe, over day and night, is one million [@naik2013]. The sum fits as well as it can.

::: note {for=history}
In 1971 Hiram Levy proposed that normal, unpolluted air holds a large number of radicals in the daytime and that they take away carbon monoxide [@levy1971]. (We read only the abstract of the paper.) If this is right, the cleaning of the air is photochemistry, and most of it stops each evening.
:::

One more partner deserves a line, though it is rare. When $\ce{O}^*$ meets $\ce{N2O}$, the laughing gas from fields and from the sea, more than half of the hits give two molecules of NO [@demore1997]. High in the stratosphere this is how NO gets there (@sec:ozn-helper). So the same atom that feeds the cleaner of the lower air feeds an enemy of ozone in the upper air. *What happens to the balance when such helpers join in?*
