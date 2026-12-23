---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up. If no temperature is given, take 25 °C. Then $p = \qty{1000}{Pa}$ is $\qty{4.03e-4}{mol/L}$.

## First steps

::: exercise exr:alo-both-limits {level=1 kind=computation}
A gas falls apart with $k_\infty = \qty{4.0}{1/s}$ and $k_0 = \qty{800}{L/(mol s)}$. Use the law of Lindemann.

- *(a)* Where is the centre, as a concentration and as a pressure?
- *(b)* Find $k$ at $10^{-5}$, at $5 \times 10^{-3}$ and at 1 mol/L. Which of the three could you have written down without the law?
:::

::: exercise exr:alo-which-partner {level=1 kind=context views=true}
A flask holds 1 Pa of a gas A, far down in the thin region. Four things are done, each one starting from this flask:

- *(a)* 200 Pa of argon come in.
- *(b)* The gas is pressed into half the space.
- *(c)* The walls are painted black, at the same temperature.
- *(d)* First $10^7$ Pa of nitrogen come in, enough for the level part of the curve. Then as much helium comes in.

For each case draw a picture of the gas with a few hits. Then mark the step on a copy of @fig:alo-two-limits with an arrow. Say what happens to the constant of A in (d) when the helium comes.
:::

::: exercise exr:alo-order-two-pressures {level=1 kind=computation}
@fig:alo-problem-low-pressure-order shows the constant of an invented gas at six pressures. The numbers are $2.2 \times 10^{-4}$, $4.2 \times 10^{-4}$, $8.1 \times 10^{-4}$ and $1.52 \times 10^{-3}$ per second at 10, 20, 40 and 80 Pa, and 0.036 and 0.047 at $10^4$ and $2 \times 10^4$ Pa.

- *(a)* Find the order between 10 and 20 Pa, between 40 and 80 Pa, and between the last two.
- *(b)* Where do you stand on the curve in each case?
- *(c)* A friend measures only the last two points and says "order 1.4, so there must be a complicated mechanism". What do you answer?
:::

::: figure fig:alo-problem-low-pressure-order {fig=p4-09-problem-low-pressure-order width=0.97}
For @exr:alo-order-two-pressures. The constant of an invented gas at six pressures.
:::

::: exercise exr:alo-hundred-pascal {level=1 kind=estimation}
In your room a molecule is hit $7 \times 10^9$ times in a second.

- *(a)* How long is the time between two hits at 100 Pa? And at $10^6$ Pa?
- *(b)* A hot $\ce{N2O5}$ needs about 20 ns to open, and nitrogen needs about three hits to cool it. What happens to most of the hot molecules at 100 Pa, and what at $10^6$ Pa?
- *(c)* At which pressure do three hits take as long as the opening? Compare it with the centre of @ex:alo-n2o5.
:::

## Two ideas at once

::: exercise exr:alo-foreign-partner {level=2 kind=derivation}
A flask holds A and a gas M that reacts with nothing. Both can give energy and both can take it. A gives with $k_1$ and takes with $k_{-1}$. M gives with $k_1'$ and takes with $k_{-1}'$. A hot molecule opens with $k_2$.

- *(a)* Write the balance of $\ce{A^*}$ and find the constant $k$ of A.
- *(b)* Show that both partners must have the same ratio of giving and taking, $k_1/k_{-1} = k_1'/k_{-1}'$. *Hint:* let the gas be dense, and remember what an equilibrium constant may depend on.
- *(c)* Show that in the thin limit the gifts add, as in @eq:alo-mixture.
- *(d)* In the thin limit without M, what is the shape of $[\mathrm{A}]$ in time? And with a hundred times as much M as A?
:::

::: exercise exr:alo-tempting-line {level=2 kind=data}
An invented gas has these constants.

| $p$, Pa | 200 | 500 | 1000 | 5000 | 20,000 |
| --- | --- | --- | --- | --- | --- |
| $k$, 1/s | 0.0172 | 0.0355 | 0.0571 | 0.137 | 0.249 |

