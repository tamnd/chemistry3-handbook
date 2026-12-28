---
title: Data lab, reading the classes
---

The European Union keeps a list of substances with their official hazard classes. Each line in it was decided by people with data on the table. What does such a line tell you, and where does it fall silent?

**Not yet tested by a person.** This lab needs paper and a pencil, and nobody opens a bottle. No class has tried it.

::: lab lab:hzx-read-the-classes (Seven solvents, line by line) {kind=data data=F2/ghs-registry}
**Question.** Do the official classes tell you which solvent reaches you first?

**The data.** The table has seven solvents that stand in the list of the European regulation [@clp2026, Annex VI]. Beside them are the boiling point and the vapour pressure at 20 °C [@pubchem2026]. We typed both off for F2, and they are in the folders `data/F2/ghs-registry` and `data/F2/solvent-table`. The sentences are shortened. Two kinds of extra sentences, which begin with EUH, are left out.

| Solvent | Boils at, °C | kPa at 20 °C | What the official classes say |
| ----------- | ----: | ----: | --------------------------------------------- |
| diethyl ether | 35 | 58.6 | burns extremely easily; harmful if swallowed; dizziness |
| dichloromethane | 40 | 47.4 | suspected of causing cancer |
| acetone | 56 | 24 | burns easily; irritates the eyes; dizziness |
| methanol | 65 | 12.9 | burns easily; toxic by mouth, skin and breath; damages organs |
| hexane | 69 | 17 | burns easily; can be fatal in the lungs if swallowed; irritates the skin; dizziness; suspected of harming fertility; damages organs after long exposure; harms life in water for long |
| ethyl acetate | 77 | 10 | burns easily; irritates the eyes; dizziness |
| ethanol | 78 | 5.8 | burns easily |

**Safety.** This is work with a table. Bottles with these names stay closed and where they are.

**Do this.**

1. Go through the last column word by word. Which words speak of a property, and which of a situation?
2. Mark for each solvent the door that its sentences name: breath, skin, mouth, eye. Some sentences name none.
3. Compute how much of the air right above each liquid is vapour. The air has 101 kPa.
4. Put the seven in order by step 3. Is it the same order as by the boiling point?
5. Which two have the shortest text? Where do they stand in the order of step 4?
6. Write one sentence for each of these two: which way does it take first, and what would you have to look up before you put it into a room?

**What you write down.** Seven shares, one order, two sentences.
:::

## What the list says {#sec:hzx-lab-classes}

Cover this part until you have your two sentences.

*Step 1.* All of it is property. "After long exposure" sounds like a story, but it still means *any* long exposure, of anybody. The list has never heard of your room.

*Step 2.* Dizziness means the breath. "Toxic by mouth, skin and breath" names three doors at once, and methanol is the only one of the seven with it. "Suspected of causing cancer" names no door at all in this list.

*Step 3.* The shares are 58, 47, 24, 13, 17, 10 and 6 percent.

*Step 4.* Nearly. Methanol boils four degrees below hexane, and still less of it flies at 20 °C. The boiling point is a good first guess and no more.

*Step 5.* Dichloromethane and ethanol have one line each. Ethanol is the last in the order. Dichloromethane is the second: nearly half of the air above it is vapour.

*Step 6.* For example: "Dichloromethane goes into the air at once, and it does so without a flame picture to warn me. I need its limit and the change of air in the room." And: "Ethanol goes more slowly, and its danger in a room is first of all fire."

So a short text is no small hazard, and it is even less a small exposure. One more thing is easy to miss. The list holds the classes that a supplier must print *at least*. A class that is not there may be missing because the substance was tested and found harmless, or because nobody had decided on it yet. The list does not say which.

You cannot put the seven into an order of danger with this table. The limits are missing. They stand in other lists, each with a country and a year, and you now know how to use them.
