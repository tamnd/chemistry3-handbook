---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Where a problem says "made up", the numbers are ours and nobody has measured them. All of this happens on paper. No answer is a rule for a kitchen, and nobody may heat, chill or keep a food after it.

## First steps

::: exercise exr:hur-three-d {level=1 kind=computation}
A bacterium in a broth of a laboratory has $D_{62} = \qty{2.0}{min}$. The numbers are made up. At the start there are $5 \times 10^6$ living cells in a millilitre. How many are left after 6 minutes at 62 °C? How many does the law give after 14 minutes, and what does this number mean?
:::

::: exercise exr:hur-who-was-it {level=1 kind=context}
Name the cause for each of these: microbe, enzyme, air or water. Say which word in the text decides it.

- A: Cut potatoes in a bowl turn grey-brown within an hour, only on the outside.
- B: A closed bag of walnuts smells of old paint after a year. The nuts are dry.
- C: A pot of soup from the day before yesterday has small bubbles in it, and nobody has warmed it.
- D: A soft sweet has become hard and sticky at the same time, and it weighs less than before.
:::

::: exercise exr:hur-read-z {level=1 kind=data}
@fig:hur-problem-read-z shows the line for a made-up microbe. Read $D$ at 60 °C and at 66 °C. How large is $z$? How large would $D$ be at 72 °C?
:::

::: figure fig:hur-problem-read-z {fig=e3-11-problem-read-z width=1}
For @exr:hur-read-z. $D$ of a microbe against the temperature. Invented data.
:::

::: exercise exr:hur-two-refrigerators {level=1 kind=computation}
The taste of a drink fades by a reaction with an activation energy of 60 kJ/mol. At 4 °C it takes 10 weeks until testers in a laboratory notice it. How long does it take at 8 °C? The numbers are made up. Why must you not use this result for the *Listeria* in a soft cheese?
:::

## Two ideas at once

::: exercise exr:hur-sixty-five {level=2 kind=computation}
In @ex:hur-curd six powers of ten of *Salmonella* took 27 minutes at 60 °C. Use $z = 10.7$ °C and compute the equal time at 65 °C. Compare it with the time from the measured $D_{65}$. Which of the two would you trust more, and why?

*This is a measurement in one curd in one laboratory. Nobody may heat a food after it.*
:::

::: exercise exr:hur-ten-times-more {level=2 kind=computation}
Two vats hold the same broth, and both are kept at a temperature at which $D = \qty{1.5}{min}$. Vat A has 200 cells in a millilitre at the start, vat B 200,000, because somebody did not clean the pipe. The numbers are made up. How long must each be heated until one cell is left in ten litres? How much of the longer time could a brush have saved?
:::

::: exercise exr:hur-two-curves {level=2 kind=data}
@fig:hur-problem-two-curves shows two strains at the same temperature. The numbers are made up.

| Time, min | 0 | 2 | 4 | 6 | 8 | 10 |
| -------------- | ---- | ---- | ---- | ---- | ---- | ---- |
| A, $\log_{10} N$ | 6.0 | 5.0 | 4.0 | 3.0 | 2.0 | 1.0 |
| B, $\log_{10} N$ | 6.0 | 5.9 | 5.2 | 4.0 | 2.7 | 1.3 |

Read $D$ for A. For B, take $D$ from the straight part between 6 and 10 minutes. A person knows only this $D$ of B and computes the time for a fall by three powers of ten. Which time comes out, and how far has B fallen by then? What could be the reason for the shape of B?
:::

::: figure fig:hur-problem-two-curves {fig=e3-11-problem-two-curves width=1}
For @exr:hur-two-curves. Living cells of two strains against the time at one temperature. Invented data.
:::

::: exercise exr:hur-two-acids {level=2 kind=data views=true}
A drink has pH 4.5, and another one pH 5.5. For each compute the share of benzoic acid ($\mathrm{p}K_\mathrm{a} = 4.20$) and of sorbic acid (4.76) that is not split. By which factor is sorbic acid ahead in each drink? Then find two reasons why this factor does not yet decide which acid a factory takes.
:::

::: exercise exr:hur-three-labels {level=2 kind=context}
Three labels, made up, but close to what you find in a shop:

- A: "Fish in tomato sauce. Can. Heated under pressure. Keep at room temperature."
- B: "Cooked ham, sliced. Ingredients: pork, salt, sodium nitrite. Packed in a protective atmosphere. Keep at 2 to 7 °C. After opening eat within 2 days."
- C: "Strawberry spread with less sugar. Preservative: potassium sorbate. Keep cold after opening."

List the hurdles of each product. For each one, say what the first hurdle is that falls when the pack is opened. Why does C need something that an ordinary jam does not need?
:::

::: exercise exr:hur-check-a-sentence {level=2 kind=context}
*Check a sentence.* We made up this one, and you can hear others like it: "The berries were frozen for a year, so they are clean, and no cooking is needed." Which part of it could be measured? Which number would you ask for? Write one sentence that is true and nearly as short.
:::

## A longer way

::: exercise exr:hur-derive-equal {level=3 kind=derivation}
Derive @eq:hur-equal. Start from two things only: @eq:hur-survivors at each of two temperatures, and the sentence that $\log_{10} D$ falls by 1 for each $z$ degrees. Say at which step you use that it is the same microbe in the same food.
:::

::: exercise exr:hur-z-and-energy {level=3 kind=derivation}
The food industry uses $z$, and chemists use the activation energy $E_\mathrm{a}$. Show that between the absolute temperatures $T_1$ and $T_2$

$$ z = \frac{\qty{2.303}{}\,R\,T_1 T_2}{E_\mathrm{a}} $$

holds. Compute $E_\mathrm{a}$ for *Salmonella* in curd between 48 and 70 °C from $z = 10.7$ °C. Then show with the formula that $z$ and $E_\mathrm{a}$ cannot both be constant over a wide range of temperatures.
:::

::: exercise exr:hur-can-record {level=3 kind=data}
In a factory a thermometer sits in the middle of a test can. Outside there is steam under pressure. The record is made up:

| Minute | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 |
| ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Middle, °C | 40 | 62 | 88 | 104 | 113 | 117 | 119 | 104 | 70 |

Each value stands for five minutes. How many minutes at 121 °C is the whole treatment worth, with $z = 10$ °C? Which part of it comes from the three hottest values? What would go wrong if one measured the temperature of the steam and not that of the middle?

*This is why factories use pressure and test cans. Nobody may can food at home after this sum.*
:::

::: figure fig:hur-problem-can {fig=e3-11-problem-can-record width=1}
For @exr:hur-can-record. Above, the temperature in the middle of the test can. Below, what each five minutes are worth at 121 °C. Invented data.
:::

::: exercise exr:hur-no-promise {level=3 kind=context}
A buyer writes to a factory: "Please confirm that no can of yours holds a living spore." The factory makes 100 million cans a year. Each one gets a treatment of twelve powers of ten, and suppose that each can had one spore before it. Compute how many living spores one must expect in a year, and in how many years one. Then write an honest answer in three sentences. Which faults of a can does your sum leave out?
:::

::: exercise exr:hur-hundred-packs {level=3 kind=estimation views=true}
A laboratory opens 100 packs from a large batch and finds the germ in none of them. How large can the share of bad packs still be? Estimate it first. Then compute the share at which a test of 100 packs finds nothing in 5 of 100 cases. Would 1000 packs help? What else could one do?
:::
