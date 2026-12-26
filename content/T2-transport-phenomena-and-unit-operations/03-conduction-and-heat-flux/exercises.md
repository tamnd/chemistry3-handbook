---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Begin each problem with the question "which resistance is the largest?". If nothing else is said, the air at a wall has 0.125 m² K/W inside and 0.040 m² K/W outside, and the conductivities come from the table in @sec:cdc-conductivity. The text says which numbers are invented.

## First steps

::: exercise exr:cdc-pan {level=1 kind=computation}
A stove gives 1500 W to a pan with a bottom of 0.030 m². The bottom is 5 mm thick.

- *(a)* How large is the heat flux?
- *(b)* How large is the fall of temperature through a bottom of aluminium, and through one of stainless steel?
- *(c)* Many steel pans have a layer of aluminium inside the bottom. What is it good for? Think of a flame that is hot at some places and not at others.
:::

::: exercise exr:cdc-five-plates {level=1 kind=data}
Five plates of 2 cm thickness are made of aluminium, stainless steel, window glass, wood and mineral wool. Through each of them goes a flux of 100 W/m².

- *(a)* Put them in the order of their fall of temperature. Use only @fig:cdc-ladder-of-conductivity and no computer.
- *(b)* Compute the five falls.
- *(c)* How thick must a steel plate be to have the same fall as the plate of wool?
:::

::: exercise exr:cdc-which-layer {level=1 kind=context}
In each case say which layer holds back most of the heat. Then say whether the proposal in brackets helps.

- *(a)* A single window pane between two rooms with still air. (Take a pane that is twice as thick.)
- *(b)* A steel pot with soup on a table, in still air. (Take a pot of copper.)
- *(c)* A person in a thin wet shirt in the wind. (Change to a dry one of the same thickness, and stand behind a wall.)
:::

::: exercise exr:cdc-unit-of-lambda {level=1 kind=derivation}
- *(a)* Get the unit of $\lambda$ from Fourier's law, and only from it.
- *(b)* Show that $a = \lambda/\rho c_p$ has the unit m²/s.
- *(c)* A friend finds a table with $\lambda$ in W/(m °C). Must he convert the numbers?
:::

::: exercise exr:cdc-cold-wall {level=1 kind=computation views=true}
In a room it is 22 °C, and the inner face of an outer wall has 14 °C. Outside it is 0 °C.

- *Symbols:* how large is the flux from the room into the wall? How large is the resistance of the whole wall with the air on both sides?
- *Curve:* draw the temperature from the air of the room to the air outside. Put a number at each boundary.
- *Particles:* what do the molecules of the air next to the wall do, and what do the atoms in the wall do?
- You put 10 cm of mineral wool on the outside. Which temperature does the inner face get?
:::

::: exercise exr:cdc-which-distance {level=1 kind=estimation}
Name the length that matters, and estimate the time with the clock of @sec:cdc-clock.

- *(a)* An apple of 8 cm comes out of the fridge. When does its middle notice the room? Take the number of water.
- *(b)* The handle of a stainless steel spoon is 15 cm long, and its bowl is in hot soup.
- *(c)* The same spoon is made of wood.
- *(d)* A pan with an aluminium bottom of 5 mm goes on a hot plate.
:::

## Two ideas at once

::: exercise exr:cdc-snow {level=2 kind=estimation}
In early winter the ground is still warm. At a certain place its temperature rises by 3.6 K for each metre that you go down. The ground there has $\lambda = 2$ W/(m K), our round number. Dry new snow has about 0.11 W/(m K) [@wikipediathermalconductivities2026].

- *(a)* How large is the heat flux out of the ground?
- *(b)* This flux goes on through 20 cm of snow. How much warmer is the ground under the snow than the top of the snow?
- *(c)* The night has −13 °C. How is it for a small plant under the snow, and how is it for one on a bare hill?
- *(d)* Which substance in the snow does the work?
:::

::: exercise exr:cdc-three-panes {level=2 kind=computation}
Take the window of @ex:cdc-window.

- *(a)* Add a third pane with a second gap. Which flux do you get?
- *(b)* Compute the temperature of the inner face for one, two and three panes.
- *(c)* How much does the fourth pane save? Why does nobody sell a window with ten panes?
- *(d)* The gap can also be filled with argon, which leads heat less well than air. Which number in your sum changes?
:::

::: exercise exr:cdc-frost-depth {level=2 kind=data}
A water pipe in the ground must not freeze. Use the numbers of @lab:cdc-ground.

- *(a)* The mean temperatures of January are −0.7 °C at 20 cm and 0.6 °C at 50 cm. In which depth is it 0 °C?
- *(b)* That was the mean of a whole month. Now think of a hard frost: at the surface the temperature swings by 10 K round a mean of 2 °C, with a period of 28 days. Take $a = 1\times10^{-6}$ m²/s. How large is $\delta$?
- *(c)* In which depth does this swing just reach 0 °C?
- *(d)* Real frost does not go so deep. What does the water in the ground do when it freezes, and why does this slow the frost down?
:::

::: exercise exr:cdc-freezer-wall {level=2 kind=computation views=true}
A freezer has −18 °C inside and stands in a kitchen of 22 °C. Its wall has 6 cm of foam with $\lambda = 0.03$ W/(m K), our round number. The air has 0.125 m² K/W on *both* sides.

