---
title: Several ions, one voltage
---

Two rivers run into a lake, and one runs out. The level of the lake can stand still for years, and still no drop of water is at rest. A voltage can stand still in the same way. This is the step from Donnan to Goldman, and it needs a new question. We no longer ask "where does each ion stop?" We ask "at which voltage do all the flows together carry no charge?"

## Two ions pull two ways {#sec:wal-two-ways}

Take the round numbers of Volume P3 for a cell at 37 °C.

| | inside, mmol/L | outside, mmol/L | balance voltage, mV |
| ------------ | ------------ | ------------ | ------------ |
| potassium | 100 | 4 | −86.0 |
| sodium | 12 | 145 | +66.6 |

If the wall lets only potassium through, the voltage is −86.0 mV. If it lets only sodium through, it is +66.6 mV. Now both can cross.

::: figure fig:wal-two-ions-pull-two-ways {fig=p7-08-two-ions-pull-two-ways width=1}
A scale of voltages with the two balance voltages at its ends. At any voltage between them potassium goes out and sodium comes in. The arrows show the net flow of each ion, computed for a wall that both cross equally easily.
:::

At any voltage between the two marks, potassium runs out and sodium runs in. Both are plus ions. If more potassium goes out than sodium comes in, the inside gets more negative. This holds potassium back and pulls sodium in, until both flows are equal. If more sodium comes in, the voltage moves the other way, with the same end. So there is one voltage at which the wall stops charging:
$$ J_{\ce{K}} + J_{\ce{Na}} - J_{\ce{Cl}} = 0. $$ {#eq:wal-zero-current}
Here $J$ is the net flux of an ion out of the cell, in mol for each square metre and second. Chloride has a minus sign because it carries a minus charge.

How long does it take to get there? The wall is a small store, as you counted. It fills in thousandths of a second (@exr:wal-which-part-is-slow).

::: figure fig:wal-zero-total-current {fig=p7-08-zero-total-current width=1}
The idea in one line: several flows, one sum that has to be zero, one voltage. Chapter 12 uses the same idea for a piece of iron that rusts.
:::

## How easily does an ion cross? {#sec:wal-how-easily}

The voltage lies somewhere between the two marks. Where, depends on how easily each ion gets through. We need a number for that.

::: definition def:wal-permeability (Permeability) {lean="none: a definition"}
An ion or a molecule crosses a wall with no voltage on it. Its net flux goes with the difference of the two concentrations:
$$ J_\mathrm{B} = P_\mathrm{B}\,(c_\mathrm{B}^\mathrm{in} - c_\mathrm{B}^\mathrm{out}). $$ {#eq:wal-permeability}
The factor $P_\mathrm{B}$ is the [[membrane-permeability>|permeability]] of the wall for B, in m/s.
:::

A permeability belongs to the ion *and* to the wall. It counts how many doors are open and how well the ion fits. If a cell opens more doors for sodium, $P_{\ce{Na}}$ grows, and the sodium itself has not changed.

With a voltage the flux is not so simple, because the voltage helps one direction. @fig:wal-flux-against-voltage shows the result for our two ions. Each curve crosses zero at its own balance voltage. The sum crosses zero somewhere between, and this is the voltage of the cell.

::: figure fig:wal-flux-against-voltage {fig=p7-08-flux-against-voltage width=1}
The outward flux of potassium and of sodium against the voltage, and their sum, when sodium crosses a hundred times less easily. The sum is zero at −78 mV. Computed at 37 °C with the fluxes of a constant field; the unit is the permeability of potassium times 1 mmol/L.
:::

## The equation of Goldman {#sec:wal-goldman}

To draw such curves one has to know what happens *inside* the wall. Nobody sees it. In 1943 David Goldman tried the simplest guess: the field in the wall is the same at each depth, so the potential falls in a straight line [@goldman1943; @wikipediagoldman2026]. This is the *constant field*. Then the flux of a plus ion with one charge is
$$ J = P\,u\,\frac{c^\mathrm{in} - c^\mathrm{out}\,\mathrm{e}^{-u}}{1 - \mathrm{e}^{-u}}, $$ {#eq:wal-flux-plus}
and that of a minus ion with one charge
$$ J = P\,u\,\frac{c^\mathrm{in}\,\mathrm{e}^{-u} - c^\mathrm{out}}{1 - \mathrm{e}^{-u}}. $$ {#eq:wal-flux-minus}
You need not know them by heart. Test them in place of that. For $u \to 0$ the fraction $u/(1-\mathrm{e}^{-u})$ goes to 1, and @eq:wal-permeability is back. And the flux of a plus ion is zero when $\mathrm{e}^{u} = c^\mathrm{out}/c^\mathrm{in}$, which is @eq:pot-balance-voltage. Both ends are right. @exr:wal-flux-in-a-field derives what lies between.

::: law law:wal-goldman (The equation of Goldman)
A wall lets $\ce{K+}$, $\ce{Na+}$ and $\ce{Cl-}$ through with the permeabilities $P_{\ce{K}}$, $P_{\ce{Na}}$ and $P_{\ce{Cl}}$. No net current crosses it. Then
$$ \Delta\varphi = \frac{RT}{F}\ln\frac{P_{\ce{K}}c_{\ce{K}}^\mathrm{out} + P_{\ce{Na}}c_{\ce{Na}}^\mathrm{out} + P_{\ce{Cl}}c_{\ce{Cl}}^\mathrm{in}}{P_{\ce{K}}c_{\ce{K}}^\mathrm{in} + P_{\ce{Na}}c_{\ce{Na}}^\mathrm{in} + P_{\ce{Cl}}c_{\ce{Cl}}^\mathrm{out}}. $$ {#eq:wal-goldman}
It holds for ions with one charge that do not disturb each other, in a wall with a constant field.
:::

::: lean law:wal-goldman
**A computer checked this.** Lean put the three fluxes of a constant field into the sum. The sum is zero at the voltage of @eq:wal-goldman and at no other voltage. It also checked that with two plus ions and no chloride this voltage lies between the two balance voltages. The fluxes went in as they are. They belong to a model of the wall that nobody has seen from the inside.
:::

::: derivation der:wal-goldman (From the fluxes to the equation) {lean="none: algebra on the fluxes of the model"}
Put the fluxes into @eq:wal-zero-current. Each has the same factor $u/(1-\mathrm{e}^{-u})$, and it drops out because the sum is zero:
$$ P_{\ce{K}}(c_{\ce{K}}^\mathrm{in} - c_{\ce{K}}^\mathrm{out}\mathrm{e}^{-u}) + P_{\ce{Na}}(c_{\ce{Na}}^\mathrm{in} - c_{\ce{Na}}^\mathrm{out}\mathrm{e}^{-u}) - P_{\ce{Cl}}(c_{\ce{Cl}}^\mathrm{in}\mathrm{e}^{-u} - c_{\ce{Cl}}^\mathrm{out}) = 0. $$
Bring all terms with $\mathrm{e}^{-u}$ to one side:
$$ P_{\ce{K}}c_{\ce{K}}^\mathrm{in} + P_{\ce{Na}}c_{\ce{Na}}^\mathrm{in} + P_{\ce{Cl}}c_{\ce{Cl}}^\mathrm{out} = \mathrm{e}^{-u}\,(P_{\ce{K}}c_{\ce{K}}^\mathrm{out} + P_{\ce{Na}}c_{\ce{Na}}^\mathrm{out} + P_{\ce{Cl}}c_{\ce{Cl}}^\mathrm{in}). $$
Solve for $u$, and multiply by $RT/F$.
:::

Chloride stands the other way round: its *inside* is above the line. A minus ion that comes in does to the voltage what a plus ion does that goes out.

Only the *ratios* of the permeabilities matter. Make all of them ten times larger, and the voltage stays. The flows become ten times larger, but this is another question.

## One part in a hundred {#sec:wal-one-in-a-hundred}

::: example ex:wal-one-in-a-hundred (A small leak)
Take the cell of the table with $P_{\ce{Na}}/P_{\ce{K}} = 0.01$ and no chloride. What is the voltage at 37 °C?

$$ \Delta\varphi = \qty{26.73}{}\ \text{mV} \times \ln\frac{4 + \qty{0.01}{}\times145}{100 + \qty{0.01}{}\times12} = \qty{26.73}{} \times \ln\frac{\qty{5.45}{}}{\qty{100.1}{}} = \qty{-77.8}{mV}. $$

Without sodium it is −86.0 mV. So the leak of a hundredth moves the voltage by 8 mV.
:::

The answer to the prediction is C. The reason is in the numerator. A hundredth is small, but it multiplies 145. This gives 1.45, and it stands beside a 4. *The permeability works together with the concentration on the side from which the ion comes.* There is little potassium outside, so a small leak of a crowded ion counts much. If you wrote A, you compared 0.01 with 1. You have to compare 1.45 with 4.

::: figure fig:wal-change-the-ease {fig=p7-08-change-the-ease width=1 interactive=p7-change-the-ease}
The voltage of the cell when the ease of sodium grows from a ten-thousandth to ten thousand times that of potassium. It goes from one balance voltage to the other and never leaves the band between them. Computed at 37 °C.
:::

::: example ex:wal-turn-over (The other end)
*Equal ease.* With $P_{\ce{Na}} = P_{\ce{K}}$ the voltage is $26.73\times\ln(149/112) = \qty{+7.6}{mV}$. The wall no longer chooses, and only the small difference of the two sums is left.

*Sodium twenty times as easy.* $26.73\times\ln(2904/340) = \qty{+57.3}{mV}$.

*A wall for sodium only.* $26.73\times\ln(145/12) = \qty{+66.6}{mV}$.
:::

Read @fig:wal-change-the-ease as a story: the concentrations do not change at all, only doors open. The voltage walks through 150 mV. This is all that a nerve needs.

## Is a constant field true? {#sec:wal-constant-field}

Hardly. A wall is not the same at each depth, and a door is a crooked path with its own charges. @fig:wal-constant-field shows the assumption and what a real potential may look like.

::: figure fig:wal-constant-field {fig=p7-08-constant-field width=1}
The potential across a wall. The straight line is the assumption of Goldman. The bent line is invented and shows what charges in the wall can do. Both have the same two ends.
:::

Another model starts from a different picture. It gives each ion a small battery with its balance voltage and a resistance of its own, all side by side in the wall. The voltage is then the mean of the balance voltages, and each has the weight of its conductance $g$ (one divided by the resistance):
$$ \Delta\varphi = \frac{g_{\ce{K}}E_{\ce{K}} + g_{\ce{Na}}E_{\ce{Na}} + g_{\ce{Cl}}E_{\ce{Cl}}}{g_{\ce{K}} + g_{\ce{Na}} + g_{\ce{Cl}}}. $$ {#eq:wal-batteries}
Both models say "between the ends, nearer to the easy ion". They differ in how the voltage moves when a concentration changes. A measured voltage can be consistent with both. It does not prove either.

## Rest is not equilibrium {#sec:wal-not-equilibrium}

Now compare the two kinds of standstill.

::: figure fig:wal-rest-is-not-equilibrium {fig=p7-08-rest-is-not-equilibrium width=1}
Donnan and Goldman side by side: what is zero in each, and what it costs to keep it.
:::

In a gel each ion is at rest. You can close the lid and come back in a year. In a cell only the *sum* is at rest. Potassium leaks out and sodium leaks in, all day. Without help the concentrations would become equal in the end, and the voltage would die. A machine in the wall, the sodium pump, carries both back. For each molecule of ATP it brings three $\ce{Na+}$ out and two $\ce{K+}$ in [@wikipediapump2026].

::: figure fig:wal-who-pays-for-the-leak {fig=p7-08-who-pays-for-the-leak width=1}
Two leaks and one pump. The leaks make the voltage. The pump keeps the concentrations that the leaks live on. The numbers are those of one turn of the pump: three sodium out, two potassium in.
:::

Three out and two in: is the pump then a source of voltage itself? Yes, a small one. If the leaks have to bring back what the pump moves, then 1.5 times as much sodium must leak as potassium. With this condition the cell of @ex:wal-one-in-a-hundred comes out at −80.3 mV and not at −77.8. So the pump adds 2.5 mV directly. All the rest it does indirectly, by keeping potassium in and sodium out.

::: figure fig:wal-check-new-voltage {fig=p7-08-check-new-voltage width=1}
For question 1. Four changes of the cell with $P_{\ce{Na}}/P_{\ce{K}} = 0.01$.
:::

::: check chk:several-ions-one-voltage
1. Say for each row of @fig:wal-check-new-voltage which way the voltage goes. Then order the changes by their size.
2. A poison stops the pump. Is the voltage gone after a second, after some hours, or never? Give the reason.
3. All permeabilities double. What happens to the voltage, and what happens to the bill for the pump?
4. A cell sits at −70 mV. Potassium has its balance at −86 mV. Which way does it walk, and is it at rest?
:::
