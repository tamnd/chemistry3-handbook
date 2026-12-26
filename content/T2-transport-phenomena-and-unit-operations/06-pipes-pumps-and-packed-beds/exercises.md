---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. If nothing else is said, water has 998 kg/m³ and 1.0 mPa s, air has 1.2 kg/m³ and 0.018 mPa s, the air outside has 101.3 kPa, $g = 9.81$ m/s², and all pipes are polished. Two digits are enough in each answer with a friction factor. The text says which numbers are invented.

## First steps

::: exercise exr:pum-garden-hose {level=1 kind=computation}
A garden hose is 20 m long and has an inner width of 13 mm. It gives 15 L of water in a minute.

- *(a)* Find the pressure that friction takes, in the four steps of @ex:pum-four-steps.
- *(b)* Do it again for a hose of 19 mm.
- *(c)* The tap has 3.0 bar. Which of the two hoses still gives a strong jet at its end when it is 80 m long?
:::

::: exercise exr:pum-read-four-points {level=1 kind=data views=true}
Use @fig:pum-friction-chart.

- *Curve:* read the friction factor at the Reynolds numbers 100, 1000, 20,000 and 1,000,000.
- *Symbols:* compute the same four with @eq:pum-laminar and @eq:pum-smooth. By how many percent did your eye miss?
- *Particles:* draw a thread of dye in the pipe for the second and for the third point.
- *(d)* What do you answer when somebody asks for $f$ at 3000?
:::

::: exercise exr:pum-height-into-bar {level=1 kind=computation}
- *(a)* A water tower stands 50 m above a tap. Which pressure has the tap at most, in bar?
- *(b)* How much more pressure is on the ears at the bottom of a pool of 3 m than at its surface?
- *(c)* A village lies 120 m above the pump. Which pressure must the pump give at least?
- *(d)* A pump gives a head of 24 m. How many bar is this for water, and how many for an oil of 900 kg/m³?
:::

::: exercise exr:pum-which-pump {level=1 kind=data}
A pipe asks for $H = 15 + 0.05\,\dot V^2$, in metres with $\dot V$ in m³/h. At least 12 m³/h are needed. A shop has three pumps. Their heads in metres are invented.

| $\dot V$ in m³/h | 0 | 5 | 10 | 15 | 20 |
| --- | ---: | ---: | ---: | ---: | ---: |
| pump A | 20 | 19 | 16 | 11 | 4 |
| pump B | 40 | 38 | 32 | 22 | 8 |
| pump C | 60 | 50 | 20 | none | none |

- *(a)* Draw the three curves and the curve of the pipe on one sheet.
- *(b)* Which flow does each pump give?
- *(c)* Which one do you take? Pump C has the greatest head of all. Why does it not help?
:::

::: exercise exr:pum-suction-on-a-mountain {level=1 kind=estimation}
The pressure of the air falls with the height. A rule for it is $p = 101\ \text{kPa}\times\mathrm{e}^{-h/8\,\text{km}}$. The water has 10 °C and a vapour pressure of 1.2 kPa.

- *(a)* How high can a pump at best suck water at 1500 m, at 3000 m and at 5000 m?
- *(b)* A real pump needs 2.5 m at its inlet, and its pipe takes 1 m. How high may it stand above the water at 3000 m?
- *(c)* Would the same pump have more or less trouble if it had to *push* the water 20 m up there?
:::

## Two ideas at once

::: exercise exr:pum-eighty-or-hundred {level=2 kind=context}
The farm of @ex:pum-four-pipes must choose between 80 and 100 mm. One metre of the pipe costs 12 coins with 80 mm and 14 coins with 100 mm. A kilowatt hour costs 0.20 coins. The prices are invented.

- *(a)* After how many years has the wider pipe paid for itself?
- *(b)* The farm later needs 15 m³/h. How does the answer change? Take the same $f$.
- *(c)* Name two things that the sum leaves out.
:::

