---
title: Room without a push
---

Here is the answer to the guess that you wrote down at the start. Two electrons without charge share a flat box, one in state 1 and one in state 2. If the spins are equal, they are 0.38 of the length of the box apart on the average. If the spins cancel, it is 0.16. Nothing pushes them. They have no charge at all in this calculation. Where does the difference come from?

## Hold one electron {#sec:spi-hold-one}

Take the minus function of @eq:spi-two-kinds and hold electron 1 at one place, at a quarter of the box. What is left is a function of $x_2$ and of nothing else. It tells where the *other* electron is found when the first one was found here (@fig:spi-sign-makes-a-hole).

::: figure fig:spi-sign-makes-a-hole {fig=q1-06-sign-makes-a-hole width=1}
Where is the second electron, when the first one was found at $0.25L$? Full line: the minus kind. Broken line: the plus kind. Dotted: a product with names. No charge is in this calculation. Computed.
:::

With the minus sign there is a hole around the first electron. The chance is zero at its place and small nearby, and the second electron is mostly in the far half. With the plus sign it is the other way round, and the second electron is found close to the first one more often than by chance. The product with names has neither. In it the second electron does not care where the first one was found.

Move the first electron in @fig:spi-hold-one-electron, and the hole moves with it. It is not a place in the box. It belongs to the pair.

::: figure fig:spi-hold-one-electron {fig=q1-06-hold-one-electron width=1 interactive=hold-one-electron}
You move the first electron, and the curve of the second one follows. The minus kind is always zero where the first electron is. The printed page shows three positions.
:::

::: example ex:spi-two-in-a-box (Nearer than a tenth of the box)
How often are the two electrons nearer to each other than $L/10$? On the plane this is a narrow band along the diagonal, and the chance is the sum of $\Psi^2$ over the band. A program with 2000 steps in each direction gives (@fig:spi-near-pairs)

- 0.200 for the product with names,
- 0.384 for the plus kind,
- 0.016 for the minus kind.

You can check this without a computer. In $\Psi_\pm^2$ the two products appear with half their weight each, and then comes a mixed term with the sign $\pm$. In the mean of the two kinds the mixed term falls out. So the mean must be the number of the product: $(0.384 + 0.016)/2 = 0.200$.
:::

::: figure fig:spi-near-pairs {fig=q1-06-near-pairs width=0.9}
The chance that two electrons without charge are nearer than a tenth of the box, for the states 1 and 2. Computed.
:::

::: example ex:spi-average-distance (How far apart on the average)
The same program gives the average distance: $0.270L$ for the product, $0.157L$ for the plus kind and $0.383L$ for the minus kind. Again the first number is the mean of the other two. In a box of 1 nm the sign, and nothing else, makes a difference of 0.23 nm, more than the length of a bond between two carbon atoms.
:::

The word *force* does not fit here. In the equation there is no term that pushes, and a single electron in the box behaves as always. The function of the pair is zero on the diagonal, and that is all. Many books speak of a "Pauli repulsion". The word is useful, and you will meet it, but read it as a name for the hole.

## The spin has its own function {#sec:spi-spin-functions}

So far we wrote functions of the places. The law of @sec:spi-which-sign speaks of places and spins together. For two electrons the function can be written as a part for the places times a part for the spins. The whole must be of the minus kind. So one of the parts has the plus sign and the other one has the minus sign.

Which functions can two spins form? Write the arrow of electron 1 first and that of electron 2 second. There are four combinations: ↑↑, ↓↓, ↑↓ and ↓↑. The first two do not change when you exchange the electrons. The last two change into each other, so they have names in them. Take their sum and their difference, as before (@fig:spi-four-spin-functions).

