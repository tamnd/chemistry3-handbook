---
title: Three salts and four formulas
---

**A lab on paper.** You need the table below and a spreadsheet or a calculator with an $\mathrm{e}^x$ button. The numbers come from the data set of Volume A1. They were read from pages that are pictures. No person has compared them with the pages yet.

## The question

A formula without its end marked is half a formula. You find the end of four of them, for three salts. Then you give each salt a size of its own, and you ask what the size means.

::: lab lab:com-three-salts (Where do four formulas end?) {kind=data data=A1/hamer-wu-nacl materials=none}

The mean activity coefficients are for 25 °C [@hamer1972].

| $m$, mol/kg | $\ce{HCl}$ | $\ce{NaCl}$ | $\ce{KNO3}$ |
| --- | --- | --- | --- |
| 0.001 | 0.965 | 0.965 | 0.964 |
| 0.005 | 0.929 | 0.928 | 0.924 |
| 0.01 | 0.905 | 0.903 | 0.896 |
| 0.02 | 0.876 | 0.872 | 0.860 |
| 0.05 | 0.832 | 0.822 | 0.797 |
| 0.1 | 0.797 | 0.779 | 0.735 |
| 0.2 | 0.768 | 0.734 | 0.662 |
| 0.5 | 0.759 | 0.681 | 0.546 |

**Your work.**

1. Compute $\lambda_\mathrm{D} = \qty{0.3045}{nm}/\sqrt{m}$ for each row.
2. Compute $\gamma$ from the limiting law, $\ln\gamma = -\qty{0.715}{nm}/(2\lambda_\mathrm{D})$. Subtract the value of the table, and write the error in percent of the table. Do it for each salt.
3. Do the same with $\lambda_\mathrm{D} + \qty{0.50}{nm}$ in the place of $\lambda_\mathrm{D}$.
4. Do the same with the rule of Davies, $\lg\gamma = -0.509\,\bigl(\sqrt{m}/(1+\sqrt{m}) - 0.30\,m\bigr)$.
5. For each formula and each salt, find the two rows between which the error passes 1 percent.
6. Turn the law with a size round, $a = \qty{0.715}{nm}/(-2\ln\gamma) - \lambda_\mathrm{D}$. Compute $a$ for each row from 0.01 on. Does it stay the same?
7. Choose one $a$ for each salt, so that the errors up to 0.1 mol/kg are as small as you can make them. How far does this formula carry?

:::

Do your own work first. The rest of the page has our results.

## Compare

The errors in percent:

| $m$ | $\ce{HCl}$: limit, 0.50 nm, Davies | $\ce{NaCl}$: limit, 0.50 nm, Davies | $\ce{KNO3}$: limit, 0.50 nm, Davies |
| --- | --- | --- | --- |
| 0.001 | −0.1, 0.0, 0.0 | −0.1, 0.0, 0.0 | 0.0, 0.1, 0.1 |
| 0.005 | −0.9, −0.1, −0.2 | −0.8, 0.0, −0.1 | −0.4, 0.5, 0.3 |
| 0.01 | −1.7, −0.1, −0.3 | −1.5, 0.1, −0.1 | −0.8, 0.9, 0.7 |
| 0.05 | −7.6, −0.8, −1.3 | −6.4, 0.4, −0.1 | −3.5, 3.6, 3.1 |
| 0.1 | −13.4, −1.7, −1.9 | −11.4, 0.5, 0.3 | −6.1, 6.6, 6.3 |
| 0.5 | −42.6, −10.3, −3.3 | −36.0, 0.0, 7.7 | −20.1, 24.7, 34.4 |

::: figure fig:com-data-three-salts {fig=p7-03-data-three-salts width=1}
The three salts of the table with the limiting law. All of them begin on the line. Hydrochloric acid leaves it first, and potassium nitrate stays near it longest. Data from [@hamer1972].
:::

::: figure fig:com-data-residuals {fig=p7-03-data-residuals width=1}
The errors of the law with a size of its own for each salt. The grey band is 1 percent. The sizes are 0.60 nm for hydrochloric acid, 0.47 for table salt and 0.20 for potassium nitrate. Computed from [@hamer1972].
:::

**The limiting law fails downwards.** Its errors all have a minus. It takes too much from every salt, because its points let the haze come to the middle of the ion.

**The best salt for the wrong reason.** The limiting law holds longest for potassium nitrate. Do not say that potassium nitrate is the most ideal of the three. It is the *least* ideal: its $\gamma$ is the smallest. Two faults with opposite signs hide each other. The law forgets the size, and it also forgets that these ions like to stay together.

**A zero that means nothing.** In the row 0.5 the size of 0.50 nm is right for table salt to 0.0 percent. At 0.05 it was off by 0.4. A curve that crosses another one is right at the crossing. It is not right because of it.

**The three sizes.** Up to 0.1 mol/kg we get the best fit with 0.60, 0.47 and 0.20 nm. The ends of 1 percent are then at 0.15, 0.39 and 0.22 mol/kg. If you got 0.58 or 0.62 for the acid, you gave other rows more weight. The size of the acid is not constant (step 6), so the best value depends on the rows. The one for potassium nitrate is smaller than any distance between the ions can be (@sec:com-size-moves).

**The last digit.** At 0.001 mol/kg, half a unit in the last digit of $\gamma$ moves $a$ by 0.15 nm. At 0.1 mol/kg it moves $a$ by 0.004 nm. That is why step 6 starts at 0.01. Where the law is best, the table says least about the size.

## Change one thing

- Take the ends for 5 percent and not for 1. Which formula gains most?
- Fit $a$ and the slope of an extra line $b\,m$ in $\lg\gamma$ together, for hydrochloric acid up to 0.5 mol/kg. How much farther do you get for the price of one more number?
- The data set of Volume A1 has 30 rows for table salt, up to the full solution. At which molality is the limiting law wrong by a factor of two?
