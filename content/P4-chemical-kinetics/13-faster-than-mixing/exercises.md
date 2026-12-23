---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. Numbers without a source are made up. Where nothing else is said, it is 25 °C.

## First steps

::: exercise exr:jum-length-to-time {level=1 kind=computation views=true}
A mixture runs with 12 m/s through a tube. Its colour fades as a reaction of the first order with a half-life of 2.5 ms.

- *Symbols:* how old is the mixture at 0.60 cm, 3.0 cm and 9.0 cm behind the mixer? Which part of the colour is left there?
- *What you see:* you stand in front of the tube for an hour. What changes at the mark of 3.0 cm in this time?
- *Particles:* one molecule passes all three marks. What does it "see" of the reaction, and what do you see of the molecule?
:::

::: exercise exr:jum-both-constants {level=1 kind=computation}
For $\ce{A + B <=> C}$ somebody finds these times after a small push:

| $[\mathrm{A}] + [\mathrm{B}]$, mmol/L | 0.20 | 0.50 | 1.0 | 2.0 |
| --- | --- | --- | --- | --- |
| $\tau$, µs | 1,250 | 800 | 500 | 286 |

Find $k_1$, $k_{-1}$ and $K$. What would $\tau$ be with hardly any A and B in the mixture?
:::

::: exercise exr:jum-mirror {level=1 kind=computation}
How far must the mirror of @fig:jum-mirror-on-a-rail move for a delay of 5.0 ps? How far for 2.0 ns? The rail can be set to 1.0 µm. What is the smallest step of the delay?
:::

::: exercise exr:jum-dead-time {level=1 kind=estimation}
An instrument has a dead time of 2.0 ms, and it still sees a signal when 5 percent of the start are left. Estimate first, and then compute: what is the largest rate constant of the first order that you can measure with it? At which constant is half of the reaction hidden? A sales page says "for reactions up to 10,000 per second". What do you ask the seller?
:::

## Two ideas at once

::: exercise exr:jum-dimer {level=2 kind=derivation}
Two equal molecules join, $\ce{2A <=> A2}$. The step forward has the rate $k_1[\mathrm{A}]^2$ and the step back $k_{-1}[\mathrm{A2}]$.

- *(a)* Let $x$ be the distance of [A] from the new rest. By how much is $[\mathrm{A2}]$ away from its rest?
- *(b)* Show that $1/\tau = 4k_1[\mathrm{A}] + k_{-1}$ for a small push. Where does the 4 come from?
- *(c)* @fig:jum-problem-dimer has four records. Read the four times, draw the line, and find both constants.
:::

::: figure fig:jum-problem-dimer {fig=p4-13-problem-dimer width=0.8}
The distance from rest after a push, for four amounts of A at rest: 10, 20, 40 and 80 µmol/L. Invented constants, computed curves.
:::

::: exercise exr:jum-warm-water {level=2 kind=data}
The ion product of water, as $\mathrm{p}K_\mathrm{w}$ at 0.1 MPa [@iapws2024]:

| Temperature, °C | 0 | 25 | 50 | 75 | 100 |
| --- | --- | --- | --- | --- | --- |
| $\mathrm{p}K_\mathrm{w}$ | 14.95 | 13.99 | 13.26 | 12.70 | 12.25 |

- *(a)* Compute $[\ce{H+}]$ in pure water at each temperature.
- *(b)* Suppose that $k_1 = 1.4 \times 10^{11}$ L/(mol s) at all temperatures. Which $\tau$ follows?
- *(c)* The constant does not stay the same. In which direction does it go when water gets warmer, and what does this do to your numbers in (b)?
- *(d)* Water at 100 °C has more $\ce{H+}$ than water at 25 °C. Is it an acid?
:::

::: exercise exr:jum-size-of-push {level=2 kind=derivation views=true}
Take the hard case of @ex:jum-how-small, $[\mathrm{A}] = [\mathrm{B}] = K_\mathrm{d}$ at rest.

- *Symbols:* write @eq:jum-with-the-square for this case, with $k_1$ and $K_\mathrm{d}$ only. How large may the push be, in percent of [A], if the square should be less than 2 percent of the first term?
- *Particles:* the push leaves too much of A and B. Why do they go home a little faster than the exponential says? And if the push leaves too little of both?
- *What you see:* somebody fits an exponential to the first half of the curve and another one to the last half. Which of the two gives the $\tau$ of the law?
:::

::: exercise exr:jum-silent {level=2 kind=context}
Four mixtures at rest are waiting for a temperature jump. Say for each what the record will look like, and what you would try in place of it.

- *(a)* The reaction has no heat. Its product is blue, and all else has no colour.
- *(b)* The reaction gives off much heat. Nothing in it has a colour, and nothing has a charge.
- *(c)* The reaction gives off much heat, the product is yellow, and at rest 99.99 percent are product.
- *(d)* The reaction gives off heat, two ions join to a neutral molecule, and at rest half of them have joined.
:::

::: exercise exr:jum-two-parents {level=2 kind=data}
After a flash two new bands appear. Their heights:

