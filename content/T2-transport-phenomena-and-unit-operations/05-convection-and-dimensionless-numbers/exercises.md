---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the solutions. Begin each problem with the question "where is the film?". If nothing else is said, water has 998 kg/m³, 1.00 mPa s and 0.60 W/(m K), and air has 1.20 kg/m³, 0.0182 mPa s and 0.0257 W/(m K), both at 20 °C. The text says which numbers are invented.

## First steps

::: exercise exr:cnv-five-flows {level=1 kind=computation}
Compute the Reynolds number and say smooth, turbulent or in between. The sizes and speeds are our round numbers.

- *(a)* Honey with 1400 kg/m³ and 10 Pa s runs with 2 cm/s through a tube of 10 mm.
- *(b)* Water goes with 0.20 m/s through a drinking straw of 5 mm.
- *(c)* Water goes with 1.5 m/s through a garden hose of 13 mm.
- *(d)* Air goes with 2.0 m/s through a windpipe of 18 mm.
- *(e)* Air goes with 3.0 m/s through a duct of 10 cm.
:::

::: exercise exr:cnv-film-from-h {level=1 kind=computation}
- *(a)* Water has $h$ = 500 W/(m² K) at a wall. How thick is the film?
- *(b)* Air has $h$ = 10 W/(m² K). How thick is the film?
- *(c)* An oil with $\lambda$ = 0.14 W/(m K) has $h$ = 50 W/(m² K). How thick is the film?
- *(d)* The film in a stream of water is 0.10 mm. How large is $h$, and how much heat leaves 1 m² of a wall that is 5 °C warmer?
- *(e)* Sugar leaves a crystal with $k$ = 2.0 × 10⁻⁵ m/s. How thick is its film?
:::

::: exercise exr:cnv-falling-ball {level=1 kind=derivation}
A ball falls through a liquid. The liquid holds it back with a force $F$. It depends on the diameter $d$, the speed $u$, and on $\rho$ and $\eta$ of the liquid.

- *(a)* Count. How many pure numbers does the rule need?
- *(b)* One of them is $\mathrm{Re}$. Build the other one from $F$, $\rho$, $u$ and $d$.
- *(c)* When the ball is tiny and slow, the density of the liquid does not matter any more. Count again. What can you now say about $F$ without any measurement?
:::

::: exercise exr:cnv-cloth-from-chart {level=1 kind=data views=true}
Four pairs of thermometers hang in four places. The readings are computed with the model of this chapter.

| Place | Dry | Wet |
| --- | ---: | ---: |
| K | 25 °C | 13.9 °C |
| L | 35 °C | 25.8 °C |
| M | 15 °C | 9.4 °C |
| N | 45 °C | 20.4 °C |

- *Curve:* read the relative humidity of each place from @fig:cnv-wet-bulb.
- *Symbols:* at which humidity are both sides of @eq:cnv-wet-bulb zero? What do the two thermometers then show?
- *Particles:* in place N water leaves the cloth fastest of all. Why does the cloth not get colder and colder?
:::

::: exercise exr:cnv-race-in-a-strip {level=1 kind=context}
In a test strip a liquid runs through a flat channel that is 10 cm long. One of its walls has a dye that must catch sugar molecules. The liquid goes with 1.0 cm/s. The sizes are our round numbers.

- *(a)* How long does the liquid stay in the channel?
- *(b)* A molecule in the middle must go 0.5 mm to the wall. How long does this take by the clock of Chapter 1, with $D = 5.2\times10^{-10}$ m²/s?
- *(c)* Who wins the race? What does the strip show?
- *(d)* The next strip has a channel in which the way to the wall is 0.05 mm. Who wins now?
:::

## Two ideas at once

::: exercise exr:cnv-air-and-water {level=2 kind=derivation}
Water and air run through the same smooth pipe at the same Reynolds number, and it is above 10,000.

- *(a)* Show with @eq:cnv-pipe that the ratio of the two $h$ is the ratio of the two $\lambda$ times the third root of the ratio of the two $\mathrm{Pr}$.
- *(b)* Put in the numbers.
- *(c)* How many times faster must the air be?
- *(d)* Which of the two pulls more strongly at the wall, and how many times?
:::

