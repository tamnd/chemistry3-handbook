---
title: An atom in a field
---

A hydrogen atom stands in an electric field $\mathcal{E}$. The field points along $z$, and it is the same everywhere in the atom. It pushes the proton one way and the electron the other way. We let the proton rest at the origin. For the electron the field is a tilted floor in three dimensions,
$$ \hat H' = e\mathcal{E}z, $$ {#eq:nud-field}
where $e$ is the elementary charge. The energy is low on the side of negative $z$.

## Why is there no shift in first order? {#sec:nud-no-first}

Take the average of $z$ in the lowest state. The cloud of 1s is round. For each place with $+z$ there is a place with $-z$ where the electron is just as often. So the average is zero, and the first order vanishes.

This is a statement about shape and not about size. A round cloud has no end that you could pull. If the field is to get hold of the atom, it must first *make* two ends, and then pull at them. So the field comes in twice. That is why the shift goes with the square, and why it does not matter whether the balloon is plus or minus.

::: figure fig:nud-cloud {fig=q1-09-cloud-in-a-field width=1}
The cloud of a hydrogen atom without a field (left) and in a field (right), with 1500 dots each. The field on the right is a twentieth of the field that the proton makes at one bohr. That is an enormous field, and we chose it so that you can see something. In the field of @ex:nud-how-small the cloud moves 2600 times less.
:::