::: exercise exr:pum-two-side-by-side {level=2 kind=data views=true}
A pump gives $H_\mathrm{p} = 20 - 0.05\,\dot V^2$ and a pipe asks for $H = 5 + 0.10\,\dot V^2$, in metres and m³/h.

- *Symbols:* find the flow for one pump, for two side by side and for two one after the other.
- *Curve:* draw all four curves and mark the three points.
- *Symbols again:* a wider pipe asks for $H = 5 + 0.01\,\dot V^2$. Find the three flows once more.
- *Words:* write a rule of one sentence for a friend who has two pumps in the garage.
:::

::: exercise exr:pum-dirty-filter {level=2 kind=derivation}
A sand filter works slowly, so only the first part of @eq:pum-ergun counts. The pressure over the bed is always the same.

- *(a)* Dirt fills the holes evenly, and $\varepsilon$ falls from 0.40 to 0.36. Which share of the flow is left?
- *(b)* In another filter the dirt stays on top, as a layer of 2 mm with grains of 20 µm and $\varepsilon = 0.50$. Compute the pressure of this layer at 5 mm/s, and compare it with 1 m of clean sand of 1 mm from @ex:pum-sand-filter.
- *(c)* Explain with *(b)* why the uppermost centimetres of a slow filter are scraped off, and the rest may stay.
:::

::: exercise exr:pum-mixed-grains {level=2 kind=context}
Two beds have the same height. One has balls of 5 mm. In the other the holes between the same balls are filled with sand of 0.5 mm.

- *(a)* Without sand the balls have $\varepsilon = 0.40$. The sand that fills the holes has $\varepsilon = 0.40$ in its own room. How large is the share of the empty room in the second bed?
- *(b)* Which size of grain counts now in @eq:pum-ergun, roughly? By which power of ten does the pressure rise for a slow flow?
- *(c)* A road is built on a layer of stones. Why does the builder wash the sand out of the stones first?
:::

::: exercise exr:pum-scale {level=2 kind=computation}
**Which resistance?** Hard water has left scale in the pipe of 50 mm of @ex:pum-four-pipes. The width is a tenth smaller all along the way.

- *(a)* The flow is kept. By which factor does the pressure rise? Take the same $f$.
- *(b)* The pressure is kept. Which share of the flow is left?
- *(c)* In another line only a tenth of the length has this scale. By how much does the pressure rise there for the same flow?
- *(d)* Scale is also rough. Does this make your answers too large or too small?
:::

::: exercise exr:pum-re-in-a-bed {level=2 kind=derivation}
Take the thin pipes of @eq:pum-thin-pipe with the speed $u_0/\varepsilon$ in them.

- *(a)* Show that their Reynolds number is $\dfrac23\,\dfrac{\rho u_0d_\mathrm{p}}{\eta(1-\varepsilon)}$.
- *(b)* How large is it where the two parts of @eq:pum-ergun are equal?
- *(c)* In a straight pipe the eddies come at about 2300. What makes the bed so different?
:::

::: exercise exr:pum-three-tanks {level=2 kind=computation}
One main feeds three equal tanks through three pipes (@fig:pum-problem-three-tanks). All outlets lie at the same height, and all pipes have the same $f$. Pipe A has 20 mm and 10 m, pipe B 25 mm and 20 m, pipe C 32 mm and 100 m.

- *(a)* Guess first. Which tank is full first, and which last?
- *(b)* Show that the flow in each pipe goes with $\sqrt{d^5/L}$.
- *(c)* The main gives 10 m³/h. How much goes through each pipe?
- *(d)* Somebody closes pipe B, and the pressure of the main stays. What happens to the flows in A and C?
:::

::: figure fig:pum-problem-three-tanks {fig=t2-06-problem-three-tanks width=1}
Three pipes from one main into three equal tanks: a narrow short one, a middle one, and a wide long one. Which tank is full first?
:::

