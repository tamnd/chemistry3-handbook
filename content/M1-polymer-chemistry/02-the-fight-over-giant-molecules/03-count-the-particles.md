---
title: Count the Particles
---

## A wall and a tube {#sec:gnt-wall}

The ends give out where the chains get long. We need a method that counts the chains themselves and does not care what they look like. You know one from Volume P3.

A wall with fine holes lets the solvent through and holds the chains back. Pure solvent stands on one side, the solution on the other. Solvent moves into the solution, and the liquid there climbs in a tube until its weight stops the flow (@fig:gnt-membrane). The pressure of this column is the [[osmotic-pressure]] $\Pi$.

::: figure fig:gnt-membrane {fig=m1-02-count-with-a-membrane width=1}
A wall that holds chains back, and a tube that shows the push. The height is drawn and not to scale.
:::

In a thin solution each particle counts the same, whether it is a molecule of sugar or a chain with a thousand rings. So the pressure is a *census*. It tells how many are there and not how heavy they are.

::: derivation der:gnt-mass-from-osmosis (The molar mass from the osmotic pressure) {lean="none: a law of nature is put in; what is left is one division"}
In a thin solution $\Pi = cRT$ (@eq:osm-van-t-hoff), and $c$ is the amount of *particles* in a volume. Let $\rho$ be the mass of polymer in the same volume. If each particle is one chain with the molar mass $M$, then $c = \rho/M$. Put this in and solve for $M$:
$$ \Pi = \frac{\rho R T}{M}, \qquad M = \frac{\rho R T}{\Pi} . $$ {#eq:gnt-osmosis}
In a real solution the chains notice each other. So one measures at several values of $\rho$, plots $\Pi/\rho$ and follows the line back to $\rho = 0$. There the value is $RT/M$.
:::

The molar mass stands *under* the line. Large molecules make a small pressure. This is the thing that trips up nearly everybody, so let us stay with it for a page.

::: figure fig:gnt-few-many {fig=m1-02-few-large-many-small width=1}
The same mass in two boxes, on the left as many small particles, on the right as a few long chains. The wall feels one push for each particle.
:::

## How high does it climb? {#sec:gnt-how-high}

Here is the sum for the guess that you wrote down at the beginning.

::: example ex:gnt-pressure-of-chains (Sugar against giants)
Each solution has 10 g in a litre, at 25 °C. Table sugar has 342 g/mol, and the chains have 225,000 g/mol. How high do the columns stand?

With $\rho = \qty{10}{kg/m^3}$ and $T = \qty{298}{K}$, @eq:gnt-osmosis gives for the sugar
$$ \Pi = \frac{\qty{10}{kg/m^3} \times \qty{8.314}{J/(mol K)} \times \qty{298}{K}}{\qty{0.342}{kg/mol}} = \qty{7.24e4}{Pa}, $$
and for the chains 110 Pa. A column of water presses with 98 Pa for each centimetre of its height. So the sugar climbs 7.4 m, up to the third floor. The chains climb 1.1 cm.

*Check:* $225{,}000/342 = 658$, and $\qty{7.4}{m}/658 = \qty{1.1}{cm}$. For chains with 22,800 g/mol, ten times as short, the column is ten times as high, 11 cm.
:::

(The sum is done as if the chains were dissolved in water. The real samples needed another solvent. Only the density of the liquid in the tube would change.)

Did you guess that the giants push harder? Most of us do. A big thing feels strong. But here nobody asks how big a particle is, only how many there are. The sugar has 658 molecules where the giants have one.

::: figure fig:gnt-column {fig=m1-02-height-of-the-column width=1 interactive=height-of-the-column}
The height of the water column for 10 g in a litre against the molar mass. Both axes go in steps of ten. Computed with @eq:gnt-osmosis. On the screen you choose the chain and watch the tube.
:::

Now turn the thought round, for here lies the key to the quarrel. In the picture of the clump the particles are large only by accident, and sooner or later a good solvent breaks them. Then hundreds of small molecules are let loose, and the column shoots up by metres. In the picture of the chain it stays low in every solvent. *A small effect that stays small* is what a giant molecule looks like from outside.

## Why not freeze it? {#sec:gnt-freezing}

Chemists of 1920 had an easier census, and they used it every day. A dissolved substance lowers the freezing point, and this too counts particles (@eq:osm-freezing). A good thermometer and some ice are enough. What would they have seen?

::: example ex:gnt-freezing-fails (A thermometer looks for giants)
10 g of sugar in 1 kg of water is $\qty{0.0292}{mol/kg}$. With $K_\mathrm{f} = \qty{1.86}{K kg/mol}$ the water freezes $\qty{0.054}{K}$ lower. How much is it for 10 g of chains with 22,800 g/mol?

The amount is $10/22{,}800 = \qty{0.00044}{mol}$, so
$$ \Delta T = \qty{1.86}{K kg/mol} \times \qty{0.00044}{mol/kg} = \qty{0.0008}{K} . $$

*Check:* 22,800 is 67 times 342, and 0.054 K is 67 times 0.0008 K.
:::

Less than a thousandth of a degree. A thermometer that shows hundredths would say that *nothing* has been dissolved. A good one that shows thousandths would jump between 0 and 1. A trace of salt from a finger does more. So a chemist who froze his solution found either no effect or an effect of the dirt. Both told him that something was wrong with the giant.

The osmotic pressure of the same solution is 11 cm of water, and any ruler can read it. The two effects count the same particles. But one of them turns a small number into a hair on a thermometer, and the other into a finger's length on a ruler (@fig:gnt-freezing).

::: figure fig:gnt-freezing {fig=m1-02-freezing-against-osmosis width=1}
The two signals of the same solutions, 10 g in a litre. Each is divided by the smallest step that one can read: 0.001 K on a good thermometer, 1 mm on a ruler. Below the line at 1 you see nothing. Computed.
:::

::: check chk:gnt-which-method
@fig:gnt-check-method has three samples. For each one, choose the ends, the freezing point or the osmotic pressure, and say what you would read.
:::

::: figure fig:gnt-check-method {fig=m1-02-check-which-method width=1}
For @chk:gnt-which-method. Three samples, invented.
:::

## Two methods, one number {#sec:gnt-one-number}

Now go back to the table of the opening. You can read it with other eyes.

The ends are counted by a chemical reaction. It finds each *molecule*, whether it swims by itself or sits in a crowd. The osmotic pressure counts *particles*. If a particle is a clump of ten molecules, it pushes once, and yet it has ten ends to be found. So the molar mass from the pressure would be ten times that from the ends.

::: example ex:gnt-two-methods (How many molecules in a particle?)
For the longest sample of the table the pressure gives 15,800 g/mol and the ends give 15,100 g/mol. How many molecules are in one particle?

$$ \frac{\qty{15800}{g/mol}}{\qty{15100}{g/mol}} = \qty{1.05}{} $$

One. The two numbers are less than 5 percent apart. For the five samples the ratios are 0.97, 1.00, 0.91, 1.06 and 1.05. The mean is 1.00.

*Check:* a clump of two molecules would give 2. No ratio comes near it.
:::

::: figure fig:gnt-two-methods {fig=m1-02-two-methods-one-number width=1}
Five samples of cellulose acetate, the pressure against the ends. On the line both numbers are equal. The dashed line is where the points would lie if each particle were a pair. Measured, from Table 5 of the lecture [@staudinger1953, page 405].
:::

The value of this table is not that the numbers are large. They are not, 20 to 55 units is a short chain. Its value is that two methods agree *which would go wrong in different ways*. Small dirt with acid groups spoils the ends, and it slips through the wall and hardly touches the pressure. A leaking wall spoils the pressure and not the ends. That both should be wrong by the same factor, five times in a row, is hard to believe.

And one more thing follows. If each chain has just one of the special ends, the chain has no branches with such ends and is no ring. So says the lecture: these are unbranched threads [@staudinger1953, page 406].

::: remark rem:gnt-short-chains (The gap)
A critic could still say: you have proved it for short chains. For the long ones, where the ends are lost, you have only the pressure. He would be right. The bridge from the short ones to the long ones is the subject of the next section, and it is made of honey.
:::
