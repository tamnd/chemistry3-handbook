---
title: Problems
---

One star asks for one step, two stars for two ideas together, three stars for patience, and each of these has a hint in the answers. Use $k_\mathrm{B} = 8.617 \times 10^{-5}$ eV/K or $1.381 \times 10^{-23}$ J/K, $e = 1.602 \times 10^{-19}$ C, $F = 96{,}485$ C/mol and $R = 8.314$ J/(K mol). Where no other number is given, an ion makes $10^{13}$ tries in a second.

## First steps

::: exercise exr:hop-hops-at-600 {level=1 kind=computation}
The hill for an empty sodium place in salt is 0.80 eV.

1. Compute $k_\mathrm{B}T$ at 600 K in electronvolts.
2. How many hops are there in one second at 600 K?
3. How many tries does one hop need?
4. How long does the empty place wait for its next hop, as a mean?
5. How many times more hops are there at 700 K?
:::

::: exercise exr:hop-hill-from-two {level=1 kind=data}
Somebody measured the hops of an ion in a solid. At 500 K there are $2.0 \times 10^{5}$ in a second, and at 700 K there are $4.5 \times 10^{7}$. The numbers are invented.

1. Compute the hill in electronvolts.
2. How many kJ/mol are this?
3. How many tries does the ion make in a second?
4. How many hops do you expect at 600 K?
:::

::: exercise exr:hop-five-solids {level=1 kind=data views=true}
Look at @fig:hop-ruler.

1. Put these five in order, the worst conductor first: salt at 1000 K, beta-alumina at 25 °C, salt at 250 °C, silver iodide at 420 K, zirconia at 1000 K.
2. Which solids on the ruler beat sea water, when you leave out the metal?
3. How many powers of ten lie between salt at 250 °C and silver iodide at 420 K?
4. A cube with an edge of 1 cm has the resistance $1/(\kappa \times \qty{0.01}{m})$ between two opposite faces. Compute it for salt at 250 °C with $3.9 \times 10^{-7}$ S/m, for silver iodide with 100 S/m, and for silver with $6.3 \times 10^{7}$ S/m.
:::

::: exercise exr:hop-which-ion {level=1 kind=context views=true}
Look at @fig:hop-line and @fig:hop-window.

1. The field pushes to the right. Why does ion 8 go first, and not ion 4?
2. Where is the empty place after three hops?
3. How many ions have crossed the middle of the line, between place 4 and place 5, after all eight hops?
4. By how many picometres is the window in salt too narrow for a sodium ion, when nothing moves aside?
5. A larger ion with the same charge sits on a sodium place. Is its hill higher or lower? Give a reason.
:::

## One more idea

::: exercise exr:hop-wall {level=2 kind=computation}
A crystal of salt has the shape of a thin wall of 0.1 mm. An empty place starts at one side. Its hill is 0.80 eV, and its step is 398.8 pm.

1. Compute $D$ at 600 K and at 1000 K.
2. How long does it take until the typical distance along one line, $\sqrt{2Dt}$, is as large as the wall? Do it for both temperatures.
3. One sodium place in 10,000 is empty. How long does a sodium *ion* need at 1000 K, roughly?
4. The measured hops in salt are about 150 times more (@sec:hop-test). Which of your answers change, and which one of them surprises you?
:::

::: exercise exr:hop-kappa {level=2 kind=computation}
Zirconia with yttrium has a cubic cell with an edge of 515.5 pm and eight places for oxygen [@cod2105681]. Of these places 3.7 percent are empty. The hill is 0.71 eV, and a step is half an edge.

1. How many empty places are in one cubic metre?
2. How often does one of them hop in a second at 1000 K?
3. Compute $D$.
4. Compute the conductivity. Which charge do you have to take?
5. A wall of this solid is 1 mm thick and has an area of 1 cm². What is its resistance?
:::

::: exercise exr:hop-three-frames {level=2 kind=context views=true}
@fig:hop-problem-frames shows three ways through a frame of negative ions.

1. In which one do ions run best? Give the reason with the words *place* and *window*.
2. What is wrong in each of the two others?
3. One of the two bad ones gets much better when you heat it. Which one, and why?
4. The way in C is a part of a layer, and not a single tunnel. What changes?
5. Suppose that the ion in B is a small one and sticks to one side of its place. What happens to its hill?
:::

::: figure fig:hop-problem-frames {fig=m2-11-problem-three-frames width=1}
Three ways through a frame, for a problem.
:::

::: exercise exr:hop-silver-cell {level=2 kind=computation}
**From the cell to something you can measure.** The cube of hot silver iodide has an edge of 510.6 pm and holds two units of $\ce{AgI}$ [@cod1509384]. One mole of it has 234.8 g.

