---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Begin each problem with a sketch of the profile. If nothing else is said, water has 998 kg/m³ and 1.0 mPa s, syrup with 60 % sugar has 1286 kg/m³ and 58.5 mPa s, air has 1.2 kg/m³ and 0.018 mPa s, and $g = 9.81$ m/s². The text says which numbers are invented.

## First steps

::: exercise exr:vsc-six-liquids {level=1 kind=estimation}
Here are six fluids: honey, water, pitch, air, blood and olive oil.

- *(a)* Put them in order without looking, the thinnest first. Then compare with @fig:vsc-ladder-of-viscosity.
- *(b)* By how many powers of ten does each one differ from water?
- *(c)* Which of the six could change its place with a neighbour, if you warmed or cooled it?
:::

::: exercise exr:vsc-pull-a-tray {level=1 kind=computation}
A tray of 20 cm by 30 cm lies on 0.50 mm of olive oil with 56 mPa s. Somebody pulls it with 0.20 m/s.

- *(a)* How large are the shear rate, the shear stress and the force?
- *(b)* How large is the force when water is in the gap?
- *(c)* How fast does the tray go on the oil, if it is pulled with 1.0 N?
:::

::: exercise exr:vsc-change-one-number {level=1 kind=computation views=true}
Through a pipe go 10 mL of water in a second, at 20 °C and smoothly. Each time only the number that is named changes.

- *Symbols:* how much flows when *(a)* the pipe is twice as long, *(b)* the pressure is three times as large, *(c)* the radius is 20 % smaller, *(d)* the water has 0 °C, *(e)* the radius is twice and the length sixteen times as large?
- *Curve:* sketch the profile of the speed for the first pipe and for case *(c)* over the same axis.
- *Particles:* a thin line of dye is laid straight across the pipe. Draw it one second later in both pipes.
:::

::: exercise exr:vsc-unit-of-eta {level=1 kind=derivation}
- *(a)* Get the unit of $\eta$ from Newton's law, and only from it.
- *(b)* Get it again from @eq:vsc-pipe-flow.
- *(c)* Show that $\eta/\rho$ has the same unit as a diffusion coefficient.
- *(d)* A friend writes $u = \rho g\delta/(2\eta)$ for the speed at the face of a film. Which unit would the speed have?
:::

::: exercise exr:vsc-honeycomb {level=1 kind=context}
A pipe is to be replaced by many thin ones that have *the same area together* (@fig:vsc-problem-honeycomb-of-tubes).

- *(a)* With four thin pipes, how wide is each? How much flows through all four at the same pressure, compared with the one wide pipe?
- *(b)* Find the rule for $N$ thin pipes.
- *(c)* How many times as much wall do the $N$ pipes have?
- *(d)* A machine must bring heat from a liquid into a wall. Why might its builder choose the honeycomb all the same?
:::

::: figure fig:vsc-problem-honeycomb-of-tubes {fig=t2-02-problem-honeycomb-of-tubes width=1}
One pipe, four pipes and sixteen pipes, cut across. The open area is the same in all three.
:::

## Two ideas at once

::: exercise exr:vsc-bottle-on-its-head {level=2 kind=estimation}
A bottle of syrup stands on its head to drain. Take its inner wall as a sheet, 10 cm high and 20 cm round.

- *(a)* After which time is only 1.0 g left on the wall at 20 °C?
- *(b)* After which time is it 0.10 g?
- *(c)* The bottle stands in a refrigerator at 5 °C, where the syrup has 160 mPa s. How do the times change?
- *(d)* Somebody pours in a little water of 40 °C and shakes the bottle. Which number of @eq:vsc-drain changes most, and for which two reasons?
:::

::: exercise exr:vsc-narrow-vessel {level=2 kind=context}
Take a vessel of the blood as a stiff pipe with a smooth flow. This is a model, and no advice about health.

