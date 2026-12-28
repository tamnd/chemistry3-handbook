---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute. In an estimate a factor of three either way is a good result. All beams are narrow ones, if nothing else is said. The half layers are in Table E (@sec:rys-half-layer), and a pair of ions in air costs 34 eV. Counters, shields and rates are invented for this page. All of this is work on paper, and no answer here is a plan for a shield.

## First steps

::: exercise exr:rys-radium-pairs {level=1 kind=computation}
**A bill for radium.** The alpha particle of radium-226 has 4.78 MeV. Its range in air is 3.4 cm.

- *(a)* How many pairs of ions does it leave in air?
- *(b)* Which charge do the electrons of these pairs have together?
- *(c)* How many pairs are on one millimetre in the mean? Compare with the fastest electron of carbon-14, 156 keV, which has a way of 28 cm.
- *(d)* What is the most that this alpha particle can lose to one electron in one hit?
:::

::: figure fig:rys-problem-sixteen {fig=p10-05-problem-sixteen-centimetres width=1}
Two equal layers of water in a beam of 662 keV, for @exr:rys-sixteen-centimetres. How many photons are missing in the two boxes?
:::

::: exercise exr:rys-sixteen-centimetres {level=1 kind=computation}
**Sixteen centimetres.** A thousand photons of 662 keV meet two layers of water, 8.1 cm each (@fig:rys-problem-sixteen).

- *(a)* How many come out behind the second layer without any event?
- *(b)* How many had their event in the first layer, and how many in the second?
- *(c)* Do the same with @eq:rys-attenuation, with $\mu = 0.0858$ for each centimetre and 16 cm.
- *(d)* How much water lets only one photon in a hundred through?
:::

::: figure fig:rys-problem-layers {fig=p10-05-problem-four-layers width=1}
Four beams and four layers, for @exr:rys-four-layers. The half layer stands below each.
:::

::: exercise exr:rys-four-layers {level=1 kind=context views=true}
**Four layers.** Look at @fig:rys-problem-layers.

- *(a)* Count the half layers in each case. Put the four in order, from the one that lets the most through to the one that lets the least through. Do not compute any power.
- *(b)* Now compute the four shares.
- *(c)* Which layer has the most mass on each square centimetre? Is it also the best one?
- *(d)* Suppose that all four beams had 140.5 keV. What is the order then?
:::

::: exercise exr:rys-half-to-two {level=1 kind=computation}
**Four times as far.** Half a metre from a small source a counter shows 665 counts per minute. Without the source it shows 25.

- *(a)* What does it show at 2.0 m?
- *(b)* Somebody forgets the background and divides 665 by 16. How large is the mistake?
- *(c)* At which distance does the source bring just as much as the background?
- *(d)* By the law of the square the source would bring 1.6 million counts per minute at a distance of 1 cm. Give two reasons not to believe this number.
:::

## Two ideas together

::: figure fig:rys-problem-counts {fig=p10-05-problem-six-counts width=1}
Six invented counts behind water, on a scale in steps of ten, for @exr:rys-six-counts. The bars are the square roots of the counts, and they hardly stick out of the rings.
:::

::: exercise exr:rys-six-counts {level=2 kind=data}
**Half a layer from six counts.** A narrow beam goes through water, and the background is off already. The counts are invented (@fig:rys-problem-counts).

| Water, cm | 0 | 3 | 6 | 9 | 12 | 15 |
| :-- | ---: | ---: | ---: | ---: | ---: | ---: |
| Counts | 3988 | 3097 | 2250 | 1707 | 1311 | 955 |

- *(a)* Compute the half layer from each pair of neighbours. How far do the five values lie apart?
- *(b)* Compute it from the first and the last count only, and give a doubt.
- *(c)* Lay a ruler through all six points. What do you get?
- *(d)* Which photon of Table E was it? Which ones can you rule out?
:::

::: exercise exr:rys-technetium-electron {level=2 kind=computation}
**A small share.** Use @law:rys-compton-edge.

- *(a)* What is the most that one electron can take from a photon of 140.5 keV in one partial hit?
- *(b)* Which share of the photon is this? Compare with the photon of 661.7 keV.
- *(c)* Why is the share so small for a weak photon? Think of a ball that meets a much heavier one.
- *(d)* Show that a photon that is thrown straight back never keeps more than 256 keV, however much it had.
:::

::: exercise exr:rys-silent-counter {level=2 kind=context}
**A counter behind glass.** A counter for beta and gamma rays has a wall of glass with 30 mg on each square centimetre. It hangs in a cellar in which there is some radon-222.

- *(a)* Write the equation for the decay of radon-222 with an alpha particle.
- *(b)* In water this alpha particle gets through 4.3 mg/cm². Can the counter see it?
- *(c)* The strongest alpha particle of the whole chain has 7.69 MeV and gets through 73 µm of water. Does this change your answer?
- *(d)* The counter shows a little more in the cellar than in the garden all the same. Who is it that it sees? Use Chapter 3.
- *(e)* "The counter is silent, so there is nothing." Correct this sentence.
:::

::: figure fig:rys-problem-crystal {fig=p10-05-problem-four-photons width=1}
Four photons of 662 keV in one crystal, for @exr:rys-four-photons. The numbers are what the electrons got, in keV. The angles are drawn flatter than they are.
:::

::: exercise exr:rys-four-photons {level=2 kind=context views=true}
**Four strokes.** Four photons of 662 keV go into the same crystal (@fig:rys-problem-crystal).

