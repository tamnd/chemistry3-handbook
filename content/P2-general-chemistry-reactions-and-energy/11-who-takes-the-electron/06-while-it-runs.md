---
title: While it runs
---

Think of two beakers with 50 mL each, 1 mol/L of $\ce{Zn^2+}$ on the left and 1 mol/L of $\ce{Cu^2+}$ on the right. A small lamp joins the metals, and nobody touches them for a week. At the end the lamp still shines, and the blue is pale. More than half of the copper ions are metal now, 62 percent of them. So the meter must show something like half of 1.10 V.

It shows 1.08 V.

Four days later the beaker has almost no colour, only 3 percent of the ions are left, and the meter still shows 1.05 V. Eight hours after that the lamp is out. We did not sit beside this cell. A program did, and @fig:ele-battery-runs-down shows what it wrote down.

::: figure fig:ele-battery-runs-down {fig=p2-11-battery-runs-down width=1}
A simulated cell that lights a lamp. The colour of the copper beaker fades from the first day on. The voltage hardly moves, and then it falls to zero in one night.
:::

Two things ask for a reason. Why does the voltage hold for so long? And what tells the reaction to stop?

## The price of one more ion {#sec:ele-nernst}

A voltage is a Gibbs energy for each charge, so look at the Gibbs energy. Chapter 5 found how it changes with the mixture: $\Delta G = \Delta G^\circ + RT\ln Q_\mathrm{r}$. For our cell $Q_\mathrm{r} = [\ce{Zn^2+}]/[\ce{Cu^2+}]$, and it grows with each ion that lands.

::: derivation der:ele-nernst (The voltage of any mixture) {lean="none: two equations are put together and divided by one number"}
Nothing in @der:ele-gibbs needed 1 mol/L. So $\Delta G = -zFE$ holds for each mixture on the way, and $\Delta G^\circ = -zFE^\circ$ is the same sentence for the standard one. Put both into the equation of Chapter 5:
$$ -zFE = -zFE^\circ + RT\ln Q_\mathrm{r}. $$
Divide by $-zF$, and the law below stands there.
:::

