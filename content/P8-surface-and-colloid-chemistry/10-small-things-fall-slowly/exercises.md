---
title: Problems
---

One star is one idea in a new case. Two stars need two ideas, or an idea and data. For three stars you find the way yourself, and there is a hint in the solutions. Write down a guess before you compute. If nothing else is said, the water has 25 °C, 997 kg/m³ and 0.890 mPa s, quartz has 2650 kg/m³, and $k_\mathrm{B}T = 4.12\times10^{-21}$ J. All glasses, rivers and reports here are invented.

## First steps

::: exercise exr:stl-ten-things {level=1 kind=context}
Put each of these ten things into a field of @fig:stl-map. One of them has no place on the map: which one, and why? The smoke of a candle, mayonnaise, foam for shaving, a sponge for the bath, toothpaste, window glass that is red from fine gold, a jelly of gelatine, the mist over a lake, sea water after a fine filter, butter.
:::

::: exercise exr:stl-two-grains-of-silt {level=1 kind=computation}
Two grains of quartz sink in a still pond, 3.0 m deep. One is 20 µm wide and the other one 0.50 µm.

- *(a)* Compute the speed of the first one with @eq:stl-stokes.
- *(b)* Find the speed of the second one without the formula.
- *(c)* How long do they need for the 3.0 m?
- *(d)* Which of your two times do you not believe, and why?
:::

::: exercise exr:stl-an-hour-of-dance {level=1 kind=computation}
A ball of casein in thin milk is 100 nm wide.

- *(a)* Compute $D$ with @eq:stl-stokes-einstein.
- *(b)* How far does it typically get to one side in one hour?
- *(c)* How far in one day?
- *(d)* After how many days is the typical way 1 cm? What does this tell you about stirring?
:::

::: exercise exr:stl-blue-against-red {level=1 kind=computation}
A liquid holds grains of 20 nm that swallow no light.

- *(a)* How many times more light of 400 nm than of 600 nm goes aside?
- *(b)* The grains join until each lump is as large as a ball of 60 nm. How many times more light does *one* lump send aside than one grain did?
- *(c)* How many times more does the whole liquid send aside now?
- *(d)* A dim lamp stands *behind* the liquid. Which colour does it seem to have?
:::

## A little more

::: exercise exr:stl-marks-on-a-cup {level=2 kind=data views=true}
A class did the lab with starch in water of 20 °C (1.00 mPa s, and 502 kg/m³ between starch and water). These are the marks on the cup. The numbers are invented.

| Minutes | 5 | 10 | 20 | 40 |
| --- | ---: | ---: | ---: | ---: |
| Clear part, cm | 1.5 | 2.7 | 4.4 | 6.6 |

- *(a)* Compute a size for each mark with @eq:stl-clock.
- *(b)* The four sizes are not equal. Which way do they go, and what does this say about the powder?
- *(c)* Which line in @fig:stl-lab-expected comes nearest?
- *(d)* Say it in three views: what does one see, what do the grains do, and which power of $t$ would the marks follow if all grains were equal?
:::

::: exercise exr:stl-a-grain-in-oil {level=2 kind=estimation}
Olive oil has about 910 kg/m³ and 80 mPa s. A grain of quartz is in it.

- *(a)* Guess first: at which size do fall and dance agree for one second, above or below the 1 µm of water?
- *(b)* Set $ut = \sqrt{2Dt}$ and solve for $d$. Which power of $d$ do you find?
- *(c)* Compute the size for $t = 1$ s, and the way.
- *(d)* The oil slows both the fall and the dance. Why does the border move at all?
:::

::: exercise exr:stl-half-height {level=2 kind=computation views=true}
Balls of latex are 0.50 µm wide and have 1050 kg/m³. They stand in water in a tall glass, and they have found their steady state.

- *(a)* Compute $l_\mathrm{g}$ and the height that halves the crowd.
- *(b)* Do the same for quartz of this size. By which factor do the two differ, and where does it come from?
- *(c)* Draw both crowds in a layer of 0.5 mm, with 20 points each, and write beside them what a person would see.
- *(d)* How large must a ball of latex be to have the half height of the quartz?
:::

::: exercise exr:stl-which-mean {level=2 kind=computation}
A liquid holds 100 grains of 10 nm for each grain of 50 nm, all of one stuff. Use @eq:stl-means.

- *(a)* Compute the mean by number, by mass and by light.
- *(b)* Which share of the mass is in the large grains, and which share of the light comes from them?
- *(c)* In @fig:stl-three-means the three marks lie far apart. In which case would they fall on one point?
- *(d)* A firm wants to sell the liquid as "fine". Another one wants to sell a filter against its large grains. Which mean will each of them print?
:::

::: exercise exr:stl-from-flicker {level=2 kind=computation}
An instrument at 90° has $q = 1.87\times10^{7}$ 1/m. The likeness of the brightness falls to $1/\mathrm{e}$ in 0.060 ms.

- *(a)* Find $D$ and the diameter.
- *(b)* The water had 26 °C, and the program believed 25 °C. In which direction is the size wrong, and by about how much?
- *(c)* A picture from an electron microscope shows grains of 15 nm. Give two reasons, and no one needs to be wrong.
:::

::: exercise exr:stl-dust-in-the-beam {level=2 kind=estimation}
A clean liquid holds grains of 20 nm. One speck of dust with 1.0 µm has fallen into the beam. Count as if the sixth power held for the speck, too.