1. Compute the density.
2. A layer of it is 1 mm thick and has an area of 1 cm². It conducts with 100 S/m. Which resistance does a meter show?
3. How large is the current at 10 mV?
4. How fast do the silver ions move on average? How long do they need for the millimetre?
5. The current flows for one hour between two plates of silver. By how much does the mass of each plate change?
:::

::: exercise exr:hop-exhaust {level=2 kind=data views=true}
@fig:hop-problem-exhaust shows the voltage of an oxygen sensor at 1000 K against air with 0.21 bar of oxygen.

1. Read the voltages at A, B and C.
2. Compute the pressure of oxygen for each of them.
3. At which of the three does the engine get too much fuel?
4. Between A and C the pressure falls by a factor of ten, and between C and B by a factor of $10^{14}$. Why does the exhaust gas make such a jump?
:::

::: figure fig:hop-problem-exhaust {fig=m2-11-problem-sensor width=1}
The voltage of a sensor in an exhaust gas during ten seconds, for a problem.
:::

::: exercise exr:hop-check-a-sentence {level=2 kind=context}
**Check a sentence.** We invented this one, but you can meet others like it: "Electricity in a solid is always electrons, because the ions of a solid are fixed."

1. Name one solid of this chapter for which the sentence is wrong, and one for which it is right.
2. Which experiment decides it for a new solid?
3. The second half of the sentence is nearly true for salt at room temperature. With which number of this chapter can you show it?
4. Write a better sentence with at most 25 words.
:::

## A long evening

::: exercise exr:hop-derive-net {level=3 kind=derivation}
In @der:hop-diffusion the walk is in space, and $D = \Gamma s^2/6$.

1. Go through the six steps again for a walk in a flat layer. Which steps stay the same? Derive $D$.
2. Do the same for a tunnel, where only right and left are possible.
3. Three empty places hop equally often and with the same step, one in a tunnel, one in a layer and one in space. Which one is furthest from its start after an hour, as a straight distance?
4. In a crystal half of the hops have the length $s$, and the other half have the length $2s$. All directions are equally likely. Find $D$.
5. In step 3 the mixed terms vanish. What does a mixed term look like when an ion likes to hop back at once? Is $D$ larger or smaller then?
:::

::: exercise exr:hop-second-kind {level=3 kind=context}
In a crystal the ions that walk use narrow tunnels, and no ion can pass another one. The crystal is 1000 places long. One place in 100 holds a foreign ion that never moves.

1. How many free places lie between two foreign ions, as a mean?
2. What is the chance that a tunnel has no foreign ion at all?
3. The crystal is cut into pieces of 100 places. Which share of the tunnels is open now?
4. Why does the same share of foreign ions do little harm in a layer?
5. Suppose that the foreign ion does move, but a thousand times more slowly than the others. What happens in the tunnel?
:::

::: exercise exr:hop-one-percent {level=3 kind=estimation}
Hot silver iodide has 100 S/m at 420 K. Can salt with enough foreign ions reach one percent of this at the same temperature? In salt an empty place has a mobility of $2.97 \times 10^{-9}$ cm²/(V s) at 420 K, from the measured hops.

1. Guess first: would one foreign ion in a thousand be enough, or one in ten, or is it impossible?
2. How many empty places in a cubic metre would you need?
3. How many sodium places are there in a cubic metre? The cube of 564.0 pm has four.
4. What do you conclude?
5. How low would the hill have to be, if every sodium ion could move and made $10^{13}$ tries in a second?
:::

::: exercise exr:hop-lowest-oxygen {level=3 kind=estimation}
A sensor at 1000 K has air with 0.21 bar of oxygen on one side. Its voltage is good to 1 mV, and its temperature to 10 K.

1. By how many percent is the pressure of oxygen wrong when the voltage is wrong by 1 mV? Does this depend on the pressure?
2. The other side has air with a little less oxygen. What is the smallest change of the pressure that you can see?
3. The sensor shows 0.80 V. By how much does the result change when the temperature is 1010 K and not 1000 K?
4. How many oxygen molecules are in a cubic centimetre at this pressure and 1000 K? Take the law of ideal gases.
5. For which use would you choose this sensor, for the air in a room or for an exhaust gas?
:::

::: exercise exr:hop-voltage {level=3 kind=derivation views=true}
Derive @eq:hop-sensor in another way. When no current flows, oxygen is at rest between the two sides.

1. Write what one mole of $\ce{O2}$ gains when it goes from the pressure $p_1$ to $p_2$.
2. Which charge goes through the wall with it, and which work does this cost against the voltage $E$?
3. At rest the two are equal. Find $E$.
4. Read the voltage for $10^{-20}$ bar at 1000 K in @fig:hop-airs, and use it to find the number of electrons for one molecule of oxygen.
5. Another wall lets protons through, and there is hydrogen on both sides. Which formula do you expect?
:::
