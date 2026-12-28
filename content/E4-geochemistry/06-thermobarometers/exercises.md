---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. The stones here are numbers and drawings. No problem asks you to find, break, heat or test one.

Useful numbers: for @eq:gba-shrink $\Delta V = \qty{-66.10}{cm^3}$, and $\Delta G_T$ is 71.7 kJ at 550 °C, 74.9 at 575, 78.1 at 600, 81.3 at 625, 84.5 at 650 and 90.9 at 700. $R = \qty{8.314}{J/(mol.K)}$. One kJ over one cm³ is one GPa. A depth in km is $102\,P/\rho$, with $P$ in GPa and $\rho$ in g/cm³. If nothing else is said, take 2.9 g/cm³ and 15 °C at the surface.

## First steps

::: exercise exr:gba-three-rocks {level=1 kind=data views=true}
@fig:gba-problem-three-rocks shows three rocks on the map of the three crystals.

1. Which crystal is stable in each?
2. How deep was R?
3. Q cools at the same pressure to 500 °C. Which crystal should form, if there is time enough?
:::

::: figure fig:gba-problem-three-rocks {fig=e4-06-problem-three-rocks width=1}
For @exr:gba-three-rocks. The rocks are invented.
:::

::: exercise exr:gba-depth-from-pressure {level=1 kind=computation}
A gauge gives 0.60 GPa for a rock.

1. How deep was it, if the rocks above had 2.7 g/cm³?
2. How deep with 2.9 g/cm³?
3. How many kilometres is one tenth of a GPa, in each case?
:::

::: exercise exr:gba-sign-of-the-slope {level=1 kind=derivation}
Along a line of balance $\Delta G$ stays zero.

1. Pressure changes by $\mathrm{d}P$ and temperature by $\mathrm{d}T$. Write down the change of $\Delta G$, and derive the slope $\mathrm{d}P/\mathrm{d}T$ from it.
2. When does the line rise, and when does it fall? Go through the four cases of signs.
3. Graphite becomes diamond with less entropy and less volume. Does the line rise? On which side of it does diamond lie?
:::

::: exercise exr:gba-shell-on-a-beach {level=1 kind=context}
A sea shell is made of aragonite. @fig:gba-problem-shell-and-stone shows the line between calcite and aragonite.

1. Which form is stable on the beach?
2. From which depth on would aragonite be stable at 25 °C? Is there such a place in the Earth?
3. Why is the shell aragonite all the same?
4. Aragonite from before the Carboniferous, which began about 360 million years ago, is almost unknown [@wikipediaaragonite2026]. Diamonds are much older. What does this say about the two walls?
:::

::: figure fig:gba-problem-shell-and-stone {fig=e4-06-problem-shell-and-stone width=1}
For @exr:gba-shell-on-a-beach. The line is a model from the tables of [@robie1995].
:::

## A step further

::: exercise exr:gba-one-more-garnet {level=2 kind=computation}
A rock at 650 °C holds garnet with calcium in 0.06 of its large seats, feldspar with the activity 0.25 of anorthite, kyanite and quartz.

1. Compute the pressure.
2. How deep is that?
3. Somebody used the activity 0.40 by mistake. Read the pressure that he got from @fig:gba-problem-one-more-garnet, and test it with a computation.
4. Does the rock of part 1 lie in the field of kyanite? And the one of part 3?
:::

::: figure fig:gba-problem-one-more-garnet {fig=e4-06-problem-one-more-garnet width=1}
For @exr:gba-one-more-garnet. Both curves hold for 650 °C.
:::

::: exercise exr:gba-which-density {level=2 kind=estimation}
Nobody has weighed the 31 km of rock that once lay on ours.

1. Estimate the smallest and the largest mean density that you would believe. Say why.
2. Which depths follow from 0.895 GPa?
3. The gauge itself has a doubt of 0.17 GPa. Which doubt is larger, that of the density or that of the gauge?
4. Suppose that a sea of 3 km lay on top of everything, with 1.0 g/cm³. How much rock is needed then for the same pressure, and how far below the surface of the sea was our rock?
:::

::: exercise exr:gba-andalusite-turns {level=2 kind=data views=true}
@fig:gba-problem-andalusite-turns shows one place in a rock at three times. The shape stayed, and the crystal inside it changed.

1. Which crystal is the older one? How do you see it?
2. The rock was at 620 °C when the needles grew. Read from @fig:gba-three-fields which pressure divides the two crystals there.
3. Two stories fit: the rock got hotter, or it was pressed harder. Draw both as arrows on the map.
4. Why did it become no kyanite?
:::

::: figure fig:gba-problem-andalusite-turns {fig=e4-06-problem-andalusite-turns width=1}
For @exr:gba-andalusite-turns. Invented.
:::

::: exercise exr:gba-fifty-degrees {level=2 kind=derivation}
*Ask the stone.* A museum has a grey rock with red grains. The label says: "Garnet gneiss. 650 ± 50 °C. Garnet: calcium in 0.10 of the seats. Activity of anorthite 0.30. It formed at a depth of 31.463 km."