- *(a)* How many of the small grains send as much light as the speck?
- *(b)* How many small grains have the mass of the speck, if the density is the same?
- *(c)* In the beam are $1.5\times10^{11}$ small grains. Which share of the light comes from the speck?
- *(d)* Rayleigh's law ends far below 1 µm, and a large piece sends *less* to the side than the sixth power says. Is your answer to (a) too large or too small?
:::

::: exercise exr:stl-river-of-clay {level=2 kind=estimation}
A river comes into a still, long lake that is 4.0 m deep. The water goes on through the lake at 0.050 m/s. It carries grains of quartz with 50, 5 and 0.5 µm.

- *(a)* Which grain in @fig:stl-problem-delta goes with which path? Answer before you compute.
- *(b)* How far does a grain of each size get before it has fallen 4.0 m?
- *(c)* The lake is 20 km long. Which grains leave it with the river?
- *(d)* The sea is salty, and there the finest grains come down as well, near the mouth of the river. Which condition of @law:stl-stokes ends there? (More in Chapter 11.)
:::

::: figure fig:stl-problem-delta {fig=p8-10-problem-delta width=1}
Three grains enter a still lake at its surface, and three paths. Which path belongs to which grain? Heights and lengths have different scales.
:::

## Find your own way

::: exercise exr:stl-two-flows {level=3 kind=derivation}
You derive the height law without the word energy. Equal grains stand in a liquid at rest, few and far from each other. At the height $z$ there are $n(z)$ of them in a cubic metre. In @fig:stl-atmosphere this is the picture on the right.

- *(a)* Each grain falls with the speed $u$. How many grains go down through a square metre at the height $z$ in one second?
- *(b)* The dance carries grains from full places to empty ones. The flow is $D$ times the slope of $n$ (the law of Fick). Write it down with its direction.
- *(c)* In the steady state both cancel at every height. Which function $n(z)$ does this give, and which length stands in it?
- *(d)* Compute this length for quartz of 1 µm from the numbers in @ex:stl-fall and @ex:stl-dance. Compare it with @ex:stl-length. What is surprising?
:::

::: exercise exr:stl-law-of-the-dance {level=3 kind=derivation}
Now go the other way, as Einstein did. You believe the height law with $l_\mathrm{g} = k_\mathrm{B}T/F$, and you believe that it has come from two flows.

- *(a)* A force $F$ pulls a ball through a liquid with the drag $3\pi\eta d\,u$. Which steady speed has it?
- *(b)* Put this into the length that you found in @exr:stl-two-flows. Find $D$.
- *(c)* The force $F$ has gone from the result. Why must it be so?
- *(d)* Somebody finds grains with a $D$ twice as large as the one from this law. He says that a new force pushes the grains apart. Another one says that the liquid is not at rest. What would each of them have to see in the height law?
:::

::: exercise exr:stl-paint-for-a-year {level=3 kind=context}
A pot of white paint holds 1.0 kg of grains for one litre of water. The grains are 0.30 µm wide and have 4200 kg/m³. It stood in the cellar for a year, and the paint is still one even mass down to the floor of the pot.

- *(a)* How long does one such grain need for 10 cm in pure water? How long is $l_\mathrm{g}$? What should you have found in the pot?
- *(b)* Which share of the volume do the grains fill?
- *(c)* Name two conditions of @law:stl-stokes that do not hold in the pot.
- *(d)* A painter says: "It is thick, so it falls slowly." Another one says: "It does not fall at all, something holds it." Think of an observation that decides between the two.
:::

::: exercise exr:stl-claim-five-nanometres {level=3 kind=context}
An advertisement says: "Our particles are 5 nm small. See them yourself in the light microscope!" Below it is a photograph with round bright spots on a dark ground, each about 300 nm wide.

- *(a)* Can the spots be *pictures* of grains of 5 nm? What sets the size of a spot?
- *(b)* Compare the light that a grain of 5 nm and one of 50 nm turn aside.
- *(c)* What could the spots be, if the photograph is honest?
- *(d)* The spots dance. How could you find the true size of the pieces from a film, without seeing their edge?
- *(e)* Write one sentence for the advertisement that would be true.
:::

::: exercise exr:stl-curve-of-clearing {level=3 kind=data}
A small balance pan hangs at the floor of a glass, 10 cm below the surface. At the start the powder of quartz is spread evenly. The pan weighs what has come down. The numbers are invented.

| Minutes | 4 | 8 | 12 | 16 | 20 | 40 | 60 | 80 | 100 | 120 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Percent on the pan | 16.1 | 32.3 | 48.4 | 64.5 | 67.8 | 75.5 | 83.3 | 91.1 | 98.9 | 100 |

- *(a)* Draw the points. Why does a powder with *one* size give a straight line that ends in a corner?
- *(b)* How many corners do you find, and at which times? Which sizes belong to them?
- *(c)* Find the share of each size. (Go back along the second straight line to the time zero.)
- *(d)* A powder has all sizes between 4 and 10 µm. How would the curve look, and what would you do in place of (c)?
:::

::: exercise exr:stl-evening-sun {level=3 kind=derivation views=true}
The light of the sun goes through the air. Take the air as a crowd of pieces far smaller than the light.

- *(a)* In each metre the beam loses a fixed share. Show that after the way $s$ the share $\mathrm{e}^{-as}$ is left. How does $a$ go with the wavelength?
- *(b)* At noon 80 percent of the blue light of 450 nm comes through clean air. How much of the red light of 650 nm does?
- *(c)* In the evening the way through the air is about 35 times as long. Compute both shares again. What is the colour of the sun?
- *(d)* A cloud in front of the blue sky is white, and its edge may be red in the evening. Explain both, with a drawing of what the drops do.
:::
