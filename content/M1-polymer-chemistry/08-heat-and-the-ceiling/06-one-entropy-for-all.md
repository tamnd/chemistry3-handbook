---
title: One entropy for all
---

**A lab on paper.** You need this page, squared paper and a calculator with a key for logarithms. A program typed the numbers from pictures of the printed pages, two times. No person has compared them with the paper yet.

## The question

@sec:freedom-lost says that all monomers lose nearly the same freedom. How far can you go with this? Take *one* entropy, the one of styrene, for five monomers. Then you need only their heats to foretell five ceilings. Look where it fails.

Before you begin, write down a guess. For which of the five will the forecast be worst: styrene, methyl methacrylate, α-methylstyrene, 2-methylpropene or butadiene?

::: lab lab:cei-line-for-styrene (A line and five forecasts) {kind=data data=heats-of-growth}

**The numbers.** The heats are in kJ for one mole of units, from the table of 1950 [@roberts1950heats, pages 222 to 224]. The ceilings are for the pure monomers [@wikipediaceiling2026].

| Monomer | $-\Delta H$, kJ/mol | ceiling in the table, °C |
| ------------------------ | ------------ | ------------ |
| styrene | 69.9 | 395 |
| methyl methacrylate | 54.4 | 198 |
| α-methylstyrene | 36.8 | 66 |
| 2-methylpropene | 52.7 | 175 |
| butadiene | 75.3 | 585 |

The heat of butadiene is marked in the paper as a first value.

**Your work.**

1. **The line.** Take $-70$ kJ/mol and $-104$ J/(mol K). Compute $\ln([\mathrm{M}]_\mathrm{eq}/c_\mathrm{pure})$ at 25, 100, 200, 300 and 400 °C, and plot it against $1000/T$.
2. **Three ceilings from the line.** The pure liquid has 8.7 mol/L. Draw flat lines for 8.7, 1 and 0.1 mol/L, and read the temperature where each of them meets your line.
3. **Five forecasts.** Compute $T_\mathrm{c} = \Delta H/\Delta S$ for the five monomers with the one entropy of $-104$ J/(mol K).
4. **The difference.** Subtract the ceiling of the table. Which forecasts are too high, and which are too low?
5. **Turn it round.** Which entropy would each monomer need, so that its heat and its ceiling fit together? Write the five entropies in a row.
6. **Judge.** Is one entropy for all a good rule? For what would you use it, and for what not?

:::

::: figure fig:cei-lab {fig=m1-08-datalab-line width=1}
The paper for your line. The scale below is 1000 divided by the temperature in kelvin, and the scale above has the temperatures in °C.
:::

## Compare

Do your own work first. These are our numbers.

- **The line.** The five values are −15.73, −10.05, −5.29, −2.18 and 0.00. They lie on one straight line, for that is how you made them.
- **Three ceilings.** The flat lines stand at 0, at $-\ln 8.7 = -2.16$ and at −4.47. They meet the line at 400, 301 and 223 °C.
- **Five forecasts.** 399, 250, 81, 234 and 451 °C.
- **The difference.** Plus 4 for styrene, plus 52 for methyl methacrylate, plus 15 for α-methylstyrene, plus 59 for 2-methylpropene, and minus 134 for butadiene.
- **The entropies.** 105, 115, 109, 118 and 88 J/(mol K), each with a minus sign.
- **The judgement.** The order of the five comes out right, and four of the five forecasts lie within 60 degrees. For the question "nearer to 100 or nearer to 400?" this is enough. For the question "will it hold at 190 °C?" it is not.

The worst one is butadiene. It is also the monomer that grows in another way, with two double bonds that open and a new one in the middle (@sec:cei-less-heat). Isoprene is its sister with a methyl group, and its measured entropy is $-98.9$. So a part of the difference is real, and a part may be the heat, which was a first value.

For methyl methacrylate we can check step 5. The calorimeters gave $-119.9$ J/(mol K) (@sec:cei-size-of-the-loss), and the ceiling asks for $-115$. The two differ by 4 percent, and this is 17 degrees in the ceiling.

::: pitfall pit:cei-small-difference (Four percent of what?)
Four percent sounds small. But the ceiling is counted from absolute zero, and four percent of 454 K are 18 degrees. In a quotient like $\Delta H/\Delta S$ an error of one percent in the entropy is an error of one percent in the temperature *in kelvin*. Say it in kelvin before you say that it is small.
:::

**What the data rule out.** That the ceiling follows the entropy. From α-methylstyrene to butadiene the heat doubles, while the entropy changes by about a fifth.

**What they cannot tell.** Whether the heats and the ceilings were found independently. The table with the ceilings does not say how each of them was measured. If somebody computed a ceiling from a heat and an entropy, then our comparison goes round in a circle. Printed ceilings also lie far apart. For pure methyl methacrylate the table has 198 °C and a review has 296 °C (@pit:cei-which-concentration).
