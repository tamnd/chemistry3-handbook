---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. Dyes and partners without a name are invented. No problem asks for a lamp. Unless a problem says otherwise, the liquid is water at 25 °C, where two small neutral molecules meet with at most 7.4 × 10⁹ L/(mol s).

## First steps

::: exercise exr:qch-three-millimoles {level=1 kind=computation}
**A smaller pinch.** Quinine with chloride has $K_\mathrm{SV}$ = 100 L/mol and $\tau_0$ = 19.3 ns.

1. Which share of the glow is left at 3 mmol/L of chloride?
2. What is the lifetime there?
3. At which concentration are nine tenths of the glow left?
:::

::: exercise exr:qch-two-points {level=1 kind=data views=true}
**A slope from two points.** @fig:qch-problem-partners shows lines for one dye with three partners, G, H and I.

1. Take line G. Read it at 4 and at 12 mmol/L, and compute $K_\mathrm{SV}$ in L/mol.
2. At which concentration does G take one half of the glow? Read it from the figure, and then compute it.
3. Sketch the *glow itself*, $F/F_0$, against the concentration of G. Is it a line?
:::

::: figure fig:qch-problem-partners {fig=p9-06-problem-three-partners width=0.95}
For @exr:qch-two-points and @exr:qch-under-the-limit. One dye with $\tau_0$ = 30 ns and three partners. The points are invented.
:::

::: exercise exr:qch-what-happens-to-kf {level=1 kind=context}
**A sentence from an exam.** "The quencher makes $k_\mathrm{f}$ smaller, so the dye shines less."

1. What is wrong? Which number does get smaller, and which one gets larger?
2. Write the sentence so that it is right.
3. Which measurement would show that $k_\mathrm{f}$ has not changed?
:::

::: exercise exr:qch-a-tenth {level=1 kind=computation}
**Nine tenths gone.** A partner takes one half of a glow at 10 mmol/L, by collisions.

1. At which concentration is a tenth of the glow left?
2. And a hundredth?
3. Your friend says: "10 mmol/L take a half, so 20 mmol/L take all." What do you answer?
:::

## Two ideas at once

::: exercise exr:qch-fates-with-partner {level=2 kind=computation}
**Count the fates.** A dye has $k_\mathrm{f} = 6.0 \times 10^{7}$ and $k_\mathrm{nr} = 4.0 \times 10^{7}\ \mathrm{s^{-1}}$. A partner comes with $k_\mathrm{q} = 5.0 \times 10^{9}$ L/(mol s), and its concentration is 10 mmol/L.

1. Of 1200 excited molecules, how many give light, how many lose their energy by themselves, and how many are robbed?
2. How long does the glow live, without and with the partner?
3. Compute $F_0/F$ from the counts and from @eq:qch-stern-volmer.
:::

::: exercise exr:qch-under-the-limit {level=2 kind=data}
**Under the speed limit?** The dye of @fig:qch-problem-partners lives 30 ns without a partner.

1. Compute the rate constant for G, H and I, as if all three came by collisions.
2. Which of the three cannot be a collision of small neutral molecules in water?
3. What do you measure next for this partner, and what do you expect?
4. For G the number is allowed. Have you shown that G collides?
:::

::: exercise exr:qch-five-tubes {level=2 kind=data}
**Five tubes without a label.** Five tubes hold the same dye and more and more of an unknown partner (@fig:qch-problem-tubes). For each one a counter gives the photons in a second and the lifetime.

1. Make a table of $F_0/F$ and of $\tau_0/\tau$.
2. Draw both into one plot. What does it say about the kind of quenching?
3. Find $K_\mathrm{SV}$ from all points, and then $k_\mathrm{q}$.
4. A sixth tube gives 11,300 photons. How much of the partner is in it?
:::

::: figure fig:qch-problem-tubes {fig=p9-06-problem-unknown-quencher width=1}
For @exr:qch-five-tubes. The numbers are invented.
:::

::: exercise exr:qch-two-decays {level=2 kind=data views=true}
**Three glasses after a flash.** @fig:qch-problem-glasses shows the glow of one dye without a partner and with three partners, X, Y and Z, on a scale of powers of ten. All glasses got the same flash.

1. Read the four lifetimes and the four heights at the start.
2. What kind of quenching is at work in X, in Y and in Z?
3. Which share of all the light is left in each glass?
4. Draw what a plain lamp and a meter for brightness would show for X and for Y.
:::

::: figure fig:qch-problem-glasses {fig=p9-06-problem-three-glasses width=0.95}
For @exr:qch-two-decays. The curves are invented.
:::

