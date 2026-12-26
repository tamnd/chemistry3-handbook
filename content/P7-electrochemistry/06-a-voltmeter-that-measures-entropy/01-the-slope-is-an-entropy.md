---
title: The slope is an entropy
---

A line through two dots has a slope. Here it is −0.653 mV for each kelvin. Why should a slope in millivolts for each kelvin be an entropy, and not only a property of this glass?

## Two sides that lose Gibbs energy {#sec:ent-slope-of-g}

The cell can run by this reaction:
$$ \ce{1/2 H2(g) + AgCl(s) -> Ag(s) + H+(aq) + Cl-(aq)}. $$
Its voltage tells how far the Gibbs energy of the right side lies below that of the left side: $\Delta G = -zFE$, with $z = 1$, by @eq:ele-gibbs.

Now warm the cell. Each substance loses Gibbs energy when it gets warmer, and the rate is its entropy (@law:gib-slopes). The left side has the larger entropy, because it has a gas. So it falls faster, and the gap gets smaller. A smaller gap is a smaller voltage.

::: figure fig:ent-slope-of-g {fig=p7-06-slope-of-g width=1}
The Gibbs energy of the two sides of the cell reaction against the temperature. The upper line falls faster, because its side has more entropy. The gap between the lines is what the voltmeter shows, times $F$. Zero is the left side at 25 °C. Computed from the entropies of NBS 270 [@wagman1968; @wagman1969].
:::

The voltmeter sees neither of the two lines. It sees the gap. So it cannot tell the entropy of one side. It tells the *difference* of the two entropies.

::: derivation der:ent-slope (From a slope to an entropy) {lean="none: one derivative of a line of the text"}
*Start.* At each temperature the cell at rest has $\Delta G = -zFE$.

*Take the derivative at constant pressure.* The left side is a sum over substances. Each one has the slope $-S$, so the sum has the slope $-\Delta S$:
$$ -\Delta S = -zF\left(\frac{\partial E}{\partial T}\right)_p. $$

*What stays constant?* The pressure, the amounts, and with them the activities. For standard voltages all activities are one at each temperature.
:::

