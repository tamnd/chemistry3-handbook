---
title: Entropy and heat
---

How many arrangements has a mole of water, a sip of 18 grams? The number has about $2.2\times10^{24}$ digits. We do not mean that the number is $10^{24}$. We mean that you need $10^{24}$ digits to write it down. @sec:why-from-zero shows how a thermometer finds it. Nobody can work with such numbers, so we take their logarithm.

## A logarithm for the count {#sec:why-log-of-ways}

@sec:why-packets left a hint. When two solids stand side by side, each way of A goes with each way of B, and the numbers of ways multiply: $W = W_\mathrm{A} W_\mathrm{B}$. A logarithm turns the product into a sum, $\ln W = \ln W_\mathrm{A} + \ln W_\mathrm{B}$. So $\ln W$ behaves like mass or energy: two bodies together have the sum of what each has. This quantity, in the units of heat and temperature, is the **entropy** $S$.

::: model mod:why-boltzmann (Entropy counts the ways)
A system with $W$ arrangements, all equally likely, has the entropy
<!-- chb:allow U003 the entropy of a whole body is in J/K, and the registry has S for one mole -->
$$ S = k_\mathrm{B} \ln W, \qquad k_\mathrm{B} = \const[4]{k_B}. $$ {#eq:why-boltzmann}
:::

The Boltzmann constant $k_\mathrm{B}$ is the gas constant for one particle: $R = N_\mathrm{A} k_\mathrm{B}$. It is there for the unit. With it, the entropy of a count and the entropy that you measure with a thermometer come out as the same number. The entropy of a body has the unit J/K. For one mole of a substance we write J/(mol K) and keep the letter $S$, as with $H$.

::: example ex:why-two-flasks (A gas gets twice the room)
One mole of a thin gas fills one flask. You open the valve to an empty flask of the same size. Each particle now has two flasks where it had one, so each particle doubles the number of ways. For $N$ particles the factor is $2^N$, and the entropy goes up by $k_\mathrm{B} \ln 2^N = N k_\mathrm{B} \ln 2$. In one mole $N$ is the Avogadro number, so with the gas constant $R = \const[4]{R}$ the entropy goes up by
$$ \Delta S = R \ln 2 = \qty{5.76}{J/(mol K)}. $$
The factor is a number with $1.8\times10^{23}$ digits. The entropy is a number that fits on a label.
:::

The number $2^N$ counts every arrangement, also those with nearly all of the gas in one flask. Is this still the entropy of a gas that fills both flasks evenly? Count only the even split. There are $N + 1$ splits, from no particle in the left flask to all $N$, and none of them has more ways than the even one. So the even split has at least one part in $N + 1$ of all arrangements. The logarithm turns this division into a subtraction, and $\ln W$ gets smaller by at most $\ln (N + 1)$. For one mole this is 55, and $\ln 2^N$ is $4.2\times10^{23}$. No measurement can see the difference. The split with the most ways gives the entropy, and all the others together add nothing that counts.

::: lean mod:why-boltzmann
**A computer checked this.** Lean counted the arrangements of an even number $N$ of particles in two equal halves. It checked that no split has more ways than the even one, and that the entropy of the even split by itself is below the entropy of all arrangements by at most $k_\mathrm{B}\ln(N + 1)$. The rule $S = k_\mathrm{B}\ln W$ went in as it is. That it gives the entropy which a thermometer finds is not a part of the proof.
:::

In @sec:why-narrow-peak a system goes from few ways to many, and with a large number of particles it does not come back. In the new words this is a law.

::: law law:why-second-law (The second law of thermodynamics) {lean="none: a law of nature"}
When nothing enters or leaves a system, its entropy goes up or stays the same. It does not go down.
:::

"Does not" means what it meant for the coins. Two solids with 50 packets do go back at times, and a gas in a flask does not. Below we give the odds for a cup of coffee.

## The count is not a mess {#sec:why-not-disorder}

Many books call entropy "disorder", and then a desk with papers all over it stands for high entropy. Put numbers on the desk. Let 20 things lie on it, each in one of a million places that you can tell apart. That gives $10^{120}$ ways to make a mess, and an entropy of
$$ k_\mathrm{B} \ln 10^{120} = \qty{3.8e-21}{J/K}. $$

Now breathe on the desk, so that it takes in one millionth of a joule. The next pages show that its entropy goes up by \qty{3.4e-9}{J/K}. This is a million million times more, and you see nothing at all. @fig:why-spread-not-disorder has both cases.

::: figure fig:why-spread-not-disorder {fig=p2-04-spread-not-disorder width=1}
(a) A tidy desk and an untidy one. Their entropies differ by almost nothing. (b) Six atoms of a solid with two packets of energy, and with three. The second has more ways, 56 in place of 21. The entropy of a thing is in (b).
:::

Entropy does not ask if a thing looks tidy. It asks in how many ways the particles and their energy can be arranged, with everything that you can see and measure staying the same. A tidy desk and an untidy desk have the same atoms at the same temperature, so they have nearly the same entropy.

## A packet counts more in the cold {#sec:why-cold-counts-more}

How does heat change the number of ways? Go back to the two solids of 25 places, with 40 packets in A and 10 in B. Let one packet move from A to B.

- Solid A goes from 40 packets to 39. Its number of ways falls to 0.625 of what it was.
- Solid B goes from 10 packets to 11. Its number of ways grows by the factor 3.18.
- Together the factor is $0.625 \times 3.18 = 1.99$.

One packet has moved, and the number of ways has nearly doubled. The packet is the same for both solids. But the cold solid had few, and one more opens many new ways to share them. The hot solid had plenty, and one less makes a small difference. @fig:why-entropy-adds shows this on the scale of the logarithm.

::: figure fig:why-entropy-adds {fig=p2-04-entropy-adds width=1}
The entropy of two solids of 25 places that share 50 packets, for each split. The short lines are slopes. When A has 40 packets, its curve is much flatter than the one of B. At 25 the two slopes are the same, and the sum is at its top.
:::

The slope of such a curve says how much entropy a body gains for each joule that it takes in. It is large for a cold body and small for a hot one. The scale of the thermometer is made so that this slope is 1 divided by the temperature in kelvin. Two bodies have the same temperature when their slopes are equal. This also holds for two different substances with packets of different sizes, because the slope counts joules and not packets. It is the better measure that @sec:why-equal-temperature asked for.

So a body with the temperature $T$ that takes in a little heat $q$ gains the entropy

<!-- chb:allow U003 the entropy of a whole body is in J/K, and the registry has S for one mole -->
$$ \Delta S = \frac{q}{T}. $$ {#eq:why-heat-over-t}

The heat must be so small that $T$ stays nearly the same, or the body must be so large. And the body must do nothing else at the same time, such as fill a second flask. If a body gives heat away, $q$ is negative and it loses entropy.

::: example ex:why-coffee-odds (The odds of the coffee that heats itself)
The coffee of @sec:why-energy-forbids-nothing has \qty{60}{°C}, and the room has \qty{20}{°C}. The coffee gives \qty{836}{J} to the room and cools by one kelvin, so its temperature on the way is \qty{332.65}{K} on average. The room gains and the coffee loses:
$$ \frac{\qty{836}{J}}{\qty{293.15}{K}} - \frac{\qty{836}{J}}{\qty{332.65}{K}} = \qty{2.852}{J/K} - \qty{2.513}{J/K} = \qty{0.339}{J/K}. $$
The false film has to lose this entropy again. With @eq:why-boltzmann the number of ways falls by the factor
$$ e^{(\qty{0.339}{J/K})/k_\mathrm{B}} = e^{2.5\times10^{22}}, $$
which is a number with $10^{22}$ digits. For 100 heads you wait for one case in a number with 31 digits.
:::

The energy was the same in both films. The entropy is not, and this is what makes one of them false.

## The surroundings count too {#sec:why-surroundings}

The second law speaks of a system that nothing enters or leaves. An ice cube is not such a system, because heat goes in. But the ice and the room together are. Their total must go up:

$$ \Delta S_\mathrm{total} = \Delta S_\mathrm{sys} + \Delta S_\mathrm{surr} > 0. $$ {#eq:why-total}

The system can lose entropy, if its surroundings gain more. Water in the freezer does this each time that it turns into ice.

::: derivation der:why-surroundings (The entropy of the surroundings) {lean="none: one division"}
A change runs at constant pressure and takes in the heat $\Delta H$. This heat comes from the surroundings, so for each mole they take in $-\Delta H$. The room is large and its temperature $T$ stays the same. By @eq:why-heat-over-t,
$$ \Delta S_\mathrm{surr} = -\frac{\Delta H}{T}. $$ {#eq:why-surroundings}
A change that gives out heat has $\Delta H < 0$, and the entropy of its surroundings goes up.
:::

The temperature stands below the line. The same heat gives more entropy to a cold room than to a warm one, as @fig:why-entropy-of-surroundings shows.

::: figure fig:why-entropy-of-surroundings {fig=p2-04-entropy-of-surroundings width=1}
A mole of water freezes and gives 6007 J to its surroundings. The area is this heat, the height is the temperature, and the width is the entropy that the surroundings gain. The dashed line is what the water loses, 21.99 J/K. In the freezer the gain is wider than the loss, and in the room it is narrower.
:::

Now we can settle the case of the ice.

::: example ex:why-ice (Why ice melts in the room and not in the freezer)
One mole of ice takes in \qty{6007}{J} when it melts [@feistel2006, table 19]. At \qty{0}{°C} you can melt it slowly with a room that is only a little warmer, so @eq:why-heat-over-t holds for the ice as well:
$$ \Delta S_\mathrm{sys} = \frac{\qty{6007}{J/mol}}{\qty{273.15}{K}} = \qty{21.99}{J/(mol K)}. $$
We use the same two numbers for \qty{25}{°C} and \qty{-10}{°C}. In the room
$$ \Delta S_\mathrm{surr} = -\frac{\qty{6007}{J/mol}}{\qty{298.15}{K}} = \qty{-20.15}{J/(mol K)}, $$
and the total is $+1.84$. The ice melts. In the freezer
$$ \Delta S_\mathrm{surr} = -\frac{\qty{6007}{J/mol}}{\qty{263.15}{K}} = \qty{-22.83}{J/(mol K)}, $$
and the total is $-0.84$. The ice does not melt. The other direction has the signs reversed, so water freezes there.
:::

@fig:why-ice-balance puts the three temperatures side by side.

::: figure fig:why-ice-balance {fig=p2-04-ice-balance width=1}
The entropy balance of one mole of ice that melts, in J/K, at three temperatures. The ice gains the same each time. What the surroundings lose depends on their temperature. At 0 °C the sum is zero.
:::

At 0 °C the two sides cancel, and ice and water stay together for as long as you like. This is what a melting point is.

One number in the example is not exact. Ice and water have different heat capacities, so 6007 J and 21.99 J/K change a little with the temperature. If you take this into account, with the heat capacities of [@feistel2006, table 13] and [@wagman1968], the total at −10 °C is −0.81 in place of −0.84. The signs stay the same.

The three guesses of the opening have their answer now. The first is wrong: the water has 6007 J more for each mole than the ice, and in the room the ice melts all the same. The second compares 0 °C with the spark of a match. But a spark starts a change that then goes on without it, and no spark makes ice melt at −10 °C. 0 °C is not a starting signal. It is the place where the total changes its sign. The third guess is right: something besides the energy counts, and the temperature sets how much. The energy does not disappear from the story. It comes in as the heat that the surroundings lose, divided by their temperature.

::: check chk:entropy-and-heat
1. A split has 184 756 ways. What is $\ln W$, and what is $S$ in J/K?
2. You let 100 J of heat flow from a stove plate at 400 K to a room at 300 K. By how much does the total entropy go up?
3. A friend says: "Water that freezes gets more ordered, so the second law forbids ice." Where is the mistake?
4. At −20 °C, does the total for melting ice lie above or below the −0.84 J/(mol K) of −10 °C? Answer first with @fig:why-entropy-of-surroundings, then compute it.
:::
