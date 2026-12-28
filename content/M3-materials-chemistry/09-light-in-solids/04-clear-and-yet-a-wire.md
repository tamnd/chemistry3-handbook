---
title: Clear, and yet a wire
---

Touch the screen of a phone, and it knows where your finger is. There are wires over the picture, and you do not see them. A solar cell needs the same trick, and so does every flat lamp. The job reads: *let the light through, and carry a current.* Which solid can do that?

## Two wishes that fight {#sec:lum-two-wishes}

Ask for one wish at a time, and the answer is easy.

*Clear* means that no visible photon finds a step. The gap must be wider than 3.1 eV. Glass does it, and glass is an insulator. Warmth lifts no electron over such a gap.

*Conducts* means that there are free electrons with free seats close above them. Copper and silver do it, and they are mirrors. A film of silver lets two thirds of green light pass only when it is as thin as 10 nm. This is about forty layers of atoms.

::: figure fig:lum-wishes {fig=m3-09-two-wishes-that-fight width=1}
Three ways to fill the bands. The insulator is clear and does not conduct. The metal conducts and is a mirror. The third has the gap of the first and some free electrons in its upper band.
:::

The way out stands on the right side of @fig:lum-wishes. Take a solid with a wide gap, and put a *few* electrons into its empty band from outside. This is the trick of @sec:mse-levels-in-gap: a foreign atom with one electron too many. Tin in indium oxide does it. An indium ion brings three electrons into the bonds and a tin ion four. The fourth is free. Antimony in tin oxide and aluminium in zinc oxide work the same way.

::: definition def:lum-clear-conductor (Transparent conductor) {concept=transparent-conductor lean="none: a definition of a kind of solid, with nothing to prove"}
A **transparent conductor** is a solid with a gap wider than 3.1 eV and with so many free electrons in its upper band that it carries a current like a poor metal. It is used as a film, thinner than a wavelength.
:::

"A few" is a large number here. A film of indium oxide with tin had $1.2 \times 10^{27}$ free electrons in a cubic metre [@korneluk2023]. One phosphorus atom among five million atoms of silicon brings $10^{22}$, a hundred thousand times less (@sec:mse-levels-in-gap). Copper has $8.5 \times 10^{28}$, seventy times more [@wikipediachargecarrierdensity2026]. The clear conductor stands between the two, much closer to the metal.

## Where the mirror begins {#sec:lum-mirror-edge}

But free electrons make a mirror, as in every metal. Why not here?

Because they have inertia. The field of the light pushes the free electrons to and fro. When the light swings slowly, they follow it. They move so that the field in the solid is cancelled, and the light is thrown back. When the light swings too fast, they cannot follow. They hardly move, and the light goes through. The border between the two depends on how many electrons there are to share the work. With many electrons the border lies at a high frequency, so at a short wavelength.

For a solid with $n_\mathrm{e}$ free electrons in each cubic metre the border lies near