::: exercise exr:cnv-two-tanks-cool {level=2 kind=estimation}
A tank with 1 L and one with 1000 L, both of the shape of @fig:cnv-cooling-jacket-loses, are full of hot water of 60 °C and are stirred. They stand in a stream of water of 10 °C. Take 500 W/(m² K) for the wall of both.

- *(a)* Show that the mean time of the cooling is $\rho c_p V/(hA)$, with the wall $A$ and the volume $V$.
- *(b)* Compute it for both tanks.
- *(c)* After which time does each of them have 30 °C?
- *(d)* What changes when both tanks stand in air, with 10 W/(m² K)?
:::

::: exercise exr:cnv-dry-with-friction {level=2 kind=computation}
Air of 20 °C and 50 percent relative humidity blows with 10 m/s through a smooth channel. Its walls are wet and are kept at 20 °C. A gauge says that the friction at the wall is 0.30 Pa. Air that is full of vapour has 17.3 g of water in each cubic metre at this temperature.

- *(a)* Compute $f/8$.
- *(b)* Compute the mass transfer coefficient $k$ with $\mathrm{Sc}$ = 0.61.
- *(c)* How much water leaves one square metre in an hour?
- *(d)* The fan now runs twice as fast. The friction factor falls a little, by about 16 percent. How much water leaves now?
:::

::: exercise exr:cnv-points-to-one-line {level=2 kind=data views=true}
@fig:cnv-problem-points-to-one-line has three sets of measurements, two for each pipe [@stantonpannell1914].

::: figure fig:cnv-problem-points-to-one-line {fig=t2-05-problem-points-to-one-line width=1}
On the left six measurements as they were made. On the right empty axes with the line for turbulent flow. Where do the six points go?
:::

| Set | Fluid | $d$ in mm | $\bar u$ in m/s | $\tau_\mathrm s$ in Pa | $\eta/\rho$ in m²/s |
| --- | --- | ---: | ---: | ---: | ---: |
| 1 | water | 12.55 | 1.70 and 2.43 | 9.66 and 17.7 | 1.14 and 1.11 × 10⁻⁶ |
| 2 | air | 28.55 | 6.07 and 16.45 | 0.170 and 1.00 | 1.48 × 10⁻⁵ |
| 3 | air | 126.2 | 10.04 and 13.42 | 0.292 and 0.484 | 1.49 × 10⁻⁵ |

- *Symbols:* compute $\mathrm{Re}$ and $f$ for the six points. The densities are 999, 1.226 and 1.219 kg/m³.
- *Curve:* put the six points into the empty axes. Which set lies farthest to the right, and why is it not the one with the fastest stream?
- *Particles:* the points of sets 1 and 2 overlap. What is the same in the water and in the air when two points lie on each other?
:::

::: exercise exr:cnv-wind-chill {level=2 kind=context}
The weather report says: "The air has 2 °C, but in the wind it feels like −5 °C." The two numbers are invented.

- *(a)* What does a wind do to the film of air on your skin?
- *(b)* A thermometer hangs in this wind, and it is dry. What does it show?
- *(c)* A friend is afraid that the water pipe in the garden freezes, because it feels like −5 °C. What do you answer?
- *(d)* The same wind blows on a *wet* pipe, and the air is dry. Does your answer to (c) still hold?
:::

::: exercise exr:cnv-which-resistance {level=2 kind=context}
*Which resistance?* A fan makes the $h$ at a wall three times as large, from 10 to 30 W/(m² K).

- *(a)* The wall is a wet sheet on a line. By which factor does it dry faster, as long as it is wet all over?
- *(b)* The wall belongs to a house. It has 10 cm of wool with $\lambda$ = 0.040 W/(m K), and inside the air has 8 W/(m² K). By how many percent does the loss of heat grow?
- *(c)* Say in one sentence what makes the difference.
:::

## An evening each

::: exercise exr:cnv-drop-breaks {level=3 kind=derivation}
Large drops of rain break while they fall. The surface tension $\sigma$ holds a drop together. It has the unit N/m. The wind of the fall pulls it apart.

