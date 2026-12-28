---
title: Problems
---

One star is one idea in a new case. Two stars need two ideas, or an idea and data. For three stars you find the way yourself, and there is a hint in the solutions. Write down a guess before you compute. If nothing else is said, the water has 25 °C, $K = 1.23\times10^{-17}\ \mathrm{m^3/s}$ and $k_\mathrm{B}T = 4.12\times10^{-21}$ J. All lakes, inks and reports here are invented, and so are the numbers in the tables.

## First steps

::: exercise exr:dlv-five-waters {level=1 kind=computation}
Five waters hold salt with single charges: clean water that stood open in the air (0.0025 mmol/L), rain (0.10), tap water (5.0), blood (150) and the sea (700).

- *(a)* Compute the Debye length of each one with @eq:dlv-fade.
- *(b)* How much more salt makes the length ten times shorter?
- *(c)* A grain is 100 nm wide. In which of the five waters is its cloud thicker than the grain itself?
:::

::: exercise exr:dlv-pull-at-two-gaps {level=1 kind=computation}
Two balls of silica in water have $r = 250$ nm and $A_\mathrm{H} = 0.80\times10^{-20}$ J.

- *(a)* Compute the energy of the pull at 2.0 nm and at 20 nm, in $k_\mathrm{B}T$.
- *(b)* The force is $A_\mathrm{H}r/(12h^2)$. Compute it at both gaps.
- *(c)* By which factors do energy and force fall? Why are they different?
:::

::: exercise exr:dlv-read-the-curve {level=1 kind=data}
Look at @fig:dlv-hill-and-hole.

- *(a)* Read the height of the hill and its gap.
- *(b)* Read the depth of the second hole and its gap.
- *(c)* A pair sits in the second hole. How high is the hill as seen from there?
- *(d)* At which places of the curve is the force zero? Which way does it point between them?
:::

::: exercise exr:dlv-time-to-half {level=1 kind=computation}
A salt has taken the hill away. One glass holds $2.0\times10^{14}$ grains in a cubic metre, a second one $5.0\times10^{15}$.

- *(a)* Compute the half time for both.
- *(b)* Which share of the pieces is left in the second glass after one hour?
- *(c)* How many grains has a lump then, on average?
- *(d)* You did not need the size of the grains. Why not?
:::

## A little more

::: exercise exr:dlv-two-charges {level=2 kind=computation views=true}
Table salt clears a mud at 160 mmol/L. Now somebody takes a salt with two charges on both ions, like magnesium sulfate.

- *(a)* How much of it is needed if the grains are weakly charged, and how much if they are strongly charged?
- *(b)* Calcium chloride has two charges on one ion only. For weakly charged grains only the ionic strength counts. How much is needed now?
- *(c)* In the table of @sec:dlv-two-latexes find the factor between $\ce{Na+}$ and $\ce{Ca^2+}$. To which limit is it closer?
- *(d)* Say it in three views. What does one see in the glass, what do the ions do at the grain, and which number in @eq:dlv-corner is changed by the charge of the ion?
:::

::: exercise exr:dlv-small-or-large {level=2 kind=derivation views=true}
Two powders of one stuff have the same potential of 30 mV and $A_\mathrm{H} = 10^{-20}$ J. One has grains 50 nm wide, the other one 500 nm. Both stand in 100 mmol/L of table salt, with the same mass in a litre.

- *(a)* The model grain has a hill of $14.7\,k_\mathrm{B}T$ in this water. Find the hill for both powders without a new curve.
- *(b)* How many more small grains than large ones are in a litre?
- *(c)* Which powder clumps first, and why do two reasons point the same way?
- *(d)* The second hole of the model grain is $3.7\,k_\mathrm{B}T$ deep. What do you expect for the large grains, hill or not?
- *(e)* Draw both curves in one graph and two glasses below it.
:::

::: exercise exr:dlv-six-points {level=2 kind=data}
Someone measured the stability ratio of a clay in six salt waters.

| Salt in mol/L | 0.020 | 0.030 | 0.040 | 0.060 | 0.10 | 0.20 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $W$ | 4000 | 500 | 110 | 14 | 1.1 | 1.0 |

