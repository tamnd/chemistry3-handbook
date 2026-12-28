---
title: The Price of a Photon
---

The colour decides, says the table of the last section. A colour is a wavelength, and a wavelength is an energy. Chemists count energy in kilojoules for each mole, because bonds have their prices in this unit. *What does a colour cost in kilojoules?*

## From a colour to kilojoules {#sec:mea-colour-to-kilojoules}

One photon has the energy $E_\mathrm{ph} = hc/\lambda$ (@law:lin-photon). It is a tiny number of joules, and nobody has a feeling for it. So take a whole mole of photons, $6.02 \times 10^{23}$ of them, as you do with molecules (@sec:lin-a-mole-of-packets).

::: derivation der:mea-mole-of-photons (The energy of a mole of photons) {lean="none: three constants of the SI multiplied together"}
*One photon.* $E_\mathrm{ph} = hc/\lambda$.

*A mole of them.* Multiply by the Avogadro constant:
$$ N_\mathrm{A} E_\mathrm{ph} = \frac{N_\mathrm{A} h c}{\lambda}. $$

*The number on top.* All three constants are exact numbers of the SI [@codata2022]. Their product is 0.119627 J m/mol. Write it in kilojoules and nanometres:
$$ N_\mathrm{A} E_\mathrm{ph} = \frac{119\,627\ \mathrm{kJ\,nm\,mol^{-1}}}{\lambda}. $$ {#eq:mea-mole-of-photons}
:::

This is the one formula of the chapter that you should know by heart. For a quick guess take 120,000. *Short waves make large packets.* Half the wavelength means twice the energy.

A mole of photons had a name of its own in old books, the *einstein*. We do not use it. A mole of photons is a mole.

::: example ex:mea-blue-mole (One mole of blue)
*Question.* How much energy is in one mole of photons of 450 nm? How much is it in electron volts for each photon, and how much beside the warmth of a room?

*Plan.* Use @eq:mea-mole-of-photons first. Then divide by 96.485 kJ/mol for each electron volt (@eq:lin-factor), and by $RT$ at 25 °C, which is 2.479 kJ/mol.

*Work.* $119\,627/450 = 265.8$ kJ/mol. That is $265.8/96.485 = 2.76$ eV, and $265.8/2.479 = 107$ times $RT$.

*Check.* Visible light goes from about 1.8 to 3.1 eV, and blue is in the upper half. That fits.

*What it means.* Keep the last number, 107. A molecule at room temperature has a few $RT$ of energy to move, turn and shake. One blue photon brings a hundred times $RT$ in one gift.
:::

Do this sum for nine wavelengths, and you have a table that will serve you for the whole volume. In the last column stands how many times $RT$ it is.

| Wavelength, nm | What it is | eV | kJ/mol | times $RT$ |
| ---: | :--- | ---: | ---: | ---: |
| 254 | far ultraviolet | 4.88 | 471.0 | 190 |
| 300 | ultraviolet, edge of sunlight on the ground | 4.13 | 398.8 | 161 |
| 350 | near ultraviolet, goes through a window | 3.54 | 341.8 | 138 |
| 400 | violet | 3.10 | 299.1 | 121 |
| 450 | blue | 2.76 | 265.8 | 107 |
| 500 | blue-green | 2.48 | 239.3 | 97 |
| 600 | orange | 2.07 | 199.4 | 80 |
| 680 | red, the photon of a leaf | 1.82 | 175.9 | 71 |
| 700 | the end of red | 1.77 | 170.9 | 69 |

: What a mole of photons brings, computed from @eq:mea-mole-of-photons. $RT$ is taken at 25 °C.

From violet to the end of red the energy does not even halve. All that the eye can see lies between 160 and 320 kJ/mol. This is the same range as many chemical bonds, and that is no small thing. If visible photons were ten times smaller, a leaf could do nothing with them.

## What does a bond cost? {#sec:mea-what-a-bond-costs}

Put the two price lists side by side. The table in P1 has the mean energies of bonds in molecules of a gas (@sec:bon-mean-energies). Divide 119,627 by such an energy, and you get the *longest* wavelength whose photon could pay for this bond.

::: figure fig:mea-price-list {fig=p9-01-price-list-of-bonds width=1}
Six bonds and the light that could pay for them. A bar gives the energy of the bond. The number at its end is the longest wavelength whose photon has as much. Cl-Cl from [@cox1989], the others are mean values from [@wagman1968].
:::

The bond between two chlorine atoms costs 243 kJ/mol, and all light up to 493 nm could pay for it. That is blue and violet. A C-C bond costs about 331 kJ/mol and needs light below 362 nm, just outside what we see. For O-H one needs 258 nm, and light of this kind does not come through the air to the ground (@sec:sun-air).

So sunlight on the ground could pay for some bonds and not for others. This looks like a finished theory. *Any photon that is large enough breaks the bond.* Is it so?

::: figure fig:mea-colour-slide {fig=p9-01-colour-to-kilojoules width=1 interactive=colour-to-kilojoules}
Wavelength below, energy of a mole of photons at the side. The marks at the side are three bonds. Follow the curve to the right: the packet gets smaller, and one bond after the other becomes too dear. Computed from @eq:mea-mole-of-photons.
:::

## Paying is not enough {#sec:mea-paying-is-not-enough}

It is not so. Go back to the first row of Leary's table (@xp:mea-one-colour-at-a-time). Light of 330 nm has the largest packets of all in the list, 363 kJ/mol, and he saw nothing happen. Or take a clear plastic. A chain of pure polyethene has only C-C and C-H bonds. Light of 340 nm has 352 kJ/mol, more than a C-C bond costs. It goes through the chain and does nothing at all, because such a chain takes only light below about 250 nm (@sec:lif-sun).

::: figure fig:mea-paying {fig=p9-01-paying-is-not-enough width=1}
Two kinds of light that nobody takes. Above, light of 340 nm meets a pure chain of carbon. Its packets are large enough for a C-C bond, and still nothing is paid. Below, green light goes through water. Its packets would also be too small for an O-H bond.
:::

A photon is like a banknote that is given whole or not at all. It cannot be broken into change on the way, and three small notes do not add up to a large one. But it must also be *accepted*. Each kind of molecule accepts only certain colours. Why this is so is the subject of P5. Here we need only the fact. A price list without a list of what is accepted tells you nothing.

There is even a third step. Suppose that the molecule takes the photon, and the packet is large enough. Now the energy sits in the electrons, and a bond need not be the place where it goes. The molecule can give it away as light or as warmth before anything breaks. How often that happens is the great question of this volume. *Of a hundred photons, how many did it?*

So three questions stand in a row, and a bond breaks only after three times yes:

1. Is the packet large enough?
2. Does the molecule take it?
3. Does the energy go into the bond, before it goes elsewhere?

How does a plastic chair ever get old in the Sun, then? A real plastic is not a pure chain. Traces from the factory and places where oxygen has already been hold groups that do accept sunlight (@sec:lif-sun). The damage begins at the guests, and from there it goes to the host.

## A window is a filter {#sec:mea-a-window-is-a-filter}

Our newspaper lay behind glass. Glass also accepts some colours and not others. A pane of window glass lets about 90 percent of the light above 350 nm through. Below 300 nm it stops more than 90 percent [@wikipediaultraviolet2026].

::: figure fig:mea-glass {fig=p9-01-glass-lets-through width=1}
Sunlight on the ground, in grey, and the part behind a window, in blue. The sunlight is a standard spectrum [@pvlibspectrum2026]. The step of the glass is a sketch that we drew through the two numbers of the text. It is not measured.
:::

The largest packets of sunlight stay outside. Still, the light of 360 to 385 nm that made the paper yellow comes in without trouble. *That is why a page behind a closed window can turn yellow.* It does not follow that a window protects a person, and it does not follow that it does not. This book gives no advice on that.

::: check chk:mea-which-colour-pays
1. A lamp makes light of 600 nm. Another one makes light of 300 nm. How do the energies of their photons compare?
2. In @fig:mea-check-colour, which of the four lamps could pay for the bond, by size?
3. Does the bond break in the light of these lamps? What else must you know?
4. Somebody says: "Red light of 700 nm has 171 kJ/mol. Two such photons are 342 kJ/mol, so red light breaks a C-C bond." What is wrong here?
5. Do in your head: about how many kJ/mol have photons of 480 nm?

::: figure fig:mea-check-colour {fig=p9-01-check-which-colour-pays width=1}
A bond of 280 kJ/mol and four lamps, all invented.
:::
:::

A blue photon brings 107 times $RT$. *Could a molecule not simply wait until it has as much from its neighbours?*