- *(a)* The pull of the wind has to do with the density $\rho$ of the air, the speed $u$ and the diameter $d$. Which pure number can you build from $\rho$, $u$, $d$ and $\sigma$? Say it as a race or a fight of two.
- *(b)* A falling drop has its speed when the drag, about $\rho u^2d^2$, holds its weight, about $\rho_\mathrm w g d^3$. Put this into the number of (a).
- *(c)* The drop breaks when the number of (a) is near some fixed value. Show that then the largest drop does not depend on the air at all, and give the length that comes out. Water has $\sigma$ = 0.072 N/m.
- *(d)* What would you still have to measure?
:::

::: exercise exr:cnv-price-of-time {level=3 kind=derivation}
You want a large tank to be mixed in the *same time* as the small one of @ex:cnv-ten-times. Each length grows by the factor $s$.

- *(a)* What must the turns do, by @eq:cnv-mixing-time?
- *(b)* Show that the power grows with $s^5$ and the power for each litre with $s^2$.
- *(c)* The small tank had 0.31 W for its litre. At which volume do you need ten times as much for each litre?
- *(d)* Check the height of the bars in @fig:cnv-choose-what-stays for this choice.
:::

::: exercise exr:cnv-cloth-at-45 {level=3 kind=computation}
In a dry land the air has 45 °C and 10 percent relative humidity. Somebody hangs a wet cloth around a jug. Water has these vapour pressures: 2.34 kPa at 20 °C, 2.49 kPa at 21 °C, 2.65 kPa at 22 °C, and 9.6 kPa at 45 °C. The pressure of the air is 101.3 kPa.

- *(a)* Compute $\omega = 0.622\,p/(P - p)$ for this air.
- *(b)* Try 20 °C, 21 °C and 22 °C in @eq:cnv-wet-bulb with the factor 0.90. Between which two whole degrees does the cloth stop? Take $c_p$ = 1006 J/(kg K) and $\Delta_\mathrm{vap}h$ = 2.45 MJ/kg.
- *(c)* A chart with the factor 1 gives another value. Is it higher or lower?
- *(d)* The next week the air has 45 °C and 60 percent. The model gives 36.8 °C. What does this mean for the jug?
:::

::: exercise exr:cnv-what-to-keep {level=3 kind=context}
Four recipes go from 1 L to 1000 L. For each of them say which quantity the small test should share with the large tank, and how you would run the test. @fig:cnv-test-that-tells is an example.

- *(a)* Two liquids meet and react within a second. If they meet badly, they make a brown by-product.
- *(b)* A reaction runs for six hours and gives off 20 W for each litre.
- *(c)* Thin crystals swim in the liquid, and the tips of the blades break them.
- *(d)* A reaction runs for six hours, gives off nearly no heat, and everything is dissolved.
:::

::: exercise exr:cnv-ten-times-larger {level=3 kind=context}
*Can it be true?* A seller of tanks says: "Ten times larger in each direction, same recipe, same power for each litre: same result."

- *(a)* List five quantities that are not the same in the two tanks, each with its factor.
- *(b)* Describe a recipe for which the sentence is true all the same, with numbers.
- *(c)* Describe one for which it is false.
- *(d)* Write a sentence that the seller could say with a good conscience.
:::

::: exercise exr:cnv-behind-a-pipe {level=3 kind=data}
*Break the analogy.* A wind of 10.1 m/s blows across a round pipe with an outer diameter of 30 mm, so $\mathrm{Re}$ is 20,000. For a wire or a rod across a wind the drag coefficient is about 1 [@wikipediadragcoefficient2026]. That means that the wind pushes one metre of the pipe with $F = \tfrac12\rho u^2\times d\times\qty{1}{m}$. The heat was measured by many people, and a correlation in our textbook gives $\mathrm{Nu}$ = 79 [@lienhard2024].

- *(a)* Compute $F$ and spread it over the whole surface of the metre of pipe. Which "friction" would this be?
- *(b)* Compute $h$ from it with the analogy.
- *(c)* Compute $h$ from $\mathrm{Nu}$. By which factor is (b) wrong?
- *(d)* If the analogy holds for the true friction, which share of the drag is friction?
- *(e)* The pipe is wet. Can you still foretell $k$ from $h$? Do it.
:::
