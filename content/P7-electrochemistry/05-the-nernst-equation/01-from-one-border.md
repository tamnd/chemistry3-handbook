---
title: From one border
---

A silver strip stands in water with silver ions, 0.01 mol in a litre. Ions of the water land on the metal and take an electron. Atoms of the metal leave as ions and give their electron back. Both happen all the time, equally often, and the meter stands still.

Now somebody takes away nine of ten ions in the water. What do the others do?

## Nine of ten are gone {#sec:nst-nine-of-ten}

At the first moment nothing is new for the atoms in the metal. They leave as often as before. But fewer ions land, because there are fewer of them. So more silver goes than comes, and each atom that goes leaves an electron behind. The metal gets more negative.

This slows down the ions that want to go. It also helps those that want to land. After a short time the two are equal again. Both crowds are thinner now, and the metal has a lower potential.

::: figure fig:nst-tenth-of-the-ions {fig=p7-05-tenth-of-the-ions width=1}
A silver strip in three moments. Left: at rest. Middle: nine of ten ions of the water are gone, and fewer land than leave. Right: at rest again. The metal has a few electrons more, and its potential is 59 mV lower. The numbers of arrows are invented.
:::

::: example ex:nst-price-of-rest (What the new rest costs)
The potential falls by 59.2 mV. The border holds about 20 µF on each square centimetre (@def:lay-double-layer).

*Charge.* $20 \times 0.0592 = 1.2\ \text{µC}$ on each square centimetre.

*Silver.* $1.2\times10^{-6}/96{,}485 = 1.2\times10^{-11}$ mol. That is 1.3 ng.

*Compare.* One millilitre of the thin solution still has $1\times10^{-6}$ mol of silver ions. One in 80,000 of them came from the strip. The meter reacts, and the solution has hardly noticed.
:::

A meter that moves by 59 mV because of a nanogram is a good witness. But why 59, and why the same number for silver, for iron and for hydrogen? For this we need the traffic only at its end, when it is equal. The law for that is already in your hands.

## One step, one law {#sec:nst-one-step}

::: derivation der:nst-from-one-border (The law of Nernst from one border)
*The question.* A metal M stands in a solution of its ions $\ce{M^{z+}}$ with the activity $a$. How does its potential depend on $a$?

