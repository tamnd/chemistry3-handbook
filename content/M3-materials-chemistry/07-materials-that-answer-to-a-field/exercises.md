---
title: Problems
---

Take $\varepsilon_0 = \qty{8.854e-12}{F/m}$, the charge of an electron as $\qty{1.602e-19}{C}$ and $g = 9.81$ m/s². Sizes and measurements without a source are invented for this page. All problems are for paper. No capacitor, no lighter and no device is opened for them, for a capacitor can hold its charge long after the plug is out.

## First steps

::: exercise exr:fie-two-foils {level=1 kind=computation}
On a drawing two metal foils of 20 cm by 30 cm lie flat on both sides of a sheet of paper. The paper is 0.10 mm thick and has a permittivity of 1.4.

1. What is the capacitance?
2. How much charge sits on each foil at 1.5 V?
3. Three sheets of paper lie between the foils in place of one. What is the capacitance now?
4. In truth there is air between foil and paper, 0.05 mm in all. What does @eq:fie-stack give for one sheet with this air?
:::

::: exercise exr:fie-who-leans {level=1 kind=data views=true}
Use @fig:fie-ladder and the words of @sec:fie-nobody-leaves. Five solids: polyethylene, diamond, sapphire ($\ce{Al2O3}$), strontium titanate, ice far below its melting point.

1. Say for each one which of the three ways to lean is open to it.
2. Put the first four in the order of their permittivity, and read a value or a range for each.
3. Diamond and polyethylene both have only electrons that lean. Which one leans more, and what could be the reason? Think of how many bonds there are in one cubic centimetre.
4. For light, the square of the refractive index gives about 2.3 for polyethylene and 3.1 for sapphire. Which of the two is far from its value on the ladder, and what does that tell you?
:::

::: exercise exr:fie-ten-kilohertz {level=1 kind=computation}
A weight rings at 10 kHz. It stands 2.0 µm from a plate of 0.20 mm², as in @ex:fie-up.

1. By how much does the pull of the earth shift it?
2. How large is the change of the capacitance?
3. How many electrons move at one volt?
4. A car that hits a wall slows down with 50 times the pull of the earth. How far does this weight go? How far would the one with 3 kHz go? Which of them can still tell what happens?
:::

::: exercise exr:fie-cloud {level=1 kind=estimation}
A flat cloud with an area of 4 km² hangs 1 km above a field. Take cloud and ground as two plates.

1. Guess first: is the capacitance nearer to a farad, a microfarad or a picofarad?
2. Compute it.
3. The cloud has parted 10 C of charge from the ground. How large is the voltage, and how large is the field?
4. Air breaks down at about 3 MV/m [@wikipediadielectric2026]. Compare. Where could the field be larger than your number?

When you hear thunder, you do not stand in the field and compute. You go into a house or a car.
:::

## Two ideas at once

::: exercise exr:fie-a-bad-layer {level=2 kind=derivation}
Between two plates lie two layers: a ceramic of 1.0 µm with $\varepsilon_\mathrm{r} = 3000$, and on its face a poor layer of 0.010 µm with $\varepsilon_\mathrm{r} = 4$.

1. Start from @eq:fie-stack. Show that the pair behaves like one solid of the whole thickness with $\varepsilon_\mathrm{r} = (d_1 + d_2)/(d_1/\varepsilon_1 + d_2/\varepsilon_2)$.
2. Compute this number. The poor layer is one percent of the thickness. What has it done?
3. Which share of the voltage lies on the poor layer?
4. Two layers of the same thickness have the numbers 3 and 3000. Show that the pair has a number near 6, and say in words why the 3000 hardly matters.
:::

::: exercise exr:fie-lighter-and-scale {level=2 kind=context}
Two parts have two jobs (@fig:fie-problem-lighter). In a lighter for a stove a push must give a spark. In a kitchen scale a bowl stands for minutes, and the number on the display must stay.

::: figure fig:fie-problem-lighter {fig=m3-07-problem-lighter-and-scale width=1}
A push that lasts a hundredth of a second, and a bowl that stands for a minute.
:::

A maker offers the same white ceramic for both. Pressed, it brings charge to its two faces. The charge leaks away through the solid and the wires, so that after each 10 s only 37 percent is left ($1/\mathrm{e}$).

1. Write down function, limits and aim for both parts.
2. Which share of the charge is left after 0.01 s, and which after 60 s?
3. For which job is the ceramic good, and what would the scale show for a bowl of 500 g after a minute?
4. Where in this chapter did you meet a way to measure a push that lasts? Sketch how a scale could work with it.
5. Why does the leaking do no harm in the phone, where the weight also stands still for minutes?
:::

::: exercise exr:fie-three-axes {level=2 kind=data}
A phone reports three numbers, the pull along its short side, along its long side and through the glass. The unit is $g$. Four readings:

| Reading | short side | long side | through the glass |
| :-- | --: | --: | --: |
| A | 0.00 | 1.00 | 0.00 |
| B | 0.71 | 0.71 | 0.00 |
| C | 0.50 | 0.50 | 0.71 |
| D | 0.10 | 0.15 | 0.05 |

1. Compute the length of each reading as an arrow in space, $\sqrt{x^2 + y^2 + z^2}$.
2. How is the phone held in A? In B? By how many degrees is the long side tilted from the upright in B and in C?
3. What happens in D?
4. The phone lies flat on a table that turns slowly, like a record. Which of the three numbers change? What can this sensor not know?
:::

::: exercise exr:fie-loop-to-memory {level=2 kind=context views=true}
A cell of a memory is a film of a ferroelectric between two plates of 1 µm². Its polarization at rest is 0.20 C/m². Look at @fig:fie-loop.

