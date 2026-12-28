---
title: A Small Change of Colour
---

Most light that passes a molecule never touches it. Some of it is thrown to the side. And a little of that comes back with another colour, and this little part has met the molecule while it danced.

## A faint line after two days {#sec:ram-two-days}

In 1928 C. V. Raman and K. S. Krishnan told in a short letter about a new kind of light [@raman1928]. Light of one colour went into a liquid, and to the side came a trace of light with other colours [@wikipediaramanscattering2026]. Two men in Moscow, Landsberg and Mandelstam, found the same in the same weeks [@wikipediaramanscattering2026]. Raman got the Nobel Prize for it in 1930 [@nobelraman1930], and the light has his name.

A gas is much thinner than a liquid, so its trace is much weaker. Franco Rasetti tried it in the winter after that, in Pasadena in California. His lamp was a lamp of mercury. We tell about this lamp, and nobody copies it: its ultraviolet light burns the skin and the eyes [@wikipediagermicidal2026], and the vapour of mercury is poisonous [@epamercuryhealth2026]. He let its light fall on a gas and put a photographic plate where the light came out at the side. Then he waited, for two days and more [@rasetti1929].

After this time the plate had the lines of the lamp, black and thick. And beside them stood a few faint lines that the lamp does not have.

| Gas | Line of the lamp | New line, cm⁻¹ | Distance, cm⁻¹ |
| --- | --- | ---: | ---: |
| nitrogen | 404.7 nm, violet | 22,374 | 2330 |
| nitrogen | 435.8 nm, blue | 20,598 | 2339 |
| oxygen | 435.8 nm, blue | 21,384 | 1553 |
| carbon monoxide | 404.7 nm, violet | 22,550 | 2154 |
| carbon monoxide | 435.8 nm, blue | 20,781 | 2156 |

: The new lines of 1929 [@rasetti1929]. Rasetti says that his numbers can be wrong by up to ten cm⁻¹.

(Carbon monoxide is on this list as a molecule, and we meet it only on paper. Nobody can see or smell this gas, and it kills. Each home that burns something needs a detector for it [@epaco2026].)

Look at the two rows of nitrogen. The two new lines stand at different places. But the last column says nearly the same number twice. Do you know the number? The vibration of nitrogen makes a step of 2330 cm⁻¹ [@huberherzberg2026]. We could not see this step in infrared light, because two equal atoms have no dipole. Here it is.

## Two lamps, one distance {#sec:ram-two-lamps}

A photon came in with the energy of violet light. Another photon went out with less. The rest has stayed in the molecule: one step of its dance. The molecule does not care for the colour of the photon. It takes the price of one step from each lamp.

::: definition def:ram-shift (Raman shift) {lean="none: a definition"}
Light of the wavenumber $\tilde\nu_0$ falls on a sample, and light of the wavenumber $\tilde\nu_\mathrm{out}$ comes out. The **Raman shift** is
$$ \Delta\tilde\nu = \tilde\nu_0 - \tilde\nu_\mathrm{out}. $$ {#eq:ram-shift}
It is the energy that the light has left in the molecule, written as a wavenumber. It is positive when the light lost energy, and negative when it gained some.
:::

::: figure fig:ram-shift-stays {fig=p5-07-shift-stays-when-the-lamp-changes width=1 interactive=shift-stays-when-the-lamp-changes}
Nitrogen with two lamps, computed for a step of 2330 cm⁻¹. The upper scale goes in wavenumbers: both arrows have the same length. The lower scale goes in nanometres: the same two arrows are 42 and 49 nm long.
:::

So the answer to the question of the chapter's first page is: the new line *moves with the lamp*. What stays is the distance. And it stays only on the scale of energy, in wavenumbers. In nanometres even the distance changes. Here is a sum that shows it.

::: example ex:ram-two-lamps (Where will the new line stand?)
Nitrogen takes a step of 2330 cm⁻¹. Where does its new line stand for light of 404.66 nm, and where for light of 435.83 nm?

A guess first. Is the new light redder or more violet than the lamp? It lost energy, so it is redder, and its wavelength is longer.

The sum. Go to wavenumbers, subtract, and come back.
$$ \frac{10^7}{\qty{404.66}{}} = \qty{24712}{}, \quad \qty{24712}{} - 2330 = \qty{22382}{}, \quad \frac{10^7}{\qty{22382}{}} = \qty{446.8}{}\ \text{nm}. $$
$$ \frac{10^7}{\qty{435.83}{}} = \qty{22945}{}, \quad \qty{22945}{} - 2330 = \qty{20615}{}, \quad \frac{10^7}{\qty{20615}{}} = \qty{485.1}{}\ \text{nm}. $$

*Look back.* The first distance is 42.1 nm, the second 49.3 nm. If you subtract nanometres, you get a wrong "vibration" that changes with the lamp. So always go through the wavenumbers. (A careful laboratory also corrects for the air. Light in air has a wave that is shorter by 3 parts in 10,000 than in empty space. Here this changes nothing that you would see.)
:::

This is why the axis of a Raman spectrum has the shift on it, and not the colour of the light. Then two laboratories with two lamps print the same picture. The lamp itself stands at zero.

## Three ways to go on {#sec:ram-three-fates}

What can happen to a photon that meets a molecule for which its colour does not fit?

::: figure fig:ram-three-fates {fig=p5-07-three-fates-of-light width=1}
Three ways to go on, drawn by us. Nearly all light passes. A small part is thrown to the side with its own colour. A tiny part comes out with another colour, and then the molecule has one step more.
:::

Most photons pass without a change. Some go to the side and keep their colour. This is the light that makes the sky blue, and its name is *Rayleigh light*. And a few go to the side with a changed colour. This is Raman light.

How few? In a clear solid or a liquid, between one photon in a thousand and one in ten thousand is thrown to the side. Only about one in a *million* comes out changed [@wikipediaramanscattering2026].

::: figure fig:ram-one-in-a-million {fig=p5-07-one-in-many-millions width=1}
On the left a million photons as a square, drawn to scale, and on the right its corner, 18 times larger. The small grey corner is the part that is thrown to the side with its own colour, here one in a thousand. The changed photon is the single dot.
:::

This number explains the two days of Rasetti, for in a gas there are hundreds of times fewer molecules in the way than in a liquid. It also explains why the method slept for a long time, until there were lamps of one pure colour that are strong enough, the lasers. Such lamps belong in a closed machine, and we come to it in @sec:ram-machine.

One thing did *not* happen in all this: the molecule did not swallow the photon. Violet light has 24,712 cm⁻¹, and nitrogen has no level at this height. There is nothing where the photon could stay. How can light leave energy behind without being taken? This is the question of the next section.

::: figure fig:ram-check-find {fig=p5-07-check-find-the-line width=1}
For the check: a green lamp of 532 nm shines on oxygen, whose step is 1556 cm⁻¹. Three places are marked. Which one is right?
:::

::: check chk:ram-find-the-line (Check yourself)
1. At which of the three places in @fig:ram-check-find does the new line of oxygen stand?
2. Somebody finds a line 30 nm away from a lamp of 500 nm, and with another lamp a line 40 nm away. Can both belong to the same dance? What do you compute?
3. A new line stands on the *other* side of the lamp, with more energy. What must the molecule have had before?
:::