1. Which of these numbers did somebody read from the stone, and which ones were computed?
2. Show from @eq:gba-line that for a fixed recipe the slope is $\mathrm{d}P/\mathrm{d}T = (\Delta S - R\ln K)/\Delta V$. For the four minerals $\Delta S = \qty{-127}{J/K}$.
3. How far do 50 °C move the pressure, and how far the depth?
4. Write a better last sentence for the label.
:::

::: exercise exr:gba-quartz-counts-one {level=2 kind=derivation}
In @eq:gba-k the activity of quartz is 1.

1. Two rocks are alike, but one has ten times as much quartz. Show with the Gibbs energy of *one mole* that the pressure of balance is the same.
2. A third rock has no quartz at all. Can you still use the gauge? Which side of the reaction is in trouble?
3. In a glassy melt silica is thinned out and has the activity 0.5. Does this move the pressure of balance up or down? By how much at 650 °C?
:::

::: exercise exr:gba-pressed-coal {level=2 kind=context}
*Check a sentence.* A page for children says: "Diamonds are coal that was pressed for a long time."

1. Most diamonds that have been dated are far older than the first land plants [@wikipediadiamond2026]. What is coal made of, and what follows?
2. Coal lies a few kilometres deep. What does the line in @fig:gba-diamond-line ask for?
3. Does "for a long time" help, if the pressure is too small?
4. Write a sentence for children that is short *and* right.
:::

## With a hint

::: exercise exr:gba-two-lines {level=3 kind=computation views=true}
@fig:gba-problem-two-lines has both lines of our rock. The thermometer runs through 650 °C and 0.207 GPa, where it was measured in the laboratory, and climbs by 0.0233 GPa for each °C. The gauge runs through 650 °C and 0.895 GPa and climbs by 0.00152 GPa for each °C.

1. Read the point where they cross.
2. Compute it.
3. In @ex:gba-real-garnet we took 650 °C. How large was the mistake in pressure and in depth?
4. The thermometer is wrong by 75 °C. How far does the crossing move? Is it enough to say that the pressure "has a doubt of so much", or must you say more?
:::

::: figure fig:gba-problem-two-lines {fig=e4-06-problem-two-lines width=1}
For @exr:gba-two-lines. Both lines belong to the invented rock of the chapter.
:::

::: exercise exr:gba-a-valley {level=3 kind=data}
Five rocks were taken along a valley, 10 km apart. All have kyanite and quartz, and in all the activity of anorthite is 0.30. @fig:gba-problem-a-valley-of-samples gives the temperatures and the calcium in the garnets.

1. Compute the five pressures and depths.
2. All five lie at one height today. What did the range do after the garnets had grown? Give the tilt in degrees.
3. How many °C for each kilometre did each place have?
4. All pressures may be wrong by 0.17 GPa. Is the tilt lost in this doubt?
:::

::: figure fig:gba-problem-a-valley-of-samples {fig=e4-06-problem-a-valley-of-samples width=1}
For @exr:gba-a-valley. The rocks and the numbers are invented.
:::

::: exercise exr:gba-slab-stays-cold {level=3 kind=estimation}
A plate of ocean floor sinks into the hot mantle. Heat needs the time $t \approx L^2/\kappa$ to go through rock of the thickness $L$. For rock $\kappa \approx 10^{-6}\ \text{m}^2/\text{s}$.

1. How long does heat need for 10 km of rock? For 1 km?
2. A piece of rock 10 km inside the plate still made blueschist at a depth of 30 km. How fast must the plate have sunk, at least?
3. Plates move by a few centimetres in a year. Does this fit?
4. Then the plate stops, and nothing else happens. What becomes of the blueschist?
:::

::: exercise exr:gba-garnet-with-a-rim {level=3 kind=data}
A study of a gneiss from Lower Austria gives these numbers [@sorger2024]. In a ring near the edge of the garnet about 6 of 100 large seats hold calcium, and the old cores of the feldspar have 31 percent anorthite. Further out the garnet has 3 to 4, and the young rims of the feldspar have about 36 percent. For the first pair the authors find about 820 °C, and for the second at least 800 °C. Take 820 °C and 800 °C, 3.5 for the rim, and take the share of anorthite as its activity.

1. Compute the pressure for the ring. $\Delta G_T$ is 106.1 kJ at 820 °C.
2. Compute the pressure for the rim, first with kyanite. $\Delta G_T$ is 103.6 kJ at 800 °C.
3. The border between kyanite and sillimanite is at 0.95 GPa at 800 °C. So the rim belongs with sillimanite. With it $\Delta G_T$ is 92.8 kJ and $\Delta V$ is −54.68 cm³. What comes out now?
4. The authors find about 1.0 GPa and 0.5 to 0.6 GPa for this rock, with a full model. Compare.
5. Somebody takes the ring of the garnet and the *rim* of the feldspar, at 800 °C and with kyanite. What does he get, and what does it mean?
:::

::: exercise exr:gba-five-kilometres {level=3 kind=context}
You are asked for the temperature and the pressure of a rock that never was deeper than 5 km, far from any melt.

1. Estimate both numbers. Take 27 °C for each km and 2.9 g/cm³.
2. Would you ask garnet and mica? Give two reasons.
3. Would the three crystals of $\ce{Al2SiO5}$ help? What does the map say, and why should you not trust it here?
4. What kind of mineral or trace would you look for instead? Name what it should do at such a temperature.
:::
