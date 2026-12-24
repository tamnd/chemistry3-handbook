---
title: The ammonia of 1923
---

**A lab on paper, and the milestone of this volume.** You need a calculator with logarithms, or better a spreadsheet. The measured numbers come from the paper of Larson and Dodge. They were typed twice from pictures of the page, both times by a program, and no person has compared them with the paper yet.

## The question

Take the tables of heat. Compute the ammonia in the tube of 1923. Then say how sure you are, and what the tube can tell the tables. All that you learned in Chapters 3, 5, 8, 12 and 13 comes together on this page. You have seen our way through it in this chapter. Now walk it without us, with four points at once.

In 1923 a gas went slowly over a catalyst in a tube of iron. It had 76.2 percent of hydrogen, 23.5 percent of nitrogen and 0.3 percent of argon (@fig:sqz-gas-of-1923). The authors let it flow more and more slowly, until its share of ammonia no longer changed. They also came from the other side, with too much ammonia at the start [@larson1923].

::: figure fig:sqz-gas-of-1923 {fig=p3-13-gas-of-1923 width=0.9}
A thousand molecules of the gas of 1923: 762 of hydrogen, 235 of nitrogen and three of argon.
:::

This is a data set to analyse, and nobody should copy the experiment. A tube with hydrogen at 100 atmospheres and 450 °C is no home experiment and no school experiment. Carl Bosch reports that hydrogen took the carbon out of the steel of his first tubes until they burst, and that leaking hydrogen often caught fire by itself [@bosch1932]. It is work for a laboratory that is built for it.

::: lab lab:sqz-ammonia-1923 (Tables of heat against a tube of iron) {kind=data data=larson-dodge-1923}

The temperature is 450 °C, 723.15 K. For simplicity take one part of nitrogen to three parts of hydrogen. The share changes by about 1 percent of its value.

| $p$ in atm | $\ce{NH3}$ measured, percent | $\phi(\ce{N2})$ | $\phi(\ce{H2})$ | $\phi(\ce{NH3})$ |
| ------ | ------ | ------ | ------ | ------ |
| 10 | 2.04 | 1.003 | 1.002 | 1.000 |
| 30 | 5.80 | 1.010 | 1.007 | 1.000 |
| 50 | 9.17 | 1.017 | 1.011 | 0.999 |
| 100 | 16.35 | 1.036 | 1.023 | 0.994 |

The $\phi$ are from the equation of Peng and Robinson, computed for the mixture at balance.

1. **From 25 to 450 °C.** Start with $\Delta H^\circ = \qty{-91.80}{kJ/mol}$ and $\Delta S^\circ = \qty{-198.1}{J/(K mol)}$. $\Delta C_p$ of the reaction in J/(K mol) is −44.3 at 298 K, −39.4 at 400, −33.3 at 500, −27.5 at 600, −22.4 at 700 and −21.3 at 723 K. The mean of two neighbours times the step in $T$ gives a strip of the heat. The same mean times $\ln(T_2/T_1)$ gives a strip of the entropy. Add the strips, and find $\Delta H^\circ$ and $\Delta S^\circ$ at 723 K.
2. **The constant.** Compute $\Delta G^\circ$ and $K$ at 723 K.
3. **Ideal gases.** Solve @eq:sqz-root for the four pressures. One atmosphere is 1.01325 bar. By how many percent of its value does each miss?
4. **Real gases.** Compute $K_\phi$ for each row and solve again.
5. **Plot.** Take a copy of the empty sheet in @fig:sqz-milestone-page. Draw the misses of both theories against the pressure. Which row of points is steady, and which one walks? (Your misses are a little larger than those of @fig:sqz-enthalpy-that-fits. That figure uses the gas of 1923, with its argon.)
6. **Turn it round.** From each measured share compute $q$ with @eq:sqz-one-equation, and from it $K$, with your $K_\phi$. Take the mean of the four constants. Which shift of $\Delta_\mathrm{f}H^\circ$ of ammonia brings the table to this $K$?
7. **Compare.** Set your heat beside $-45.94 \pm \qty{0.35}{kJ/mol}$ of CODATA [@cox1989], and write one sentence that you could defend.
:::

::: figure fig:sqz-milestone-page {fig=p3-13-milestone-page width=1}
The sheet for step 5, with one point of each theory. The other six are your work.
:::

## Compare

Do your own work first.

**From 25 to 450 °C.** The areas are −13.94 kJ/mol and −30.5 J/(K mol). So $\Delta H^\circ = \qty{-105.74}{kJ/mol}$ and $\Delta S^\circ = \qty{-228.6}{J/(K mol)}$.

**The constant.** $\Delta G^\circ = \qty{+59.6}{kJ/mol}$ and $K = 5.0 \times 10^{-5}$. With finer steps it is $4.90 \times 10^{-5}$, so your few trapezoids cost 1.5 percent. Go on with 4.90.

**Ideal and real gases.**

| $p$ in atm | measured | ideal, percent | miss | $K_\phi$ | real, percent | miss | $K$ from the measured share |
| ------ | ------ | ------ | ------ | ------ | ------ | ------ | ------ |
| 10 | 2.04 | 2.20 | +8 | 0.990 | 2.21 | +8 | 4.14 × 10⁻⁵ |
| 30 | 5.80 | 6.09 | +5 | 0.970 | 6.18 | +7 | 4.25 × 10⁻⁵ |
| 50 | 9.17 | 9.44 | +3 | 0.948 | 9.65 | +5 | 4.33 × 10⁻⁵ |
| 100 | 16.35 | 16.18 | −1 | 0.891 | 16.87 | +3 | 4.49 × 10⁻⁵ |

**Plot.** The ideal row walks by nine percent and crosses zero shortly before 100 atmospheres. The real row lies too high everywhere and walks by five.

**Turn it round.** The mean of the four constants is $4.30 \times 10^{-5}$. The shift is
$$ \delta = \frac{RT}{2}\ln\frac{\qty{4.90}{}}{\qty{4.30}{}} = \frac{\qty{6.013}{}}{2} \times \qty{0.130}{} = \qty{+0.39}{kJ/mol}, $$
and the heat of formation becomes −45.51 kJ/mol. The 2 stands there because the equation makes two molecules. All 28 points together gave −45.55 (@sec:sqz-turned).

**What does not fit.** Look at your last column. The constants creep upwards, from 4.14 to 4.49. That is 8 percent, and the authors spoke of 3 at the most. For ideal gases it would be 20 percent, so $\phi$ has done most of the work, but not all of it. Is the rest a fault of the equation of Peng and Robinson? Of the analysis, at 10 atmospheres, where only one molecule in fifty is ammonia? This table cannot say. At other temperatures the creeping is smaller. We tell you so that you do not take the fit for more than it is.

**A sentence to defend.** For example: "At 450 °C the yields of 1923 ask for a heat of formation near −45.5 kJ/mol, a little outside the band of CODATA, if the entropies of the tables are right." If your sentence has the word "proves" in it, write another one.

## Change one thing

- Use only the point at 10 atmospheres and ideal gases. Which heat do you get? Is this a good idea?
- Suppose that the entropy is wrong and the heat is right. Which $\Delta S^\circ$ at 723 K brings $K$ to $4.30 \times 10^{-5}$?

**Our answers.** The point at 10 atmospheres gives $K = 4.17 \times 10^{-5}$ and a shift of +0.48 kJ/mol. The idea is good, since the gas hardly matters there. It is also dangerous, because now one gas analysis carries everything. The entropy would have to be −229.8 in the place of −228.7 J/(K mol). One unit in 229 does the same as 0.39 in 46. The two can be told apart only with points at other temperatures.
