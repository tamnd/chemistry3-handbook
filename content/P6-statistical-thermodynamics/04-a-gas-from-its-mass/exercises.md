---
title: Problems
---

The constants of nature and the masses of the atoms are in the front of the volume. If a problem does not say it, the gas has 25 °C and 1 bar. For quick work: $\Lambda$ of argon is 16.0 pm at 25 °C, and $\Lambda$ goes as $1/\sqrt{mT}$.

::: exercise exr:mon-two-beads {level=1 kind=computation}
**Count it first.** You put two beads into four boxes.

*(a)* The beads have the numbers 1 and 2. How many ways are there? Draw them as a square of 4 × 4 fields.

*(b)* Rub off the numbers. How many ways are there if a box holds at most one bead? How many if it may hold two?

*(c)* Where are the two answers of (b) in your square? What does the diagonal have to do with it?

*(d)* What does the division by $2!$ give? Which fields does it count wrongly?
:::

::: exercise exr:mon-nitrogen-wave {level=1 kind=computation}
A molecule of $\ce{N2}$ has 28.01 u.

*(a)* Find its thermal wavelength at 25 °C, starting from argon.

*(b)* What is it at the boiling point of nitrogen, 77.36 K?

*(c)* How many states has one molecule in a litre at 25 °C?

*(d)* You want to make $\Lambda$ as long as the mean distance between two molecules. The gas keeps the density that it has at 25 °C and 1 bar, where the mean distance is 3.45 nm. How cold must it be? Why does nobody see this?
:::

::: exercise exr:mon-xenon-hot {level=1 kind=computation}
Xenon at 400 K and 1 bar. An atom has 131.29 u.

*(a)* Compute $\Lambda$ and $q/N$.

*(b)* Compute the entropy of a mole.

*(c)* Get the same number from the 169.69 J/(K mol) at 25 °C, with one logarithm.
:::

::: exercise exr:mon-more-states {level=1 kind=context views=true}
@fig:mon-problem-neon shows the entropy of three kinds of neon atoms. They have the masses 19.992, 20.994 and 21.991 u.

*(a)* What is different in the levels of the three, and what is the same?

*(b)* Read from the drawing how much more entropy the heaviest one has than the lightest one. Compute it, too.

*(c)* Now four samples of one atom each: helium in one litre, helium in two litres, argon in one litre, and helium in one litre at twice the temperature. Put them in order by the number of their states.

*(d)* By which factor is each larger than the first?
:::

::: figure fig:mon-problem-neon {fig=p6-04-problem-neon-and-its-brothers width=1}
The entropy of a mole of three kinds of neon atoms at 25 °C and 1 bar, computed from the mass.
:::

::: exercise exr:mon-heat-capacity {level=2 kind=derivation}
*(a)* Find $C_V$ of a gas of single atoms from @eq:mon-energy. Why is it the same for helium and xenon?

*(b)* Find $C_p$ by taking the entropy @eq:mon-sackur-tetrode at a fixed pressure and using $C_p = T\,\partial S/\partial T$.

*(c)* Take the entropy at a fixed *volume* and do the same. What comes out?

*(d)* A student wants to find out with a heater whether atoms have names. Why will this not work?
:::

::: exercise exr:mon-cold-argon {level=2 kind=data}
Argon boils at 87.30 K under 1 atm.

*(a)* Compute the entropy of the gas there.

*(b)* Flubacher and others measured the heat of vaporization as 1555.0 cal/mol, with an error of 4.6 [@gosman1969, p. 19]. What is the jump of entropy, with its error?

*(c)* What entropy must the liquid have at 87.30 K? What would you have to measure to make a test of this number?

*(d)* The gas at its boiling point is not ideal. Its atoms attract each other a little. Is its true entropy larger or smaller than your number in (a)?
:::

::: exercise exr:mon-mixing {level=2 kind=derivation}
Two vessels stand side by side, each with $N$ atoms at the same temperature and the same pressure. The wall between them goes away.

*(a)* One side has argon and the other side has neon. Write $Q$ before and after. By how much does the entropy grow?

*(b)* Both sides have argon. Do the same.

*(c)* Now give the argon atoms names, so $Q = q^N$. What do you get for (a) and for (b)? Which of the two results is wrong, and how does one see it with a wall and no measurement?

*(d)* The two gases of (a) become more and more alike. The mass of the one is changed step by step until it is the mass of the other. Does the answer of (a) slowly go to that of (b)? What is strange about this?
:::

::: exercise exr:mon-air-of-a-room {level=2 kind=estimation}
A room has 50 m³ of air at 25 °C and 1 bar. Take the air as nitrogen.

*(a)* Estimate the number of molecules and the number of flying states for one molecule.

*(b)* How many states are there for each molecule?

*(c)* You breathe out half a litre of air. One molecule of it goes on its way through the room. By which factor does its number of flying states grow? By how much does this raise the entropy, for one molecule in units of $k$?

*(d)* What does the answer of (b) say about the question if the molecules are "in each other's way"?
:::

::: exercise exr:mon-sodium {level=2 kind=computation}
Sodium vapour consists mostly of single atoms, with 22.99 u. Each atom has one outer electron, and its spin can point in two ways with the same energy.

*(a)* Compute the entropy of a mole at 25 °C and 1 bar from the flight only. (The vapour is not stable there. Tables still give this value, for an ideal gas.)