::: exercise exr:qch-air-in-water {level=2 kind=estimation}
**The thief from the air.** Water that stands in air at 25 °C holds 0.26 mmol/L of oxygen [@usgs2011]. Suppose that oxygen quenches with $1 \times 10^{10}$ L/(mol s), a round number that we chose.

1. How much of its glow does a dye with 300 ns lose in such water?
2. How much does quinine lose, with 19.3 ns?
3. A chemist wants to neglect the air, with an error of at most 1 percent. How short must the life of the dye be?
4. Why do people who work with long lifetimes drive the air out of their liquids?
:::

::: exercise exr:qch-straight-so-collisions {level=2 kind=context}
**You are the referee.** A manuscript says: "The plot of $F_0/F$ is a straight line with a slope of 100 L/mol. The quenching is therefore collisional." The dye has a lifetime of 2.6 ns, and the liquid is water.

1. Why does the "therefore" not hold?
2. Compute $k_\mathrm{q}$ from the numbers of the authors. What do you conclude?
3. Write two sentences to the authors: which measurement do you ask for, and what would each result mean?
:::

## An evening's work

::: exercise exr:qch-curve-both {level=3 kind=derivation}
**Two constants and no clock.** A partner forms pairs and also collides.

1. Start from @eq:qch-both and show that
$$ \frac{F_0/F - 1}{[\mathrm{Q}]} = (K_\mathrm{SV} + K_\mathrm{s}) + K_\mathrm{SV}K_\mathrm{s}[\mathrm{Q}] . $$
2. For an invented dye $F_0/F$ is 2.08 at 10, 3.52 at 20 and 7.48 at 40 mmol/L. Compute the left side for the three points. Do they lie on a line?
3. Find the two constants.
4. Which of them is $K_\mathrm{SV}$? Look closely at the formula before you answer.
:::

::: exercise exr:qch-out-of-reach {level=3 kind=derivation}
**A line that bends down.** In a large molecule some dyes sit inside, where no partner comes, and some sit outside. The share $a$ is outside and is quenched by collisions with the constant $K$. The rest is never quenched. Before the partner comes, all shine alike.

1. Show that $F/F_0 = (1 - a) + a/(1 + K[\mathrm{Q}])$. Where does $F_0/F$ go when the concentration gets large?
2. Show that $\dfrac{F_0}{F_0 - F} = \dfrac{1}{a} + \dfrac{1}{aK[\mathrm{Q}]}$.
3. For an invented molecule $F_0/F$ is 1.667 at 5, 2.143 at 10, 2.778 at 20 and 3.667 at 50 mmol/L. Which share can be reached, and how large is $K$?
4. Does the lifetime change here? Which one would you see?
:::

::: exercise exr:qch-three-lifetimes {level=3 kind=data}
**Fibre 2.** The archive has a second fibre [@witthauer2023]. In @eq:qch-fibre its constants are:

| Temperature, °C | $A$, µs | $k$, 1/mmHg | $f$, µs |
| --- | --- | --- | --- |
| 25.2 | 90.16 | 0.04977 | 6.06 |
| 29.3 | 89.84 | 0.05407 | 5.89 |
| 35.7 | 90.83 | 0.06265 | 4.97 |

1. At 25.2 °C the clock shows 80, 40 and 20 µs. Compute the three pressures.
2. Do the same with the constants of 35.7 °C.
3. By how many percent does the answer fall for each degree that the tip is warmer than you think?
4. The tip has 32 °C, and the clock shows 40 µs. Give a pressure and an honest doubt.
:::

::: exercise exr:qch-lifetime-not-brightness {level=3 kind=context}
**Why a clock?** A brightness is easier to measure than a lifetime of microseconds. A maker of sensors takes the lifetime all the same.

1. Name four things that change the brightness at the end of a fibre and have nothing to do with oxygen.
2. For each of them: does it change the lifetime?
3. The lamp gets weaker by a tenth over the years. Somebody uses the brightness and the constants of 24.9 °C, but without the term $f$. The true pressure is 20 mmHg. What is read?
4. When does the lifetime lie, too?
:::

::: exercise exr:qch-wall-of-a-sensor {level=3 kind=estimation}
**How thick may the coat be?** Oxygen must walk into the coat of a sensor before the glow can feel it. In a time $t$ it comes about $\sqrt{2Dt}$ far in one direction. Suppose that $D$ in the coat is $2 \times 10^{-11}\ \mathrm{m^2/s}$, a hundredth of the value in water. We chose this number.

1. How thick may the coat be if the sensor shall answer within one second?
2. A coat is 50 µm thick. How long does the sensor need?
3. How far does an oxygen molecule walk during one glow of 94 µs? What does this mean for the place in the coat that a dye "feels"?
4. A thin coat is quick. What speaks against a coat of 0.1 µm?
:::
