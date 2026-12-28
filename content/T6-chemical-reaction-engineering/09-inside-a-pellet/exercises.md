---
title: Problems
---

One star is a first step. Two stars need two ideas, or data. Three stars can take an evening, and each of them has a hint in the answers. "Our stuff" is the invented catalyst of the chapter: $D_\mathrm{eff} = \qty{1.0e-9}{m^2/s}$ and $k = \qty{1}{s^{-1}}$, so its reach is 32 µm. All of these are problems for paper.

## First steps

::: exercise exr:pel-modulus-of-a-slab {level=1 kind=computation}
A slab of catalyst is 1.0 mm thick and open on both sides. A slow reaction in it has $k = \qty{0.040}{s^{-1}}$, and $D_\mathrm{eff}$ is $\qty{1.0e-9}{m^2/s}$.

- *(a)* Compute the reach and the modulus.
- *(b)* Which share of the slab works?
- *(c)* Now the slab lies on a glass plate, and nothing can get in from below. What are $L$, the modulus and the share?
- *(d)* By which factor does the slab make less than before?
:::

::: exercise exr:pel-three-beads {level=1 kind=data views=true}
Three beads have the moduli 0.3, 1 and 5.

- *(a)* Read their shares from the curve in @fig:pel-effectiveness-log-log. Then compute them with @eq:pel-sphere-share.
- *(b)* Draw each bead cut open, and shade the places where A is.
- *(c)* Draw for each bead the level of A from the outside to the middle.
- *(d)* Which of your two drawings tells you more easily where the work is done, and which one tells you how much?
:::

::: exercise exr:pel-bead-for-a-half {level=1 kind=computation}
Take our stuff.

- *(a)* How wide is a bead with $\varphi = 0.5$? Which share of it works?
- *(b)* The bead must be 1.0 mm wide. How slow must the reaction be so that $\varphi$ is 0.5?
- *(c)* Beads of the same stuff are used in a gas with $D_\mathrm{eff} = \qty{3.4e-7}{m^2/s}$, and $k$ is the same. How wide may they be for $\varphi = 0.5$?
:::

::: exercise exr:pel-inside-at-home {level=1 kind=context}
In each of these cases something has to get into a body before it can do its work. Say what wanders, what it does inside, and what you would do to make it faster: *smaller pieces*, *stirring* or *neither*.

- *(a)* A dry sponge and a stone of the same size lie in a bowl of water.
- *(b)* A whole potato and a sliced one lie in salted water. In which one does the salt get to the middle sooner?
- *(c)* A heap of iron nails and a ball of steel wool of the same mass stand in damp air.
- *(d)* A lump of sugar and a spoon of sugar lie in tea that nobody stirs.
:::

::: exercise exr:pel-a-ring-for-a-bead {level=1 kind=computation}
A bead is 4.0 mm wide. A ring of the same stuff has the same mass (@fig:pel-problem-a-ring). It is 4.0 mm wide, has a hole of 2.0 mm, and is 3.56 mm high.

- *(a)* Compute the volume of both bodies, and check that the masses are the same.
- *(b)* Compute the outer surface of both. The ring has four faces.
- *(c)* Find $L$ of both.
- *(d)* The reaction is fast. How many times the work of the bead does the ring do? And how many times when the reaction is slow?
:::

::: figure fig:pel-problem-a-ring {fig=t6-09-problem-a-ring width=1}
A bead and a ring with the same mass. The ring has a door more.
:::

## Two ideas

::: exercise exr:pel-middle-of-a-slab {level=2 kind=computation}
A fine probe in the middle of a slab finds one fifth of the outside level. The reaction is of first order.

- *(a)* Find $\varphi$. (On a calculator: $\cosh^{-1}$, or try values.) Between which two curves of @fig:pel-four-profiles does the slab lie?
- *(b)* Which share of the slab works?
- *(c)* At which depth has the level fallen to one half? Give it as a part of $L$, counted from the open side.
- *(d)* The slab is 0.50 mm thick. How large is the reach?
:::

::: exercise exr:pel-slab-or-sphere {level=2 kind=computation}
A slab and a sphere of the same stuff both have $L = \qty{0.10}{mm}$.