*(b)* What does the electron add?

*(c)* The table has 153.718 J/(K mol) [@cox1989]. Does it fit?

*(d)* Argon has 18 electrons, and each has a spin. Why did we add nothing for argon?
:::

::: exercise exr:mon-is-this-a-test {level=2 kind=data}
**Is this a test?** A table has these entropies at 25 °C [@cox1989]:

| Substance | J/(K mol) |
| ------------------------ | ----------------: |
| argon, gas | 154.846 ± 0.003 |
| mercury, gas | 174.971 ± 0.005 |
| mercury, liquid | 75.90 ± 0.12 |

*(a)* Compute the first two from the masses. (Mercury has 200.59 u.)

*(b)* Two of the three have a tiny doubt, and one has a large one. What do you guess about the way in which each was found?

*(c)* Which of the three can be a witness for the formula of Sackur and Tetrode, and what else do you need for it?

*(d)* A friend writes: "The formula has been confirmed for argon to five figures." Give the sentence a better form.
:::

::: exercise exr:mon-flat-gas {level=3 kind=derivation}
Atoms stick to a smooth surface, but they can slide on it freely. This is a gas with two directions only.

*(a)* Show that $q = A/\Lambda^2$, where $A$ is here the area.

*(b)* Show that the entropy is $Nk\,(\ln(q/N) + 2)$.

*(c)* Argon at 25 °C has one atom on each 10 nm². Compute $q/N$ and the entropy of a mole.

*(d)* What takes the place of the pressure? Find it from the slope of $\ln Q$ with the area.
:::

::: exercise exr:mon-column {level=3 kind=derivation}
A tall column of gas stands in the field of the earth. It has the base $A$, and it goes up without an end. An atom at the height $z$ has the extra energy $mgz$. The temperature is the same everywhere.

*(a)* Show that the sum of one atom is $q = A z_0/\Lambda^3$ with $z_0 = kT/(mg)$. What does the length $z_0$ mean?

*(b)* Compute $z_0$ for argon and for nitrogen at 25 °C.

*(c)* Find the energy of an atom from the slope of $\ln q$. How large is the heat capacity of the column?

*(d)* It is the same number as $C_p$ of a gas in a vessel with a piston. Why?
:::

::: exercise exr:mon-pressure-of-a-metal {level=3 kind=derivation}
A metal is in balance with its vapour of single atoms. The metal has the entropy $S_\mathrm{m}$ and the heat of vaporization $\Delta H$, both for a mole.

*(a)* In balance the jump of entropy is $\Delta H/T$. Show that the vapour pressure is
$$ p = \frac{kT}{\Lambda^3}\,\mathrm{e}^{5/2 - S_\mathrm{m}/R - \Delta H/(RT)}. $$

*(b)* Mercury at 25 °C has $S_\mathrm{m} = 75.90$ J/(K mol) and $\Delta H = 61.38$ kJ/mol [@cox1989]. Compute $p$.

*(c)* The paper of 1951 has $1.935\times10^{-3}$ mmHg for 25 °C. How well does it agree?

*(d)* An error of 0.12 J/(K mol) in the entropy and one of 0.04 kJ/mol in the heat: by how many percent does each move the pressure?
:::

::: exercise exr:mon-cold-helium {level=3 kind=estimation}
Helium at its boiling point, 4.22 K and 1 atm, has only 7.5 states for each atom. How wrong is the formula?

*(a)* Take *two* helium atoms in the vessel. They are alike, and they may share a state. Show, as with the beads, that
$$ Q_2 = \tfrac12\left(q(T)^2 + q(T/2)\right). $$

*(b)* Show that $q(T/2) = q(T)/2^{3/2}$.

*(c)* With $N$ atoms there are about $\tfrac12N^2$ pairs. Each pair makes $Q$ larger by the factor $1 + 1/(2^{3/2}q)$. Show that the pressure becomes
$$ p = \frac{NkT}{V}\left(1 - \frac{N}{2^{5/2}\,q}\right). $$

*(d)* How large is this correction at the boiling point? The measured gas there is 1.46 times as dense as the gas law says [@webbook2026]. Is this the counting?
:::

::: exercise exr:mon-electrons {level=3 kind=context}
In copper there are $8.5\times10^{28}$ free electrons in a cubic metre. Take them for a gas.

*(a)* Compute $\Lambda$ of an electron at 25 °C. Its mass is $9.109\times10^{-31}$ kg.

*(b)* The electron has two states of its spin, so $q = 2V/\Lambda^3$. How many states are there for each electron?

*(c)* At which temperature would $q/N$ be 1? Copper melts at 1358 K. What do you conclude?

*(d)* Two electrons never share a state. Say in words where the electrons have to sit. Why do they hardly take heat when you warm the metal a little?
:::

::: exercise exr:mon-find-h {level=3 kind=data}
Pretend that Planck's constant is unknown. The heats of mercury say that the vapour at 629.73 K and 101,325 Pa has the entropy 191.30 J/(K mol) (@sec:mon-find-h).

*(a)* Find $q/N$ from it.

*(b)* Find $\Lambda$.

*(c)* Find $h$. By how many percent do you miss the true value, $6.626\times10^{-34}$ J s?

*(d)* The heats have an error of about 1 J/(K mol). How large an error does this make in $h$?
:::