- *(a)* The whole pipe loses 20 % of its radius. How much flow is left at the same pressure?
- *(b)* How much more pressure would give the old flow?
- *(c)* Now only one tenth of the length loses 20 % of its radius. How much flow is left?
- *(d)* In the same tenth, half of the radius is gone. How much is left? Compare the last two answers. What does this say about a pipe that gets narrow little by little?
- *(e)* Name two things that the model gets wrong about a real vessel.
:::

::: exercise exr:vsc-muddy-glass {level=2 kind=estimation}
A glass with 10 cm of muddy water stands still. The grains have 2650 kg/m³.

- *(a)* Which is the largest grain that can still float in it after one hour? And after one day?
- *(b)* The next glass is only 5 cm high. How do the sizes change?
- *(c)* Would warm water of 40 °C clear faster? By how much?
- *(d)* After three days the water is clear. A living germ of 1 µm may have 1100 kg/m³. How far has it sunk? What does "clear" say about "good to drink"?
:::

::: exercise exr:vsc-four-weights {level=2 kind=data}
Two students did the lab with a sheet of 10 cm by 10 cm and syrup with 60 % sugar. The numbers are invented.

| Time in min | 1 | 2 | 4 | 8 |
| --- | ---: | ---: | ---: | ---: |
| Anh, syrup in g | 1.33 | 0.92 | 0.67 | 0.46 |
| Ben, syrup in g | 1.48 | 1.07 | 0.82 | 0.61 |

- *(a)* Compute the viscosity from each of Anh's masses with @eq:vsc-lab. Which temperature did his room have?
- *(b)* Do the same with Ben's. What do you see?
- *(c)* Plot both rows against $1/\sqrt t$. Where do the two lines meet the axis on the left?
- *(d)* What did Ben do differently, most likely? What is his viscosity when you take this into account?
:::

::: exercise exr:vsc-two-moving-plates {level=2 kind=derivation views=true}
Two plates have a gap of 2.0 mm with water between them. Both can move.

- *Symbols:* the lower plate goes with 0.10 m/s to the right, the upper one with 0.30 m/s to the right. Find $u(x)$ from the balance of a slice, and the shear stress. Do the same when the lower plate goes with 0.10 m/s to the *left* and the upper one with 0.10 m/s to the right.
- *Curve:* draw both profiles. Where does the water stand still?
- *Particles:* you sit on the lower plate and look at the water. Can you tell which of the two cases it is?
:::

::: exercise exr:vsc-two-layers {level=2 kind=derivation}
Between two plates lie two layers, one on top of the other: 1.0 mm of olive oil with 56 mPa s and 1.0 mm of water. The plate at the oil stands, and the plate at the water moves with 0.10 m/s.

- *(a)* Nothing is made inside. What does the balance say about the flux in the two layers?
- *(b)* Find the shear stress. Which layer decides it?
- *(c)* How fast is the place where the two liquids touch? Draw the profile.
- *(d)* Oil on water runs through a pipe more easily than oil without water, if the water is at the wall. Explain it with your drawing.
:::

## A long way

::: exercise exr:vsc-flat-slit {level=3 kind=derivation}
Water is pressed through a flat slit between two walls. Their distance is $h$, the slit is $b$ wide and has the length $L$ along the flow.

- *(a)* Put $x = 0$ into the middle. Balance a slab from $-x$ to $x$, and find the shear stress.
- *(b)* Find the profile of the speed.
- *(c)* Show that $\dot V = \dfrac{b\,h^3}{12\,\eta}\,\dfrac{\Delta p}{L}$.
- *(d)* A crack in a wall is 0.10 mm wide, 1.0 m long and 2.0 cm deep. The water behind it has a pressure of 10 kPa. How much comes through in a minute? How much, when the crack is half as wide?
- *(e)* Why is it the third power here and the fourth power in a pipe?
:::

::: exercise exr:vsc-dust-and-fog {level=3 kind=estimation}
Dust has 2000 kg/m³. Take air at rest first.

