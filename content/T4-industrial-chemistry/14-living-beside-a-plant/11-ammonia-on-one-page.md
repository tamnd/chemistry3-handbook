---
title: Ammonia on one page
---

This is the last page of the volume, and it is yours. You take one plant from the molecule to the street. You need paper, a pocket calculator with a key for logarithms, and about an hour and a half.

**Nobody has tried it yet.** Before the release of the volume ten readers are to do this page with a clock, and write down their time and their mistakes. Until then this line stays here.

::: lab lab:rtk-the-ammonia-plant (Ammonia on one page) {kind=data data=P2/larson-dodge-1923 materials=none}

The plant makes ammonia, $\ce{1/2 N2 + 3/2 H2 <=> NH3}$. Everything here is a calculation on paper. Take one sheet, and draw three boxes on it, one for each part. Leave room below for a letter.

**Part 1. How much ammonia is there at equilibrium,** at 400 °C and 100 atm (101.3 bar)? The gas starts with one part of nitrogen and three of hydrogen. In the end the share $y$ of its molecules is ammonia. Then

$$ \frac{y}{(1-y)^2} = k , \qquad k = K\,\frac{p}{p^\circ}\cdot{\qty{0.25}{}}^{\qty{0.5}{}}\cdot{\qty{0.75}{}}^{\qty{1.5}{}} . $$ {#eq:rtk-share}

1. *Guess first.* I expect ______ percent of the molecules.
2. For one mole of ammonia the heat of the reaction at 25 °C is $-46.1$ kJ, the entropy is $-99.4$ J/K, and the change of the heat capacity is $-22.7$ J/K. Bring heat and entropy to 673 K. Take the heat capacity as fixed.
3. Compute $\Delta G^\circ$ and then $K$ (@eq:far-gibbs-constant).
4. Compute $k$ (@eq:rtk-share), and then $y = \bigl(2k+1-\sqrt{4k+1}\bigr)/(2k)$.
5. In 1923 Larson and Dodge measured this gas [@larson1923]. Compare. In which direction does your model miss? What do you expect at 300 atm?

| At 400 °C | 10 atm | 30 atm | 50 atm | 100 atm |
| :--- | --: | --: | --: | --: |
| measured, percent | 3.85 | 10.09 | 15.11 | 24.91 |
| the model, percent | 3.7 | 9.7 | 14.5 | yours |

**Part 2. Where can the plant work?**

6. Copy @fig:rtk-milestone-map, or put thin paper over it. Shade the field in which all three lines say yes.
7. Pick one point in your field. Write down its temperature and its pressure.
8. Which line is it closest to? What would change if this line moved?
9. How fast is the reaction at your point, compared with 450 °C? Take 100 kJ/mol for the hill, and $k_\mathrm{r} \sim \mathrm{e}^{-E/RT}$.

**Part 3. How good is a plant that takes 28 GJ for one tonne?** All of it comes from methane, which gives 802.3 kJ/mol when it burns.

10. If nothing is lost, 7/16 mol of methane makes 1 mol of ammonia: $\ce{7CH4 + 10H2O + 8N2 + 2O2 -> 16NH3 + 7CO2}$. Check the atoms.
11. How much methane does the equation need for one tonne of ammonia, in GJ?
12. When one mole of ammonia burns, it gives 316.6 kJ. How much energy is in one tonne?
13. Compute two efficiencies: the methane of the equation against the 28 GJ, and the energy in the ammonia against the 28 GJ. Which comparison is the fair one?
14. How much carbon dioxide belongs to one tonne, by the equation and for the whole plant?

**The letter.** Under each box write one sentence with a number and its unit. Then write *five sentences to a neighbour of this plant*: what goes in, what comes out, what is in the tank, what could go wrong, and whom one can ask.
:::

::: figure fig:rtk-milestone-map {fig=t4-14-milestone-map width=1}
The map for part 2, with three lines. The curve comes from the model of part 1. The place of the other two lines is our own choice: a rate of 29 percent of that at 450 °C, and 300 bar for the steel.
:::

## What you should find {#sec:rtk-page-found}

Cover this part until your sheet is full.

**Part 1.** At 673 K the heat is $-46.1 - 0.0227\times375 = -54.6$ kJ, and the entropy is $-99.4 - 22.7\,\ln(673/298) = -117.9$ J/K. So $\Delta G^\circ = -54.6 + 79.4 = +24.8$ kJ and $K = 0.012$. With 101.3 bar this gives $k = 0.40$ and $y = 0.233$, or 23.3 percent. Without step 2 it would have been 34.5 percent.

The measurement has 24.9 percent. The model gives *too little*, and the gap of 1.6 is larger than the scatter of such a measurement. Look along the row. At 10, 30 and 50 atm the measured value is 1.04 times the model, always the same. A factor that does not care about the pressure points to $K$, that is, to our three numbers and to the fixed heat capacity. At 100 atm the factor is 1.07. There something new begins: the molecules are so close that they feel each other, and the gas is no longer an ideal one (@sec:sqz-factor). At 300 atm the gap will be larger still.

**Part 2.** The field is a triangle with one bent side. It lies to the right of 400 °C, below 300 bar and above the curve, and it ends at about 540 °C. There is no single right point. *A point is right when it lies in the field and you can name the line that it is closest to.*

Say you took 450 °C and 200 bar. Then 23 percent are possible, and the closest line is the curve, about 95 bar below. At 425 °C the rate is 55 percent of that at 450, at 400 °C it is 29, and at 500 °C nearly three times as large. A better catalyst moves the upright line to the left. Then the same ammonia needs less pressure.

**Part 3.** One tonne of ammonia is 58,700 mol.

| | Computation | Result |
| :--- | :--- | --: |
| methane by the equation | $58{,}700\times7/16 = 25{,}700$ mol, times 802.3 kJ | 20.6 GJ |
| energy in the ammonia | $58{,}700$ mol times 316.6 kJ | 18.6 GJ |
| against the equation | 20.6/28 | 74 percent |
| against the product | 18.6/28 | 66 percent |
| carbon dioxide by the equation | 25,700 mol times 44.01 g | 1.13 t |
| carbon dioxide of the plant | $28\ \text{GJ}/802.3\ \text{kJ} = 34{,}900$ mol, times 44.01 g | 1.54 t |

The first comparison is the fair one for a plant that starts from methane. No plant can need less than 20.6 GJ on this way, so 100 percent is the best it could do. The second one counts something as a loss that no engineer can save.

**The letter** has no right answer either. Test yours with five questions.

1. Would somebody without chemistry understand each word?
2. Does it name the substance in the tank, and what it does to the eyes and the lungs [@njammonia2016]?
3. Is there one number in it, and does it have a scale?
4. Does it say what is *not* known?
5. Does it say whom to ask, and what to do in an alarm: follow the authority of the place?

Write down your time: ______ minutes. Which step took longest?

## Twenty points {#sec:rtk-page-points}

Each part has six points, and the letter has two.

| Points | For |
| --: | :--- |
| 2 | the number, with its unit |
| 2 | the comparison with a measurement, a line or a limit |
| 1 | the reason |
| 1 | one limit of the model |

A lost point is a hint where to read again.

- *Part 1, the number:* how far this reaction goes (@sec:hab-how-far), and Volume P2 on $K$ and the heat (@eq:far-gibbs-constant). *The comparison and the limit:* the same table of 1923 as a lab (@lab:hab-against-1923), and Volume P3 on it (@sec:sqz-three-tables).
- *Part 2, the lines:* the four sides of the window (@sec:hab-four-sides), why nobody works in the cold (@sec:sqz-cold), and what stops the size of a plant (@sec:fed-what-stops).
- *Part 3, the equation:* the hydrogen from methane (@sec:rfm-two-carbons). *The two efficiencies:* the energy of one tonne, added up (@sec:hab-energy).
- *The letter:* what a neighbour must be told (@sec:rtk-must-be-told).

Here the volume ends. It began with atoms from the earth, and it ends with a sheet of paper that somebody next door can read.
