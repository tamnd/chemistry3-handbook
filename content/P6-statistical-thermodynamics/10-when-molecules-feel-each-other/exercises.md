---
title: Problems
---

The constants of nature are in the front of the volume. If a problem does not say it, argon has the valley with $d = 0.307$ nm, $\lambda = 1.70$ and $\varepsilon/k = 93$ K. For quick work: $b = 1261\,d^3$ in cm³/mol, with $d$ in nm, and $\lambda^3 - 1 = 3.913$.

::: exercise exr:vir-long-rods {level=1 kind=computation}
**Count it first.** A line has ten places. A rod covers *three* of them. You have a blue rod and a red one.

*(a)* In how many ways can one rod lie on the line?

*(b)* The blue rod covers the places 1, 2 and 3. How many ways are left for the red one? How many are left when the blue rod covers 4, 5 and 6?

*(c)* How many ways are there for both, and how many are lost?

*(d)* For $n$ places the count is $(n-5)(n-4)$. How much harder than two points do the two rods push on the end of the line?
:::

::: exercise exr:vir-hard-gas {level=1 kind=computation}
A gas of hard balls has $d = 0.40$ nm.

*(a)* Compute $B$.

*(b)* By how many percent is $pV_\mathrm{m}/(RT)$ larger than one at 300 K and 1 bar?

*(c)* What is $B$ at 600 K?

*(d)* The balls get half the diameter. What happens to $B$?
:::

::: exercise exr:vir-colour-the-sign {level=1 kind=data views=true}
Three gases were drawn like @fig:vir-hole-hill and the squares were counted. Gas A has 40 squares in the hole and 90 in the hill. Gas B has 55 and 55. Gas C has 60 and 22.

*(a)* Draw each gas as two bars, the hole down and the hill up.

*(b)* What is the sign of $B(T)$ for each gas?

*(c)* Two equal bottles have the same temperature and 1 bar. One holds gas A, and one holds gas C. Which bottle holds more molecules? Draw both as a sample of molecules.

*(d)* Somebody says that gas B has no forces. What do you say?
:::

::: exercise exr:vir-ten-bar {level=1 kind=computation}
One mole of argon at 200 K and 10 bar.

*(a)* What volume does the gas law give?

*(b)* Correct it with $B(200\ \mathrm{K}) = -48.0$ cm³/mol.

*(c)* The table has 1614.5 cm³ [@nistgas2026]. How large is the miss, and how large was it without the correction?

*(d)* Would you trust the same road at 200 bar?
:::

::: exercise exr:vir-well-again {level=2 kind=computation}
Use the valley of argon.

*(a)* Compute the hill over the hole at 400 K, and $B(T)$.

*(b)* Do the same at 1000 K.

*(c)* What is the largest value that $B(T)$ of this well can ever have?

*(d)* The page gives values for argon up to 700 K. Would you believe your answer to (b)? Look at @fig:vir-misfit.
:::

::: exercise exr:vir-a-and-b {level=2 kind=derivation}
*(a)* Find $a$ and $b$ from the numbers of the valley.

*(b)* With these $a$ and $b$, where does van der Waals put the change of the sign? Give a formula with $\lambda$ and $\varepsilon$ first.

*(c)* The well itself has it at 409 K. Why is van der Waals lower?

*(d)* Show that his Boyle temperature does not depend on the size of the atoms.
:::

::: exercise exr:vir-neon {level=2 kind=data}
**Is this a test?** Neon changes the sign of $B(T)$ at 119.5 K, and at 690 K it has 13.9 cm³/mol [@nistgas2026]. Take $\lambda = 1.70$ as for argon.

*(a)* Find $\varepsilon/k$ and then $d$.

*(b)* Predict $B(T)$ at 290 K and at 50 K. The table has 11.4 and −36.5.

*(c)* Which of your four numbers are results of a fit, and which are tests?

*(d)* Compare neon with argon. Which has the deeper valley, and by which factor? What does P1 say about the reason?
:::

::: exercise exr:vir-energy {level=2 kind=derivation}
The energy of a real gas is not $\tfrac32NkT$.

*(a)* Start from @eq:vir-ln-z and @eq:vir-b-from-room and use $U = kT^2\,\partial\ln Q/\partial T$. Show that a mole has the additional energy
$$ \Delta U = -\frac{RT^2}{V_\mathrm{m}}\,\frac{\mathrm{d}B}{\mathrm{d}T}. $$

*(b)* Between 250 and 350 K the $B(T)$ of argon grows by 20.8 cm³/mol. Find $\Delta U$ at 300 K and 1 bar.

*(c)* The table of energies falls by 0.60 J/mol between 0.1 and 0.2 bar at 300 K. Does this fit?

