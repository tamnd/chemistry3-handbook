---
title: Molecules that catch light
---

A dark shirt on a clothes line gets warm in the sun, and a white one beside it stays cooler. The dark cloth takes the light and keeps the energy as warmth. A sunscreen works like the dark shirt. It is dark only for waves that you do not see, so nobody notices.

::: definition def:sun-uv-filter (Ultraviolet filter) {lean="none: a definition, with nothing to prove"}
An **ultraviolet filter** is a substance in a product for the skin that takes up or scatters ultraviolet light before the light reaches the skin.
:::

There are two families. In this section the filters are molecules that are dissolved in the oil of the cream. In the next one they are grains of a mineral.

## Catch, shake, and catch again {#sec:sun-catch}

What happens to a photon that meets such a molecule? In @fig:sun-catch you can follow it. The molecule takes the photon, and for an instant it holds all of its energy. Then it shakes. The shaking goes over to the molecules around it, and shaking molecules are what we call warmth. After that the filter is as it was before, and it can take the next photon.

::: figure fig:sun-catch {fig=e1-04-catch-and-warm width=1}
One round of work. The molecule is drawn as a sign, two rings and a bridge.
:::

So the cream does not use up the light, and it does not store it. It turns ultraviolet light into a little warmth. You do not feel this warmth, because the rest of the sunlight brings much more. And a good filter is not used up in the first minute, because each molecule can go round again and again.

Compare this with what @ex:sun-energy found. A photon of 300 nm has enough energy to break a bond. In a good filter the energy is spread over many atoms before any bond has time to break. The art of the chemist is to find molecules that shake quickly and break seldom.

## What the catchers have in common {#sec:sun-row}

@fig:sun-three shows three filters that stand on many labels. Chemists draw them with lines: each corner and each end is a carbon atom, and a double line is a double bond, which holds two atoms together more strongly than a single one. The hydrogen atoms on the carbon are left out.

::: figure fig:sun-three {fig=e1-04-three-filters width=1}
Three filter molecules. The coloured part is one row in which double and single bonds change places.
:::

You need no more than one look at the colour. All three have rings and double bonds, and the double bonds are not scattered over the molecule. They come one after the other: double, single, double, single. Such a row of *alternate double bonds* is what takes the light [@conjugated2019]. The black part is a tail. It takes no light that the sun sends us, and it has another task: it is oily, so the filter dissolves in the oil of the cream and not in the sea.

Avobenzone is worth a second look, because it is the one of the three that works in the UVA. In space it is a long and nearly flat molecule (@fig:sun-filter-turn). On the website you can turn it, mark the row, and look along its edge.

::: figure fig:sun-filter-turn {fig=e1-04-filter-turn width=1 interactive=filter-turn}
Avobenzone as balls and sticks, from the front and from the edge. Black is carbon, white is hydrogen and red is oxygen. The shape is calculated.
:::

Why does avobenzone catch longer waves than the other two? A rule helps, and you can see it on small molecules (@fig:sun-row). Ethene has one double bond and takes most light at 171 nm. With two in a row it is 217 nm, with three 258 nm [@conjugated2019]. A longer row takes a longer wave, which means a smaller photon. A carrot shows where this ends. Its orange substance has eleven double bonds in one row. That row takes blue light, so the carrot looks orange, and your eye can see what the molecule does.

::: figure fig:sun-row {fig=e1-04-longer-row-longer-wave width=1}
The longer the row, the longer the wave. The first three take light that you cannot see, and the last one takes blue.
:::

A filter should stand between these two. Its row must be long enough for the ultraviolet light of the sun, and it must stop before the blue. Go too far with the row, and the cream is yellow.

## Read a spectrum {#sec:sun-spectrum}

How strongly a substance takes the light of each wavelength is drawn as a curve, and the curve is called its *spectrum*. The height is the *absorbance*, with the letter $A$. One unit of absorbance is less light by a factor of ten. So $A = 1$ lets a tenth through, $A = 2$ a hundredth, and $A = 0$ everything.