*Who crosses.* The ion crosses this border, and the electron does not. So at rest the ion has the same electrochemical potential on both sides, by @law:sit-equal-at-rest:
$$ \mu^\circ_\text{water} + RT\ln a + zF\varphi_\text{water} = \mu_\text{metal} + zF\varphi_\text{metal}. $$ {#eq:nst-two-sums}
The pure metal has no concentration that could change. So $\mu_\text{metal}$ is a constant.

*Solve for the step.*
$$ \varphi_\text{metal} - \varphi_\text{water} = \frac{\mu^\circ_\text{water} - \mu_\text{metal}}{zF} + \frac{RT}{zF}\ln a. $$
The first part is the unknown number of @sec:sit-not-apart. The second part is new, and we know everything in it.

*Ask the meter.* The potential $E$ of the electrode is measured against a hydrogen electrode that nobody touches (@def:sit-hydrogen-scale). All its steps are constant, and so is the step where the copper wire meets our metal. Put every constant together into one, and call it $E^\circ$:
$$ E = E^\circ + \frac{RT}{zF}\ln a. $$ {#eq:nst-metal}

*Read it.* $E^\circ$ is the potential at $a = 1$, because there the logarithm is zero. We cannot compute it, for it holds the parts that nobody can take apart. We can measure it, and @sec:nst-line-to-zero does so.
:::

::: lean der:nst-from-one-border
**A computer checked this.** Lean checked that equal electrochemical potentials on both sides and the formula for the step say the same, for each charge number that is not zero. It also checked that only the quotient of two activities counts: from $a_1$ to $a_2$ the potential changes by $(RT/zF)\ln(a_2/a_1)$. That the two sides are equal at rest went in as it is, and so did the constant steps in $E^\circ$.
:::

In the traffic nine of ten ions had to go before the potential moved by 59 mV. Here you see why it is a *factor* and not an amount that counts. An ion has $RT\ln a$ as its chemical part. A tenth of the ions means the same loss each time, $RT\ln10 = \qty{5.7}{kJ/mol}$. The charge part must make up for it, and that is a fixed number of volts.

::: figure fig:nst-path-to-the-law {fig=p7-05-path-to-the-law width=1}
The sum for one mole of silver ions in the metal and in the water, before and after the dilution. The chemical part in the water sinks by 5.7 kJ/mol. The sums are level again when the metal has sunk by 59 mV. The heights are not to scale.
:::

## Not only metals {#sec:nst-not-only-metals}

In a platinum wire no platinum ion crosses. If the water has $\ce{Fe^2+}$ and $\ce{Fe^3+}$, electrons cross instead. The same three lines work for them. The electrons in the platinum must have the same electrochemical potential as the electrons that the two irons exchange:
$$ \tilde\mu(\ce{Fe^3+}) + \tilde\mu_\mathrm{e} = \tilde\mu(\ce{Fe^2+}). $$
Each iron brings its own $RT\ln a$, and they stand on opposite sides. So the *ratio* comes under the logarithm.

You can do this for each half reaction. Write it so that it takes electrons, $\text{ox} + z\,\ce{e-} \rightarrow \text{red}$, and put all activities of the right side over those of the left side.

::: law law:nst-one-electrode (The law of Nernst for one electrode) {evidence=lab:nst-within-a-millivolt lean="none: a law of nature; the derivation starts from equal electrochemical potentials"}
An electrode at rest, at which one half reaction with $z$ electrons can run both ways, has the potential
$$ E = E^\circ - \frac{RT}{zF}\ln\frac{a_\text{red}}{a_\text{ox}}. $$ {#eq:nst-one-electrode}
This is the **Nernst equation** for one electrode. Pure solids and liquids have the activity one. A gas counts with its pressure over 1 bar. If a formula has two of a particle, its activity is squared.
:::

::: figure fig:nst-kinds-of-border {fig=p7-05-kinds-of-border width=1}
Four borders and who crosses them. The law is the same in each row. What stands under the logarithm depends on the half reaction. The gas counts with $p/p^\circ$, and $p^\circ$ is 1 bar.
:::

::: example ex:nst-three-electrodes (Three electrodes at 25 °C)
*Silver in silver ions with $a = 0.010$.* The strip is at $0.799 + 0.0592 \times \lg 0.010 = 0.799 - 0.118 = \qty{0.681}{V}$.

*Platinum in water with ten $\ce{Fe^3+}$ for each $\ce{Fe^2+}$.* $0.770 + 0.059 = \qty{0.829}{V}$. Both irons can be rare. Their ratio counts.

*Platinum with hydrogen of 1 bar at pH 7.* $0 + 0.0592 \times (-7) = \qty{-0.414}{V}$. "Zero volts for hydrogen" belongs to pH 0.
:::

::: figure fig:nst-check-sign {fig=p7-05-check-sign width=1}
For question 1. Four lines for the potential of an electrode against the logarithm of one activity. All other activities are one.
:::

Three conditions stand in the law, and they are easy to lose. *At rest:* when a current runs, the potential is another one, and Chapter 7 says by how much. *Both ways:* the reaction must run quickly in both directions. Platinum in water with oxygen has a half reaction on paper, but its traffic is so thin that any trace of another substance decides the potential. *One half reaction:* if two of them run at one metal, the metal can obey only one. Chapter 12 lives from this case, and its name is rust.

::: check chk:from-one-border
1. Which line of @fig:nst-check-sign belongs to silver in silver ions, which one to copper in copper ions, and which one to silver chloride in chloride ions? What could the last line be?
2. The silver strip of the example gets twice as large. What happens to its potential, and what to the nanogram?
3. A solution has 0.001 mol/L of $\ce{Fe^2+}$ and as much $\ce{Fe^3+}$. You pour in the same volume of water. What does the platinum show then?
4. In the derivation nobody mentions how fast ions land and leave. Is that a fault?
:::