$$\lambda_\mathrm{m} = 2\pi c\,\sqrt{\frac{\varepsilon_0\,\varepsilon_\infty\,m^*}{n_\mathrm{e}\,e^2}}$$ {#eq:lum-mirror-edge}

Light with a *shorter* wavelength passes, and light with a *longer* one is thrown back. Here $\varepsilon_0$ is the electric constant. The number $\varepsilon_\infty$ says how the bound electrons lean, and it is close to $n^2$. The mass $m^*$ is the mass that the electron seems to have in the net of the solid. We state the formula. Its core is one square root: *four times the electrons, half the wavelength.*

::: example ex:lum-clear-film (Two films and a metal)
*Where does the mirror begin with $10^{27}$ electrons in a cubic metre? Take $\varepsilon_\infty = 4$ and $m^* = 0.35$ times the mass of the electron.*

*The root.* $\varepsilon_0 \varepsilon_\infty m^* = 8.854 \times 10^{-12} \times 4 \times 0.35 \times 9.109 \times 10^{-31} = 1.129 \times 10^{-41}$. And $n_\mathrm{e} e^2 = 10^{27} \times (1.602 \times 10^{-19})^2 = 2.567 \times 10^{-11}$. The root of the ratio is $6.63 \times 10^{-16}$ s.

*The edge.* $2\pi \times 2.998 \times 10^{8} \times 6.63 \times 10^{-16} = 1.25 \times 10^{-6}$ m, or 1.25 µm. This is infrared. All visible light passes.

*Ten times fewer.* With $10^{26}$ the edge moves to $1.25 \times \sqrt{10} = 3.95$ µm.

*Copper.* With $8.5 \times 10^{28}$ electrons, $\varepsilon_\infty = 1$ and the full mass, the edge lies at 0.115 µm. This is far in the ultraviolet. All visible light meets a mirror.

*Back.* The two inputs 4 and 0.35 are our choice for this kind of oxide. A measured film of indium oxide with tin changes from clear to mirror at 1.26 µm [@polyanskiy2024]. So the size is right.
:::

Measurements on films of tin oxide show how sharp the change is. A film without any foreign atoms put in had $3.3 \times 10^{26}$ electrons in a cubic metre. It let 72 percent of the infrared between 1.4 and 2.5 µm pass. One with antimony had $1.0 \times 10^{27}$ and was somewhat thicker. It let 1.3 percent pass. Of visible light the two let 78 and 65 percent through [@ramzan2026].

::: figure fig:lum-edge {fig=m3-09-edge-of-the-mirror width=1 interactive=move-the-mirror-edge}
A film of 150 nm on glass, computed with the model of @eq:lum-mirror-edge. What passes is drawn against the wavelength, for two numbers of electrons. The coloured band marks visible light.
:::

So a metal *can* be clear. It must only have few enough electrons. And the clear conductor *is* a mirror, for a light that you cannot see. Keep this in mind. A film that lets the sun in and throws the warmth back sounds like something for a window, and we come to it in @sec:lum-silver.

## Ohms for a square {#sec:lum-square}

How well does the film carry a current? Let the conductivity be $\kappa$ and the thickness $d$. A piece of length $L$ and width $b$ has the resistance

$$\frac{L}{\kappa\, d\, b} = \frac{1}{\kappa d}\cdot\frac{L}{b}$$

The current flows along $L$. For a square, $L = b$, and the second factor is 1. *A square of a film has one resistance, whether it is as large as a stamp or as a table.*

$$R_\square = \frac{1}{\kappa\, d}$$ {#eq:lum-square}

A larger square is longer, which hinders the current, and wider, which helps it by the same factor (@fig:lum-square). A strip ten times as long as wide is a row of ten squares.

::: figure fig:lum-square {fig=m3-09-square-of-a-film width=1}
Why the size of a square does not matter. Four small squares, two behind each other and two beside each other, have together the resistance of one.
:::

The measured film was 70 nm thick, let 85 percent of the light through, and had $1/\kappa = 5.2 \times 10^{-6}$ Ω m [@korneluk2023]. Its square has $5.2 \times 10^{-6}/(70 \times 10^{-9}) = 74$ Ω. This meets the job from the opening page, below 100 Ω. The same film of copper would have about 0.24 Ω, and you would see your own face in it.

Can the film be made better? There are three handles, and each has its price.

- *Thicker.* Twice the thickness halves the ohms. But more light is taken on the way, and the film can crack when the screen is bent.
- *More electrons.* The conductivity grows. But the edge of the mirror moves towards visible light. At $3 \times 10^{27}$ it stands at 0.72 µm, and red begins to fade.
- *Electrons with a longer path.* This costs no light at all. So those who make such films work on order, on clean grains and on few faults.

::: informal (Where the indium goes)
Most of the indium that the world uses goes into such films for flat screens [@usgsindium2025]. In 2024 about 1,080 t were produced. Therefore many groups look for a film without it. Tin oxide with antimony has come far: $5.3 \times 10^{-6}$ Ω m with $1.0 \times 10^{27}$ electrons in a cubic metre [@ramzan2026]. This is nearly the value above. Its electrons move about as easily. How scarce an element is, and what follows from it, is a matter of Chapter 14.
:::

::: check chk:lum-clear-or-not
::: figure fig:lum-check-clear {fig=m3-09-check-clear-or-not width=1}
What passes three films of one thickness, computed with the model of @eq:lum-mirror-edge.
:::

1. Which film has the most free electrons, and which one the fewest?
2. Which film would you take for a screen? Give both halves of the reason.
3. Film A gets four times as many electrons. Where does its edge go?
4. A strip of film is 60 mm long and 5 mm wide, with 74 Ω for each square. What is its resistance from end to end?
:::