1. Draw the loop. Mark the point that shall mean "one" and the point that shall mean "zero".
2. To read, the circuit always pushes the cell up. How much charge flows if it was up already, and how much if it was down? Neglect the small lean.
3. How many electrons are that?
4. The film is 100 nm thick and turns at 5 MV/m. Which voltage does it need? Which one with 10 nm?
5. After a "zero" was read, what is in the cell? What has the circuit to do?
6. Another film has a thin loop with almost no rest at zero field. For which job of this chapter is it better?
:::

::: exercise exr:fie-press-quartz {level=2 kind=computation}
A finger presses with 3.0 N on a plate of quartz of 1.0 cm² and 1.0 mm. Take 2.31 pC/N and $\varepsilon_\mathrm{r} = 4.5$.

1. How much charge comes to the faces?
2. What is the capacitance of the plate?
3. Which voltage appears?
4. A cable with 100 pF joins the plate to a meter. Which voltage does the meter show?
5. Would PZT with 466 pC/N and a permittivity of 1700 give a much larger voltage in part 3? Compute it, and say what it does better.
:::

::: exercise exr:fie-reads-the-heat {level=2 kind=context}
On a page about phones you read: "The screen reads the heat of your finger. That is why it does not work with cold hands." The sentence is invented, and you can hear ones like it.

1. Which observation in it can be true?
2. Name two things that work on a screen and are cold.
3. What else is different about hands on a cold day? Think of the skin, and of what people wear.
4. Plan a test that tells warmth from charge, with nothing but your fingertip, paper and a dry cloth. Say what each idea predicts.
5. Write a better sentence, with at most 25 words.
:::

## Find your own way

::: exercise exr:fie-which-ion-stays {level=3 kind=derivation}
In @ex:fie-polarization the frame stood still and titanium moved. A second reader says: "I hold titanium fixed, and the frame moves the other way. The polarization is then different."

1. A cell holds the charges $q_1, q_2, \dots$, and each shifts by $s_1, s_2, \dots$ along one axis. Write its moment.
2. Now add the same shift $t$ to all of them. What happens to the moment, if the cell has no charge as a whole?
3. So who is right? Say it in one sentence.
4. A cell has a volume of $6.43 \times 10^{-29}$ m³. Barium stands still, titanium (4+) goes up by 14 pm, and three oxide ions (2−) go down by 3 pm each. Compute $P$.
5. By how much would the oxide ions have to go down to reach 0.26 C/m² with whole charges? The record says that they shift by much less. What is wrong with the picture?
:::

::: exercise exr:fie-energy-in-a-drawing {level=3 kind=data}
A lamp for a camera needs 10 J in a moment. Which solid could hold this energy, and in how much room? This stays a sum on paper. A real capacitor with 10 J at some hundred volts can injure a person badly, also when the device is off.

1. Take the solids of the table in @sec:fie-breaks and a third of the largest field. Why only a third?
2. Compute the energy in one cubic centimetre and the volume for 10 J.
3. Silica needs the least room. The film may be only 1 µm thick. How large is its area, and which voltage lies on it?
4. PTFE film can be 10 µm thick. Which voltage does it have at a third of its field? Which area does it need?
5. Name three things that a maker has to know and that are not in this table.
:::

::: exercise exr:fie-half-of-it {level=3 kind=data views=true}
A small ceramic capacitor sets the beat of a lamp that blinks. The beat goes with $1/C$, and at 25 °C the lamp blinks twice in a second. This is what a maker measured.

| Temperature / °C | Capacitance / nF |
| --: | --: |
| 25 | 100 |
| 45 | 78 |
| 55 | 62 |
| 65 | 47 |
| 85 | 28 |

1. Draw the points and a smooth curve.
2. At which temperature is half of the capacitance left?
3. How often does the lamp blink at 65 °C?
4. Which letters of the table in @sec:fie-choose fit to this part: C0G, X7R or Y5V?
5. What lies between the plates, and what happened to it? Choose another part for this job, and give one reason.
:::

::: exercise exr:fie-two-valleys-one-hill {level=3 kind=derivation}
Take the model of @der:pvk-two-bottoms, $E(s) = -As^2 + Bs^4$, for the shift $s$ of titanium. The valleys lie at $\pm s_0$, and the hill between them is $D$ high.

1. Show that $E = D\left(-2\,u^2 + u^4\right)$ with $u = s/s_0$.
2. A field adds $-p\,\mathcal{E}\,u$, where $p$ is the moment of the cell in its valley. Draw the energy for a small and for a larger field.
3. The shallow valley is gone when no place with $u < 0$ has the slope zero. Show that this happens at $\mathcal{E}_\mathrm{c} = \dfrac{8}{3\sqrt3}\,\dfrac{D}{p}$.
4. Take $D = 20$ meV, a chosen number, and $p = 1.7 \times 10^{-29}$ C m. Compute this field.
5. Real crystals turn at about one MV/m or less. What does the model leave out?
6. Why does a graph with one valley in the middle describe the crystal above 120 °C?
:::

::: exercise exr:fie-count-electrons {level=3 kind=estimation}
A phone lies level and is tilted by one degree. The capacitance of @ex:fie-up changes by 0.2 fF.

1. How many electrons is that at 1 V?
2. Near upright the last degree changes the capacitance by only 0.0019 fF. How many electrons now?
3. A count wanders by itself by about the charge $\sqrt{k_\mathrm{B}TC}$, with $C = 0.885$ pF. This is a rule that we do not derive. How many electrons is that at 300 K?
4. Compare the three numbers. How can the phone measure one degree near upright all the same? Find two ways.
:::
