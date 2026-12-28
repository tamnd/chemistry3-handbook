---
title: How Many Photons
---

Two glasses of water stand in the light. In each we put the same number of dye molecules. One glass gets orange, and the other one stays like water, although both dyes have a jump at the same energy. The jump is there, and still most photons pass. How good is a molecule at catching light?

## The shadow of a molecule {#sec:cfl-shadow}

::: figure fig:cfl-shadow {fig=p5-09-shadow-of-a-dye width=1}
Beta-carotene, $\ce{C40H56}$, drawn to scale. The dark disc is its shadow for light of 451 nm, a mean over all directions of the molecule. The disc is a number and no real shape.
:::

Think of a photon as a small ball and of the molecule as a disc that catches each ball that hits it. How large must the disc be, so that the glass gets as dark as it is? This area is the *cross section* σ of the molecule. We may call it the shadow.

The shadow comes from the number that a chemist measures. This is the *molar absorption coefficient* ε: the absorbance of 1 mol in 1 L in a layer of 1 cm. Go from one litre to single molecules, and from powers of ten to powers of e:
$$ \sigma = \frac{1000 \ln 10}{N_\mathrm{A}}\,\varepsilon = \qty{3.82e-21}{cm^2} \times \varepsilon. $$ {#eq:cfl-shadow}
Here ε is in L/(mol cm), and the 1000 is the number of cubic centimetres in a litre.

Beta-carotene has $\varepsilon = 139{,}500$ at 451 nm [@omlccarotene2026]. So its shadow is $5.3 \times 10^{-16}$ cm², or 0.053 nm². The molecule itself covers more than 1 nm² when it lies flat. So it is a dark net with holes: about one photon in twenty that comes through the molecule is caught, if the energy fits.

One in twenty is a *strong* catch. We shall soon meet molecules that catch one in a million.

::: example ex:cfl-how-dilute (How little dye makes a glass dark?)
*How much beta-carotene gives an absorbance of 1 in a glass of 1 cm?*

From $A = \varepsilon c \ell$ we get $c = 1/139{,}500 = 7.2 \times 10^{-6}$ mol/L. One mole has a mass of 537 g, so this is 3.8 mg in one litre.

*Look back.* Count the molecules: each cubic centimetre has $4.3 \times 10^{15}$ of them. Their shadows add up to $4.3 \times 10^{15} \times 5.3 \times 10^{-16}\ \mathrm{cm^2} = 2.3\ \mathrm{cm^2}$ behind one square centimetre of glass. The shadows cover the area more than twice, and still one tenth of the light passes. This is so because the discs overlap: some places have five of them, and some have none.
:::

::: figure fig:cfl-how-dark {fig=p5-09-how-dark-is-the-glass width=1}
Beta-carotene in a layer of 1 cm, at 451 nm. The absorbance grows in a straight line with the amount. The part that passes falls fast and then slowly.
:::

@fig:cfl-how-dark has both ways to say it. The straight line is good for computing. The curve is what the eye gets.

## Area, not height {#sec:cfl-area}

Is ε at the top a fair measure of a dye? Not yet. Heat and the solvent smear a band, as Chapter 8 of this volume told. A warm glass has a broader and lower band than a cold one, and the molecules in it are the same.

What stays the same is the *area* of the band. In Chapter 8 the sum over all steps of one jump was fixed, however the steps shared it. Here is the same law in another coat. A jump has a fixed amount of catch, and it can spread it over a narrow or a broad piece of the spectrum.

::: figure fig:cfl-area {fig=p5-09-area-not-height width=1}
Two model bands with the same area. The narrow one is three times as high as the broad one. Each molecule takes the same number of photons from a light that has all wavenumbers in equal parts.
:::

For the area we need an axis on which the same area always means the same thing. This is the wavenumber $\tilde\nu$ and not the wavelength. Now we need something to compare with. What would be a perfect catcher?

Physics has one: a single electron that hangs on a spring and can swing in each direction. Light shakes it, and it takes energy when the light has its own frequency. One can compute the area of its band from the charge and the mass of the electron, without a word about chemistry. This electron gets the number 1.

::: definition def:cfl-oscillator-strength (Oscillator strength) {lean="none: a name for a measured area, divided by a fixed one"}
The **oscillator strength** $f$ of a band is its area divided by the area that one free electron on a spring would have. With ε in L/(mol cm) and $\tilde\nu$ in cm⁻¹,
$$ f = \qty{4.32}{} \times 10^{-9} \int \varepsilon\,\mathrm{d}\tilde\nu. $$
It is a plain number without a unit.
:::

::: figure fig:cfl-strength-scale {fig=p5-09-strength-on-a-scale width=1}
Strengths on a scale of powers of ten. Filled dots: from a measured band. The heights above the scale belong to a band that is 3000 cm⁻¹ wide. Beside each group stands the reason of its weakness.
:::

::: example ex:cfl-as-strong-as-it-gets (As strong as it gets)
*How high is a band with $f = 1$, if its shape is a bell and it is 3000 cm⁻¹ wide at half of its height?*

The area under a bell is 1.0645 times its height times this width. So
$$ \varepsilon_\text{top} = \frac{1}{\qty{4.32}{} \times 10^{-9} \times \qty{1.0645}{} \times 3000} \approx \qty{72500}{L/(mol cm)}. $$

*Look back.* This gives a fast rule for each band in a liquid: divide ε at the top by 70,000, and you have about its strength. The rule is good to a factor of two, because bands have widths between 1500 and 6000 cm⁻¹.
:::

Test the rule with the carrot. The top is at 139,500, so we expect $f \approx 2$. The area gives 2.5, and you will add it up yourself in @lab:cfl-strength-of-a-carrot. A number above 1? One electron cannot do this. But the molecule has 22 electrons in its long cloud, and in this jump they swing together. For $N$ electrons all the strengths of all jumps have the sum $N$. The proof for one electron in a box is waiting in @exr:cfl-all-lines-of-one-electron.

## How far does the charge go? {#sec:cfl-how-far}

Chapter 2 of this volume told what makes a jump strong. While the electron changes from one state to the other, the cloud swings to and fro. The size of this swing is the *transition dipole* μ. The rate of the jump goes with its square. Now we can turn a measured area into this length.

::: derivation der:cfl-from-area-to-dipole (From the area of a band to the swing of the charge)
*Step 1.* The light must do work on the charge. The probability of the jump goes with $\mu^2$. Each caught photon takes away the energy $hc\tilde\nu$. So the energy that is missing from the light, and with it the area, goes with $\tilde\nu\mu^2$:
$$ f = C\,\tilde\nu\,\mu^2. $$

*Step 2.* For the constant $C$ we use the electron on the spring, for which we know that $f = 1$. Quantum mechanics gives it the levels of a spring, and between the two lowest ones the dipole along one direction is
$$ \mu_x^2 = \frac{e^2\hbar}{2m_\mathrm{e}\omega} = \frac{e^2 h}{8\pi^2 m_\mathrm{e} c\,\tilde\nu}. $$

*Step 3.* This holds for light that swings along $x$. The spring lets the electron swing in three directions, and all three belong to the band. So $\mu^2$ is three times as large. Put it into the first line with $f = 1$:
$$ C = \frac{8\pi^2 m_\mathrm{e}c}{3 h e^2}. $$

*Step 4.* With μ in debye and $\tilde\nu$ in cm⁻¹, the constants give
$$ f = \qty{4.70}{} \times 10^{-7}\;\tilde\nu\,\mu^2. $$ {#eq:cfl-strength-from-dipole}
:::

The 3 has a simple meaning for a real dye. Its charge swings along the chain only. In a liquid the molecules point in all directions, and light meets one third of them, so to speak, in the right position.

::: example ex:cfl-swing-of-chlorophyll (The two swings of chlorophyll a)
*The band of chlorophyll a in the red has the area $4.95 \times 10^7$ L/(mol cm²), between 600 and 700 nm. How far does the charge swing?*

The strength is $4.32 \times 10^{-9} \times 4.95 \times 10^7 = 0.214$. The middle of the band is at 15,400 cm⁻¹. So
$$ \mu = \sqrt{\frac{\qty{0.214}{}}{\qty{4.70}{} \times 10^{-7} \times \qty{15400}{}}} = \qty{5.4}{}\ \text{debye}. $$
One electron that is moved by 100 pm makes 4.80 D. So the swing is as large as one full charge over 113 pm.

*Look back.* The blue band, between 380 and 480 nm, has $f = 1.06$ and 9.6 D, or 200 pm. The molecule has a large flat ring. The charge does not run from one side of it to the other. It swings across a part of the ring.
:::

There is a price for a strong catch. What catches well also gives back well. Chapter 2 of this volume has the law: the strength of the jump up fixes how fast the molecule could fall down again by sending light. For $f$ near 1 in the visible this takes some nanoseconds. Most dyes do not wait so long, because the energy gets lost as heat much earlier. The few that hold it are the ones that shine, and P9 tells their story.

::: check chk:cfl-strongest-band
@fig:cfl-check-strongest has three model bands, each with its height and its width.

1. Order them by their strength. Which one catches the most photons from a white light?
2. Which one gives the darkest glass for a lamp that sends only the light of its top?
3. Two of them come from the same molecule, once in a cold and once in a warm solvent. Which two?
:::

::: figure fig:cfl-check-strongest {fig=p5-09-check-strongest-band width=1}
For the question. The numbers are invented.
:::