| Time, µs | 0 | 1 | 2 | 3 | 4 | 6 | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Band 1 | 60 | 36 | 22 | 13 | 8 | 3 | 0 | 0 | 0 | 0 |
| Band 2 | 20 | 34 | 42 | 46 | 47 | 46 | 39 | 24 | 14 | 9 |

- *(a)* Draw both curves. With which time does band 1 fall? With which time does band 2 fall at the end?
- *(b)* Somebody says: "Band 1 turns into band 2." Which number of the table fits, and which does not?
- *(c)* Tell a story with two parents that fits all of it. Which experiment could prove you wrong?
:::

::: exercise exr:jum-five-marks {level=2 kind=data}
In a stream with 8.0 m/s the signal of a substance A is read at five marks. The liquid with A, before the mixer and thinned as in the tube, has the signal 100.

| Mark, cm | 1.0 | 2.0 | 4.0 | 6.0 | 8.0 |
| --- | --- | --- | --- | --- | --- |
| Signal | 62.3 | 48.5 | 29.4 | 17.9 | 10.8 |

- *(a)* Turn the marks into times, and draw the logarithm of the signal. Is it one reaction of the first order? What is $k$?
- *(b)* Take the line back to time zero. What do you find, and what did you expect?
- *(c)* There are two stories for the missing part: a second, faster reaction, or a mixer that is longer than its drawing. You may change the speed of the stream. What does each story foretell for 4.0 m/s?
:::

::: exercise exr:jum-ph-and-tau {level=2 kind=computation views=true}
$\ce{H+}$ and $\ce{OH-}$ find each other with $1.4 \times 10^{11}$ L/(mol s).

- *Symbols:* compute $\tau$ in water with pH 4, 6, 7, 8 and 10. Leave out $k_{-1}$, and take $K_\mathrm{w} = 1.0 \times 10^{-14}$.
- *What you see:* sketch $\log\tau$ against the pH. Where is the top, and why is the curve the same on both sides?
- *Particles:* at pH 4 an extra $\ce{H+}$ and an extra $\ce{OH-}$ are made by the push. Which of the two finds a partner at once, and who are its partners?
:::

## A long evening

::: exercise exr:jum-two-steps {level=3 kind=derivation}
After the meeting comes a second, slower step: $\ce{A + B <=> C}$, then $\ce{C <=> D}$, with $k_1$, $k_{-1}$ and then $k_2$, $k_{-2}$. The first step is so fast that it is at rest again before the second has moved. Write $S = [\mathrm{A}] + [\mathrm{B}]$ at rest and $K_\mathrm{d} = k_{-1}/k_1$.

- *(a)* A push gives two times. The first is that of @eq:jum-relaxation. Show that the second is
$$ \frac{1}{\tau_2} = k_2\,\frac{S}{S + K_\mathrm{d}} + k_{-2}. $$
- *(b)* Draw $1/\tau_2$ against $S$. What are its value near $S = 0$ and its value for large $S$? Where have you seen this curve?
- *(c)* $k_1 = 1.0 \times 10^{8}$ L/(mol s), $k_{-1} = 1.0 \times 10^{4}$, $k_2$ = 400 and $k_{-2}$ = 100 per second. Compute both times for $S$ = 0.10 and 0.40 mmol/L. Was it fair to call the first step fast?
:::

::: exercise exr:jum-large-push {level=3 kind=derivation}
Here the push is not small. You keep the square in @eq:jum-with-the-square:
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = -\frac{x}{\tau} - k_1x^2. $$

- *(a)* Put $u = 1/x$, and find the equation for $u$. It is one that you can solve.
- *(b)* Show that
$$ x = \frac{x_0\,e^{-t/\tau}}{1 + k_1x_0\tau\left(1 - e^{-t/\tau}\right)}. $$
- *(c)* Check the four numbers of @ex:jum-how-small with it. What is left at $t = \tau$ after a push of 100 percent?
- *(d)* What does the curve look like for late times? What follows for somebody who can only make large pushes?
:::

::: exercise exr:jum-choose {level=3 kind=context}
Four reactions come to your laboratory. For each say which method you choose, what starts the reaction, what tells the time, and which *one* number you must ask for before you say yes.

- *(a)* Two clear liquids give a yellow one. After five minutes half of it is done.
- *(b)* An enzyme meets its partner, and a glow goes out. It takes about 20 ms. There is one milligram of the enzyme.
- *(c)* Two ions join and part, half and half. A mixing instrument shows nothing: it is always at rest at the first look.
- *(d)* A bond opens after light, and the pieces have another colour. A flash lamp shows the pieces at once, and never the molecule in between.
:::

::: exercise exr:jum-next-flash {level=3 kind=context}
A flash goes through a solution of an invented dye Q. At once a band stands at 600 nm, and it falls with 3 µs. A band at 480 nm rises with 3 µs and stays for a long time. A friend writes: "Q opens, the open form X absorbs at 600 nm, and X turns into P at 480 nm."

There are three other stories. X meets a second X, and P is a pair. X meets oxygen from the air. X is Q with much energy and falls back to Q, and P comes from something else. You may do three more experiments with the flash. Plan them. For each, write what each of the four stories foretells. Which experiment would you do first, and why? What would you still not know at the end?
:::