- *(a)* Draw the points as in @fig:dlv-latex-corner and find the corner.
- *(b)* How steep is the falling line?
- *(c)* What would the clay do in tap water with 5 mmol/L, and what in the sea? How sure are you for each of the two?
- *(d)* Someone reports only the points at 0.020 and 0.20 mol/L. Between which two numbers can the corner lie?
:::

::: exercise exr:dlv-two-lakes {level=2 kind=estimation}
A storm brings 20 mg of clay into each litre of two lakes. The grains are about 1 µm wide with 2650 kg/m³. The soft lake has an ionic strength of 0.30 mmol/L, almost all of it from ions with one charge. The hard lake has 6.0 mmol/L, most of it from calcium.

- *(a)* How many grains are in a cubic metre?
- *(b)* What is the shortest half time that is possible for them?
- *(c)* Compute both Debye lengths. In which lake do you expect a high hill?
- *(d)* After a week the hard lake is clear and the soft one is still cloudy. Is this what the chapter says? Name one more thing that you would like to know.
:::

::: exercise exr:dlv-walk-to-zeta {level=2 kind=computation}
Grains of clay in thin salt water walk with the mobility $-3.1\times10^{-8}\ \mathrm{m^2/(V\,s)}$.

- *(a)* Compute the zeta potential.
- *(b)* How far does a grain go in one second in a field of 500 V/m, and in which direction?
- *(c)* After somebody has added salt, the mobility is $-1.2\times10^{-8}\ \mathrm{m^2/(V\,s)}$. By which factor did zeta fall? By which factor did the push at $h = 0$ fall?
- *(d)* "So the clay has lost more than half of its charge." Answer in two sentences.
:::

::: exercise exr:dlv-ink-with-lumps {level=2 kind=context}
Two bottles of black ink stand on a shelf. In the first one there is a soft dark layer at the floor, and one shake brings it up again. Into the second one somebody has dipped a pen that was wet with sea water. It has lumps now, and no shaking helps.

- *(a)* In which hole of @fig:dlv-hill-and-hole do the grains of each bottle sit?
- *(b)* What did the sea water do?
- *(c)* A friend wants to save the second bottle and thins it with very clean water until the salt is as low as before. Why does this not help?
- *(d)* What could the maker of the ink do, so that sea water does no harm? (Look at @fig:dlv-what-is-left-out.)
:::

::: exercise exr:dlv-lasts-a-month {level=2 kind=estimation}
A colour for walls is allowed to lose half of its pieces in 30 days, and not sooner. It holds $5.0\times10^{15}$ grains in a cubic metre, and it behaves like our model grain.

- *(a)* How large must $W$ be at least?
- *(b)* Turn this into a hill with @eq:dlv-w.
- *(c)* The month becomes ten years. How many $k_\mathrm{B}T$ more do you need?
- *(d)* What do you learn from (c) for somebody who sells such colours?
:::

## Find your own way

::: exercise exr:dlv-two-plates {level=3 kind=derivation}
In @sec:dlv-each-with-each one molecule stood before a thick wall. Its energy at the distance $x$ is $-\pi Cn/(6x^3)$. Now you turn the molecule into a second wall.

- *(a)* The second wall has the same stuff, with $n$ molecules in a cubic metre. Cut it into slices. Which energy has a slice of 1 m² at the distance $x$ from the first wall?
- *(b)* Add up all slices from $x = h$ outward. Find @eq:dlv-walls and the constant $A_\mathrm{H}$ in terms of $C$ and $n$.
- *(c)* Find the pressure between the walls as the slope of the energy. Compute it for $A_\mathrm{H} = 10^{-20}$ J at 1 nm and at 10 nm, and compare it with the pressure of the air.
- *(d)* Each direction of adding took away one power. Two long thin threads that lie side by side: which power do you expect for each metre of thread?
:::

::: exercise exr:dlv-where-both-vanish {level=3 kind=derivation}
At the corner the hill just touches the zero line. In @fig:dlv-hill-melts it lies between two of the curves.

