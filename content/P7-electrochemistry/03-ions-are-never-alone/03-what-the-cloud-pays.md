---
title: What the cloud pays
---

An ion that sits in a cloud of the other sign sits comfortably. Its energy is lower than in clean water. How much lower? You could think that this needs a hard sum over all the charge in the haze. It needs one line, because the potential is already there.

## What the ion feels {#sec:com-what-it-feels}

The potential in @eq:com-cloud belongs to the ion *and* its cloud. The ion does not feel itself. So take away the bare ion, and look at what is left at the place $r \to 0$:
$$ \frac{z_\mathrm{B}e}{4\pi\varepsilon_\mathrm{r}\varepsilon_0}\cdot\frac{\mathrm{e}^{-r/\lambda_\mathrm{D}} - 1}{r} \;\longrightarrow\; -\frac{z_\mathrm{B}e}{4\pi\varepsilon_\mathrm{r}\varepsilon_0\lambda_\mathrm{D}}. $$ {#eq:com-cloud-at-ion}

Read the right side. It is the potential of the charge $-z_\mathrm{B}e$ at the distance $\lambda_\mathrm{D}$. *For the ion in the middle, the whole haze is as good as its charge on one ball at the Debye length.* Now the name "thickness" has a sharp meaning.

::: figure fig:com-charge-step-by-step {fig=p7-03-charge-step-by-step width=1}
An ion gets its charge in ten equal parts. The cloud grows with it. The bars show what the cloud pays back for each part: little for the first one, and most for the last.
:::

Is the energy then the charge times this potential? Not yet. The cloud is there because the ion is there. Bring the charge in small parts (@fig:com-charge-step-by-step). For the first part there is no cloud, and nothing is paid back. For the last part the cloud is nearly complete. On average it is half complete. So the energy is *half* of the product. You know the half from the charged border in Chapter 2 and from every capacitor.

::: derivation der:com-limiting-law (The root) {lean="none: follows from the law of the cloud"}
The electric energy of one ion in its cloud is
$$ w = \tfrac12\,z_\mathrm{B}e\cdot\left(-\frac{z_\mathrm{B}e}{4\pi\varepsilon_\mathrm{r}\varepsilon_0\lambda_\mathrm{D}}\right) = -\frac{z_\mathrm{B}^2e^2}{8\pi\varepsilon_\mathrm{r}\varepsilon_0\lambda_\mathrm{D}}. $$ {#eq:com-energy}
The chemical potential of an ion that counts for less is lower by $RT\ln\gamma_\mathrm{B}$. We say that the cloud is the *only* reason for it. Then $\ln\gamma_\mathrm{B} = w/(k_\mathrm{B}T)$, and with the yardstick $r_\mathrm{c}$ of @eq:com-reach
$$ \ln\gamma_\mathrm{B} = -z_\mathrm{B}^2\,\frac{r_\mathrm{c}}{2\lambda_\mathrm{D}}. $$ {#eq:com-two-lengths}
The length in the lower part goes with $1/\sqrt{I_m}$, so the whole goes with $\sqrt{I_m}$. With the number for water at 25 °C and the logarithm to the base ten,
$$ \lg\gamma_\mathrm{B} = -A\,z_\mathrm{B}^2\sqrt{I_m}, \qquad A = \qty{0.510}{}. $$ {#eq:com-limiting}
Here $I_m$ is the number in mol/kg.
:::

@eq:com-two-lengths is worth a second look. An activity coefficient, that odd factor in the tables, is half the ratio of two lengths (@fig:com-half-of-two-lengths). One length says how far a single charge reaches against the heat, 0.715 nm in water. The other says how far away the crowd stands. As long as the crowd is far away compared with the reach, an ion counts for nearly one.

::: figure fig:com-half-of-two-lengths {fig=p7-03-half-of-two-lengths width=1}
Two lengths, drawn to scale for three solutions. The upper bar is the reach $r_\mathrm{c}$ and the lower one is $\lambda_\mathrm{D}$. Half of their ratio is $-\ln\gamma$ for a single charge.
:::

A1 gave you this law with $A = 0.509$ and no reason (@law:act-limiting-law). Here is the reason. That we find 0.510 has no deep meaning. The two numbers take $\varepsilon_\mathrm{r}$ of water from different tables. No measurement of a salt went into either. You put in the charge of an electron, the temperature and how water weakens a field. Out comes how table salt behaves in thin solution. This theory of 1923 is called the **Debye-Hückel theory**.

::: example ex:com-price (The price of a cloud)
How much energy does the cloud take from one mole of single ions at 0.010 mol/kg? How much is $\gamma$?

*Solution.* $\ln\gamma = -0.715/(2 \times 3.045) = -0.1174$, so $\gamma = 0.889$. The energy is $0.1174\,RT = 0.1174 \times 2.479 = \qty{0.29}{kJ/mol}$. That is less than an eighth of $RT$.

*Second way.* $10^{-0.510\times\sqrt{0.010}} = 10^{-0.0510} = 0.889$.
:::

It is tiny. To melt one mole of ice takes twenty times as much, 6.01 kJ. We notice the 0.29 kJ/mol only because it sits in an exponent. The cell of the opening notices it as millivolts.

::: example ex:com-two-and-three (Two charges and three)
What are the activity coefficients of $\ce{Mg^2+}$ and of $\ce{La^3+}$ at the ionic strength 0.010 mol/kg?

*Solution.* The exponent of the single charge is −0.1174. For two charges it is four times as large, −0.470, and $\gamma = 0.625$. For three charges it is nine times as large, −1.057, and $\gamma = 0.35$.

*Look at the sizes.* An ion with three charges counts for a third in a solution that looks like tap water. The theory is at its limit here, as you saw in @sec:com-straight-line. The next section corrects the 0.35 to 0.40.
:::

::: figure fig:com-charges-two-and-three {fig=p7-03-charges-two-and-three width=1}
The activity coefficient of ions with one, two and three charges by the limiting law. The dashed lines have the correction of the next section, with a size of 0.50 nm. Computed.
:::

## Nobody has one ion {#sec:com-pairs}

A bottle with nothing but $\ce{Na+}$ does not exist, and no experiment gives $\gamma$ of one kind of ion. What a table has is the mean for the salt (@def:act-mean-activity-coefficient). For a salt with $\nu_+$ plus ions and $\nu_-$ minus ions in its formula it is
$$ \ln\gamma_\pm = \frac{\nu_+\ln\gamma_+ + \nu_-\ln\gamma_-}{\nu_+ + \nu_-}. $$ {#eq:com-mean}
Put the limiting law into it and use that the salt is neutral, $\nu_+z_+ = \nu_-|z_-|$. Then the sum of the squares becomes a product:
$$ \lg\gamma_\pm = -A\,|z_+z_-|\sqrt{I_m}. $$ {#eq:com-limiting-salt}
Try it with $\ce{CaCl2}$: $(1\times4 + 2\times1)/3 = 2$, and $|z_+z_-| = 2$.

## Back to the cell {#sec:com-back-to-the-cell}

The cell of the opening has hydrogen at the left and silver chloride at the right. By the law of Nernst, with activities, its voltage is
$$ E = E^\circ - \frac{2RT}{F}\ln\frac{m}{m^\circ} - \frac{2RT}{F}\ln\gamma_\pm, $$ {#eq:com-cell}
where $m^\circ$ is 1 mol/kg. The first two parts are the ion that counts for one. The last part is the gap, and the theory says how large it is: $\frac{2RT}{F}\cdot\frac{r_\mathrm{c}}{2\lambda_\mathrm{D}}$.

| $m$, mol/kg | measured, mV | if each ion counts for one, mV | gap, mV | the limiting law says, mV |
| --- | --- | --- | --- | --- |
| 0.001 | 579.09 | 577.30 | 1.79 | 1.91 |
| 0.002 | 544.18 | 541.68 | 2.50 | 2.70 |
| 0.005 | 498.40 | 494.59 | 3.81 | 4.27 |
| 0.01 | 464.12 | 458.98 | 5.14 | 6.03 |
| 0.05 | 385.79 | 376.28 | 9.51 | 13.49 |
| 0.1 | 352.33 | 340.66 | 11.67 | 19.08 |

::: figure fig:com-limit-tested {fig=p7-03-limit-tested width=1}
The gap of the cell against the root of the molality. Dots: measured [@bates1954]. Straight line: the limiting law, with no number fitted. The dots come to the line at the thin end and leave it on the other side. The dashed line has a size, from the next section.
:::

At 0.001 mol/kg the theory is right to an eighth of a millivolt, and at 0.1 it misses by more than seven. "Limiting law" is a good name. It is the *direction* in which all salts leave the value one, and not the road.

There is a small loop in this test, and you should see it. The number $E^\circ = \qty{222.34}{mV}$ is the voltage at $\gamma = 1$. Nobody can measure there. The authors drew their points to zero with the help of this theory. So here is a test without $E^\circ$. Subtract two rows. From 0.01 to 0.001 mol/kg the voltage goes up by 114.97 mV. Ions that count for one would give $2 \times 59.16 = \qty{118.32}{mV}$. The difference is 3.35 mV. The limiting law says 4.12, and with a size of 0.50 nm you get 3.37. The cloud passes.

::: figure fig:com-time-line-1923 {fig=p7-03-time-line-1923 width=1}
From Arrhenius to the cloud that moves. The years are those of the papers.
:::

How new was this in 1923? For more than thirty years chemists had known that strong acids and salts do not count for their full number. Many took it as a sign that a part of the salt had not fallen apart. With the ideas of Arrhenius that was a reasonable thought, and for vinegar it is right. Debye and Hückel turned the question round. *All of it is apart, and the ions hold each other back.*

::: check chk:what-the-cloud-pays
1. Why is the energy half of "charge times potential of the cloud"? Say it in one sentence without a formula.
2. The ionic strength gets four times as large. What happens to $\ln\gamma$, and what to $\gamma = 0.96$?
3. In a liquid with a smaller $\varepsilon_\mathrm{r}$, does the reach $r_\mathrm{c}$ get longer or shorter? Is the thin law good over a wider range there, or over a narrower one?
4. An activity coefficient of $\ce{HCl}$ is 0.80. A friend says: "So 20 percent of the acid is not split." Give one observation from this volume that speaks against it.
:::