- *(a)* Plot $1/k$ against $1000\ \mathrm{Pa}/p$. Does it look like a line?
- *(b)* Take each pair of neighbours, draw the line through the two, and read the limit $k_\infty$ that it promises.
- *(c)* In which direction do the promises go? What can you say about the true limit with a good conscience?
- *(d)* Compare with @fig:alo-line-of-one-over-k. Is this bend a mistake of the measurement?
:::

::: exercise exr:alo-three-in-four {level=2 kind=computation views=true}
Three portions walk among four springs.

- *(a)* Draw all ways to spread them, with dots and walls as in @der:alo-springs. How many are there? Find a good order for the drawing, so that you miss none.
- *(b)* In how many ways has the first spring at least two portions? In how many has it all three? Compare with @eq:alo-portions.
- *(c)* In how many ways has *some* spring at least two portions? Why is this not four times the answer of (b) in general, and why is it so here?
- *(d)* The molecule can open at any of its four springs. What does this do to the constant?
:::

::: exercise exr:alo-atom-and-wall {level=2 kind=estimation}
A few oxygen atoms are in pure $\ce{O2}$ at 10 Pa and 25 °C. The constant for $\ce{O + O2 + O2 -> O3 + O2}$ is $6.1 \times 10^{-34}\ \mathrm{cm^6/s}$ [@atkinson2004, page 1473].

- *(a)* How long does an atom wait until it is caught by an $\ce{O2}$ in the gas?
- *(b)* In a flask of ordinary size an atom wanders to the wall within some milliseconds. How often does it touch the wall before (a) happens?
- *(c)* Atoms do join at walls. Why is a wall such a good third body?
- *(d)* A chemist wants to measure the constant in the gas at 10 Pa. What is the trouble, and why does more pressure help?
:::

::: exercise exr:alo-ozone-heights {level=2 kind=context}
An oxygen atom in the air waits 14 µs at the ground and 29 ms at 30 km (@ex:alo-two-atoms). The constant is $5.8 \times 10^{-34}\,(T/298\ \mathrm{K})^{-2.6}\ \mathrm{cm^6/s}$ for air as partner. At 12 km it is 217 K and $1.93 \times 10^4$ Pa, and at 40 km it is 251 K and 278 Pa.

- *(a)* Compute the wait at 12 and at 40 km.
- *(b)* Draw the four waits against the height, with powers of ten on the axis of the time. Read the wait at 20 km.
- *(c)* From 12 to 40 km the wait grows by a factor of nearly ten thousand. How much of it is the pressure, and how much the temperature?
- *(d)* The opening of $\ce{N2O5}$ also changes with the height (@fig:alo-pressure-slider). Which of the two matters more there, and why is it the other one here?
:::

::: exercise exr:alo-helium-added {level=2 kind=computation}
A flask holds 10 Pa of $\ce{N2O5}$ at 25 °C. Take $k_0 = \qty{76}{L/(mol s)}$ for nitrogen, $k_\infty = \qty{0.070}{1/s}$ and $F_\mathrm{c} = 0.35$. $\ce{N2O5}$ counts as 5.5 nitrogens and helium as half of one.

- *(a)* How long does a molecule wait for its opening?
- *(b)* 2000 Pa of helium come in. The gifts become 19 times as many. Does the constant grow 19 times? Compute it.
- *(c)* And with 20,000 Pa of helium?
- *(d)* What does the helium do to the *whole* decay, which takes 8 hours?
:::

## A long evening

::: exercise exr:alo-never-above {level=3 kind=derivation}
A gas has two sorts of hot molecules. The first gives the limits $a_1 = k_{0,1}[\mathrm{M}]$ and $b_1 = k_{\infty,1}$, the second $a_2$ and $b_2$. Each obeys the law of Lindemann, $k = ab/(a + b)$.

