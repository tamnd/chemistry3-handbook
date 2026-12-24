---
title: No heat gets in
---

Back to the bicycle. You push the handle down, and in half a second the air in the pump has less than half of its volume. In that time hardly any heat can leave it. So one of the two doors is closed, and the account has one line: $\Delta U = w$ (@fig:acc-three-views). You have done work on the air, and the air has it now. It cannot show it in any other way than by being hot.

::: figure fig:acc-three-views {fig=p3-02-three-views-push width=1}
One push in three languages. You see a warm pump. The molecules hit a wall that comes towards them. The symbols have one line, because no heat has passed.
:::

A process without heat is called [adiabatic]{.idx}. There are two ways to get one. Wrap the system so well that nothing passes, or be so fast that there is no time.

## A wall that comes closer {#sec:acc-wall}

How does a push get into the molecules? Follow one of them (@fig:acc-wall). It flies to the right with 500 m/s and hits a piston that stands still. It comes back with 500 m/s. Now let the piston come towards it with 1 m/s. For the piston the molecule arrives with 501 m/s and leaves with 501 m/s. But the piston itself moves with 1 m/s, so for you the molecule flies back with 502 m/s. A tennis player does the same with a ball.

::: figure fig:acc-wall {fig=p3-02-wall-that-comes-closer width=0.98}
One molecule and a piston. If the piston comes closer, the molecule leaves faster than it came. If the piston moves away, it leaves slower.
:::

One hit changes the speed by 0.4 percent. But in a pump each molecule hits the piston again and again on the way down. All these small gains add up, and the gas gets hot. If the piston moves away, each hit takes a little speed, and the gas gets cold. If the piston stands still, or if there is no piston at all, nothing changes. This is the empty bulb of @sec:acc-no-push once more.

Do you see what is *not* in this story? The molecules come closer together, but that is not why they get faster. In an ideal gas they do not notice each other. A gas is not hot because it is dense. It is hot because it was pushed.

## How hot? {#sec:acc-how-hot}

Now we need a formula. The gas is ideal, no heat passes, and we go in small steps, so that the pressure outside is always that of the gas.