- *(a)* Write down the two conditions $V = 0$ and $\mathrm{d}V/\mathrm{d}h = 0$ for @eq:dlv-sum. Divide one by the other and find the gap.
- *(b)* Find $\lambda_\mathrm{c}$ and show that the radius drops out.
- *(c)* Both ions of the salt have the charge number $z$. How does $c_\mathrm{c}$ go with $z$, if $\varphi_*$ is at its ceiling $4k_\mathrm{B}T/(ze)$?
- *(d)* And if the potential is small? What does a measured power of 4 tell you about the grains?
- *(e)* The real corner is where $W$ becomes 1. Is it at more or at less salt than your formula says?
:::

::: exercise exr:dlv-too-much {level=3 kind=context views=true}
A works tests its brown river water in six jars with more and more of an iron salt. The ions of it have three charges and stick well to clay.

| Jar | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Dose in µmol/L | 0 | 20 | 60 | 200 | 600 | 6000 |
| Water after an hour | brown | brown | clear | brown | brown | clear |

- *(a)* Explain the jars 1 to 4 with @fig:dlv-ions-that-stick.
- *(b)* Which sign has zeta in each of the first five jars?
- *(c)* Jar 6 is clear again. Is it for the same reason as jar 3?
- *(d)* Draw for the jars 1, 3 and 4 what one sees, what a grain looks like, and the curve of the energy.
- *(e)* The next day the river carries twice as much clay. In which direction do you move the dose?
:::

::: figure fig:dlv-water-works {fig=p8-11-problem-water-works width=1}
Six jars after an hour, with more and more of the clearing salt from left to right. For @exr:dlv-too-much.
:::

::: exercise exr:dlv-magnet {level=3 kind=context}
A firm sells a magnet for the water pipe. "The field charges the grains of lime, so they push each other off and cannot stick. Magnetised water even dissolves the old lime in your kettle."

- *(a)* The advertisement makes three claims. Write each one down in a form that can be tested.
- *(b)* The smallest magnet that an electron makes has $9.3\times10^{-24}$ J in a field of 1 T. The magnet on the pipe has 0.1 T. Compare the energy with $k_\mathrm{B}T$.
- *(c)* What would "charged grains" need besides a charge, so that they do not stick in hard water?
- *(d)* The page shows a letter from a happy buyer. Plan a test with two kettles that could convince you, or the firm. What must the person who judges the lime not know?
:::

::: exercise exr:dlv-force-against-theory {level=3 kind=data}
Someone brings two balls with $r = 2.0$ µm together and writes down the force. It is a push at every gap.

| Gap in nm | 1.0 | 5.0 | 10 | 15 | 20 | 30 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Force in nN | 2.10 | 0.98 | 0.47 | 0.23 | 0.11 | 0.03 |

- *(a)* Find the Debye length from the points between 5 and 20 nm.
- *(b)* On the shelf stand three bottles of table salt with 0.5, 2.0 and 10 mmol/L. Which one was it?
- *(c)* Go on with your exponential to 1.0 nm. Subtract the pull with $A_\mathrm{H} = 2\times10^{-21}$ J. How much is missing to the measured force?
- *(d)* Which line of @fig:dlv-what-is-left-out could explain the rest? What would you measure next to test it?
- *(e)* The instrument feels 0.03 nN. What can you say about 40 nm?
:::

::: exercise exr:dlv-why-cells-do-not-clump {level=3 kind=context}
Blood has the salt of about 150 mmol/L. Red cells float in it, some micrometres wide and with a minus charge, and in flowing blood they part again after they have touched.

- *(a)* How far does the charge of a cell reach?
- *(b)* Take the cell as a ball with a radius of 4 µm. The second hole of the model grain is $3.7\,k_\mathrm{B}T$ deep in 100 mmol/L, and here it is a little deeper. How deep would the hole of the cell be, if it were a ball of quartz with 30 mV?
- *(c)* A cell is mostly water. What does this do to $A_\mathrm{H}$?
- *(d)* The skin of a cell is covered with chains of sugars that stand out into the water, farther than the charge reaches. What can they do that charge cannot?
- *(e)* So why is it wise for a living thing not to trust in charge as its only guard? Give a reason with numbers from this chapter.
:::