*(d)* What does the sign mean? What is the energy of a gas of hard balls?
:::

::: exercise exr:vir-helium {level=2 kind=context}
@fig:vir-problem-helium shows $B(T)$ of helium.

*(a)* Read the temperature at which the sign changes.

*(b)* Which depth follows, if $\lambda$ is 1.70? Compare with argon.

*(c)* A gas that streams through a throttle becomes colder only when it is well cooled before (P3). Why must helium be made so much colder than nitrogen before this works?

*(d)* The wavelength $\Lambda$ of helium at 5 K is 0.39 nm. Why do you not trust the number of (b) fully?
:::

::: figure fig:vir-problem-helium {fig=p6-10-problem-helium width=1}
The second virial coefficient of helium, from volumes at 0.2 and 0.4 bar [@nistgas2026].
:::

::: exercise exr:vir-how-near {level=2 kind=estimation}
Argon at 300 K and 1 bar.

*(a)* Estimate the mean distance of two atoms. How many diameters is this?

*(b)* Estimate which share of the atoms has another one in its valley. The bonus is 1.36.

*(c)* At which pressure does each atom have one neighbour in its valley, on average?

*(d)* An atom loses about $\varepsilon$ when a neighbour comes into the valley. What energy does a mole gain or lose in this way at 1 bar? Compare with @exr:vir-energy.
:::

::: exercise exr:vir-two-sheets {level=2 kind=data views=true}
Two sheets of the paper lab have lost their temperatures. Both belong to argon. Sheet P has 63 squares in the hole and 128 in the hill. Sheet Q has 59 and 60. The tails are counted.

*(a)* Which sheet is hotter? How do you see it from the hill?

*(b)* Compute $B(T)$ for both. One square is 0.757 cm³/mol. Then find the two temperatures from the table of the data lab.

*(c)* Why is the hole smaller on the hotter sheet? Would it change for hard balls?

*(d)* Draw for each sheet what a place at 0.39 nm counts: the energy of the pair as a step, and beside it the factor as a bar.
:::

::: exercise exr:vir-far-pull {level=3 kind=derivation}
Hard balls with the diameter $d$ pull each other from a distance: $u(r) = -\varepsilon\,(d/r)^6$ for $r > d$.

*(a)* Write $B(T)$ for a hot gas, where $\mathrm{e}^x - 1$ is nearly $x$.

*(b)* Do the sum over the shells. Show that $a = b\,N_\mathrm{A}\varepsilon$.

*(c)* Which share of $a$ comes from distances beyond $2d$?

*(d)* A pull that falls as $1/r^3$ would make trouble. Which?
:::

::: exercise exr:vir-two-gases {level=3 kind=derivation}
A mixture has the mole fractions $x_1$ and $x_2$ of two gases.

*(a)* How many pairs of each kind are there among $N$ molecules?

*(b)* Find $B$ of the mixture by the road of @der:vir-pairs. Compare with @eq:fug-b-mix.

*(c)* Both are hard balls, with 0.20 and 0.40 nm. How near can two different ones come? Compute $B$ for equal amounts.

*(d)* A student takes the mean of the two pure values. How wrong is this, and in which direction?
:::

::: exercise exr:vir-wrong-point {level=3 kind=data}
A row for krypton. One value has a typing error of 10 cm³/mol.

| $T$ in K | 190 | 230 | 270 | 310 | 350 | 410 | 490 | 570 | 690 |
| ------------- | -----: | ----: | ----: | ----: | ----: | ----: | ---: | ---: | ---: |
| $B(T)$ in cm³/mol | −126.6 | −87.8 | −63.2 | −56.3 | −33.9 | −20.5 | −8.4 | −0.1 | 8.2 |

*(a)* Plot the row against $1/T$ and find the wrong value.

*(b)* Repair it with a straight line in $1/T$ between its neighbours.

*(c)* Find the depth of the valley for $\lambda = 1.70$ from the zero. Compare the ratio to argon with the ratio of the critical temperatures, 209.5 and 150.7 K.

*(d)* The error sits in one value of nine. Would a program that fits the well notice it? What would you look at?
:::

::: exercise exr:vir-rods-in-full {level=3 kind=derivation}
Hard rods with the length $d$ slide on a line with the length $L$, and there are $N$ of them. This gas can be counted in full, at any density.

*(a)* Push all rods together in thought, and look at the free length. Why is the number of ways the same as for $N$ points on a line of the length $L - Nd$?

*(b)* Find the pressure (a force, on a line). Write it with $\rho = N/L$.

*(c)* Write the result as a series in $\rho$. What are the second and the third coefficient?

*(d)* For balls the second coefficient is four times the volume of the ball. What is it here, in lengths of the rod? Explain it with the picture of the closed room.
:::
