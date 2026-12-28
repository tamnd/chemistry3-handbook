---
title: Always a Little Redder
---

In 1852 George Stokes stood in Cambridge with a test tube, a black paper with a small hole, and a collection of coloured glasses. The tube held quinine in water. Daylight fell through the hole, and behind it a thin blue arc shone in the liquid. Where did the blue come from?

## Two places for one glass {#sec:glo-two-places}

The simple answer would be: from the daylight. There is blue in daylight, and perhaps the liquid throws it to the side, as the air of the sky does.

Stokes took a pale glass with the colour of smoke. He held it before his eye, and he could still see much of the arc. Then he held the same glass before the hole. The arc was gone.

Think about this for a moment. It is one glass. If the light going in were the same sort of light as the light coming out, the glass would weaken it alike in both places. It does not. So something goes in that this glass stops, and something else comes out that the glass lets pass. A second glass, of a brown-red colour, did the opposite: it let the arc be made, and before the eye it stopped it [@stokes1852, page 467].

::: figure fig:glo-stokes {fig=p9-03-stokes-in-1852 width=1}
The experiment with the glasses, drawn after the words of the paper. The smoke-coloured glass before the hole (left) and before the eye (right). It is the same glass, so what goes in is not what comes out. Stokes let the invisible part of sunlight into the tube; nobody needs to do this again at home.
:::

In the same paper he looked at a great many other things: glasses, plants, papers, solutions. He wrote about "one law [...] which appears to be universal, namely, that when the refrangibility of light is changed by dispersion it is always lowered" [@stokes1852, page 499]. "Refrangibility" is how strongly a prism bends the light. Violet is bent most and red least. In our words: *what comes out is redder than what went in.* He had "not met with a single exception".

You have met this rule before (@sec:glw-ladder). Now we want to know how much redder, and why.

## Up, a rest, down, a rest {#sec:glo-two-coolings}

::: figure fig:glo-three-views {fig=p9-03-three-views-green-protein width=1}
Three views of a green glow. What you see: a liquid that shines green. What is there: a barrel of protein, and in its middle a small dye [@wikipediagfp2026]. What we write: two curves, one for the light that goes in and one for the light that comes out. The curves are measured [@fpbasespectra2026].
:::

Look at one dye molecule in the middle of its barrel. It sits on the lowest rung of the ground state, S₀. A photon comes, and the cloud of electrons jumps. The nuclei have had no time. They still stand where the *old* cloud held them, and for the new cloud these are the wrong places. So the molecule arrives above the floor of the new valley, and it begins to shake.

It has neighbours, and it gives them the shaking within picoseconds. This is the *first cooling*. Now it rests on the lowest rung of S₁, the first excited state, and here it stays for a few nanoseconds, a thousand times as long as the cooling took.

Then it glows. The cloud falls back, and once more it is too quick for the nuclei. They stand where the *new* cloud held them. For the old cloud these are the wrong places again. So the molecule arrives above the floor of the lower valley too, and shakes, and cools. This is the *second cooling*.

::: figure fig:glo-up-down {fig=p9-03-up-high-down-low width=1 interactive=up-high-down-low}
Up, cooling, down, cooling. The arrow of the light up starts at the floor and ends high. The arrow down starts at the floor and ends high as well. So the arrow down is shorter by both coolings. The valleys are a model with equal springs. In the reader you go through the four steps one by one.
:::

Compare the two straight arrows in @fig:glo-up-down. The way up is as long as the distance of the two floors *plus* the first cooling. The way down is as long as the same distance *minus* the second cooling. The photon that comes out is smaller by both.

