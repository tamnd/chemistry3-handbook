---
title: So few ions
---

Volume P3 let potassium stop at −86 mV. It told you *where* the ion stops. It did not tell you how many ions had left the cell by then. Make a guess before you read on. Is it a tenth of them? A hundredth?

## A wall is a capacitor {#sec:wal-capacitor}

Start with a wall between two salt waters and no voltage. The inside has much potassium and the outside little. Now open doors in the wall through which only potassium fits.

Ions hit the wall from both sides, all the time. From the crowded side more of them find a door. So at first more potassium goes out than comes in. Its partner, a minus ion, has to stay behind. Each ion that leaves makes the inside a little more negative and the outside a little more positive. This pulls the next ones back. At −86 mV as many come in as go out, and the net flow stops.

::: figure fig:wal-three-views-wall {fig=p7-08-three-views-wall width=1}
The wall of a cell in three views. You see a fibre in salt water. The particles: doors for potassium, a few extra plus charges outside and as many minus charges inside. The symbols: a potential that is flat in both waters and falls in the wall. Sizes are not to scale.
:::

The extra charges do not spread through the water. The minus ones inside and the plus ones outside pull at each other, so both sit close to the wall. Two crowds of opposite charge with a thin layer between them: this is a [capacitor]{.idx}. @sec:sit-few-electrons met one at a metal.

::: figure fig:wal-wall-is-a-capacitor {fig=p7-08-wall-is-a-capacitor width=1}
Two salt waters conduct, and the fatty wall between them does not. So the wall is the layer of a capacitor, and the waters are its plates. A drawing without a scale.
:::

We need a sign, and we choose the one that people use for cells.

::: definition def:wal-membrane-potential (Membrane potential) {lean="none: a definition"}
The **membrane potential** is the potential inside minus the potential outside:
$$ \Delta\varphi = \varphi_\mathrm{in} - \varphi_\mathrm{out}. $$ {#eq:wal-membrane-potential}
:::

In a gel or a glass bulb we also say which side is "in". A cell at rest has $\Delta\varphi < 0$.

Now the counting. A capacitor with the capacitance $C$ and the voltage $U$ holds the charge $Q = CU$ on each of its faces. The walls of cells are much alike: they have about 1 µF for each square centimetre, which is 0.01 F/m² [@bionumbersvoltage2026].

::: example ex:wal-count (How many ions make 90 mV?)
A round cell has a radius of 10 µm, and its water holds 0.1 mol/L of potassium. How many potassium ions must leave, so that the inside is 90 mV more negative? Which part of all is that?

*For one square centimetre.* $Q = 1\ \text{µF} \times 0.090\ \text{V} = 9.0\times10^{-8}$ C. One ion has $1.602\times10^{-19}$ C. So we need $5.6\times10^{11}$ ions.

*For the cell.* Its surface is $4\pi r^2 = 1.26\times10^{-5}$ cm². This gives $7.1\times10^6$ ions, seven million.

*All potassium.* The volume is $\tfrac43\pi r^3 = 4.19\times10^{-12}$ L. With 0.1 mol/L there are $4.19\times10^{-13}$ mol, or $2.5\times10^{11}$ ions.

*The part.* $7.1\times10^6/2.5\times10^{11} = 2.8\times10^{-5}$. Of 100,000 potassium ions, three have left.
:::

::: figure fig:wal-one-in-thirty-thousand {fig=p7-08-one-in-thirty-thousand width=1}
Each dot stands for one potassium ion in the cell of @ex:wal-count. There are 36,000 dots. One of them, the large one, has gone out, and this makes 90 mV.
:::

So the answer to the first question of this section is one ion in 36,000. No chemist would find this loss by an analysis. A careful one gives four digits, and here only the fifth would change. If you analyse the water inside, it is neutral as far as you can tell (@sec:mob-stays-neutral). The voltage is there all the same.

*Concentrations cost much matter. Voltages cost almost none.* You will need this sentence in each section of this chapter.

## Does the size matter? {#sec:wal-size}

Repeat the count with letters. The charge on the wall goes with the surface, $4\pi r^2$, and the store of ions with the volume, $\tfrac43\pi r^3$. The part that has to leave is
$$ \text{part} = \frac{C\,|\Delta\varphi| \cdot 4\pi r^2}{F c\cdot\tfrac43\pi r^3} = \frac{3\,C\,|\Delta\varphi|}{F\,c\,r}. $$ {#eq:wal-part}
A larger cell needs a smaller part. A smaller cell needs a larger one, because it has more wall for each drop of water.

::: figure fig:wal-check-how-many {fig=p7-08-check-how-many width=1}
For question 1. Three round cells with 0.1 mol/L of potassium and 90 mV. One part is known, and you find the others.
:::

## A thin wall and a strong field {#sec:wal-field}

Ninety millivolts is little. A small battery has nearly seventeen times as much. But this voltage lies over a wall of about 5 nm. Divide:
$$ \frac{\qty{0.090}{V}}{\qty{5e-9}{m}} = \qty{1.8e7}{V/m}. $$
That is 18 million volts for each metre. A spark jumps through dry air when the field reaches about 3 million [@wikipediadielectric2026]. The field in the wall of each of your cells is six times as strong (@fig:wal-thin-wall-large-field).

::: figure fig:wal-thin-wall-large-field {fig=p7-08-thin-wall-large-field width=1}
The potential across a wall of 5 nm, computed for 90 mV. The dashed line is as steep as air can bear before a spark. The number for air comes from much wider gaps, so it is only a yardstick here.
:::

A door in the wall is a large molecule, and parts of it carry charge. A field of this size pushes such parts about. So a small change of the voltage can open or shut a door. @sec:wal-gate needs such doors.

::: check chk:so-few-ions
1. Fill the empty places of @fig:wal-check-how-many. Do it without a calculator.
2. A cell has $\Delta\varphi = -90$ mV. You double the potassium on *both* sides. What happens to the voltage at which potassium stops? What happens to the number of ions that have to leave?
3. A friend says: "The inside is negative, so there must be far more minus ions than plus ions in it." What is right, and what is wrong?
4. Where are the extra ions: everywhere in the water, or at the wall? Give the reason.
:::

One kind of ion could cross here. What if the salt can cross, both of its ions, and one *other* ion cannot? Then something new happens, and it does not even need a wall.
