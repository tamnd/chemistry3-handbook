---
title: Problems
---

Take $k_\mathrm{B} = 8.617 \times 10^{-5}$ eV/K and $\lambda = 1240/E$, with the wavelength in nanometres and the energy in eV. Solids without a name are made up for this page. Compounds of cadmium, arsenic and nickel stand here as numbers, and none of them is a thing to buy or to touch.

## First steps

::: exercise exr:mse-three-fillings {level=1 kind=context views=true}
Three crystals have $N$ atoms each.

- *a*: one orbital and one electron for each atom.
- *b*: four orbitals in a lower and four in an upper band for each two atoms, eight electrons for each two atoms, a gap of 5 eV.
- *c*: as b, with a gap of 0.7 eV.

1. Draw the bands of the three as ladders side by side, on one scale of energy, and make the filled rungs dark.
2. Which one is a metal, which one a semiconductor, which one an insulator?
3. Say for each one what happens to its conductivity from 20 to 30 °C.
4. Draw what an eye would see for each solid, if you may choose only from "clear", "grey with a shine" and "red".
:::

::: exercise exr:mse-edge-of-gaas {level=1 kind=computation}
Gallium arsenide has a gap of 1.42 eV [@strehlow1973]. (Compounds of arsenic are known to cause cancer [@ntparsenic2021].)

1. At which wavelength is its edge?
2. Does visible light pass? What does the crystal look like?
3. A remote control sends light of 940 nm. Does this light go through?
4. A photon of green light with 2.3 eV is taken in. How much more energy does it bring than the gap needs?
:::

::: exercise exr:mse-colour-from-gap {level=1 kind=data}
| Solid | Gap / eV |
| --- | ---: |
| BP | 2.0 |
| ZnO | 3.35 |
| SnS₂ | 2.2 |
| InP | 1.34 |
| Cu₂O | 2.02 |

The gaps are from one table [@strehlow1973].

1. Compute the five edges.
2. Sort the five into "white or colourless", "yellow to orange", "red" and "dark grey".
3. The table calls SnS₂ yellow. How well does your rule do?
4. Which of the five could you use as a filter that lets red light pass and stops blue light?
:::

::: exercise exr:mse-twenty-degrees {level=1 kind=computation}
1. By which factor does the number of carriers grow in pure silicon (1.12 eV) from 300 to 320 K?
2. And in pure germanium (0.665 eV)?
3. Is the factor for 20 degrees twice the factor for 10 degrees, or its square? Why?
4. The free path falls as $1/T$. By which factor does it fall in the same stretch?
:::

## Two ideas at once

::: exercise exr:mse-gap-from-two-resistances {level=2 kind=computation}
A bead of a pure semiconductor has a resistance of 10.0 kΩ at 20 °C and of 2.00 kΩ at 60 °C.

1. By which factor did the conductivity grow?
2. Compute the gap. Watch the 2.
3. What do you get if you forget the 2, and how would you notice it?
4. The bead is a thermometer. What is its resistance at 40 °C?
:::

::: exercise exr:mse-how-many-foreign {level=2 kind=computation}
A crystal of silicon should have $10^{15}$ electrons in each cubic centimetre at 300 K, all from phosphorus. The cell is a cube with an edge of 543.1 pm and eight atoms [@wikipedialatticeconstant2026].

1. How many silicon atoms come on one phosphorus atom?
2. How many cells is that, and how long is the edge of a cube with so many cells?
3. How many electron holes are left in a cubic centimetre? Use $n_\mathrm{i} = 10^{10}$ for the pure crystal.
4. By accident, $4 \times 10^{14}$ boron atoms for each cubic centimetre are in the crystal too. How many electrons are free now?
:::

::: exercise exr:mse-window {level=2 kind=context}
Molten quartz sand that has cooled to a glass has a gap of about 8.0 eV [@strehlow1973].

1. Where is its edge? Why is the glass clear *and* colourless?
2. Window glass often looks green when you look into the edge of the pane. Can this be the gap? What else could it be, and why do you see it only at the edge?
3. Ground glass is a white powder, and so is ground salt. Explain why a clear solid becomes white when it is ground.
4. A friend says: "Glass is clear because light fits between its atoms." Give one fact that this sentence cannot explain.
:::

::: exercise exr:mse-line-with-a-bend {level=2 kind=data}
::: figure fig:mse-problem-line {fig=m2-08-problem-unknown-line width=1}
The electrons in the conduction band of a made-up crystal against $1000/T$. One step up is a factor of ten.
:::

1. On which side of @fig:mse-problem-line is it hot?
2. The line has two parts. Which one belongs to the crystal's own pairs, and which one to foreign atoms?
3. Read two places of the steep part, and compute the gap.
4. How many foreign atoms has the crystal in each cubic centimetre?
5. At about which temperature do the two parts meet?
:::