- *Symbols:* compute the flux and the temperature of both faces.
- *Curve:* draw the staircase from the kitchen to the frozen peas. In which direction does the heat go?
- *Particles:* why is a foam with small bubbles better than one with a few large holes?
- The freezer has 3 m² of wall. How much heat comes in during a day, in kWh?
:::

::: exercise exr:cdc-large-egg {level=2 kind=estimation}
An egg of a hen needs a certain time until its middle has the right temperature.

- *(a)* An egg of a goose has the same form and twice the mass. How many times as long does it need?
- *(b)* An egg of an ostrich is about three times as long as an egg of a hen, our round number. And this one?
- *(c)* A friend says: "Twice the mass, twice the time." In which case would he be right?
:::

::: exercise exr:cdc-empty-wall {level=2 kind=context}
Old houses often have a double wall: brick, a gap of 5 cm, brick.

- *(a)* Which resistance would the gap have, if the air in it stood perfectly still? Use the table.
- *(b)* The measured value is only about 0.18 m² K/W. What does the air do in the gap, and what else crosses it without needing air?
- *(c)* Somebody fills the gap with mineral wool. Wool leads heat better than still air. Why does the wall get better all the same?
- *(d)* In a vacuum flask the gap holds no gas at all, and its walls shine like a mirror. Which two ways are closed here?
:::

::: exercise exr:cdc-three-walls {level=2 kind=context}
@fig:cdc-problem-three-walls shows the temperature in three walls. Each of them has three layers of the same thickness, and the heat goes from left to right.

- *(a)* In which wall do all three layers have the same conductivity?
- *(b)* Read off the falls in wall B. Which layer leads heat best, and how do the three conductivities compare?
- *(c)* One wall is not in a steady state. Which one, and how do you see it? Is it getting warmer or colder?
- *(d)* Can you say from the picture whether A or B loses more?
:::

::: figure fig:cdc-problem-three-walls {fig=t2-03-problem-three-walls width=1}
Three walls with three layers each. What do the slopes tell? The profiles are invented.
:::

## A long way

::: exercise exr:cdc-side-by-side {level=3 kind=derivation}
A wall has layers *beside* each other. A share $f$ of its area is a material with $\lambda_1$, and the rest has $\lambda_2$. The thickness is $d$, and the two faces have the temperatures $T_1$ and $T_2$.

- *(a)* What do the two parts have in common now, the flux or the fall of temperature?
- *(b)* Show that the mean flux is $\big(f\lambda_1 + (1-f)\lambda_2\big)(T_1 - T_2)/d$.
- *(c)* Steel screws go through 10 cm of mineral wool, from face to face. They take 0.1 % of the area. By how many percent does the loss grow?
- *(d)* When do you add resistances, and when do you add their inverses?
:::

::: exercise exr:cdc-ball {level=3 kind=derivation}
A hot ball with the radius $r_1$ has a coat up to the radius $r_2$. The area of a sphere is $4\pi r^2$.

- *(a)* Show that $\dot Q = \dfrac{4\pi\lambda(T_1 - T_2)}{1/r_1 - 1/r_2}$.
- *(b)* Take $r_1 = 10$ cm, $\lambda = 0.04$ W/(m K) and 50 K. Compute $\dot Q$ for coats of 2, 5, 10 and 30 cm.
- *(c)* What happens when the coat gets thicker without end? Compare with the flat wall and with the pipe.
- *(d)* Why does a small animal need more food for each kilogram than a large one? Use the result of (c).
:::

::: exercise exr:cdc-thin-wire {level=3 kind=derivation}
A wire of the radius $r_1$ has a coat up to $r$. The air takes $h$ from the surface.

- *(a)* Write down the sum of the two resistances for one metre of wire.
- *(b)* Show that this sum is smallest at $r = \lambda/h$.
- *(c)* A plastic coat has $\lambda = 0.2$ W/(m K), our round number, and $h$ is 10 W/(m² K). Up to which radius does the coat help the wire to stay cool?
- *(d)* Why is there no such radius for a flat wall?
:::

::: exercise exr:cdc-wall-makes-heat {level=3 kind=derivation}
Fresh concrete sets and makes heat while it does so. A wall of the thickness $2L$ makes the heat $q$ in each cubic metre and each second. Both faces are kept at the same temperature $T_0$. The state is steady.

- *(a)* Why is the slope zero in the middle?
- *(b)* How much heat goes through the plane at the distance $x$ from the middle?
- *(c)* Show that the middle is hotter than the faces by $qL^2/2\lambda$.
- *(d)* Take $q = 300$ W/m³ and $\lambda = 1.7$ W/(m K), our round numbers. How much hotter is the middle of a wall that is 1 m thick, and of one that is 20 cm thick? Which rule of Chapter 1 do you see again?
:::

::: exercise exr:cdc-paint-claim {level=3 kind=context}
*Can it be true?* We wrote this sentence for the book: "A single coat of our paint, only 0.3 mm thick, saves you 40 % of the heating."

- *(a)* Take the brick wall of @ex:cdc-wall. Which resistance would the paint need, to bring the loss down by 40 %?
- *(b)* Which $\lambda$ would the paint need for this?
- *(c)* Compare it with the $\lambda$ of still air. What do you conclude?
- *(d)* What can such a paint save at the most, if it leads heat as badly as still air?
- *(e)* The seller answers: "Our paint sends the radiation back." Which number of the sum does he mean now? Say that 5 of the 8 W/(m² K) at the inner face go by radiation, our round number. What is the most that a perfect mirror could save there?
:::