- *(a)* Show that the constant of both together is never above the law with the limits $a_1 + a_2$ and $b_1 + b_2$. Find the difference in closed form.
- *(b)* When is the difference zero? Say it in words about the two clocks.
- *(c)* Extend the result to any number of sorts, without a new computation.
- *(d)* Check your formula with the table in @sec:alo-lower-and-wider.
:::

::: exercise exr:alo-many-portions {level=3 kind=derivation}
Compare the exact share of @eq:alo-portions with its limit $(1 - n/m)^{s-1}$.

- *(a)* Show that the exact share is always larger than the limit.
- *(b)* For many portions show that the ratio of the two is about $\exp\left(\frac{s(s-1)}{2}\,\frac{n}{m(m-n)}\right)$.
- *(c)* Half of all portions are needed, and there are six springs. How many portions must there be if the limit shall be good to 10 percent?
- *(d)* At room temperature a stiff spring takes portions that are larger than $RT$, and a hot molecule holds perhaps 30 of them. Is the limit a good formula for a real molecule?
:::

::: exercise exr:alo-centre-and-size {level=3 kind=derivation}
Estimate the centre from the two clocks. Let a hot molecule have $E = 1.5\,E_0$, and let each hit cool it. All hits together have $1.7 \times 10^{11}$ L/(mol s).

- *(a)* Show that the centre lies at $[\mathrm{M}] = \nu(1 - E_0/E)^{s-1}/(1.7 \times 10^{11}\ \mathrm{L/(mol\,s)})$. By which factor does it move with each spring?
- *(b)* A molecule of $N$ atoms has $3N - 6$ ways to swing (if it is not a straight row). Compute the centre for 3, 4 and 5 atoms, with $\nu = 10^{13}$ per second. The waits are also in @fig:alo-large-molecule-waits.
- *(c)* Compare with the table in @sec:alo-way-back. What is right, and what is wrong with the slope?
- *(d)* Name two reasons why a real molecule does not lose a factor of three with each spring.
:::

::: exercise exr:alo-five-points {level=3 kind=data}
Five constants of an invented gas at 25 °C, each with an error of up to 5 percent.

| $p$, Pa | 30 | 300 | 3000 | $3 \times 10^4$ | $3 \times 10^5$ |
| --- | --- | --- | --- | --- | --- |
| $k$, 1/s | 0.0097 | 0.074 | 0.37 | 1.08 | 1.55 |

- *(a)* Fit the law of Lindemann, by hand on paper with powers of ten or with a spreadsheet. Look at the distances of the five points from your best curve, with their signs. What do you see?
- *(b)* Now fit @eq:alo-broad with $F_\mathrm{c} = 0.5$, and then with 0.4 and 0.3. What are $k_0$ and $k_\infty$ in each case?
- *(c)* Which of the two limits do you know better, and why?
- *(d)* You may measure one more point. Where?
:::

::: exercise exr:alo-light-or-hits {level=3 kind=context}
Let the light of the walls have a second chance. Take any threshold $E_0$, and write $x = E_0/RT$. The number of portions with more than $E_0$ that hit a square metre in a second is about
$$ 2\pi c\left(\frac{k_\mathrm{B}T}{hc}\right)^3 (x^2 + 2x + 2)\,\mathrm{e}^{-x}. $$

- *(a)* A molecule catches them on 0.35 nm² from all sides, so four times as many as one square of this size. Compare with a step that has $k = 10^{13}\ \mathrm{s^{-1}}\ \mathrm{e}^{-x}$. Compute the ratio for $x = 20$ and for $x = 42$.
- *(b)* Is there a threshold at which the light wins at room temperature?
- *(c)* Which of these observations can tell the two ideas apart, and which cannot: the order is one in a dense gas; the constant rises with the temperature; helium makes a thin gas faster; a flask with mirrors inside gives the same constant; the order rises when gas is pumped out?
- *(d)* In @ex:alo-light-test a molecule of $\ce{N2O5}$ catches $3 \times 10^{-11}$ portions in a second. By hits it gets $76\ \mathrm{L/(mol\,s)} \times [\mathrm{M}]$ gifts. At which pressure are the two equal? Is there a place like this?
:::
