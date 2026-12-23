---
title: The fall, counted in joules
---

When a teacher stirs zinc powder into blue copper sulfate, the beaker gets hot. Each mole of zinc gives out 218.7 kJ, and all of it ends as warmth in the room. Now let the same zinc react in a cell that drives a small motor, as on the right of @fig:ele-work-and-heat. Zinc goes into the water and copper comes out, as before. But the beakers stay almost at room temperature, and a weight goes up. How high can a mole of zinc lift it?

::: figure fig:ele-work-and-heat {fig=p2-11-work-and-heat width=1}
One mole of zinc, two ways. In the beaker all 218.7 kJ become heat. A perfect cell would turn 212.6 kJ into work, and only the small dark part of the bar would warm the room.
:::

The electrons know. A volt is one joule for each coulomb. A mole of zinc sends two moles of electrons through the wire, which is the charge $2F$, or 192,971 C. The meter of @sec:the-cell showed close to 1.10 V, so the electrons can do work of about 212 kJ. This lifts a car of 1000 kg to the roof of a house with seven floors, 22 metres up.

Now look in the tables of Chapter 4. The standard Gibbs energy of this reaction is $\Delta G^\circ = -147.06 - 65.49 = -212.55$ kJ/mol. That is the same number, and it came from a book without a single wire in it.

## Why they are the same {#sec:ele-why-the-same}

The cell runs best when it runs slowly. Let the motor hold back the current until it almost stops. Then nothing is lost in hot wires, and the total entropy of the cell and the room does not grow. This is the limit that no real cell reaches and that each cell can come close to.

::: derivation der:ele-gibbs (The work of a perfect cell) {lean="none: an energy balance and an entropy balance, with physics as the premise"}
Let one mole of the reaction run at constant temperature and pressure, and let it move $z$ moles of electrons. The charge $zF$ falls through the voltage $E$, so the cell does the electric work $zFE$.

*Energy.* The reaction gives out $-\Delta H$. A part of it leaves as work, so the rest, $-\Delta H - zFE$, goes to the room as heat.