::: exercise exr:mse-grey-tin {level=2 kind=derivation views=true}
Tin has two forms (@sec:sil-two-tins). In white tin each atom has four neighbours at 302 pm and two at 318 pm. Grey tin has the net of diamond with bonds of 281 pm and a gap of about 0.08 eV [@strehlow1973].

1. Draw the bands of the two forms side by side. Which one has a gap, and why has the other one none?
2. Extend the row diamond, silicon, germanium with grey tin. What does the length of the bond do to the gap?
3. Compute $\mathrm{e}^{-E_\mathrm{g}/2k_\mathrm{B}T}$ for grey tin at 280 K, and for silicon at the same temperature.
4. Does grey tin have many or few pairs compared with silicon? Is it closer to a metal or to silicon?
5. Draw a piece of each form as the eye sees it, and one atom with its neighbours for each.
:::

::: exercise exr:mse-no-electrons-that-move {level=2 kind=context}
You read: "An insulator has no electrons that can move. They are all tied to their bonds."

1. How many outer electrons does a cubic centimetre of diamond have? It holds $1.76 \times 10^{23}$ atoms.
2. In the picture of bands, is one electron of the full band at one place?
3. So why is there no current?
4. Write a better sentence, not longer than the first two together.
:::

## A long evening

::: exercise exr:mse-when-own-pairs-win {level=3 kind=estimation}
A crystal of silicon has $10^{16}$ phosphorus atoms in each cubic centimetre. At 300 K its own pairs are $10^{10}$ in the same volume.

1. Guess the temperature at which the crystal would make $10^{16}$ pairs of its own. Write the guess down.
2. Compute it with the exponential of @eq:mse-carriers.
3. The number of free seats near the edges also grows, as $T^{3/2}$. Show that this lowers the answer to about 710 K.
4. Many devices of silicon work with foreign atoms in different places of one crystal. Why do they stop working far below your temperature?
5. Do the same for germanium with the bare exponential, with $2 \times 10^{13}$ pairs at 300 K. Which crystal would you take for a device that gets hot?
:::

::: exercise exr:mse-two-edges {level=3 kind=data}
::: figure fig:mse-problem-edges {fig=m2-08-problem-two-edges width=1}
The light that passes through two thin layers, a and b. Both hold cadmium, sulfur and selenium in the same amounts. Drawn with straight steps.
:::

The gap of the sulfide is 2.42 eV and the gap of the selenide is 1.72 eV [@strehlow1973].

1. Which layer is made of one kind of crystal, and which one of two kinds of grains?
2. Read the edges in @fig:mse-problem-edges and turn them into gaps.
3. Take a straight line between the two ends. Which share of selenium does the mixed crystal have?
4. In layer b the middle step stands at one half. What does this tell you about the grains?
5. Why does an electron in the mixed crystal not "see" sulfur at one place and selenium at the next, and so make two edges after all?
:::

::: exercise exr:mse-two-from-balance {level=3 kind=derivation}
At a given temperature $np = n_\mathrm{i}^2$ in *every* piece of one solid, clean or not. Let the crystal hold $N$ donors in each cubic centimetre, and let all of them have given their electron.

1. The crystal is neutral. Write the equation for the charges: electrons on one side, electron holes and donors on the other.
2. Solve for $n$, and show that the pure crystal comes out for $N = 0$.
3. Show that $n \approx N$ and $p \approx n_\mathrm{i}^2/N$ when $N$ is large.
4. Which crystal has the smallest number of carriers $n + p$ at all? Prove your answer.
5. In a pure crystal the 2 stands in the exponent. In a crystal with many donors, how does $p$ depend on the temperature? Is the 2 still there?
:::

::: exercise exr:mse-is-nickel-oxide {level=3 kind=context}
Is nickel oxide a semiconductor? Here is what you may use.

- The gap from light is 3.7 eV. In the same table another number stands beside it, 0.92 eV, from the change of the conductivity with the temperature [@strehlow1973].
- With one oxygen for each nickel the solid is green. With a little too much oxygen it is black [@wikipedianickeloxide2026].
- The simple count of electrons calls it a metal.

1. Write three sentences for "yes".
2. Write three sentences for "no".
3. How can heat give 0.92 eV and light 3.7 eV for the same solid?
4. Which definition of a semiconductor did you use? Would it also take in zinc blende?
:::

::: exercise exr:mse-blue-diamond {level=3 kind=estimation}
The Hope Diamond is deep blue and has 45.52 carat, which is 9.104 g [@wikipediahopediamond2026]. About one in a thousand natural diamonds is of its type, and boron makes the colour. One boron atom for a million carbon atoms is enough [@wikipediadiamondtype2026].

1. Why can the blue not come from the gap of diamond?
2. How many carbon atoms are in the stone?
3. Let one atom in a million be boron. What is the mass of all the boron, in micrograms? Compare it with a grain of salt of about 60 µg.
4. Is boron a donor or an acceptor here? What is left in the valence band?
5. The electrons of the full band can now take in light with little energy. Which end of the visible light is hit first, and why does the stone look blue?
6. Would you expect this stone to conduct?
:::