- *(a)* At which energy does the counter write a stroke for each?
- *(b)* Which stroke lies in the gap between the edge and the peak? Why does the rule of the edge not forbid it?
- *(c)* Are there two of the four that only their paths tell apart, and not their strokes?
- *(d)* The crystal is made twice as wide. For which of the four can the stroke move, and to where?
:::

::: exercise exr:rys-ten-half-layers {level=2 kind=derivation}
**Ten of them.**

- *(a)* Show without a calculator that ten half layers let a little less than a thousandth through.
- *(b)* How many half layers are needed for a tenth? This is the *tenth layer*.
- *(c)* How thick is it in lead for 662 keV?
- *(d)* Show that two layers of different materials, one behind the other, let the same share through in both orders. For which rays in this chapter is the order not the same, and why does your proof fail there?
:::

::: exercise exr:rys-apron {level=2 kind=context}
**An honest sentence for an apron.** *"A lead apron stops all radiation."* Take a layer of 0.50 mm of lead.

- *(a)* Which share of a narrow beam gets through at 50 keV, at 140.5 keV and at 662 keV? At 50 keV $\mu/\rho$ is 8.04 cm²/g.
- *(b)* For which of these is the sentence nearly right?
- *(c)* Write a true sentence of the same length.
- *(d)* Is the apron radioactive afterwards?
:::

## An evening each

::: figure fig:rys-problem-water {fig=p10-05-problem-two-energies width=1}
The share of a narrow beam behind water, at two energies, for @exr:rys-lead-in-water. The upright scale goes in steps of ten.
:::

::: exercise exr:rys-lead-in-water {level=3 kind=data}
**Lead, told in water.** How much water does the same as a layer of lead? Use @fig:rys-problem-water and Table E.

- *(a)* 1.0 cm of lead lets 29 percent through at 662 keV. Read from the graph how much water does this, and check it by computing.
- *(b)* 1.0 mm of lead lets 6.8 percent through at 140.5 keV. How much water is it here?
- *(c)* How much water equals 1.0 cm of lead at 140.5 keV? Why do you find no point for it on the graph?
- *(d)* Compare the *masses* on one square centimetre in (a) and (c). What does lead save, metres or kilograms?
- *(e)* Do the same at 1461 keV. What is odd about the masses here, and why?
:::

::: exercise exr:rys-broad {level=3 kind=context views=true}
**More than the formula.** Look at the right side of @fig:rys-narrow. A model gave these numbers for a wide beam of 662 keV on a wide slab of water, for each 100 photons that went in:

| Water, half layers | 0.5 | 1 | 2 | 3 | 4 |
| :-- | ---: | ---: | ---: | ---: | ---: |
| came out untouched | 71 | 50 | 25 | 12.6 | 6.5 |
| came out scattered | 20 | 31 | 39 | 35 | 26 |
| mean energy of the scattered ones, keV | 433 | 396 | 345 | 310 | 289 |

- *(a)* Compute for each layer by which factor the formula is too low.
- *(b)* Why does this factor grow with the thickness?
- *(c)* Why does the number of the scattered ones first rise and then fall?
- *(d)* Compute the factor for the *energy* that comes out. Is it larger or smaller than the one for the number?
- *(e)* Would the factor be larger or smaller for photons of 50 keV in lead?
:::

::: figure fig:rys-problem-body {fig=p10-05-problem-own-photons width=1}
A person as a cylinder of water, for @exr:rys-own-photons. The photons start everywhere inside.
:::

::: exercise exr:rys-own-photons {level=3 kind=estimation}
**You shine.** In a person of 70 kg some 4400 nuclei of potassium-40 decay in each second (@sec:dec-you). In 10.7 percent of the decays a photon of 1461 keV leaves the nucleus.

- *(a)* How many such photons are made in one second?
- *(b)* Take the person as a cylinder of water (@fig:rys-problem-body). Estimate the share that gets out without any event.
- *(c)* How many photons leave you in one second?
- *(d)* Somebody sits down one metre away from you. The side that is turned to you has 0.6 m². How many of your photons reach this person in a second?
- *(e)* Is this a reason to sit further apart? Compare with what the other person makes by themselves.
:::

::: exercise exr:rys-long-line {level=3 kind=derivation}
**A source like a thread.** A long straight thread sends out $\lambda$ photons for each metre and second, evenly to all sides.

- *(a)* Find with a drawing of cylinders how the number that crosses each square metre changes with the distance $r$.
- *(b)* Add up the small pieces of the thread with @law:rys-inverse-square. Show that a small ball at the distance $r$ is met by $\lambda/(4r)$ photons for each square metre of its cross section.
- *(c)* The thread is only 2.0 m long. By which factor does the number fall from 10 to 20 cm, and by which from 4 to 8 m, both opposite its middle? Use $I \propto \frac{2}{r}\arctan\frac{L}{2r}$.
- *(d)* What is the rule in front of a large wall that shines everywhere?
:::

::: exercise exr:rys-air-above {level=3 kind=estimation}
**The roof of air.** Photons of 1 MeV come from the sky and meet the air above a town.

- *(a)* How many grams of air stand above each square centimetre? Take the pressure of the air, $1.013\times10^5$ Pa.
- *(b)* How thick is a layer of water with the same mass, and how thick one of lead?
- *(c)* For air $\mu/\rho = 0.0636$ cm²/g at 1 MeV [@hubbell2004]. Which share comes down without any event?
- *(d)* On a mountain 5500 m high half of the air is below you. What is the share there?
- *(e)* Yet the photograph of @fig:rys-lab-photo was taken on a mountain and is full of tracks. How can this be?
:::