::: law law:ent-slope (The slope of a voltage) {evidence=lab:ent-one-cell-many-temperatures lean="none: a law of nature; the derivation starts from the Gibbs energy of the reaction"}
A cell at rest has a voltage $E$ that changes with the temperature. At constant pressure and constant composition the slope gives the entropy of the cell reaction:
$$ \Delta S = zF\left(\frac{\partial E}{\partial T}\right)_p. $$ {#eq:ent-slope}
With $E^\circ$ it gives the standard entropy $\Delta S^\circ$.
:::

::: example ex:ent-two-points (Two dots, one entropy)
*Slope.* $(219.04 - 225.57)/10 = \qty{-0.653}{mV/K}$.

*Entropy.* $1 \times 96{,}485 \times (-0.653\times10^{-3}) = \qty{-63.0}{J/(K.mol)}$.

*How sure?* Say that each reading is right to 0.05 mV. The two errors together are $0.05\sqrt2 = \qty{0.07}{mV}$ in 10 K, and this is 0.7 J/(K mol).

*Compare.* The tables have −62.5 J/(K mol) [@wagman1968; @wagman1969].
:::

One percent, with a thermometer and a voltmeter.

## How many joules are in a millivolt? {#sec:ent-volts-to-joules}

::: figure fig:ent-volts-to-joules {fig=p7-06-volts-to-joules width=1}
A ruler with three scales. One millivolt for each kelvin is 96.5 J/(K mol) with one electron, and 193 J/(K mol) with two. The marks show four cells of this chapter. Computed from [@wagman1968; @wagman1969].
:::

Keep one number: a millivolt for each kelvin is worth 96.5 J/(K mol) for one electron. The entropies of reactions are often of the size 10 to 200 J/(K mol). So the voltages of cells move by some tenths of a millivolt for each kelvin. That is little. From 10 to 30 °C a cell for a lamp hardly notices it. But a good voltmeter does.

This also tells why the voltage is such a sharp tool here. The heat of a reaction is a sum of many kilojoules, and you find an entropy only as a small rest. The slope has no large part. It is the entropy itself.

## An engine made of two cells {#sec:ent-two-cells-engine}

The derivation was short. Was it too short? Here is a second way, and it does not use the Gibbs energy at all.

Take two of our cells, one in a bath of 20 °C and one in a bath of 30 °C. Join them against each other. The cold one has the higher voltage, 225.57 against 219.04 mV. So it wins. It runs forward, and it forces the warm one to run backward. What the cold cell makes, the warm cell uses up.

::: figure fig:ent-two-cells-engine {fig=p7-06-two-cells-engine width=1}
Two equal cells, joined against each other. For one mole of electrons the pair gives 0.63 kJ of work. The warm cell takes 19.1 kJ from its bath, and the cold cell gives 18.5 kJ to its own. On paper, with a tiny current.
:::

Carry the substances from the one cell to the other. After a while there is no change in the substances at all. But we did get work:
$$ F\,(E_\text{cold} - E_\text{warm}) = \qty{96485}{} \times \qty{6.53}{mV} = \qty{0.630}{kJ} $$
for each mole of electrons. So the pair is a heat engine. It has two baths and no fuel.

And for a heat engine Carnot has a rule, whatever it is made of. It is @eq:one-carnot. If it runs so slowly that it can turn round at each moment, its share of work is $10/303.15 = 0.0330$. So the warm cell must take the heat
$$ q = \frac{\qty{0.630}{kJ}}{\qty{0.0330}{}} = \qty{19.1}{kJ} $$
from its bath. It takes it at 303.15 K, and that is an entropy of 63.0 J/K.

There is our number again. The warm cell runs *backward* and takes in 63.0 J/K. So the reaction that runs forward loses 63.0 J/K. No heat was measured. The second law does not leave the cell another choice.

(We passed over one thing. The substances must be warmed and cooled on their way. On paper the ones that go up take this heat from the ones that come down. A small rest is left, and it vanishes when the two baths come closer together.)

## Why does it fall here? {#sec:ent-why-it-falls}

::: figure fig:ent-tilt-the-lines {fig=p7-06-tilt-the-lines width=1}
Three cells with 222 mV at 25 °C and three entropies. The entropy sets the tilt, and the voltage at one temperature says nothing about it. Computed for one electron.
:::

A cell whose reaction *gains* entropy gets a higher voltage when it is warm. A cell that loses entropy gets a lower one. This is Le Chatelier's old rule in millivolts: warming favours the side with more entropy.

So you can often say the sign before you measure. Look for gases first.

::: figure fig:ent-entropy-before-after {fig=p7-06-entropy-before-after width=1}
The entropies of the partners in our cell, for one mole of electrons. Before: half a mole of hydrogen and one of silver chloride. After: silver and the two ions. The sum falls from 161.5 to 99.0 J/(K mol). Data from [@wagman1968; @wagman1969].
:::

In our cell half a mole of gas disappears, and with it 65 J/K. The two ions come free, and you may expect that this gives much of it back. It gives 56.5 J/K for *both*. That is little for a mole of positive ions and a mole of negative ones. As a gas, a mole of $\ce{HCl}$ has 187 J/(K mol).

::: figure fig:ent-ions-order-water {fig=p7-06-ions-order-water width=1}
Why ions in water have so little entropy. Left: hydrogen chloride as a gas, 187 J/(K mol). Right: the same mole as ions in water, 56 J/(K mol). The water molecules beside each ion are turned and held. A drawing, not to scale. Numbers from [@wagman1968].
:::

The ions pay for their freedom. Each one turns the water molecules around it, and turned water has fewer ways to be (@fig:ent-ions-order-water). Many cells that make ions lose entropy for this reason.

(The tables say 0 for $\ce{H+}$ and 56.5 for $\ce{Cl-}$. This is an agreement and not a measurement. Only the sum of the two is a fact. Chapter 14 asks how far one can go beyond it.)

::: figure fig:ent-check-which-slope {fig=p7-06-check-which-slope width=1}
For questions 1 and 2. The voltages of three cells against the temperature. The number of electrons is written at each line. Invented cells.
:::

::: check chk:the-slope-is-an-entropy
1. What sign has the entropy of each reaction in @fig:ent-check-which-slope?
2. Which of the three reactions has the largest change of entropy? Count before you answer.
3. You write the reaction of our cell twice as large, with $\ce{H2}$ and two electrons. What happens to the voltage, to its slope and to $\Delta S$?
4. In a cell two gases turn into liquid water. Does its voltage rise or fall when the cell gets warmer?
:::
