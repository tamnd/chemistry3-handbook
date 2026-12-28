---
title: Ten hours for five questions
---

**An activity on paper.** It takes about 40 minutes, by yourself or in a group of up to four. No person has done it for us yet.

## The question

You have ten hours of one processor and five questions. Can you pay for all five, and will the answers be good enough?

::: lab lab:lev-cards-on-the-map (Nine cards and ten hours) {kind=activity materials=none}

You need paper, scissors, a pencil and a calculator. Nothing in this activity can hurt you, if you are careful with the scissors.

**Make the cards.** Cut nine cards and copy one line of the table on each. The time is that of one energy of ethanol. We invented the times for this game, so that you can add them up. The power is that of @law:lev-scaling. The error is the mean size for the fifteen reactions of @fig:lev-errors.

| Card | Time for ethanol | Power $p$ | Error in kJ/mol |
| --- | ---: | ---: | ---: |
| HF/STO-3G | 1 s | 4 | 135 |
| B3LYP/6-31G* | 20 s | 4 | 43 |
| HF/cc-pVTZ | 1 min | 4 | 28 |
| PBE/cc-pVTZ | 1 min | 3 | 25 |
| B3LYP/cc-pVTZ | 2 min | 4 | 17 |
| ωB97X-D/cc-pVTZ | 2 min | 4 | 17 |
| MP2/cc-pVTZ | 3 min | 5 | 8.5 |
| CCSD(T)/cc-pVDZ | 5 min | 7 | 30 |
| CCSD(T)/cc-pVTZ | 3 h | 7 | 9.0 |

**Lay the map.** Put the cards on the table. To the right goes the set, small sets on the left. Upwards goes the method, HF at the bottom. Compare with @fig:lev-lab.

**Guess.** Which two cards do you expect to use most? Write them down.

**Five orders.** For each order choose one card. The price is the time on the card, times the factor for the size, times the number of energies. The factor is $s^p$, where $s$ says how many times the molecule is as large as ethanol, and $p$ is the power on the card.

| Order | Question | Size $s$ | Energies | Error allowed |
| --- | --- | ---: | ---: | --- |
| 1 | a reaction of small molecules | 1 | 4 | 10 kJ/mol |
| 2 | the same reaction for a molecule twice as large | 2 | 4 | 20 kJ/mol |
| 3 | a first look at 100 small molecules | 1 | 100 | 45 kJ/mol |
| 4 | two chains that lie side by side | 2.5 | 3 | the far pull must be in it |
| 5 | a bond that is pulled far apart | 1 | 10 | see for yourself |

**Pay.** Add up the five prices. If the sum is above ten hours, change a card and pay again.

:::

::: figure fig:lev-lab {fig=q2-02-lab-cards-on-the-map width=1}
The cards of @lab:lev-cards-on-the-map on their map. Two of them lie in the same field, because both are hybrids in the same set. The number on each card is its error.
:::

## Compare

Do your own work first. Here is one way to pay.

| Order | Card | Price |
| ---: | --- | --- |
| 1 | MP2/cc-pVTZ | $4 \times 3 = 12$ min |
| 2 | ωB97X-D/cc-pVTZ | $4 \times 2 \times 2^4 = 128$ min |
| 3 | B3LYP/6-31G* | $100 \times 20\ \text{s} = 33$ min |
| 4 | ωB97X-D/cc-pVTZ | $3 \times 2 \times 2.5^4 = 234$ min |
| 5 | none | 0 |

The sum is 407 min, 6.8 hours. More than three hours are left.

**The dearest card is a bad buy here.** CCSD(T)/cc-pVTZ would cost 12 hours for order 1, more than you have. By our fifteen reactions it is no better than MP2.

**Order 4 has two cards that fit.** MP2 also has the far pull. But with the power 5 it costs $3 \times 3 \times 2.5^5 = 879$ min, nearly 15 hours. The two cards of CCSD(T) know the far pull as well, and with the power 7 they are dearer still.

**Order 5 is a trap.** No card is good for a bond that is pulled far apart, because all nine begin with one determinant (@law:lev-one-determinant). The right answer is to keep the money.
