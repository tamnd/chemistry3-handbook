---
title: Problems
---

One star asks for one step, two stars for two ideas together, three stars for patience, and each of these has a hint in the answers. Use $R = \qty{8.314}{J/(mol.K)}$ and Table G in @sec:xpn-what-stops, if a problem gives no other number.

## First steps

::: exercise exr:xpn-silica-heat {level=1 kind=computation}
Estimate from the formula $\ce{SiO2}$ how much heat one gram of fused silica takes up for each kelvin. The measured value at room temperature is 0.77 J/(g K). Is the guess too high or too low, and why?
:::

::: exercise exr:xpn-order-of-bases {level=1 kind=data views=true}
@fig:xpn-map-of-bases shows nine solids. A chip of silicon needs a base that leads heat, and that grows by less than 10 millionths for each kelvin.

*(a)* Which part of the picture is allowed by the limit for growth? *(b)* Put copper, aluminium, alumina, silicon and stainless steel into an order, the best conductor first. *(c)* Which of the five are left when the base must not conduct a current?
:::

::: figure fig:xpn-map-of-bases {fig=m3-10-problem-map-of-bases width=1}
Conductivity against expansion, for problem 2. The values are those of Table G.
:::

::: exercise exr:xpn-rail {level=1 kind=computation}
A rail of steel is 25 m long. Between a cold night in winter and a hot day in summer its temperature changes by 50 K. How large must the gap be that takes up the growth? Use $11.7 \times 10^{-6}$/K.
:::

::: exercise exr:xpn-cup-of-tea {level=1 kind=estimation}
You pour 200 g of tea of 90 °C into a glass of 250 g that has 20 °C. Estimate the temperature when both are equally warm. Water takes up 4.18 J/(g K). For the glass take 0.77, the value of fused silica.
:::

## One more idea

::: exercise exr:xpn-bridge {level=2 kind=context}
A bridge has beams of steel and a road of concrete, and it is 60 m long (@fig:xpn-problem-bridge). Its temperature lies between −15 °C in winter and 45 °C in the summer sun. It is built at 10 °C. Both solids grow by about $12 \times 10^{-6}$/K.

*(a)* How wide must the gap be at least on the day of building? *(b)* How wide is it then in winter? *(c)* Concrete with rods of steel in it is used all over the world. Why is it good luck that both have nearly the same number?
:::

::: figure fig:xpn-problem-bridge {fig=m3-10-problem-bridge-in-summer width=1}
The bridge of problem 5. One end is fixed, and the other one lies on a roller.
:::

::: exercise exr:xpn-two-thermometers {level=2 kind=data}
A long round rod of 10 mm is held at 100 °C at one end. The air has 20 °C. @fig:xpn-problem-rod shows five readings along it. They are invented.

*(a)* Read $\ell$ from the points. *(b)* Compute the conductivity, with $h = \qty{10}{W/(m^2 K)}$. *(c)* Which solid of Table G comes nearest?
:::

::: figure fig:xpn-problem-rod {fig=m3-10-problem-readings-on-a-rod width=1}
Five readings along a rod, for problem 6. Invented numbers.
:::

::: exercise exr:xpn-rod-with-gap {level=2 kind=derivation}
A rod of the length $L$ lies between two walls. At the start there is a small gap $g$ between the rod and one wall.

*(a)* Derive the stress in the rod after a rise of the temperature by $\Delta T$. *(b)* At @eq:xpn-walls the length did not matter. Does it matter now? *(c)* A rod of steel with 2 m and one with 0.5 m both have a gap of 0.5 mm. Both get 40 K warmer. Compute the stress in each one, with 200 GPa and $11.7 \times 10^{-6}$/K.
:::

::: exercise exr:xpn-strip-two-views {level=2 kind=data views=true}
@fig:xpn-problem-strip shows a double strip in two ways: as a drawing at 100 °C, and as a curve of its end against the temperature.

*(a)* At which temperature were the two strips tied together flat? *(b)* Which of the two grows more, the upper or the lower one? *(c)* Where is the end at −60 °C? Draw the strip for this temperature. *(d)* What does the curve look like if both strips are made twice as thick?
:::

