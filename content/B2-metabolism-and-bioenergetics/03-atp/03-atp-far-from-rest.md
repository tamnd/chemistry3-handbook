---
title: ATP Is Far from Rest
---

## A deep fall and a high hill {#sec:adp-deep-and-high}

Back to the glass of water. ATP lies more than 30 kJ/mol above its products, and it stays there. Is this not strange? A stone on a slope rolls down.

It is a stone in a hollow, with a wall in front of it. The four minus signs that push ATP apart are also a fence. A water molecule comes with the free pair of its oxygen, and the oxygen atoms of the phosphates stand around the phosphorus and push it off. To get through one needs a lot of energy at one place, and in water at room temperature this happens seldom (@fig:adp-long-wait).

::: figure fig:adp-long-wait {fig=b2-03-long-wait-low-fall width=1}
The fall says how far, and the hill says how fast. The enzyme lowers the hill on the road to the partner. The two ends stay where they are. The heights of the hills are drawn and not measured.
:::

Two numbers, two questions. $\Delta G$ is the difference between the ends. It says which way, and how far. The hill between them says how fast (@sec:hil-far-and-fast). Nothing in the first number tells you the second one.

For a coin this is the best thing that could happen. If the hill were low, ATP would be gone before it reached a partner. If the fall were small, nobody would take it. ATP is worth much *and* it waits, and an enzyme decides when the wait is over. A coin should have both.

How long does it wait in the body? A person has about 0.1 mol of ATP in all, which is 50 g. In a day about 100 mol are made and used, or 50 kg [@wikipediaatp2026]. So each molecule is used and built again about 1000 times in a day of 86 400 seconds. This makes 86 seconds for one round, a minute and a half. Nobody carries 50 kg of ATP about. The same few grams run in a circle.

## Where would it stop? {#sec:adp-where-rest}

You know the number for the ends when all stand at 1 mol/L. *What would the cell look like if the reaction were allowed to run until it rests?*

::: example ex:adp-how-far (How far away is rest?)
At rest $\Delta G = 0$, and the quotient $[\text{ADP}][\text{P}_\mathrm{i}]/[\text{ATP}]$ is $K'$. How large is it at 37 °C, and how far is a cell of *E. coli* from it?

*Estimate.* Each factor of ten is 5.94 kJ/mol. In 30.5 there are a little more than five of them. So $K'$ is a little above $10^5$.

*Solution.* $K' = e^{30.5/2.579} = 1.4 \times 10^5$. The unit is mol/L, because two concentrations stand above and one below. In the bacterium there are 9.6 mmol/L of ATP, 0.56 of ADP and 20 of phosphate:

$$ Q = \frac{(\qty{0.56}{} \times 10^{-3})(20 \times 10^{-3})}{\qty{9.6}{} \times 10^{-3}} = \qty{1.17}{} \times 10^{-3} . $$

The distance is $K'/Q = 1.4 \times 10^5 / 1.17 \times 10^{-3} = 1.2 \times 10^8$.

*Check.* $RT\ln(1.2 \times 10^8) = 2.579 \times 18.6 = 48$ kJ/mol. This is the size of $\Delta G$ in this cell, as @eq:fre-distance says.

*What if* the cell were at rest and still had 20 mmol/L of phosphate? Then ADP would stand to ATP as $1.4 \times 10^5 / 0.020$, or seven million to one. A bacterium with a room of one cubic micrometre has six million molecules of ATP now. It would have about one left.
:::

A hundred million times away from rest: that is the state of a living cell. Take a moment with @fig:adp-hundred-million. The −30.5 is only the part from rest to the middle of the scale, where the quotient is 1 mol/L. The cell itself adds the other part when it keeps ATP high and ADP low.

::: figure fig:adp-hundred-million {fig=b2-03-a-hundred-million width=1}
The quotient of ATP on a line of powers of ten, in mol/L and at 37 °C. Rest is far to the right. The three cells of @ex:adp-three-cells stand on the left. Computed from the table of that example.
:::

## Three cells {#sec:adp-three-cells}

Now with numbers from more than one cell. $Q$ needs concentrations in mol/L, and the formula is the one of Chapter 2 with ATP put in:

