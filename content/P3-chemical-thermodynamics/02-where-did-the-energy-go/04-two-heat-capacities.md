---
title: Two heat capacities
---

You buy heat by the joule. One mole of nitrogen shall become 10 K warmer. In a closed steel vessel this costs 208 J. In a cylinder with a loose piston it costs 292 J. It is the same gas, the same mass and the same 10 K. Where are the other 84 J?

## Locked or free {#sec:acc-locked-or-free}

You can answer from the last section. A gas that gets warm needs more room at the same pressure. With a loose piston it gets this room and pushes the air back. With a locked piston nothing is pushed. So with the loose piston the bill has two lines, and with the locked one it has one line (@fig:acc-open-or-shut).

::: figure fig:acc-open-or-shut {fig=p3-02-open-or-shut width=1 interactive=open-or-shut}
One mole of nitrogen gets 10 K warmer. Left: the piston is locked. Right: the piston is free, and the pressure stays at 1 bar. The gas is equally warm in both.
:::

Let us give the price per kelvin a name.

::: definition def:acc-heat-capacity (Heat capacity) {lean="none: a definition, with nothing to prove"}
The **heat capacity** of a system is the heat for a small warming, divided by the change of the temperature. Its value depends on what is held while the heat comes in. Two ways have their own symbols, for a system that does no work but volume work:
$$ C_V = \left(\frac{\partial U}{\partial T}\right)_V \qquad\text{and}\qquad C_p = \left(\frac{\partial H}{\partial T}\right)_p. $$ {#eq:acc-capacities}
$C_V$ is for a fixed volume. $C_p$ is for a fixed pressure, and $H$ is the [enthalpy]{.idx} $U + pV$. For one mole we write $C_{V,\mathrm{m}}$ and $C_{p,\mathrm{m}}$, in J/(mol K).
:::

Why do these two formulas give heats? Take the fixed volume first. Then there is no volume work, $w = 0$, and all the heat goes into $U$. So the heat for each kelvin is the slope of $U$. For the fixed pressure, P2 has shown in @der:hea-constant-pressure that the heat equals the change of $H$. So the heat for each kelvin is the slope of $H$.

There is more in it. Heat depends on the path. But if you say which path, "at fixed volume" or "at fixed pressure", the heat becomes the change of a state function. This is the trick by which chemists put heats into tables.

For an ideal gas F1 has found the difference with two slopes (@der:var-heat-capacities):
$$ C_{p,\mathrm{m}} - C_{V,\mathrm{m}} = R = \qty{8.314}{J/(mol.K)}. $$ {#eq:acc-cp-cv}
It is the same for each ideal gas at each pressure. Now you can also see why. One mole at the pressure $p$ grows by $R\,\Delta T/p$ when it gets $\Delta T$ warmer, and the work is this volume times $p$. A higher pressure is harder to push, but the gas grows less. The two cancel. For 10 K the work is 83 J, and the table of real nitrogen has 84 J.

In @fig:acc-cv-cp the light part is as tall for helium as for carbon dioxide. The dark part is not. Helium has only the motion of its atoms through the room, and it has $\frac{3}{2}R$. Nitrogen can also turn. Carbon dioxide can turn, and its atoms can also shake against each other. Each new kind of motion takes a share of the heat. Chapter 3 uses the measured values, and a later volume derives them.

::: figure fig:acc-cv-cp {fig=p3-02-cv-cp-bars width=0.98}
The two heat capacities at 25 °C and 1 bar, for one mole [@nistfluid2026]. The dark part is the price at fixed volume. The light part is what the free piston adds.
:::

And liquid water? Its two heat capacities are 74.5 and 75.3 J/(mol K). The difference is 0.8 and not 8.3, because water hardly grows when it gets warm. For liquids and solids in the kitchen you may write one heat capacity and forget the question. For gases you may not.

::: pitfall pit:acc-which-capacity (Which C goes with ΔU?)
For an ideal gas $\Delta U = n\,C_{V,\mathrm{m}}\,\Delta T$ holds on *every* path, also when the volume changes. The $V$ in the symbol says how $C_V$ was measured, and not how you may use it. In the same way $\Delta H = n\,C_{p,\mathrm{m}}\,\Delta T$ holds on every path. What depends on the path is $q$: it equals the first only at fixed volume, and the second only at fixed pressure.
:::

## A stock for the open vessel {#sec:acc-enthalpy}

Most chemistry happens in open vessels. There the pressure is that of the room, and each gas that comes or goes moves the air. If you kept the account with $U$, you would have to subtract the work of the air each time. So people use a second stock, which has the work of the air built in: the enthalpy $H = U + pV$ (@def:hea-enthalpy). @fig:acc-enthalpy compares the two accounts.

::: figure fig:acc-enthalpy {fig=p3-02-what-enthalpy-is-for width=0.96}
Two accounts for one event at fixed pressure. With $U$ there are two lines. With $H$ the heat is the whole account.
:::

What does the extra $pV$ mean? Think of a gas in a room of air. To put it there, somebody had to push away the air from the volume $V$, and this cost $pV$. The enthalpy is the energy of the thing together with the price for its place. At fixed pressure
$$ \Delta H = \Delta U + p\,\Delta V. $$ {#eq:acc-h-and-u}

For solids and liquids the place is cheap, and $\Delta H$ and $\Delta U$ are nearly the same. For gases $pV = nRT$. If a reaction at one temperature makes $\Delta n_\mathrm{gas}$ moles of gas more than it uses, then
$$ \Delta H = \Delta U + \Delta n_\mathrm{gas}\,RT. $$ {#eq:acc-dn-gas}

::: example ex:acc-boil-one-mole (The work that hides in steam)
*The system.* 1 mol of water, 18 g, in an open pot at 100 °C and 1.013 bar. It boils away.

*What crosses the border.* Heat from the stove comes in. At fixed pressure it is $\Delta H = \qty{40.65}{kJ}$. Work goes out, because the steam pushes the air back.

*The work.* The steam is treated as an ideal gas, and the volume of the liquid is left out:
$$ w = -p\,\Delta V = -RT = -\qty{8.314}{J/(mol.K)} \times \qty{373.1}{K} \times \qty{1}{mol} = \qty{-3.10}{kJ}. $$

*The stock.* $\Delta U = q + w = 40.65 - 3.10 = \qty{37.55}{kJ}$.

*A look back.* The volumes of the real steam and of the liquid are 30.14 L and 0.019 L [@nistfluid2026]. They give 3.05 kJ and 37.60 kJ, so the ideal gas is good enough here. About 92 percent of the heat goes into pulling the molecules apart. The other 8 percent have moved the air of the kitchen (@fig:acc-boil).
:::

::: figure fig:acc-boil {fig=p3-02-boil-account width=0.95}
The account of 18 g of water that boil away. The 30 L of steam are 1600 times as much as the liquid, and the air had to make room for them.
:::

::: example ex:acc-ammonia-shrinks (A reaction that is helped by the air)
*The system.* 1 mol of nitrogen and 3 mol of hydrogen in a cylinder with a free piston, at 298 K. They become 2 mol of ammonia. This is on paper: at 298 K the reaction does not start without help.

*The heat.* At fixed pressure it is $\Delta H = 2 \times (\qty{-45.90}{kJ}) = \qty{-91.80}{kJ}$ [@janaf1998].

*The gas.* Four moles become two, so $\Delta n_\mathrm{gas} = -2$. The piston comes in, and the air does work on the system:
$$ w = -\Delta n_\mathrm{gas}\,RT = +2 \times \qty{8.314}{} \times \qty{298.15}{}\;\mathrm{J} = \qty{+4.96}{kJ}. $$

*The stock.* $\Delta U = q + w = -91.80 + 4.96 = \qty{-86.84}{kJ}$.

*A look back.* The surroundings get 91.80 kJ as heat, although the stock of the mixture falls by only 86.84 kJ. The other 4.96 kJ came from the air that pushed (@fig:acc-ammonia).
:::

::: figure fig:acc-ammonia {fig=p3-02-ammonia-shrinks width=0.96}
Four moles of gas become two. The air pushes the piston in, and this work leaves again as heat.
:::

::: check chk:two-heat-capacities
1. One mole of helium gets 20 K warmer, once in a closed vessel and once under a free piston. How much heat does each take? Take 12.5 J/(mol K) for the closed one.
2. By how much does $U$ change in each of the two cases of question 1?
3. Is $C_p$ larger than $C_V$ also for a gas at 100 bar that is still nearly ideal? Is the difference larger there?
4. Chalk is heated, and carbon dioxide comes off: CaCO₃ → CaO + CO₂. Which is larger, $\Delta H$ or $\Delta U$?
5. A friend warms the air of a room of 50 m³ in winter. Which heat capacity should be used, and does all the warm air stay in the room?
:::

The stove, the ice and the tablet all work with one door for heat and one for work. In the last section we close the first door. Then the pump gets warm.