*Entropy.* The room gains this heat divided by $T$, and the cell itself changes by $\Delta S$. In the perfect cell the sum of @eq:why-total is zero:
$$ \Delta S + \frac{-\Delta H - zFE}{T} = 0. $$
Multiply by $T$ and solve for the work: $zFE = -(\Delta H - T\Delta S)$. The bracket is the Gibbs energy, so
$$ \Delta G = -zFE. $$ {#eq:ele-gibbs}
:::

If the cell runs fast, the total entropy grows. Then more heat goes to the room and less work is left. So $-\Delta G$ is the most that a cell can give, and a lamp or a motor gets less.

This is also how we made the ladder. When $\ce{Cu^2+}$ takes its electrons from hydrogen, only one of the substances has a Gibbs energy of formation that is not zero, the copper ion with 65.49 kJ/mol. So $\Delta G^\circ = -65.49$ kJ/mol, and
$$ E^\circ = \frac{-\Delta G^\circ}{zF} = \frac{\qty{65490}{J/mol}}{2 \times \const[4]{F}} = \qty{0.339}{V}. $$

## Heights and areas {#sec:ele-heights-and-areas}

Now the question of the two silver ions gets its answer. In @fig:ele-energy-is-an-area the voltage is a height, the charge is a width, and the energy is the area. Write the equation twice, and the width doubles. The area doubles too. The height has no reason to change.

::: figure fig:ele-energy-is-an-area {fig=p2-11-energy-is-an-area width=0.8}
Copper gives electrons to silver ions, with the equation written once and written twice. The energy is the area, so it doubles. The voltage is the height, and it stays.
:::

Areas can be added, always. Heights can be added only when they have the same width. In a cell this is so, because each electron that leaves the left half enters the right one. But try it with iron.

::: example ex:ele-iron-steps (From iron(III) to the metal)
The ladder has $\ce{Fe^3+}$ to $\ce{Fe^2+}$ at 0.769 V and $\ce{Fe^2+}$ to $\ce{Fe}$ at −0.409 V. What is the potential of $\ce{Fe^3+ + 3e- -> Fe}$? The sum of the heights, \qty{0.360}{V}, is wrong. The first step has one electron and the second has two, so add the areas and divide by three:
$$ E^\circ = \frac{1 \times \qty{0.769}{V} + 2 \times (\qty{-0.409}{V})}{3} = \qty{-0.016}{V}. $$
:::

@fig:ele-iron-areas shows how the two areas nearly cancel. You can also see from it what acid does to an iron nail. Two electrons of an iron atom fall 0.409 V each on their way to $\ce{H+}$. The third one would have to climb 0.769 V, so acid does not get it. The nail becomes $\ce{Fe^2+}$, and the brown of rust needs something that pulls harder.

::: figure fig:ele-iron-areas {fig=p2-11-iron-areas width=1}
Two steps and the direct way. The number in each box is height times electrons, in volts. On the right the same total is spread over three electrons, so the height is almost nothing.
:::

## From a voltage to K {#sec:ele-from-e-to-k}

Chapter 5 turned a standard Gibbs energy into an equilibrium constant, with $\Delta G^\circ = -RT\ln K$. We have a second expression for the same energy.

::: derivation der:ele-k (An equilibrium constant from a voltage) {lean="none: two expressions for one energy are set equal; the statement about a flat battery comes with the Nernst equation"}
Under standard conditions @eq:ele-gibbs says $\Delta G^\circ = -zFE^\circ$. Set this equal to $-RT\ln K$ and divide by $-RT$:
$$ \ln K = \frac{zFE^\circ}{RT}. $$ {#eq:ele-k}
At 25 °C a factor of ten in $K$ costs $RT\ln 10/F = \qty{0.05916}{V}$ when one electron moves. So you can compute with powers of ten:
$$ \log K = \frac{z\,E^\circ}{\qty{0.05916}{V}}. $$ {#eq:ele-log-k}
:::

Voltages are small numbers, and constants grow fast. With two electrons a tenth of a volt already gives $K = 2400$. The three scales in @fig:ele-volt-to-gibbs run side by side, and everything to the right of zero runs by itself from standard conditions.

::: figure fig:ele-volt-to-gibbs {fig=p2-11-volt-to-gibbs width=1 interactive=volt-to-gibbs}
One fact on three scales, for reactions with two electrons at 25 °C. On the site you move the voltage and the number of electrons, and the three scales follow.
:::

::: example ex:ele-k (How much blue is left?)
For zinc and copper with \qty{1.1015}{V},
$$ \log K = \frac{2 \times \qty{1.1015}{V}}{\qty{0.05916}{V}} = \qty{37.24}{}, \qquad K = \qty{1.7}{} \times 10^{37}. $$
Give a solution of $\ce{Cu^2+}$ enough zinc, and let it end with 1 mol/L of $\ce{Zn^2+}$. Then $[\ce{Cu^2+}]$ at equilibrium is $1/K$, or \qty{5.8e-38}{mol/L}. That is one copper ion in 29 cubic kilometres of solution. A concentration like this has no meaning for a beaker. In plain words: all of it is gone.
:::

It works for reactions without any use as a battery, too. How much silver chloride dissolves in water? So little that you can hardly weigh it. But two rungs of the ladder know it.

::: example ex:ele-silver-chloride (A voltmeter for a salt that does not dissolve)
Let $\ce{AgCl}$ take an electron at 0.222 V, and let silver give it back at 0.799 V. The silver metal cancels, and the sum is
$$ \ce{AgCl(s) -> Ag+ + Cl-} \qquad E^\circ = \qty{0.222}{V} - \qty{0.799}{V} = \qty{-0.577}{V}. $$
With one electron $\log K = -0.577/0.05916 = -9.75$, so $K = 1.8 \times 10^{-10}$. Both ions have the same concentration in pure water, and its square is $K$. This gives \qty{1.3e-5}{mol/L}, or 1.9 mg of the salt in a litre. Chapter 10 calls this $K$ the solubility product.
:::

## A thermometer against a voltmeter {#sec:ele-two-tables}

Did we go around in a circle? Our ladder comes from Gibbs energies, so it is no wonder that it returns them. A real test needs a voltage that somebody measured and a Gibbs energy that needs no voltage. Roger Bates and Vincent Bower measured one such voltage with great care in 1954 [@bates1954]. In their cell hydrogen gives electrons to silver chloride:

$$ \ce{1/2 H2(g) + AgCl(s) -> Ag(s) + H+ + Cl-} $$

::: example ex:ele-two-tables (Two roads to one number)
*With heat.* The table of the committee CODATA gives enthalpies and entropies with their uncertainties [@cox1989]. For this reaction it gives \qty{-40.07}{kJ/mol} for the enthalpy and \qty{-62.44}{J/(mol K)} for the entropy. The Gibbs energy is
$$ \qty{-40.07}{kJ/mol} + \qty{298.15}{K} \times \qty{0.06244}{kJ/(mol K)} = \qty{-21.45}{kJ/mol}, $$
with an uncertainty of 0.15 kJ/mol. Divide by $-F$: the cell should show 0.222 V, give or take 0.002 V.

*With wires.* Bates and Bower found 0.22234 V, from 81 cells at 25 °C.
:::

Both roads end at the same place, and the voltmeter is a hundred times sharper. One caution: we did not check whether voltages of such cells also helped to fix the table of CODATA. If they did, the agreement is less of a surprise.

::: check chk:voltage-is-gibbs
1. The cell of copper and silver has $E^\circ = 0.460$ V. How much work can it do at most for one mole of copper, and how much for one mole of silver?
2. A reaction with $z = 1$ has $E^\circ = -0.059$ V. What is $K$? Does nothing at all happen when you mix the substances on the left?
3. Oxygen goes to water in two steps, by way of $\ce{H2O2}$. The ladder has 0.695 V for the first step and 1.763 V for the second, each with two electrons. Compute the potential for the whole way and compare it with the rung of oxygen and water.
4. "My cell gets warm while it runs, so it gives more than $-\Delta G$." What is wrong?
:::

All this holds for 1 mol/L of everything. A cell that runs uses up its $\ce{Cu^2+}$ and makes $\ce{Zn^2+}$, so after one minute it is not a standard cell any more. What does the meter show then?
