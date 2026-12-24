---
title: Air in the Water
---

Two labs with tables. You need a pencil, a ruler and a calculator, and you touch no substance.

## The most that water can hold {#sec:rdx-air-table}

::: lab lab:rdx-air-in-the-water (Air in the water) {kind=data data=oxygen-in-water}

The table has the oxygen in fresh water that has been in contact with air for long enough, at a pressure of 760 mmHg (101.3 kPa). It comes from the US Geological Survey, which computed it with equations of Benson and Krause [@rounds2020].

| Temperature, °C | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Oxygen, mg/L | 14.62 | 12.77 | 11.29 | 10.08 | 9.09 | 8.26 | 7.56 | 6.95 |

1. *Guess.* Before you draw: is it a straight line? What would a straight line say about water at 90 °C?
2. *Draw* the eight points, and a smooth curve through them.
3. *Compute.* A bottle of 200 mL is titrated with thiosulfate of 0.0250 mol/L. How many millilitres does saturated water need at 5 °C, and how many at 30 °C?
4. *The fish.* A fish breathes the same volume of water in both rivers. How much more oxygen passes its gills in the cold one?
5. *A town in the mountains.* At 20 °C and 700 mmHg the same source gives 8.36 mg/L. Divide by the value of the table, and divide the pressures. Which law do you recognise, and why is there a small difference between the two numbers?
6. *Your own river.* A sensor shows 10.4 mg/L at 25 °C at noon. Is the sensor broken?

:::

::: figure fig:rdx-lab-points {fig=a1-08-data-lab-points width=1}
The eight points with a straight line through the first and the last, and with a smooth curve. Look at it after you have drawn your own.
:::

**Compare.** The points bend (@fig:rdx-lab-points). From 0 to 5 °C the water loses 1.85 mg/L, and from 30 to 35 °C only 0.61. The straight line from the first to the last point falls by 0.219 mg/L for each degree and reaches zero at 67 °C. So it would say that water at 90 °C holds less than nothing. A line that is good between two points says nothing about a place far outside.

The bottle needs 12.8 mL at 5 °C and 7.6 mL at 30 °C. The cold river brings 69 percent more oxygen past the gills.

In the mountains $8.36/9.09 = 0.920$ and $700/760 = 0.921$. The amount follows the pressure of the air, which is Henry's law. A small difference stays, because the water vapour in the air takes a part of the pressure, and this part does not get smaller in the mountains.

The sensor need not be broken. At noon green plants make oxygen faster than it can leave, and the water holds 126 percent of the table. Come back before sunrise and look again.

**Change one thing.** Use another bottle, 300 mL, and find the concentration of thiosulfate with which a millilitre again means 1 mg/L. (You should get 0.0375 mol/L.)

## Is it six? {#sec:rdx-six-section}

The table of @sec:rdx-account says that one dichromate ion takes six electrons. How does anybody know? You can count the electrons by themselves, as charge.

::: lab lab:rdx-is-it-six (Is it six?) {kind=data data=srm-certificates}

NIST tested the dichromate of its bottle in two ways [@srm136f]. In one, a current made iron(II) in the vessel, and this iron gave its electrons to the dichromate. Current and time give the charge. In the other, no current ran. The dichromate met arsenic(III) in excess, and cerium(IV) counted the rest. (Arsenic compounds are strong poisons. This is a report from a laboratory for standards and nothing to repeat.) The certificate combines the two into one value: 99.9954 % ± 0.0044 % as potassium dichromate. It uses $M = \qty{294.1846}{g/mol}$ and $F = \qty{96485.336}{C/mol}$.

1. How much charge does a portion of 0.2500 g take, if six electrons go to each ion?
2. Suppose that somebody believes in five electrons, and reads the *same* charge. What percentage would they write on the certificate? And with seven, and with three?
3. Which of these results can be thrown out at once, without a second method?
4. What would have to be true of the salt for seven to be the right number? How does the second method help?

:::

**Compare.** With six electrons the charge is
$$ \frac{\qty{0.2500}{} \times \qty{0.999954}{}}{\qty{294.1846}{}} \times 6 \times \qty{96485.336}{} = \qty{491.9}{C}. $$
With five the same charge would need 120.0 percent of dichromate in the bottle, and with three 200.0 percent. No bottle holds more than itself, so all numbers below six are out. With seven the salt would be 85.7 percent pure. That is possible in principle. But then a seventh of a salt that crystallises well and meets all tests of purity would have to be something else that takes no electrons at all.

Now the second method. It has no ammeter and no clock. It weighs a different substance and counts with another one. Two ways that share only the law of the account agree so well that NIST puts an uncertainty of 0.0044 percent on their mean. This is what a good test of @law:rdx-electron-count looks like.

**Change one thing.** Do question 2 for iron(II). If somebody believed that it gives two electrons, what would a pure iron salt look like on the certificate? (Like a salt with 50 percent of iron(II).)
