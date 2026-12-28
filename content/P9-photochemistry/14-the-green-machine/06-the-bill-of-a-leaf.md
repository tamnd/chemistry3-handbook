---
title: The Bill of a Leaf
---

Now you write the bill yourself. You get a table with numbers of other people and a sheet with empty lines. For each line you also say where the number comes from. An account in which guesses and measurements look alike is worth nothing.

## The question {#sec:gma-bill-question}

*Where does the energy go between the light and the sugar, once for a leaf in weak red light, once in weak blue light, and once for a field over a whole day?*

| Number | Value | Kind |
| --- | ---: | --- |
| oxygen for each absorbed photon | 0.106 ± 0.001 | measured [@bjorkman1987] |
| photons for one $\ce{O2}$ in the machine | 8 | counted from the steps |
| energy stored with one mole of $\ce{O2}$ | 480 kJ | computed from tables (@sec:psn-uphill) |
| share of white light that a leaf takes | 0.84 | measured on lettuce [@zhen2020] |
| visible part of the energy of sunlight | 0.43 | computed from a standard spectrum [@pvlibspectrum2026] |
| mean energy of a mole of visible photons | 217 kJ | computed from the same spectrum |
| part of the sugar that a plant burns itself | 0.39 | measured on lettuce (@sec:psn-lettuce-question) |

Table: What other people have found.

| Number | Value | Kind |
| --- | ---: | --- |
| sunlight in one day on a square metre | 20 MJ | assumed |
| share of the light that falls on leaves and not on soil | 0.80 | assumed |
| photons for one $\ce{O2}$, as a mean over the day | 25 | assumed |

Table: The assumed field.

No person has done this lab with the chapter in hand yet. A program has computed the numbers for comparison.

::: lab lab:gma-the-bill-of-a-leaf (Write the bill) {kind=data data=leaf-account}

You need paper, a pencil and a pocket calculator.

1. *Guess.* Write down a guess for the last line of the field: how many grams of sugar stay on one square metre after the day?
2. *Red light.* Take 9.43 photons of 660 nm for one $\ce{O2}$. Write four lines: energy in, energy stored, share of the energy, share of the photons that work.
3. *Blue light.* The same for 450 nm. Which lines change?
4. *The field, going down.* Begin with 20 MJ. Go through the visible part, the soil, the leaves, the machine with 25 photons, and the breath. Write the energy that is left after each step.
5. *Grams.* One mole of $\ce{CH2O}$ stores 480 kJ and has 30.03 g. Turn the last number into grams.
6. *Mark.* Put M for measured, C for computed or A for assumed beside each number that you used.
7. *Look for the weak line.* Which of the assumed numbers would you measure first, if you could measure only one?

:::

## Compare {#sec:gma-bill-compare}

*Red.* A mole of photons of 660 nm has 181.3 kJ. In come $9.43 \times 181.3 = 1710$ kJ, and 480 are stored. This is 28 percent. The share of the photons that work is $8/9.43 = 85$ percent.

*Blue.* A mole of photons of 450 nm has 265.8 kJ. In come 2506 kJ, and 480 are stored: 19 percent. The share of the photons is again 85 percent. Only the column of the energy has seen the colour.

*The field.*

| Step | Factor | Left in MJ | Kind of the factor |
| --- | ---: | ---: | --- |
| sunlight of the day | | 20.0 | A |
| visible part | 0.43 | 8.60 | C |
| falls on leaves | 0.80 | 6.88 | A |
| absorbed | 0.84 | 5.78 | M |
| stored, $480/(25 \times 217)$ | 0.0885 | 0.511 | C from A |
| not burned by the plant | 0.61 | 0.312 | M |

Table: The bill of the field.

At the end there are 0.312 MJ, or $312/480 = 0.65$ mol of $\ce{CH2O}$. This is 19.5 g on each square metre, and 1.6 percent of the energy that came in. It lies between the 1 and 2 percent that crops keep.

*The kinds.* Two of the six lines in the last table are assumed, and a third one hangs on an assumption. The number 25 has the largest say. With 15 photons the field would have made 33 g, and with 40 only 12. So this is the line to measure first. The people who build gas chambers over whole plants do it for this reason.

Did you find the 1.6 percent convincing, since it lands in the right place? Be careful. We chose the 25 ourselves. An assumed number that was picked to fit can never be used as a proof.

## Change one thing {#sec:gma-bill-change}

The plant breeders promise a plant whose leaves absorb 0.92 of the light in place of 0.84. How many grams does the field gain on paper? Then think of @fig:gma-light-sugar. On which part of the curve do the leaves at the top of the field stand at noon, and what do they do with more light?

*Our answer.* With 0.92 the leaves take $0.92/0.84 = 1.095$ times as much light. If the rest stays, 19.5 g become 21.4 g. But the top leaves stand on the flat part of the curve at noon. More absorbed light goes through the valve there, and the lower leaves get less. So the field gains less than 9.5 percent, and it may even lose.