::: exercise exr:pum-sugar-in-air {level=2 kind=computation}
Sugar crystals of 0.5 mm shall float in air of 20 °C. Take 1590 kg/m³ for the sugar and $\varepsilon = 0.42$.

- *(a)* Which speed does @eq:pum-umf give?
- *(b)* Test with @eq:pum-ratio whether the second part may be left out. With both parts it is 0.17 m/s. By how many percent was *(a)* wrong?
- *(c)* How large is the pressure below a bed of 20 cm? Give it in pascals and in centimetres of water.
- *(d)* What happens to the bed when all crystals are ground to a quarter of their size?
:::

## A whole evening

::: exercise exr:pum-cheapest-width {level=3 kind=derivation}
A pipe costs $a\,x^{3/2}$ in each year, where $x$ is its width divided by 100 mm. Its friction costs $b\,x^{-5}$ in each year.

- *(a)* Why does the friction have the power −5?
- *(b)* Find the width with the lowest sum.
- *(c)* Show that at the lowest point the pipe costs $10/3$ times as much as the friction, whatever $a$ and $b$ are.
- *(d)* Put in $a = 1500$ and $b = 112$ (invented, in coins for each year). Find the best width. How much more does one pay with 63 mm, and how much with 100 mm?
- *(e)* The price of energy doubles. By how many percent does the best width change?
:::

::: exercise exr:pum-carry-sand-up {level=3 kind=estimation}
Water shall carry sand up an upright pipe of 100 mm.

- *(a)* Compute with Stokes' law how fast a grain of 0.5 mm sinks in still water. Test Re. Why must the answer be wrong, and in which direction?
- *(b)* The drag of a grain up to a Reynolds number of some hundred is Stokes' drag times $1 + 0.15\,\mathrm{Re}^{0.687}$ (@sec:vsc-stokes-stops). Find the speed by trying.
- *(c)* Which flow in L/s is needed at least? What would you take in practice, and why?
- *(d)* A grain of 1 mm sinks with 0.16 m/s. Compare the growth with the square of the size.
:::

::: exercise exr:pum-magic-device {level=3 kind=context}
**Can it be true?** A salesman writes: "Clip our device on your water pipe. It puts the water in order, and your pump needs half the power." The house has a pump that lifts the water by 30 m and gives 20 m at the tap. Friction takes 3 m.

- *(a)* Suppose the device took *all* friction away. Which share of the power would be saved?
- *(b)* Now a long pipe over flat land, where friction is everything. By which factor would $f$ have to fall for the half? Compare with the polished pipe in @fig:pum-friction-chart. The steel pipe has $f = 0.023$ at Re = 70,000.
- *(c)* What would you like to see measured before you buy? Give a test with a control.
- *(d)* Which honest ways save half the power in a long pipe?
:::

::: exercise exr:pum-three-grains-wide {level=3 kind=data}
**Break it.** Somebody pours balls of 5 mm into a tube of 15 mm and lets water run through slowly. The pressure is compared with @eq:pum-ergun for $\varepsilon = 0.40$. The numbers are invented.

| Tube over ball | 3 | 5 | 10 | 20 | 50 |
| --- | ---: | ---: | ---: | ---: | ---: |
| measured over computed | 0.40 | 0.62 | 0.83 | 0.92 | 0.98 |

- *(a)* Draw the ratio against the first line. From which width on would you trust the formula to 10 %?
- *(b)* At a flat wall the balls cannot lie as close as inside. Which $\varepsilon$ explains the first number, if only the first part of the equation counts? Solve by trying.
- *(c)* A second effect works the other way. The wall of the tube holds the water, too, and @eq:pum-ergun does not count this wall. For the tube of 15 mm compute the wall of the tube and the surface of the balls in one metre.
- *(d)* A student builds a small model of a big reactor, 3 balls wide, and measures the pressure in it. What do you advise?
:::
