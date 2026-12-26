---
title: Two crowds at rest
---

Hang a strip of silver in water that holds silver ions, and join a good voltmeter. After a moment the reading stands still. No current goes through the strip. It gets neither lighter nor heavier. Does anything happen at its surface?

## A zero made of two numbers {#sec:btv-zero-of-two}

Chapter 2 has the beginning of the answer. A metal in water does not come to rest because the ions stop. It comes to rest when as many of them come back as leave (@sec:sit-why-it-stops). So a silver ion lands on the strip, takes an electron and is a silver atom. Somewhere else on the strip a silver atom leaves its electron behind and goes into the water as an ion:
$$ \ce{Ag+ + e- <=> Ag}. $$
Both go on all the time. Each of them is a current. The first takes electrons out of the metal and the second leaves electrons in it. The meter can only show the difference, and the difference is zero.

::: figure fig:btv-two-crowds-one-border {fig=p7-07-two-crowds-one-border width=1}
A silver strip at rest, in three views. You see a strip that does not change. The particles: ions that land and atoms that leave, the same number of each. The symbols: two currents of the same size and with opposite signs. The number of particles is invented.
:::

Think of a bridge between two halves of a city. In the evening each half has as many people as in the morning. Did nobody use the bridge? You cannot conclude that. A thousand people may have crossed in each direction, or four. The two bridges look the same to the person who counts heads at the end of the day.

How could you see the traffic itself? Mark one of the crowds. Suppose that the atoms of the strip are of a kind that you can recognise later, and the ions in the water are not. If the border is dead, the marks stay in the strip. If there is traffic, marks turn up in the water, and the meter still says zero (@fig:btv-labelled-silver). Radioactive atoms are such marks. An experiment with them belongs to a laboratory that is made for it, and we use it here only as a thought.

::: figure fig:btv-labelled-silver {fig=p7-07-labelled-silver width=1}
A thought experiment. Left: all marked atoms are in the metal. Right: later, some marks are in the water, and as many plain ones have taken their places. Nothing else has changed. A drawing without a scale.
:::

## How large is the traffic? {#sec:btv-how-large}

We need a name for the size of the two equal currents.

::: definition def:btv-exchange-current (Exchange current density) {lean="none: a definition"}
At an electrode at rest, the oxidation and the reduction give two currents of the same size in opposite directions. The size of one of them, for each square metre of the surface, is the **exchange current density** $j_0$. It has the unit A/m², and it is positive.
:::

People often say [exchange current]{.idx} for short. We give $j_0$ in mA/cm² or A/cm², as nearly all tables do; 1 mA/cm² is 10 A/m². $j_0$ belongs to a reaction *on a surface in a liquid*. Change the metal, the temperature or the concentrations, and it is another number.

What kind of number is it? Let us translate it into electrons.

::: example ex:btv-exchange-in-atoms (How often does each atom get a visit?)
Take $j_0 = \qty{1.0}{mA/cm^2}$. How many electrons cross in each direction, and how many is that for each atom of the surface?

*Electrons.* One milliampere is $1.0\times10^{-3}$ C in a second. Divide by the charge of one electron: $1.0\times10^{-3}/1.602\times10^{-19} = 6.2\times10^{15}$ in each second and on each square centimetre.

*Atoms.* Give each atom of the surface a square with a side of 0.3 nm. Then there are $1/(3\times10^{-8})^2 = 1.1\times10^{15}$ of them on a square centimetre.

*Together.* Each place has $6.2\times10^{15}/1.1\times10^{15} \approx 6$ visits in a second, and as many departures.

*The other end.* On lead or mercury, the exchange current of hydrogen in acid is about $10^{-12}$ A/cm² (@sec:btv-ladder). This is a thousand million times less. There each place waits for its next visit for six years.
:::

::: figure fig:btv-count-both-ways {fig=p7-07-count-both-ways width=1 interactive=p7-count-both-ways}
Two electrodes at rest, watched for the same short time. In the fast one many electrons cross, and in the slow one hardly any. The counts below are equal in both pairs, so both meters show zero. The numbers are invented.
:::

Six visits in a second and one visit in six years: both electrodes are at rest, and no voltmeter can tell them apart. As soon as you ask them for a current, they are as different as two things can be. *The voltage at rest says where the balance is. The exchange current says how lively it is.*

## Away from rest {#sec:btv-away-from-rest}

Each electrode has a potential at which it is in balance. Volume P2 gives the table, and the law of Nernst puts the concentrations in. We call this potential $E_\mathrm{eq}$. If no current runs and nothing else reacts, the electrode sits there. A whole cell then shows its *voltage at rest*, the difference of two such potentials.

Now something from outside moves the electrode away from this place: a second electrode in a cell, or an instrument.

::: definition def:btv-overpotential (Overpotential) {lean="none: a definition"}
The **overpotential** $\eta$ of an electrode is the difference between its potential and the potential at which its reaction is in balance:
$$ \eta = E - E_\mathrm{eq}. $$ {#eq:btv-overpotential}
:::

Volume P2 calls this extra the overvoltage (@sec:cor-overvoltage), and many books do. It is the same thing. Look at the sign. If you make the metal more positive, $\eta > 0$. This pulls electrons out of the water side into the metal, so it is good for the oxidation. A reduction runs with $\eta < 0$. In this volume the current at one electrode has the same rule: *an oxidation is positive, a reduction is negative*. So $\eta$ and the net current always have the same sign.

You could think that a push starts one of the two currents. It does not, because both are there already. It makes one larger and the other smaller (@fig:btv-rest-is-not-still).

::: figure fig:btv-rest-is-not-still {fig=p7-07-rest-is-not-still width=1}
The current of the oxidation, the current of the reduction and their sum, close to rest. At $\eta = 0$ the sum is zero, and the two parts are not. Computed with the law of the next section for $\alpha = 0.5$.
:::

Follow the figure from the left to the right. At −40 mV the reduction has 2.2 times the exchange current, and the oxidation still has 0.46 of it. At rest both have 1. At +40 mV they have changed places. Nothing special happens in the middle. The sum passes through zero there, and that is all.

There is one more current that you should not confuse with these. If you change the potential, the double layer must first be filled, and for a short time a current runs that needs no electron to cross at all (Chapter 4). With 20 µF/cm² it is over after a fraction of a thousandth of a second. The current of this chapter goes on as long as the push goes on.

::: figure fig:btv-check-what-is-zero {fig=p7-07-check-what-is-zero width=1}
For question 1. Five quantities of one electrode at rest.
:::

::: check chk:two-crowds-at-rest
1. @fig:btv-check-what-is-zero lists five quantities of an electrode at rest. Which of them are zero?
2. Two silver strips hang in the same solution. One is polished and the other is rough, with ten times the true surface. Compare their voltages at rest, and compare their exchange currents for each square centimetre that you see from outside.
3. An electrode has $\eta = \qty{-0.15}{V}$. Which way do the electrons go on balance? What sign has the current?
4. A friend measures the voltage at rest again and again, more and more carefully, and hopes to find $j_0$ from it. What do you tell him?
:::

We can now say what a push does: it favours one crowd. But why by a factor, and why by a factor of seven for a tenth of a volt?