::: definition def:nud-polarizability (Polarizability) {lean="none: a name for a coefficient"}
In a weak field the energy of an atom without a dipole of its own falls by a square,
$$ E - E_0 = -\tfrac12\,\alpha_\mathrm{p}\,\mathcal{E}^2, $$ {#eq:nud-polarizability}
and it gets a dipole moment along the field, $\mu = \alpha_\mathrm{p}\mathcal{E}$. The coefficient $\alpha_\mathrm{p}$ is the **polarizability** of the atom.
:::

Both parts of the definition have the *same* number in them, and the half is the half of @sec:nud-half. A dipole $\mu$ in a field has the energy $-\mu\mathcal{E} = -\alpha_\mathrm{p}\mathcal{E}^2$. Half of it was paid for moving the cloud.

The polarizability says how soft an atom is. Its SI unit, $\mathrm{C^2\,m^2/J}$, says little to anybody. So people divide by $4\pi\varepsilon_0$, and what is left is a *volume*. In this chapter we always give this volume, in $a_0^3$ or in cubic ångström. One Å is 100 pm, and $a_0^3$ is 0.1482 Å³.

::: figure fig:nud-parabola {fig=q1-09-shift-is-a-square width=0.95}
The lowest level of hydrogen against the field. Twice the field, four times the shift. The sign of the field does not matter.
:::

## How soft is hydrogen? {#sec:nud-how-soft}

Now we need the numerators and the gaps. For the field along $z$ the 1s function is coupled only to p functions that point along $z$, and not to s or d. (An s function is as round as 1s, and a d function has the same value at two opposite points of the atom. Between these two points $z$ times 1s changes its sign, so the parts cancel.) Begin with the nearest neighbour, 2p. The area is $\int\psi_{1\mathrm{s}}\,z\,\psi_{2\mathrm{p}}\,\mathrm{d}\tau = 0.7449\,a_0$, and the gap is $\tfrac12 - \tfrac18 = \tfrac38$ hartree. With @eq:nud-second-order and @eq:nud-polarizability this neighbour gives
$$ \frac{\alpha_\mathrm{p}}{4\pi\varepsilon_0} = 2\times\frac{\qty{0.7449}{}^2}{3/8}\,a_0^3 = \qty{2.96}{}\,a_0^3. $$

Now the others. State 3p adds 0.40 and 4p adds 0.13. All the bound p states together give 3.66. Is this the end? No. An electron in a hydrogen atom can also have an energy above zero, and then it is free. These states belong to the complete set as well. They add another 0.84. Together it makes 4.50.

A fifth of the softness of hydrogen comes from states in which the electron is not bound. This sounds strange, and it is a good test of how you think about the sum. Nobody has pulled the electron out. The new cloud is a bit narrower on one side and wider on the other than any mixture of bound states could be, and the free states help to draw it.

You may not like this sum. It has no end, and its last part is an integral over free states. There is a way around it.

::: derivation der:nud-exact-cloud (The new cloud, without a sum) {lean="none: two derivatives and one integral; planned for the Lean phase of the volume"}
We count lengths in bohr and energies in hartree. The field is then a plain number $F$, and $\hat H' = Fz$. The function 1s is $\psi_0 = \mathrm{e}^{-r}/\sqrt\pi$.

*Step 1. One equation for the whole change.* Call the change of the function $\chi = c_1\psi_1 + c_2\psi_2 + \cdots$, with the shares of @eq:nud-shares. Let $\hat H_0 - E_0$ act on it. Each $\psi_j$ gets the factor $E_j - E_0$, and this cancels the gap in the denominator. What stays is $-\sum_j H'_{j0}\,\psi_j$. That is the function $-\hat H'\psi_0$, written as a sum. So
$$ (\hat H_0 - E_0)\,\chi = -Fz\,\psi_0. $$ {#eq:nud-one-equation}
We need a function $\chi$ that does this, and no sum at all.

*Step 2. Try the simplest function that leans.* For $\chi = f\psi_0$ the pull of the proton drops out, and a short computation gives
$$ (\hat H_0 - E_0)\,(f\psi_0) = \left(-\tfrac12\nabla^2f + \frac{\partial f}{\partial r}\right)\psi_0. $$ {#eq:nud-factor}
With $f = z$ the first term is zero and the second is $z/r$. So we get $\frac{z}{r}\psi_0$. We wanted $z\psi_0$. Not yet.

*Step 3. Try once more, with $f = rz$.* Now the first term is $-2z/r$ and the second is $2z$. So we get $\left(2 - \frac{2}{r}\right)z\,\psi_0$. Half of this and the result of step 2 make $z\psi_0$, because the two terms with $1/r$ cancel. So the answer is
$$ \chi = -F\,z\left(1 + \frac{r}{2}\right)\psi_0. $$ {#eq:nud-new-cloud}

*Step 4. The energy.* The second order is the area $\int\psi_0\,Fz\,\chi\,\mathrm{d}\tau$. In a round cloud the average of $z^2$ is a third of the average of $r^2$. For 1s the averages of $r^2$ and $r^3$ are 3 and 7.5. So
$$ E^{(2)} = -F^2\left(\frac{3}{3} + \frac12\cdot\frac{\qty{7.5}{}}{3}\right) = -\frac94F^2. $$ {#eq:nud-nine-quarters}
:::

Compare with $-\tfrac12\alpha_\mathrm{p}\mathcal{E}^2$, and you have the result
$$ \frac{\alpha_\mathrm{p}}{4\pi\varepsilon_0} = \frac92\,a_0^3. $$ {#eq:nud-hydrogen}
No other neutral atom gives you such a plain number. It is exact for the equation of Chapter 5, with a proton that is a point and stays at rest.

::: example ex:nud-hydrogen-in-a-field (Two roads and two walls)
*Is 4.5 $a_0^3$ plausible, if you do not trust the trick?*

*The sum.* 2.96 from 2p, 0.70 from all other bound states and 0.84 from the free ones make 4.50. This is a second road to the same number.

*A wall from below.* Each part of the sum is positive. So the polarizability is larger than the part of 2p, 2.96 $a_0^3$.

*A wall from above.* No gap is smaller than the first one, $\tfrac38$. Put this gap into *all* parts. Then the sum over the squares is the average of $z^2$, which is 1. (The shares of a function add up to its whole, Chapter 3.) So the polarizability is smaller than $2/\tfrac38 = 5.33\,a_0^3$.

*In other units.* $4.5 \times 0.1482 = 0.667$ Å³.
:::

The two walls are worth more than they look. They need the first gap and one average, and nothing else. For an atom that you cannot solve, this is often all you have. Read them the other way round too: the *mean* gap of hydrogen, for a field, is $2/4.5 = 0.444$ hartree or 12.1 eV. That is a bit more than the first gap, and a bit less than the ionization energy. In the data lab this simple thought will order ten atoms.

::: figure fig:nud-pull {fig=q1-09-pull-the-cloud interactive=pull-the-cloud width=1}
Hydrogen in a field of 0.03. Left: the function along $z$, with and without the field. Middle: the dipole, a straight line. Right: the energy, a parabola.
:::

## How small is it? {#sec:nud-how-small}

::: example ex:nud-how-small (Ten million volts per metre)
*A field of $10^7$ V/m acts on a hydrogen atom. By how much does its level fall, and how far does the cloud move?*

*The unit of the field.* The proton makes a field of $5.142\times10^{11}$ V/m at the distance of one bohr. This is our unit. The outer field is $F = 10^7/(5.142\times10^{11}) = 1.94\times10^{-5}$ of it.

*The energy.* $-\tfrac94F^2 = -8.5\times10^{-10}$ hartree. Times 27.2114 eV this is $-2.3\times10^{-8}$ eV.

*The dipole.* $4.5\,F = 8.8\times10^{-5}\,ea_0$. So the middle of the cloud has moved by $8.8\times10^{-5}$ bohr, or 0.0046 pm. That is 4.6 fm, about five times the radius of the proton.
:::

The atom has a size of about 100 pm, and its cloud moves by less than a ten-thousandth of that. The energy is a millionth of what heat gives to an atom in a room. So what makes the paper jump?

Two things that we have left out so far. First the number of atoms. A bit of paper has some $10^{19}$ of them, and all lean to the same side. (Paper also has molecules with ends of their own, and they turn. It is a little damp too, and charges can move in the damp. Both help, and they are different effects.) Second, the field of a balloon is not the same everywhere. It is stronger near the balloon. By @eq:nud-polarizability an atom has less energy where the field is stronger. So a force pulls it to the place of the strong field, and the sign of the field has dropped out in the square. *That* is why the balloon pulls at paper whether it is plus or minus, and why it never pushes a piece that has no charge.

## Soft and hard atoms {#sec:nud-soft-hard}

What makes an atom soft? Look at the sum. The numerators grow when the cloud is wide, because $z$ is large there. The denominators are small when the first empty level is near. Large atoms with a loosely held electron have both.

::: figure fig:nud-softness {fig=q1-09-size-and-softness width=1}
Ten atoms with their polarizability. The edge of each cube is the third root of the volume. Helium is the hardest of them, and potassium is 200 times softer. The values are from the database of the data lab.
:::

@fig:nud-softness shows how far this goes. Helium has 0.21 Å³, and potassium has 43 Å³. Look at the neighbours argon and potassium. One more electron and one more proton, and the softness grows 26 times. The new electron is far outside and weakly held, and it does nearly all of the leaning.

::: figure fig:nud-neighbours {fig=q1-09-why-the-neighbours-attract width=1}
Two atoms without a charge. At one moment the cloud on the left leans, and its field makes the other one lean. The two clouds are found on the same side more often than chance would have it.
:::

An atom also leans in the field of a *neighbour*. Two noble gas atoms have no field on average, but the electrons of each feel where those of the other are. The product of two states, one in each atom, mixes into the lowest state of the pair. That is a second order with two gaps in the denominator, and by @sec:nud-always-down it lowers the energy. So all atoms with a round cloud attract each other when they are far apart. P1 told this story with clouds that lean (@sec:clouds-that-lean). Volume Q7 will compute it. The tiny second order holds liquid argon together.

::: check chk:nud-field
1. A field lowers the energy of an atom by $10^{-9}$ eV. What does a field that is ten times as strong do?
2. In @fig:nud-check-softer there are two model atoms, each with one electron and two levels. Which one is softer, and by what factor?
3. A person says: "The first order is zero, so the atom does not feel the field." Which word is wrong?
4. The field points to the right. To which side does the cloud of the electron lean, and to which side does the dipole point? (A dipole points from minus to plus.)
:::

::: figure fig:nud-check-softer {fig=q1-09-check-softer width=0.95}
For question 2 of the check. Atom A has a gap of 10 eV and a coupling area of 50 pm. Atom B has a gap of 5 eV and a coupling area of 100 pm.
:::

All this rests on a gap. The electron of hydrogen has the first level for itself, with nothing within 10 eV. Now go one level up, and look who lives there.