$$ \text{part of the light that goes through} = 10^{-A} $$ {#eq:sun-absorbance}

@fig:sun-spectra has the curves of the three filters. Look first at the grey field behind them: that is the sunlight on the ground, and it starts at about 295 nm. A filter is of use where its curve stands over the grey field.

::: figure fig:sun-spectra {fig=e1-04-spectra-of-filters width=1}
The spectra of three filters in a liquid, read by us from a figure in [@stelz2022]. Each is drawn with its own peak as 1, so the heights of two filters may not be compared.
:::

Octocrylene and octinoxate have their peaks near 305 nm. They stop the light that burns most, and beyond 360 nm they let nearly everything pass. A cream with one of them and no other filter could have a high number on the bottle and leave most of the UVA to the skin. Avobenzone does the opposite. Its peak is near 360 nm, and at 300 nm it has a valley. No single one of them covers the whole field.

::: example ex:sun-gap (Two filters close a gap)
In a laboratory 20 mg of octocrylene is dissolved in a litre of a clear liquid. A glass cell holds a layer that is 1 cm thick.

**What does it do at 310 nm?** Its absorbance there is 0.65. $10^{-0.65} = 0.22$, so 22 percent goes through.

**And at 370 nm?** The absorbance is 0.03. $10^{-0.03} = 0.93$, so 93 percent goes through. This is the gap.

**What if 6 mg of avobenzone is added?** At the same wavelength absorbances add up. Avobenzone has 0.51 at 370 nm, and together that is 0.54. $10^{-0.54} = 0.29$: now 29 percent goes through.

**What is the whole range worth now?** From 290 to 370 nm the sum is never below 0.5, so at least two thirds of the light is stopped at every wavelength.
:::

On the website you can pour the two filters into the liquid yourself and see the gap close (@fig:sun-mix).

::: figure fig:sun-mix {fig=e1-04-mix-two-filters width=1 interactive=mix-two-filters}
The two filters of @ex:sun-gap, and both together. The heights add up at each wavelength.
:::

This is why a label has three, four or five filters in its list. One is there for the short waves and one for the long ones. A third may keep the others in order.

## Filters that get tired {#sec:sun-tired}

A filter that goes round for ever would be perfect. Some do not. Avobenzone has two shapes. One is flat, takes UVA and is steady. Now and then a hydrogen atom moves to another place, and the second shape appears. That one takes UVC and breaks easily in the light [@nitulescu2023]. Little by little the UVA filter is lost.

What helps is the right company. Octocrylene can keep avobenzone steady when there is enough of it. A study from 2021 tested this with a sun lamp and mixtures of filters in a liquid. In one mixture avobenzone stood together with octocrylene and two more filters. After two hours it had lost only 16 percent of its protection against UVA (@fig:sun-tires). Then the authors put grains of zinc oxide into the same mixture, and most of the protection was gone after the same time [@ginzburg2021].

::: figure fig:sun-tires {fig=e1-04-filter-that-tires width=1}
What was left of the protection against UVA after two hours under a lamp, for one mixture without grains and with two kinds of grains [@ginzburg2021]. These are liquids in glass, and no creams on skin.
:::

Be careful with this picture. The grains in the test were bare. The mixture was no cream, and nobody wore it. So it does not say that a sunscreen with zinc oxide fails. It says that one cannot judge a mixture by looking at its parts one at a time. Somebody has to test the mixture. That is one reason why we give no recipe for a sunscreen in this book. A cream from your kitchen has a number too, but you have no way to measure it, and a wrong number ends as a burn.

## Who may be in the bottle {#sec:sun-limits}

Nobody can put any catcher into a cream because it catches well. In the European Union only filters from a list in the law are allowed, each with a highest amount (@fig:sun-limits). In the United States a sunscreen is regulated as a medicine, and the FDA keeps a list of its own [@fdasunscreen2026].

::: figure fig:sun-limits {fig=e1-04-limits-in-the-law width=1}
The highest percent of eight filters in a product for the skin in the European Union, text of 1 May 2026 [@eucosmetics2026]. For some of them the law adds conditions, for example for sprays.
:::

The lists change, because people learn. In June 2026 the FDA added bemotrizinol, and in September 2026 it took two old filters off its list, because their risks were larger than their benefit [@fdasunscreen2026]. So a list has a date, like every other piece of knowledge about health.

The names change as well, from one side of an ocean to the other. *Avobenzone* on an American bottle is *Butyl Methoxydibenzoylmethane* on a European one, and *octinoxate* is *Ethylhexyl Methoxycinnamate*. If you look for the UVA filter in the list of your own bottle, look for both names.

::: check chk:molecules-that-catch-light
1. Where does the energy of a photon go after a filter has caught it?
2. A cream has octinoxate as its only filter. Which part of the sunlight does it hardly touch?
3. A film has an absorbance of 2 at 310 nm. How much of this light goes through? And through two such films, one on the other?
4. Molecule G has four double bonds in one row, and molecule H has six. Which one takes the longer waves?
:::