- *(a)* How long does a grain of 10 µm, of 2.5 µm and of 1 µm need to fall 2.5 m?
- *(b)* Check the Reynolds number of the largest one.
- *(c)* The air of a room moves with some centimetres in a second, up here and down there. What becomes of your three times?
- *(d)* A filter takes dust out only from the air that goes through it. A room has 50 m³. How much air must a fan send through the filter in an hour, so that it does more against dust of 1 µm than falling does?
- *(e)* A cloud is made of drops of water. Why does it not fall down? Give two reasons with numbers.
:::

::: exercise exr:vsc-ring-in-ring {level=3 kind=derivation}
A thin rod of the radius $a$ lies exactly on the axis of a pipe with the radius $R$. The liquid flows in the ring between them.

- *(a)* Balance a ring from $r$ to $r + \mathrm dr$. Show that $r\,\tau_\mathrm{s} = \dfrac{\Delta p}{2L}\,r^2 + C$ with a number $C$ that you do not know yet.
- *(b)* Find the profile with the two conditions at the walls.
- *(c)* At which radius is the speed greatest? Take $a = R/10$.
- *(d)* The flow is that of the empty pipe times
$$ 1 - k^4 - \frac{(1-k^2)^2}{\ln(1/k)}, \qquad k = a/R . $$
How much flow does a rod of a tenth of the radius cost? And one of a hundredth?
- *(e)* The rod takes 1 % of the area in *(d)*. Why does it cost so much more?
:::

::: exercise exr:vsc-ketchup {level=3 kind=data views=true}
Somebody put ketchup between two plates. The points are invented, and real ones look like them.

| Shear rate in 1/s | 5 | 10 | 20 | 40 | 80 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Shear stress in Pa | 26 | 29 | 34 | 44 | 64 |

- *Curve:* plot the points. Which of the four curves of @fig:vsc-four-curves is it? Read off the start stress.
- *Symbols:* compute $\tau_\mathrm{s}/\dot\gamma$ for the first and the last point. How thick a layer stays on an upright wall for ever, with 1100 kg/m³?
- *Particles:* the bottle stands on its head. A plug sits in its neck. Balance its weight against the start stress at the wall of the neck. How wide must the neck be, so that the ketchup comes by itself? What does a knock do?
:::

::: exercise exr:vsc-can-it-be-true {level=3 kind=context}
*Can it be true?* We wrote this sentence for the book: "Our new nozzle has half the diameter. So it lets through half as much oil, and you save half of your heating costs."

- *(a)* Which share would be left by the law of Hagen and Poiseuille?
- *(b)* A nozzle is a short hole and not a long pipe. In a short hole the speed depends hardly on the width. Which share is left then?
- *(c)* The house loses as much heat as before. What does the burner do?
- *(d)* Write one true sentence for the seller.
:::

::: exercise exr:vsc-break-the-fourth-power {level=3 kind=data}
Two smooth pipes are each 10 m long. One has a diameter of 20 mm, the other of 10 mm. The table has the flow of water. The numbers are computed with formulas of Chapter 6, and nobody measured them.

| Pressure in Pa | 20 | 50 | 10,000 | 100,000 |
| --- | ---: | ---: | ---: | ---: |
| 20 mm, mL/s | 7.9 | 19.6 | 397 | 1480 |
| 10 mm, mL/s | 0.49 | 1.23 | 60.5 | 226 |

- *(a)* Divide the first row by the second in each column. Where does the fourth power hold?
- *(b)* Compute Re for each number. Where is the border?
- *(c)* From 10,000 to 100,000 Pa the pressure is ten times as large. How much does the flow grow? What would a smooth flow do?
- *(d)* Which power of the diameter do the last two columns have?
- *(e)* Find in words a reason why the narrow pipe is *less* bad in a rough flow than in a smooth one.
:::