- *(a)* How thick is the slab, and how wide is the sphere?
- *(b)* The modulus is 1.6. Compute both shares. How far are they apart?
- *(c)* Do the same for a modulus of 16.
- *(d)* A colleague used the formula of the slab for beads and is worried about the error. $D_\mathrm{eff}$ is known to a factor of two. Comfort her with a number.
:::

::: exercise exr:pel-twice-the-speed {level=2 kind=computation views=true}
A better wall makes $k$ twice as large. Two slabs get this wall. Before, one had $\varphi = 0.2$ and the other $\varphi = 10$.

- *(a)* Compute the new moduli and the new shares.
- *(b)* How many times more does each slab make?
- *(c)* Draw the level of A in both slabs, before and after.
- *(d)* Say it in two sentences to somebody who has to decide which plant gets the better catalyst.
:::

::: exercise exr:pel-false-order {level=2 kind=derivation}
A reaction has the rate $k_n c^n$. It runs in a large bead, where only a skin works.

- *(a)* In a reaction of first order, the chance of one molecule to react in a second is $k$. Show that for order $n$ it is $k_n c^{\,n-1}$.
- *(b)* Put this in the place of $k$ in the reach, with $c = c_\mathrm{s}$. How does the reach depend on $c_\mathrm{s}$?
- *(c)* The rate is about the full rate at the outside times the thickness of the skin. Show that it goes with $c_\mathrm{s}^{(n+1)/2}$.
- *(d)* Which order do you see for a true order of 0, 1 and 2? Say for order 0 what happens to the skin when there is more A.
:::

::: exercise exr:pel-wall-from-a-width {level=2 kind=estimation}
- *(a)* A gram of carbon has 1.0 cm³ of pores, 4 nm wide. How much wall is this?
- *(b)* How large can the surface of a gram get at all? Imagine a solid with 2 g/cm³ that is split into sheets of 0.3 nm, one layer of atoms, with room between them. Estimate the surface.
- *(c)* A seller offers 30,000 m² in one gram. What do you think?
- *(d)* A bead has 200 m² of wall in each gram, and each 10 nm² of it hold one place where the reaction can happen. How many places are in one gram?
:::

::: exercise exr:pel-lowest-energy {level=2 kind=context}
A firm writes: "Our pellets have the lowest activation energy on the market, 39 kJ/mol. So they are the best catalyst." A laboratory grinds some of them to a fine powder and measures again (@fig:pel-problem-low-energy).

- *(a)* Read the figure. How many times more does the powder do at $1000/T = 2.85$, at 3.05 and at 3.25?
- *(b)* What does the slope of the pellets tell you?
- *(c)* What would you write in place of the firm's second sentence?
- *(d)* A buyer has a cold process and another buyer a hot one. Who of the two should ask for smaller pellets first?
:::

::: figure fig:pel-problem-low-energy {fig=t6-09-problem-low-energy width=1}
The pellets of the firm and the same catalyst as a fine powder. The numbers are invented.
:::

## An evening each

::: exercise exr:pel-wall-that-eats {level=3 kind=derivation}
A porous wall with the thickness $w$ stands between two rooms. On the left the level of A is $c_\mathrm{s}$. On the right a strong wind takes A away, so its level there is zero. In the wall A reacts with first order. Such a wall can keep a bad smell out.

- *(a)* Write the balance of a slice. Which two conditions stand at the two sides?
- *(b)* Show that $c = c_\mathrm{s}\sinh[\Phi(1 - z)]/\sinh\Phi$ fulfils all three. Here $z$ is the way through the wall as a part of $w$, and $\Phi = w\sqrt{k/D_\mathrm{eff}}$.
- *(c)* Which share of the A that enters on the left comes out on the right? Show that it is $1/\cosh\Phi$.
- *(d)* How many reaches thick must the wall be so that 1 percent comes through?
:::

::: exercise exr:pel-area-under-the-profile {level=3 kind=derivation views=true}
The share that works can be found in two ways: from what flows in at the outside, or from what is used up at all places together.

- *(a)* Integrate @eq:pel-profile from $z = 0$ to 1, and show that the area is $\tanh\varphi/\varphi$.
- *(b)* Why must both ways give the same?
- *(c)* In a sphere the area below the profile is *not* the share. Say why, and write down the right integral. (You need not solve it.)
- *(d)* Show the number 0.33 for $\varphi = 3$ in three ways: as an area, as a thickness and as a flow through a door.
:::