$$ \Delta G = \Delta G^{\circ\prime} + RT \ln \frac{[\text{ADP}]\,[\text{P}_\mathrm{i}]}{[\text{ATP}]} . $$ {#eq:adp-cell-gibbs}

As before, we use the −30.5 kJ/mol of 25 °C at 37 °C and accept a small error.

::: example ex:adp-three-cells (Three cells, three prices)
Compute $\Delta G$ of ATP + H₂O → ADP + P$_\mathrm{i}$ in each cell. For the bacterium ATP and ADP were measured, and the phosphate was taken from an older work [@bennett2009]. The second row is from a table on red blood cells [@wikipediaglycolysis2026]. The third cell is invented.

| Cell | ATP, mmol/L | ADP, mmol/L | P$_\mathrm{i}$, mmol/L |
| --- | -----: | -----: | -----: |
| *E. coli* in glucose | 9.6 | 0.56 | 20 |
| red blood cell | 1.85 | 0.14 | 1.0 |
| invented, tired | 5 | 5 | 5 |

*Estimate.* All quotients are far below 1, so all three numbers are below −30.5.

*Solution.* For the red blood cell: $Q = (0.14 \times 10^{-3})(1.0 \times 10^{-3})/(1.85 \times 10^{-3}) = 7.6 \times 10^{-5}$. Then $2.579 \times \ln(7.6 \times 10^{-5}) = -24.5$, and

$$ \Delta G = \qty{-30.5}{} - \qty{24.5}{} = \qty{-55.0}{kJ/mol}. $$

In the same way *E. coli* has $-30.5 - 17.4 = -47.9$ kJ/mol, and the tired cell has $-30.5 - 13.7 = -44.2$ kJ/mol.

*Check.* The red blood cell has the least ATP of the three and still the largest fall. This looks wrong until you see its phosphate, which is twenty times lower than in the bacterium.

*What if* you forget the factor $10^{-3}$ and put in mmol/L? Then $Q$ is a thousand times too large, and each result is off by 17.8 kJ/mol. The red blood cell would come out at −37.2. The number looks harmless, so nobody would notice.
:::

::: figure fig:adp-three-cells {fig=b2-03-three-cells width=1}
The fall of ATP in the three cells. The pale part is the same everywhere, 30.5 kJ/mol. The dark part belongs to the cell. The concentrations of the third cell are invented.
:::

Look at the size of the dark parts. Between a cell in good order and a tired one lie only four to eleven kilojoules. The tired cell has as much ADP as ATP, and its coin still pays 44 kJ/mol! *So why is it tired?* Because an enzyme that needs 46 will now stand still. A cell does not fail when its ATP is worth nothing. It fails when it is worth a few kilojoules less than some step needs.

::: example ex:adp-double-adp (Twice the ADP)
In the red blood cell ADP rises from 0.14 to 0.28 mmol/L, and the rest stays. What does $\Delta G$ do?

*Estimate.* A factor of ten is 5.94 kJ/mol. A factor of two is less than a third of a power of ten, so it is less than 2 kJ/mol.

*Solution.* Only $Q$ changes, and it doubles. $\Delta G$ goes up by $RT \ln 2 = 2.579 \times 0.693 = 1.8$ kJ/mol, from −55.0 to −53.2 kJ/mol. This is 3 percent.

*Check.* With the new numbers in @eq:adp-cell-gibbs you get −53.2 kJ/mol again.

*What if* ATP were cut in half in place of this? The same 1.8 kJ/mol. The logarithm does not see which of the two has changed.
:::

If you guessed "half", you took the quotient for its logarithm. This is an easy slip. Three percent looks like nothing. But for the enzymes of the cell the doubled ADP is loud news. Some of them bind ADP, and one of these is waiting for it in the next section.

::: law law:adp-far-from-rest (ATP is held far from rest) {evidence=lab:adp-three-cells lean="none: a statement about measured concentrations in cells"}
In a living cell the quotient $[\text{ADP}][\text{P}_\mathrm{i}]/[\text{ATP}]$ is far smaller than at rest, about $10^8$ times in *E. coli* and $10^9$ times in a red blood cell. What ATP can pay is the distance from rest,

$$ \Delta G = RT \ln \frac{Q}{K'} , $$

and the cell has to keep this distance up by making ATP as fast as it is used.
:::

The law has a hard side. The distance is no property of the molecule. You can buy pure ATP in a vial. If you put some of it into a glass with ADP and phosphate in the ratio of rest, it would pay nothing. The coin has its worth from the state of the bank.

Change the three numbers yourself in @fig:adp-slide-three.

::: figure fig:adp-slide-three {fig=b2-03-three-cells interactive=slide-three-numbers width=1}
Change ATP, ADP and phosphate, each from 0.1 to 30 mmol/L. Read the quotient, its distance from rest and $\Delta G$.
:::

::: check chk:adp-tired-cell
@fig:adp-check-cell has four invented cells, A to D.

1. Which of them has the largest fall of ATP, and which the smallest?
2. Cells A and B have the same ATP. Why do their bars differ?
3. In which cell would an enzyme that needs 50 kJ/mol stand still?
:::

::: figure fig:adp-check-cell {fig=b2-03-check-tired-cell width=1}
For @chk:adp-tired-cell. The concentrations of ATP, ADP and phosphate in four invented cells. The scale has powers of ten.
:::
