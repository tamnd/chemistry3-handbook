---
title: Seven Grey Fields
---

**Not yet tested by a person.** An AI agent wrote this lab. The slices are drawn by a program from a model, and nothing was baked. No reader has done it for us yet.

## The question {#sec:mad-paper-lab}

*How do you get a factor for ten degrees out of colours?* You have no instrument and no unit for brown. You have your eyes, and a scale that you can lay beside the thing. People who test paint, urine strips and swimming pools work in the same way.

::: figure fig:mad-grey-fields {fig=e3-05-lab-seven-grey-fields width=1}
*Above:* the scale, seven grey fields from 0 to 6. *Below:* twelve drawn slices at three temperatures. The number under each slice is its time in minutes. All of it comes from a model with one activation energy.
:::

::: lab lab:mad-brown-on-paper (Seven grey fields) {kind=activity materials=none}

You need a pencil, a ruler, a sheet of paper and good light. The work takes about 40 minutes. Everything is on this page, and no food is needed.

1. **Guess.** Look at the three rows for one moment. How much faster is one row than the row above it? Write down a number.
2. **Match.** Compare each slice of @fig:mad-grey-fields with the scale. Write down the field that fits best. Half steps are allowed. A trick helps: cut two small holes into a strip of white paper, so that you see one slice and one field and nothing else.
3. **Again.** Do the first row a second time without looking at your first numbers. How far apart are they? This is the doubt of your eye.
4. **Draw.** Make a graph for each temperature: time to the right, brown upwards. Lay a smooth line through the points. Does it start at once, or does it wait?
5. **Read.** Draw a level line at brown 3. Where does each curve cross it? These are the three *times to equal brown*.
6. **Compute.** Divide the times: 130 °C by 140 °C, and 140 °C by 150 °C. Compute the activation energy from each quotient with @law:mad-ten-degrees.
7. **Ask.** Would you get the same factor at brown 2? Try it.

:::

## What the model says

The program that drew the slices knows the answer. Do not read on before you have your own numbers.

| Temperature (°C) | Brown of the four slices | Time to brown 3 (min) |
| ---: | :---: | ---: |
| 130 | 0.5, 1.4, 2.5, 3.6 | 35.0 |
| 140 | 0.5, 1.5, 2.7, 3.9 | 16.4 |
| 150 | 0.7, 2.1, 3.5, 5.0 | 8.0 |

The quotients are $35.0/16.4 = 2.13$ and $16.4/8.0 = 2.05$. The model has an activation energy of 105 kJ/mol. From the first quotient you get
$$E_\mathrm{a} = \frac{\qty{8.314}{} \times \qty{403.15}{} \times \qty{413.15}{} \times \ln \qty{2.13}{}}{10}\ \mathrm{J/mol} = 105\ \mathrm{kJ/mol}.$$

*How good can an eye be?* Say you are wrong by half a field at 130 °C. There the brown grows by about 0.11 fields a minute, so the time is wrong by 4.5 minutes, or 13 percent. For the quotient of two neighbours this makes the energy wrong by about 17 percent. Now use the first and the last row together. The step is 20 degrees and not 10, and the same slip makes only half of the error. *So measure over a wide range.* It costs nothing and helps more than sharper eyes.

**What the lab does not say.** Real slices do not come from a model with one energy. They dry at the edge, they rise, and the light on them is never even. And a grey field hides the difference between a yellow and a red brown.

**Change one thing.** Lay a yellow sheet of paper around a grey field, and then a black one. Does the field look the same? A person who matches colours for a living uses grey walls.