::: exercise exr:pel-between-the-slopes {level=3 kind=derivation}
Between the full and the half activation energy lies a bend (@fig:pel-bent-arrhenius). Let $D_\mathrm{eff}$ be the same at all temperatures.

- *(a)* The rate that one sees goes with $\sqrt k\,\tanh\varphi$, and $\varphi$ goes with $\sqrt k$. Take the logarithm, differentiate by $\ln k$, and show that
$$ \frac{E_\text{seen}}{E_\mathrm{a}} = \frac12\left(1 + \frac{2\varphi}{\sinh 2\varphi}\right) . $$
- *(b)* What comes out for small and for large $\varphi$?
- *(c)* A reaction has 80 kJ/mol. What does one see at $\varphi = 0.3$, 1 and 3?
- *(d)* Somebody sees 62 kJ/mol and says: "That is no half, so diffusion plays no part." What do you say?
:::

::: exercise exr:pel-a-thinner-shell {level=3 kind=computation}
A bead of 3.0 mm has metal only in an outer shell, a tenth of its radius thick. In the shell $k$ is $\qty{0.25}{s^{-1}}$, and $D_\mathrm{eff}$ is $\qty{1.0e-9}{m^2/s}$. Treat the shell as a flat slab, as in @ex:pel-eggshell.

- *(a)* Which share of the metal does the bead have, compared with one that is full of it?
- *(b)* How many reaches thick is the shell? Which share of the work of an endlessly deep layer does it do?
- *(c)* How thin may the shell be if it is to do 90 percent of that work?
- *(d)* All the metal of a full bead is now put into the shell of *(a)*, and $k$ grows with the metal. By which factor does the work grow against *(b)*? Why is it not 3.7?
:::

::: exercise exr:pel-two-sizes-two-temperatures {level=3 kind=data}
A catalyst was measured in two sizes. The table has the rate in each cubic metre of bead, divided by the level outside, in $10^{-3}\ \mathrm{s^{-1}}$. The numbers are invented.

<!-- chb:allow H003 one table: two sizes at four temperatures, the data of the problem -->
| width | 300 K | 310 K | 360 K | 370 K |
| :-- | --: | --: | --: | --: |
| 3.0 mm | 0.342 | 0.886 | 16.0 | 23.6 |
| 1.5 mm | 0.355 | 0.977 | 29.4 | 44.5 |

- *(a)* Compute for each temperature how many times more the smaller beads do. Who is in charge where?
- *(b)* Compute the activation energy that each size shows, between 300 and 310 K and between 360 and 370 K.
- *(c)* Which of the four numbers is closest to the true one? Is it too high or too low?
- *(d)* Somebody uses only the two values of the large beads at 360 and 370 K to forecast the rate at 300 K. How wrong is the forecast?
:::

::: exercise exr:pel-a-bead-that-warms-up {level=3 kind=derivation}
A reaction gives heat, and the heat must get out of the bead by the way on which A came in. In a bead at rest, heat flows with a law like that of Fick, with the thermal conductivity in the place of $D_\mathrm{eff}$ and the temperature in the place of the level.

- *(a)* Draw a closed surface somewhere inside the bead. Each mole of A that wanders in through it leaves its heat inside. Show from this that at each place
$$ T - T_\mathrm{s} = \frac{(-\Delta_\mathrm{r}H)\,D_\mathrm{eff}\,(c_\mathrm{s} - c)}{\text{thermal conductivity}} . $$
- *(b)* Where is the bead hottest, and how hot can it get at most?
- *(c)* A gas has $c_\mathrm{s} = \qty{10}{mol/m^3}$ and $D_\mathrm{eff} = \qty{3.4e-7}{m^2/s}$, and a liquid has 1,000 mol/m³ and $\qty{1.0e-9}{m^2/s}$. The reaction gives 100 kJ/mol in both. The conductivity is 0.20 W/(m K) for the bead in the gas and 0.50 W/(m K) for the bead in the liquid. Compute the largest rise.
- *(d)* A warm inside can do *more* than an outside that has all the A. What does this mean for $\eta_\mathrm{eff}$?
:::
