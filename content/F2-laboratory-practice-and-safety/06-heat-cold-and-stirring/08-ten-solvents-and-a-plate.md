---
title: Ten solvents and a plate
---

**A lab on paper.** You need a computer with a spreadsheet or a sheet of paper with squares, and no substance at all. No person has tested this page yet. A program computed the numbers under "Compare".

## The question

A plate is at 200 °C. Ten bottles stand in the cupboard, and each has a flash point on its data sheet. For how many of the ten is the plate too hot? And is that the right question to ask?

::: lab lab:bat-ten-solvents (Ten solvents and a plate) {kind=data data=solvent-table}

**Get the table.** It is the file `data/F2/solvent-table/extract/solvents.csv` in the folder of this series. It has ten solvents with the values from their records in PubChem [@pubchem2026]. Most of them come from the safety cards of two organizations of the United Nations. The file has more columns than you see here, among them a second value for the vapour that catches fire by itself, from another collection.

| Solvent | Boils at, °C | Flash point, °C | Catches fire by itself, °C | Vapour pressure at 20 °C, kPa |
| --- | --- | --- | --- | --- |
| diethyl ether | 35 | −45 | 160 to 180 | 58.6 |
| dichloromethane | 40 | no value | 605 | 47.4 |
| acetone | 56 | −18 | 465 | 24 |
| methanol | 65 | 9 | 440 | 12.9 |
| hexane | 69 | −22 | 225 | 17 |
| ethyl acetate | 77 | −4 | 427 | 10 |
| ethanol | 78 | 12 | 400 | 5.8 |
| cyclohexane | 81 | −18 | 260 | 10.3 |
| 2-propanol | 83 | 11.7 | 456 | 4.4 |
| toluene | 111 | 4 | 480 | 3.8 at 25 °C |

Write down two guesses. Of the ten, ______ have a flash point below 200 °C. The vapour of ______ of them can catch fire by itself at a plate of 200 °C.

**Your work.**

1. **The first count.** For how many of the ten is a plate at 200 °C hotter than the flash point? Then count for a plate at 60 °C, and for a table at 20 °C with no plate at all. What do you notice?
2. **The second count.** For how many is the plate hotter than the temperature at which the vapour catches fire by itself? Do it for 200 °C, 350 °C and 550 °C, the hottest plate of @sec:bat-sensor. Where the file has two values, take the lower one.
3. **The bath.** Each of the ten has to boil under reflux, in a plan on paper. Let the bath be 20 °C above the boiling point. We chose this number for the exercise. How warm is the bath for each? For which is water enough, if the water bath may go up to 95 °C?
4. **The air.** Divide the vapour pressure by 101.3 kPa. This is the share of the vapour in air that has stood over the liquid in a closed bottle at 20 °C. Order the ten by it, and compare with the order of the boiling points.
5. **The condenser.** In @ex:bat-condenser 94 W boil away 25 mL of water in ten minutes. Compute with the heat of vaporization, the molar mass and the density how many millilitres of each solvent go up with the same 94 W.

:::

## Compare

Finish your own counts first.

**The first count.** Nine of the ten have a flash point, and a plate at 200 °C is hotter than all nine. So is a plate at 60 °C. So is the table: all nine flash points are below 20 °C. The count is right, and it does not help you to choose a plate. A flash point below the temperature of the room says that there is enough vapour over the open liquid *already now*, and that any spark will do.

**The second count.** Here the plates differ. At 200 °C there is one, diethyl ether. At 350 °C there are three, with hexane and cyclohexane. At 550 °C there are nine, and dichloromethane is only 6 degrees away in one of the two sources. @fig:bat-count-against-plate has all the steps between. So the second column answers the question about the plate, and the first one answers the question about the spark. A chemist needs both.

::: figure fig:bat-count-against-plate {fig=f2-06-count-against-plate width=0.92}
The second count for every temperature, with the lower of the two values for each solvent. The lowest step is at 160 °C, far above a water bath. A hot plate under the bath is a surface of its own, and it counts too.
:::

Did you see how far the two sources are apart? For 2-propanol it is 456 °C on the card and 399 °C in the other collection. For ethanol it is 400 °C and 363 °C. Nobody should plan with the higher one, and nobody should go near the lower one either.

**The empty place.** The card of dichloromethane has no flash point. If you read this as "cannot burn", look one column further: both sources have a temperature at which its vapour catches fire. A place with no value is a question and not an answer. You met the same thing with the word "none" in @lab:lbl-registry-count.

**The bath.** Water is enough for five: ether (55 °C), dichloromethane (60 °C), acetone (76 °C), methanol (85 °C) and hexane (89 °C). For ethyl acetate, ethanol, cyclohexane and 2-propanol the bath would have to be between 97 and 103 °C, a few degrees too much for water. Toluene needs 131 °C. For these an oil bath or a metal block does it. And no bath of the ten comes near a temperature at which a vapour catches fire by itself. Ether is the nearest, with more than 100 degrees between them. That is what a bath is for.

**The air.** The share goes from 58 percent for ether down to about 4 percent for 2-propanol and toluene. The order is nearly that of the boiling points: what boils early has much vapour in the cold already. There are exceptions. Methanol boils below hexane and has less vapour at 20 °C.

**The condenser.** This is the count with the surprise.

| Solvent | mL in ten minutes with 94 W |
| --- | --- |
| water | 25 |
| methanol | 61 |
| ethanol | 78 |
| 2-propanol | 96 |
| dichloromethane | 125 |
| acetone | 134 |
| ethyl acetate | 155 |
| toluene | 159 |
| cyclohexane | 186 |
| diethyl ether | 210 |
| hexane | 233 |

With the same heat nine times as much hexane goes up as water (@fig:bat-same-heat-more-vapour). The heat that the condenser has to take is the same for all, 94 W. But if a joint is open, the leak of hexane is nine times as large. And a flask of hexane that was forgotten is dry in a ninth of the time. The values for the heat belong to 25 °C or 30 °C and not to the boiling point, so the real numbers are a little larger.

::: figure fig:bat-same-heat-more-vapour {fig=f2-06-same-heat-more-vapour width=1}
The table as bars. The heat is the same in all eleven rows.
:::

## Change one thing

Choose the limit yourself. In New York the lesson was to have at least 50 °C between the bath and the flash point of the *oil* (@sec:bat-sensor). Ask for the same 50 °C between the hottest surface in the room and the lowest temperature at which the vapour catches fire by itself. How hot may the surface be for each of the ten? Which of them would you never have in a room with a hot plate?