::: derivation der:acc-adiabat (Temperature and volume without heat)
1. In a small step the account is $\mathrm{d}U = -p\,\mathrm{d}V$, because $q = 0$. For the ideal gas $\mathrm{d}U = nC_{V,\mathrm{m}}\,\mathrm{d}T$ on each path.
2. Put in $p = nRT/V$ and divide by $nT$. Then each side has only one variable:
$$ C_{V,\mathrm{m}}\,\frac{\mathrm{d}T}{T} = -R\,\frac{\mathrm{d}V}{V}. $$
3. Add up all steps. We treat $C_{V,\mathrm{m}}$ as constant, which is good for some hundred kelvin:
$$ C_{V,\mathrm{m}} \ln\frac{T_2}{T_1} = -R \ln\frac{V_2}{V_1}. $$
4. Write $\gamma = C_{p,\mathrm{m}}/C_{V,\mathrm{m}}$. With @eq:acc-cp-cv the quotient $R/C_{V,\mathrm{m}}$ is $\gamma - 1$. So
$$ T_1V_1^{\gamma-1} = T_2V_2^{\gamma-1}. $$ {#eq:acc-adiabat-tv}
5. Replace the volumes by $V = nRT/p$, and $T$ by $pV/(nR)$, to get two other forms:
$$ \frac{T_2}{T_1} = \left(\frac{p_2}{p_1}\right)^{(\gamma-1)/\gamma} \qquad\text{and}\qquad p_1V_1^{\gamma} = p_2V_2^{\gamma}. $$ {#eq:acc-adiabat-tp}
:::

::: lean der:acc-adiabat
**A computer checked this.** Lean checked @eq:acc-adiabat-tv and the second equation in @eq:acc-adiabat-tp, for a gas that grows and for a gas that shrinks. It took four things as given. The gas is ideal, no heat comes in on the way, the pressure outside follows the gas, and $C_{V,\mathrm{m}}$ stays constant. The last one is good for some hundred kelvin, and no proof can make it better.
:::

The number $\gamma$ is 1.67 for helium, 1.40 for nitrogen and for air, and 1.29 for carbon dioxide. You find it from the bars of @fig:acc-cv-cp. A gas with a small heat capacity has nowhere to put the work but into its speed. So it gets hotter.

::: example ex:acc-pump (The air in the pump)
*The system.* 1 mol of air in a pump at 20 °C and 1 bar. It is pushed together to 3 bar. (A real stroke has far less, about 0.01 mol. The temperature does not depend on it.)

*What crosses the border.* Work comes in. For the heat we take zero, and we look at this again below.

*The temperature.* With $\gamma = 1.40$ the exponent in @eq:acc-adiabat-tp is $0.40/1.40 = 0.286$:
$$ T_2 = \qty{293}{K} \times 3^{\qty{0.286}{}} = \qty{401}{K}, \quad\text{or } \qty{128}{°C}. $$

*The work.* $w = \Delta U = \qty{20.8}{J/(mol.K)} \times \qty{108}{K} \times \qty{1}{mol} = \qty{2.25}{kJ}$.

*A look back.* @fig:acc-pump shows the path. The gas law has the last word on the volume: $V_2/V_1 = (1/3) \times (401/293) = 0.456$. The pressure is three times as high, but the volume is not a third. In a bath of 20 °C one could do the same slowly for 2.68 kJ. That is more, because the volume goes down further, to a third.
:::

::: figure fig:acc-pump {fig=p3-02-bicycle-pump width=0.98 interactive=bicycle-pump}
The state of the air in the pump, from 1 to 3 bar. Upper curve: no heat passes. Lower curve: a bath of 20 °C. The hot path arrives at a larger volume.
:::

Is the air in your pump at 128 °C? No, and it is good to know why. The number is the *most* that is possible. The pump is a metal tube, and the air touches it. @fig:acc-fast shows a small calculation for nitrogen that stands still in a tube of 3 cm width. After a tenth of a second four fifths of the extra temperature are left, after half a second a little more than half, and after five seconds almost nothing. In a real pump the air swirls, and it loses its heat faster still. This lost heat is what your hand feels at the foot of the pump. It came as work, and it leaves as heat.

::: figure fig:acc-fast {fig=p3-02-fast-is-not-heat-free width=0.97}
How much of the extra temperature is left in still nitrogen in a tube with a cold wall. The tube is 3 cm wide. A calculation, not a measurement [@nistfluid2026].
:::

So "fast" is a comparison. The push is fast if it takes less time than the heat needs to get out. Half a second is only half fast for a bicycle pump. For a cylinder as wide as a house it would be fast to take an hour.

## Air that climbs a mountain {#sec:acc-mountain}

There are cylinders as wide as a house. When wind meets a mountain, a piece of air a kilometre wide is lifted. Higher up the pressure is lower, so the piece grows and pushes the other air away. Heat has no time to come in from the side. So the air pays the work from its own stock, and it gets colder.

By how much? For a small step of pressure @eq:acc-adiabat-tp gives $\mathrm{d}T/T = (R/C_{p,\mathrm{m}})\,\mathrm{d}p/p$. Over the height $\mathrm{d}h$ the pressure of the air falls by the weight of the layer, and this is $\mathrm{d}p = -(Mp/RT)\,g\,\mathrm{d}h$. Put one into the other, and $p$, $T$ and $R$ cancel:
$$ \frac{\mathrm{d}T}{\mathrm{d}h} = -\frac{Mg}{C_{p,\mathrm{m}}} = -\frac{\qty{0.02896}{kg/mol} \times \qty{9.81}{m/s^2}}{\qty{29.2}{J/(mol.K)}} = \qty{-0.0097}{K/m}. $$ {#eq:acc-lapse}

Here \qty{28.96}{g/mol} is the mean molar mass of air [@noaa1976], and we took the heat capacity of nitrogen. The result is almost 10 °C for each kilometre (@fig:acc-rising-air). Nobody has taken heat from this air. It is cold because it has worked.

::: figure fig:acc-rising-air {fig=p3-02-rising-air width=0.96}
Dry air is lifted over a mountain. It grows and gets colder on the way up, and it is pushed together and gets warm again on the way down.
:::

The formula holds until the first drops appear. Air with water vapour reaches a point where a cloud forms. Then the vapour gives off the heat that @ex:acc-boil-one-mole needed, and the air cools more slowly. When it comes down on the other side without this water, it is warmer than before. Such warm dry winds are known behind many mountains.

::: check chk:no-heat-gets-in
1. @fig:acc-check-hot has four events. In which does the gas get warmer, in which colder, and in which does nothing change?
2. Helium and carbon dioxide start at 293 K and are pushed from 1 bar to 3 bar without heat. Which gets hotter? Give a reason without a calculation.
3. You open the valve of a tyre, and the air that comes out feels cold. Which door was used?
4. Somebody says: "It was adiabatic, so the temperature stayed the same." What is wrong?
5. In a pump the volume goes down to a half within a moment, and then the handle is held for a minute. What do pressure and temperature do in this minute?
:::

::: figure fig:acc-check-hot {fig=p3-02-check-hot-or-cold width=1}
For question 1. Four events with an ideal gas.
:::

Now you can answer the question of the first page. The energy that warms the foot of the pump was in your breakfast. It went through the first door of the pump as work, and it leaves through the second one as heat (@fig:acc-chain). The gas law did not make it. It has only told us how the pressure, the volume and the temperature must fit together afterwards.

::: figure fig:acc-chain {fig=p3-02-from-breakfast-to-hand width=0.97}
The way of the energy. It has the name work at the first door and the name heat at the second one, and between them it has neither.
:::