::: definition def:spi-singlet-triplet (Singlet and triplet)
Two spins form three functions of the plus kind and one of the minus kind:
$$ \uparrow\uparrow, \qquad \downarrow\downarrow, \qquad \tfrac{1}{\sqrt2}(\uparrow\downarrow + \downarrow\uparrow) \qquad\text{and}\qquad \tfrac{1}{\sqrt2}(\uparrow\downarrow - \downarrow\uparrow) . $$ {#eq:spi-spin-functions}
The three are the **triplet**. The one is the **singlet**. In a triplet the function of the places is of the minus kind, and in a singlet it is of the plus kind.
:::

::: figure fig:spi-four-spin-functions {fig=q1-06-four-spin-functions width=1}
The four spin functions of two electrons, and the function of the places that goes with each. Minus times plus or plus times minus: the whole always has the minus sign.
:::

The third function looks as if its spins were opposite. Ask along $z$, and you do find one up and one down. But ask along $x$, and you find both spins equal, each time. So all three are the same thing seen from three sides, two spins that go together and make one larger magnet. In the singlet the two cancel along *every* direction.

A pair in one orbital is always a singlet. The function of the places is then $\psi(x_1)\psi(x_2)$, which has the plus sign, so the spins must bring the minus. This is what the two opposite arrows in a box have meant all the time.

## Switch the charge on {#sec:spi-charge-on}

Now helium. Its lowest state has both electrons in 1s, a singlet. Lift one electron to 2s, and the two are in different orbitals. Then both kinds are possible, and there are two levels. Both are measured. The singlet lies 20.616 eV above the lowest state and the triplet lies 19.820 eV above it, 0.796 eV lower [@kramida2024]. The spins are tiny magnets, but their pull on each other is more than ten thousand times too weak for such a gap. What does it?

The sign puts the electrons into different places, and the push between their *charges* depends on the places. Compute the average push for both kinds.

::: derivation der:spi-exchange (The price of the push for both signs) {lean="none: an integral of a square that is written out"}
**What we want.** Two electrons are in the orbitals $\psi_a$ and $\psi_b$. The push gives them the potential energy $V_{12} = e^2/4\pi\varepsilon_0 r_{12}$. How large is its average for the two kinds?

**Step 1.** Write out the square of @eq:spi-two-kinds:
$$ \Psi_\pm^2 = \tfrac12\bigl[\psi_a(1)^2\psi_b(2)^2 + \psi_b(1)^2\psi_a(2)^2\bigr] \pm \psi_a(1)\psi_b(1)\,\psi_a(2)\psi_b(2) . $$

**Step 2.** Multiply by $V_{12}$ and sum over all places of both electrons. The first two terms give the same number, because only the names are exchanged. Call it
$$ J_{ab} = \iint \psi_a(1)^2\; V_{12}\; \psi_b(2)^2\;\mathrm{d}\tau_1\,\mathrm{d}\tau_2 . $$ {#eq:spi-coulomb}
It is the push between two clouds with the shapes $\psi_a^2$ and $\psi_b^2$, as you would compute it for any two clouds of charge.

**Step 3.** The mixed term gives
$$ K_{ab} = \iint \psi_a(1)\psi_b(1)\; V_{12}\; \psi_a(2)\psi_b(2)\;\mathrm{d}\tau_1\,\mathrm{d}\tau_2 . $$ {#eq:spi-exchange-integral}

**Result.** To the first order, with orbitals that do not change,
$$ E_\pm = E_0 + J_{ab} \pm K_{ab} . $$ {#eq:spi-j-and-k}
The gap between singlet and triplet is $2K_{ab}$.

**Check.** $K_{ab}$ is the energy of a cloud with the density $\psi_a\psi_b$ that pushes itself, so it is positive, and the triplet lies lower. If the two orbitals do not overlap, $K_{ab}$ is zero, and the sign no longer matters. That is the remark about the Moon.
:::

The number $J_{ab}$ is called the Coulomb integral. The number $K_{ab}$ is the **exchange energy** of the two electrons. Do not think of a force of its own that comes with it. All of it is the ordinary push of charges. The sign has only changed how often the charges are near each other.

::: example ex:spi-helium-pair (Helium with one electron lifted)
With the plain functions 1s and 2s of a nucleus with $Z = 2$ the two numbers are $J$ = 11.42 eV and $K$ = 1.19 eV. We take them as given here; Chapter 8 computes them. Without any push the two electrons have $-4 \times 13.61 - 13.61 = -68.03$ eV. So

- triplet: $-68.03 + 11.42 - 1.19 = -57.80$ eV,
- singlet: $-68.03 + 11.42 + 1.19 = -55.42$ eV.

Measured are $-59.19$ and $-58.39$ eV (@fig:spi-singlet-below-triplet). The energies are right to 5 %. The order is right as well. The gap is not: we get 2.4 eV, and measured are 0.80 eV.
:::

::: figure fig:spi-singlet-below-triplet {fig=q1-06-singlet-below-triplet width=1}
Helium with one electron in 1s and one in 2s. From left to right: no push, the push between two clouds, and the split by the sign. On the right the measured levels [@kramida2024]. The energy zero is a nucleus with both electrons far away.
:::

## The step that is easy to get wrong {#sec:spi-who-lowers}

Why is our gap three times too large? We kept the orbitals fixed. Real electrons change their clouds until the energy is as low as it can be, and the two kinds do this differently.

Now you would tell the story like this: "The triplet lies lower because its electrons are farther apart and push each other less." It is in many books, and with fixed orbitals it is true. For real helium it is false. We computed both states with 50 functions that contain the distance of the two electrons. The energies agree with the measured ones to 0.01 eV. @fig:spi-who-lowers-the-triplet has the three parts.

| Average, eV | Motion | Pull of the nucleus | Push | Sum |
| --- | ---: | ---: | ---: | ---: |
| Triplet | 59.19 | −125.68 | 7.30 | −59.19 |
| Singlet | 58.39 | −123.58 | 6.79 | −58.39 |
| Triplet minus singlet | 0.80 | −2.10 | 0.50 | −0.80 |

The last row was computed before the others were rounded.

Now read the third column. The push is *larger* in the triplet. What lowers the triplet is the pull of the nucleus.

::: figure fig:spi-who-lowers-the-triplet {fig=q1-06-who-lowers-the-triplet width=0.95}
Triplet minus singlet for helium 1s2s, part by part. A bar to the left makes the triplet lower. Our own calculation, no table was copied.
:::

Go through it in steps.

1. The sign makes a hole around each electron, in the triplet only.
2. Because of the hole the electrons come close to each other less often. If the clouds were kept as they are, this would save push.
3. The hole lets the outer electron of the triplet come closer to the nucleus without meeting the inner one. It takes this chance and gets more pull.
4. Closer to the nucleus the whole atom is smaller. The two electrons are now 235 pm apart on the average, and in the singlet 279 pm. So in the end the push is a little larger, and the pull has won.

The hole is still there, and it is still the reason. Only the last step of the story runs through the nucleus. For atoms and small molecules this has been known since good calculations became possible in the 1970s [@wikipediahund2026]. You may keep the short version for a quick guess of the order. When somebody asks you *why*, take the long one.

::: remark
**Did we not say that equal spins keep farther apart?** We said it for two electrons without charge and with fixed functions, and there it is exact. In helium the clouds of the triplet and of the singlet are not the same clouds any more. The hole of the triplet at short distance stays, with charge or without. The *average* distance also depends on the size of the atom.
:::

::: check chk:spi-hole
1. The first electron is found at $0.7L$, and both spins are equal. Which curve in @fig:spi-check-hole belongs to the second electron?
2. Two electrons are in the same orbital. Can they be a triplet?
3. For two orbitals $J$ = 8.0 eV and $K$ = 0.5 eV. How large is the gap, and which state is lower?
4. Two electrons are in two orbitals that are far from each other. How large is $K$? Does it matter then if the spins are equal?
:::

::: figure fig:spi-check-hole {fig=q1-06-check-hole width=0.95}
For question 1. Three curves for the second electron. The first one was found at the line.
:::