::: figure fig:xpn-problem-strip {fig=m3-10-problem-strip-two-views width=1}
A strip and its curve, for problem 8. The strip is 100 mm long and is held at the left.
:::

::: exercise exr:xpn-iron-base {level=2 kind=context}
**A part has a job.** An iron for clothes has a heater inside and a plate below. The heater gives 1000 W, and it is not the same everywhere. The plate has 200 cm² and should be equally warm at each place.

*(a)* Write the four lines for the plate, with a number in the limit. *(b)* Compute the drop through 5 mm for aluminium and for stainless steel. *(c)* Which one do you take? Name one thing that speaks against your choice.
:::

::: exercise exr:xpn-check-sentence {level=2 kind=context}
**Check a sentence.** "This steel takes the heat out of the pan faster, because it is a colder material." We invented the sentence.

*(a)* Which part can be right, and what would you have to measure? *(b)* Which part is wrong in any case? *(c)* Write a sentence that is true and has a number in it.
:::

## A long evening

::: exercise exr:xpn-derive-decay {level=3 kind=derivation}
A long rod has the cross-section $A$ and the perimeter $u$. It leads heat with $\lambda_\mathrm{th}$ and loses $h$ watts from each square metre of its side for each kelvin above the air. @fig:xpn-problem-slice shows a slice.

*(a)* Write the balance of heat for the slice. *(b)* Show that the extra temperature $\theta = T - T_\mathrm{air}$ obeys $\theta'' = \theta/\ell^2$, and find $\ell$. *(c)* Which solution belongs to a long rod? *(d)* A rod with the double diameter: by which factor does $\ell$ change?
:::

::: figure fig:xpn-problem-slice {fig=m3-10-problem-slice-of-a-rod width=1}
A slice of a rod in air, for problem 11.
:::

::: exercise exr:xpn-best-carriers {level=3 kind=derivation views=true}
In a simple model the voltage falls with the number of carriers $n$ as $\alpha_\mathrm{S} = (k_\mathrm{B}/e)\,(C - \ln n)$ with a constant $C$. The conductivity is $\kappa = n e \mu$, and $\mu$ does not change.

*(a)* At which $\alpha_\mathrm{S}$ is $\alpha_\mathrm{S}^2\kappa$ largest? Give it in µV/K. *(b)* Compare with two samples of bismuth telluride, which have 160 and −170 µV/K. *(c)* Find your point in the lower curve of @fig:xpn-three-numbers. Why does the best $zT$ lie at a somewhat *higher* voltage and with fewer carriers? *(d)* Explain in two sentences without a formula why neither a metal nor an insulator is a good leg.
:::

::: exercise exr:xpn-coat {level=3 kind=computation}
A coat on a blade has 1.0 W/(m K) when it is new and 1.4 W/(m K) after use. Through it goes $\qty{1.0e6}{W/m^2}$.

*(a)* How thick must it be for a drop of 150 K when it is new? *(b)* How thick, if it should still give 150 K after use? *(c)* The engineer takes the thickness of *(b)*. Which drop has the new coat? *(d)* Name two reasons not to make the coat ten times as thick.
:::

::: exercise exr:xpn-pay-back {level=3 kind=computation}
Somebody wants to put a module with $zT = 0.8$ on a hot pipe. Its warm side has 100 °C and its cold side 20 °C, and 50 W of heat go through it. The module costs 40 coins, and a kilowatt-hour costs 0.25 coins. Both prices are invented.

*(a)* What power does it give? Use the 3.4 percent of @ex:xpn-leg. *(b)* How many kilowatt-hours are this in one year? *(c)* After how many years has it paid its price? *(d)* Why would the owner of the pipe perhaps be better served by a coat of mineral wool?
:::

::: exercise exr:xpn-air-gap {level=3 kind=estimation}
Air at rest has 0.026 W/(m K), and window glass has 1.0.

*(a)* How thick is a layer of air that resists heat as well as a pane of 4 mm? *(b)* How thick would a pane have to be to do the work of 12 mm of air at rest? *(c)* A chip lies on a plate of copper, and between them is a gap of air of 10 µm, because no face is flat. Which thickness of copper has the same resistance? *(d)* What does this tell you about the grey paste under many chips?
:::