::: definition def:glo-stokes-shift (Stokes shift) {lean="none: a definition, with nothing to prove"}
The **Stokes shift** is the distance between the top of the absorption and the top of the glow, for the bands that belong to the same two states. We give it in wavenumbers:
$$ \Delta\tilde\nu_\mathrm{St} = \frac{1}{\lambda_\mathrm{in}} - \frac{1}{\lambda_\mathrm{out}} . $$ {#eq:glo-stokes-shift}
:::

Is there never an exception? For the tops of the bands, hardly. For a *single* photon there is one. A warm molecule can be shaking already when the light comes. Then a photon that is a little too small can lift it, and a larger one may come out. The difference was borrowed from the warmth of the liquid. This happens at the red edge of an absorption, and a few hundred wavenumbers are all that a molecule can borrow at room temperature. Stokes's rule is a rule about bands, and it holds because warm loans are small and coolings are large.

## Nanometres mislead {#sec:glo-nanometres}

::: example ex:glo-shifts (Four shifts)
*The question.* The tables give these wavelengths for the light that goes in best and the light that comes out most. Which substance has the largest Stokes shift, and which the smallest?

| Substance | In, nm | Out, nm | Difference, nm | Shift, cm⁻¹ |
| :--- | ---: | ---: | ---: | ---: |
| mVenus, a yellow protein | 515 | 527 | 12 | 442 |
| EGFP, a green protein | 488 | 507 | 19 | 768 |
| mTurquoise2, a blue protein | 434 | 474 | 40 | 1,944 |
| quinine in dilute acid | 347.5 | 450 | 102.5 | 6,555 |

: The values of the proteins are from FPbase [@fpbasemvenus2026; @fpbaseegfp2026; @fpbasemturquoise2026], those of quinine from a report on a standard [@velapoldi1980]. The last column is ours.

*Work.* For EGFP: $10^7/488 = 20{,}492$ and $10^7/507 = 19{,}724$. The difference is 768 cm⁻¹.

*Look back.* In nanometres the shift of quinine is 5 times that of EGFP. In wavenumbers it is 8.5 times. Which number is right? The one in wavenumbers, for it is the one that counts energy.
:::

A nanometre is not worth the same everywhere. In the ultraviolet 30 nm are a large step in energy, and in the red they are a small one. @fig:glo-two-units shows one shift of 1,500 cm⁻¹ at four places of the spectrum. In nanometres it grows from 14 to 82.

::: figure fig:glo-two-units {fig=p9-03-shift-in-two-units width=1}
The same shift of 1,500 cm⁻¹ at four places. The left scale shows it in wavenumbers, where all four bars are equal. The right scale shows it in nanometres.
:::

So when two dyes are compared, compare wavenumbers. When you choose a filter for an instrument, take nanometres, for this is what is printed on filters.

::: figure fig:glo-check-shift {fig=p9-03-check-shift width=1}
For @chk:glo-shift. Two invented dyes. For each of them the way in is on the left and the way out on the right.
:::

::: check chk:glo-shift
1. Read the two shifts in @fig:glo-check-shift in nanometres, and then compute them in wavenumbers. Which dye has the larger shift?
2. A page says: "The dye has a Stokes shift of 25 nm." What must you know before you can say how much energy this is?
3. A dye takes light at 600 nm, and its glow has its top at 580 nm. What would you say to the person who shows you this?
:::

## The account of one photon {#sec:glo-account}

Where is the energy that does not come out? It is in the shaking of the neighbours. We call this *warmth*.

::: example ex:glo-heat-in-the-dye (What the four keep)
*The question.* A photon goes in at the first wavelength of the table, and a photon comes out at the second. Which share of the energy stays behind as heat?

*Think.* The energy of a photon is $hc/\lambda$. So the share that comes out is $\lambda_\mathrm{in}/\lambda_\mathrm{out}$, and what stays is the rest.

*Work.* For EGFP: $1 - 488/507 = 0.037$. For a mole of photons 245.1 kJ go in and 236.0 kJ come out, so 9.2 kJ stay. In the same way:

| Substance | In, kJ/mol | Out, kJ/mol | Heat, kJ/mol | Share |
| :--- | ---: | ---: | ---: | ---: |
| mVenus | 232.3 | 227.0 | 5.3 | 0.02 |
| EGFP | 245.1 | 236.0 | 9.2 | 0.04 |
| mTurquoise2 | 275.6 | 252.4 | 23.3 | 0.08 |
| quinine | 344.3 | 265.8 | 78.4 | 0.23 |

: Where the energy of a photon goes, for a molecule that glows.

*Look back.* This is the price that even a perfect glow pays. A molecule that does *not* glow pays everything: its whole photon becomes heat. EGFP has the quantum yield 0.60 [@fpbaseegfp2026], so of 100 photons 60 come out, each with 96 percent of its energy, and 40 do not come out at all. The light carries $0.60 \times 0.963 = 0.58$ of the energy away.
:::

No energy is lost anywhere in this account, and none is made. A thing that glows is no source of energy. It is a changer of money that keeps a fee, and the fee is paid in heat.