::: law law:ele-nernst (The Nernst equation) {evidence=lab:ele-bates-bower lean="none: a law of nature; the derivation starts from the Gibbs energy of a mixture"}
A cell whose reaction moves $z$ electrons and has the quotient $Q_\mathrm{r}$ shows, while no current flows,
$$ E = E^\circ - \frac{RT}{zF}\ln Q_\mathrm{r}. $$ {#eq:ele-nernst}
At 25 °C this is $E = E^\circ - \dfrac{\qty{0.05916}{V}}{z}\log Q_\mathrm{r}$.
:::

The name is that of Walther Nernst. With $z = 1$ a factor of ten in the quotient costs 59.2 mV, and with $z = 2$ half of it.

::: example ex:ele-nernst (Little copper, much zinc)
In the third question of "Are you ready?" the cell had 0.010 mol/L of $\ce{Cu^2+}$ and 1.0 mol/L of $\ce{Zn^2+}$, so $Q_\mathrm{r} = 100$ and $\log Q_\mathrm{r} = 2$:
$$ E = \qty{1.1015}{V} - \frac{\qty{0.05916}{V}}{2} \times 2 = \qty{1.042}{V}. $$
:::

This is the reason why the voltage holds. The logarithm hardly notices what you see with your eyes. When half of the copper ions are gone, the quotient is 3 and the meter has lost 14 mV. When 99 percent are gone, the quotient is 199 and it has lost 68 mV. On the left of @fig:ele-nernst-line this is a gentle slope. To lose the whole 1.10 V the quotient must grow by 37 factors of ten.

::: figure fig:ele-nernst-line {fig=p2-11-nernst-line width=1}
The Nernst equation for zinc and copper, computed. In the logarithm it is a straight line. The dashed box on the right is the part that you see on the left.
:::

And why is the end so sudden? The first 90 percent of the ions keep the lamp alight for ten days, and they make one factor of ten in $[\ce{Cu^2+}]$. The next 9 percent make another one in a single day. The factor after that takes two hours and a half, and the next one a quarter of an hour. The factors come faster and faster, and each costs the same 30 mV.

::: simulation sim:ele-run-down (A cell until it is flat) {sim=run-down}
The program knows the Nernst equation and Ohm's law, $I = E/R$, with 110 ohm for the lamp and the rest of the circuit. The charge that passes changes the two concentrations, these change the voltage, and the voltage changes the current. It takes small steps until the voltage is zero. Change the resistor, the concentrations or a metal, and look at which of them moves the end.
:::

Do not believe the last part of the curve too literally. There are $3.0 \times 10^{22}$ copper ions in the beaker at the start. When the last one is left, the quotient has grown by 23 factors of ten and the equation still gives 0.43 V. Below that there is no ion for the equation to speak about. A real cell is dark long before. The ions close to the strip run low first, and the liquid itself resists the current. So a real battery sags where ours stands firm.

## Flat {#sec:ele-flat}

When does the voltage reach zero? There is a neat way to see it.

::: derivation der:ele-flat (A flat cell is at equilibrium)
By @eq:ele-k the standard voltage is $E^\circ = \dfrac{RT}{zF}\ln K$. Put this into @eq:ele-nernst:
$$ E = \frac{RT}{zF}\left(\ln K - \ln Q_\mathrm{r}\right). $$ {#eq:ele-distance}
The factor in front is not zero. So $E = 0$ exactly when $\ln Q_\mathrm{r} = \ln K$, and since no two numbers have the same logarithm, exactly when $Q_\mathrm{r} = K$.
:::

::: lean der:ele-flat
**A computer checked this.** Lean checked all three cases: $E$ is zero exactly when $Q_\mathrm{r} = K$, positive exactly when $Q_\mathrm{r}$ is smaller, and negative exactly when it is larger. It took @eq:ele-nernst and @eq:ele-k as given. A voltmeter tests those two, and it must hardly draw a current.
:::

Read the equation once more. The meter shows how far the mixture is from equilibrium, on a scale of logarithms. A new battery is a reaction that was kept from its equilibrium by the lack of a wire. A flat one has arrived. If $Q_\mathrm{r}$ is larger than $K$, the voltage is negative and the electrons go the other way.

::: pitfall pit:ele-no-electrons-lost (A flat battery has not lost its electrons)
"The battery is empty, its electrons are used up." Count them. Each electron that left the zinc went through the lamp and sits in a copper atom on the other strip. The cell has as many as on the first day, and its mass is the same. The lamp did not eat electrons. It took their energy.
:::

## A cell from one metal {#sec:ele-one-metal}

The equation makes a strange offer. Take the same metal twice. Then $E^\circ$ is zero, and there should be a voltage all the same, as long as the two solutions are different. @fig:ele-concentration-cell shows it with copper.

::: figure fig:ele-concentration-cell {fig=p2-11-concentration-cell width=1}
Copper against copper. The pale side gains ions and the blue side loses them, so the two solutions move toward each other. The change of the strips is drawn far too large.
:::

::: example ex:ele-concentration-cell (59 millivolts from nothing but water)
On the left there is 0.010 mol/L of $\ce{Cu^2+}$, on the right 1.0 mol/L. The reaction takes an ion from the right and gives one to the left, so $Q_\mathrm{r} = 0.010/1.0$ and $\log Q_\mathrm{r} = -2$:
$$ E = 0 - \frac{\qty{0.05916}{V}}{2} \times (-2) = \qty{0.0592}{V}. $$
It ends when both beakers have the mean, 0.505 mol/L.
:::

What drives this cell? No new substance is made. For each copper atom that dissolves on one side, one is made on the other. You could pour the two solutions together and get the same end without any wire. It is mixing, and nothing else. Mixing spreads the ions over more places, and the entropy of Chapter 4 grows. Here it goes through a wire on the way, and it could turn a tiny motor.

## A meter for acid {#sec:ele-ph-meter}

Now use hydrogen instead of copper. The half $\ce{2H+ + 2e- -> H2}$ with 1 bar of the gas has the potential 0 at 1 mol/L of $\ce{H+}$. At any other concentration @eq:ele-nernst gives

$$ E = \qty{0.05916}{V} \times \log\frac{[\ce{H+}]}{\qty{1}{mol/L}} = -\qty{0.05916}{V} \times \mathrm{pH}. $$

A voltmeter reads the pH of Chapter 8, and 59 mV are one unit. Nobody carries a bottle of hydrogen to a swimming pool, though. The instrument in @fig:ele-ph-meter has a bulb of thin glass instead. Its two surfaces take up $\ce{H+}$ from the liquids that they touch. If the inside has pH 7 and the outside does not, a voltage lies across the glass. It follows the same law, with nearly the same 59 mV.

::: figure fig:ele-ph-meter {fig=p2-11-ph-meter width=1}
A pH meter in section, and its ideal voltage at 25 °C. The wires are silver with a coat of silver chloride. In the shop both tubes are often one inside the other, and the instrument looks like a pen.
:::

The factor $RT/F$ has a temperature in it. At 37 °C a unit of pH is 61.5 mV, so a good meter has a thermometer too. And a mistake of one millivolt is 0.017 units, while a mistake of one unit of pH is a factor of ten in $[\ce{H+}]$. Logarithms forgive the instrument and not the chemist.

## The coins again {#sec:ele-coins}

In the opening a layer of zinc, wet card and copper gave a little more than 0.6 V, and @sec:the-potential-table could not say why. The card is not a standard solution. Now we can correct for that.

::: estimate est:ele-coins (The rungs in a wet card)
Take pH 3 for salt water with a splash of vinegar. The zinc ions come only from the coin itself, so guess $10^{-4}$ mol/L of them. The half of hydrogen then stands at
$$ \qty{-0.05916}{V} \times 3 = \qty{-0.177}{V}, $$
and the half of zinc at
$$ \qty{-0.762}{V} + \frac{\qty{0.05916}{V}}{2} \times (-4) = \qty{-0.880}{V}. $$
The difference is \qty{0.70}{V}.
:::

Are guesses good enough here? A factor of ten in the zinc ions moves the answer by 30 mV, and a factor of ten in $\ce{H+}$ by 59 mV. A third guess is hidden: we took hydrogen of 1 bar at the copper, as if its bubbles had pushed the air away. Still, $\ce{H+}$ can explain a layer of 0.6 V, with a little lost on the way. Oxygen could give 1.93 V, as @fig:ele-coin-rungs shows, and the coins never come near it. That does not say that oxygen takes no electrons at all. It is slow at a copper surface, and a slow half cannot feed a lamp by itself. A meter takes far less current than a lamp, so @lab:ele-four-cups puts the claim of $\ce{H+}$ to a test.

::: figure fig:ele-coin-rungs {fig=p2-11-coin-rungs width=0.8}
Three rungs of the ladder, for 1 mol/L and for the wet card with pH 3 and a guess of $10^{-4}$ mol/L of zinc ions. Minus is at the top.
:::

One clue from the museum is left. The lamp grows faint while the card dries, and it recovers when you wet it. The rungs are not to blame for this. Ions need water to move, and a dry card is a cell without a bridge.

::: check chk:while-it-runs
1. A cell of copper with 1.0 mol/L of $\ce{Cu^2+}$ and silver with 0.10 mol/L of $\ce{Ag+}$ runs by $\ce{Cu + 2Ag+ -> Cu^2+ + 2Ag}$, with $E^\circ = 0.460$ V. What does the meter show?
2. You need 2.0 V and have only zinc and copper. Can you reach it in one cell by making the $\ce{Zn^2+}$ solution thinner?
3. Two copper strips stand in 0.10 mol/L and 0.0010 mol/L of $\ce{Cu^2+}$. How large is the voltage, and which strip gets heavier?
4. The cell is flat. Do zinc atoms still go into the solution?
:::

So a voltage from a table and a voltage on a meter differ by a logarithm. This can be turned around: measure at several concentrations, take the logarithm away, and you get the number for the table. Bates and Bower did it, and you can repeat it with their readings in @lab:ele-bates-bower.
