---
title: The Cation Itself
---

If you want to know the valley, look into the valley. For this the ion must live longer than an instant. In water it lives for less than a billionth of a second. How do you look at such a thing?

## A sample in the great cold {#sec:nor-cold-tube}

George Olah found the place where such ions stay. In a very strong acid at low temperature there is nothing that would catch them. A very strong acid eats skin and eyes: already ordinary sulfuric acid burns them badly [@pubchem2026], and these acids are far stronger. They belong to a few laboratories with trained people, and the rest of this section needs only their spectra.

::: figure fig:nor-tube {fig=o3-14-cold-tube width=1}
A sample in the great cold, as a sketch. The narrow tube stands in a magnet, and cold gas flows around it. The ions lie in the tube by the billion, and they stay for days.
:::

In the summer of 1962 Olah told a meeting about his first ions. Winstein and Brown were both there, for their debate was the main event. Each of them took the young man aside and warned him to be careful. And each of them asked him, just in case, for evidence, one *for* the bridge and the other one *against* it [@olah1994].

## Which carbon atoms look equal? {#sec:nor-equal}

A spectrum with carbon-13 has one line for each kind of place. Seven carbon atoms could give seven lines. What came out?

::: figure fig:nor-cooling {fig=o3-14-spectra-while-it-cools width=1 data=norbornyl-lines}
The lines of the ion at two temperatures, as sticks, read from the spectra printed in Olah's lecture [@olah1994]. The numbers above are carbon atoms. Our readings are good to about 3 ppm, and the heights show only how many carbon atoms share the line.
:::

At $-\qty{80}{\degreeCelsius}$ there are three lines. At $-\qty{159}{\degreeCelsius}$ there are five, although two of the sticks in @fig:nor-cooling stand for two lines each, which lie almost on each other. On cooling some lines have *split*. You know what this means (@def:exh-coalescence): atoms that changed their places in a hurry now stay where they are.

::: figure fig:nor-equal {fig=o3-14-which-carbons-look-equal width=1}
Three moves, and the carbon atoms that they mix. Equal colours and equal letters mean "one line". From the left: the hydrogen jump from C3 to C2 mixes all seven. The jump between C6, C1 and C2 mixes three with three. The last move is the one of the quarrel, and it makes C1 equal to C2 and C3 equal to C7.
:::

Now cool the ion in your mind, step by step (@fig:nor-equal).

*At room temperature* everything runs. The spectrum of hydrogen is one broad hump.

*At about $-\qty{70}{\degreeCelsius}$* the slowest move is frozen. This is the jump of a hydrogen atom from C3 to its neighbour C2. Three kinds of carbon are left: {1, 2, 6}, {3, 5, 7} and 4. You see three lines.

*At $-\qty{159}{\degreeCelsius}$* the next move stands still, a jump of a hydrogen atom between C6, C1 and C2. Now there are five kinds: {1, 2}, {3, 7}, 4, 5 and 6.

And there it stops. C1 and C2 give *one* line. In model B this must be so, because the mirror makes them equal. In model A there is one more move, the swing of C6 from C1 to C2, and it is too fast even at $-\qty{159}{\degreeCelsius}$.

::: law law:nor-average-or-one (A mean, or one place) {lean="none: a consequence of the law of melting lines"}
When two kinds of atoms change their places faster than their lines can follow, the spectrum shows their mean. It is then the same spectrum as that of one kind of atom at the mean place. Only more cold, a quicker method or the *place* of the line can tell the two cases apart.
:::

::: figure fig:nor-mean {fig=o3-14-mean-or-one-line width=1}
Two places that lie 2,500 Hz apart, with more and more exchange from the top to the bottom. Computed. The lowest curve looks like an atom with one place, and it is a mean of two.
:::

Look at the third way out of the law, the *place* of the line. It asks a question that costs nothing. Where would the mean lie?

::: example ex:nor-place (Where should the mean be?)
In model A one of the two carbon atoms carries the full plus sign, and the other one is an ordinary carbon atom of the frame. In the spectrum of the isopropyl ion, a plain ion with its plus sign on a carbon atom with two neighbours, this carbon atom stands at 321 ppm [@olah1994]. An ordinary carbon atom next to it may stand at 60 ppm or a little higher.

*The mean.* $(321 + 60)/2 = 190$ ppm.

*What was found.* The common line of C1 and C2 stands at about 121 ppm (@fig:nor-cooling). That is 70 ppm too low. No reading error is so large.

*Does it end the case?* It is a heavy weight against model A. But it uses the isopropyl ion as a *reference* for a classical ion in a cage, and nobody had ever seen one of these. You know by now what a clever opponent does with a reference.
:::

## One heavy partner {#sec:nor-heavy}

In 1977 Martin Saunders showed a sharper question on other cations, and in 1980 he put it to this one [@saunders1980]. Make the two forms of model A *a little* unequal, and see if anything moves.

Put one atom of heavy hydrogen on C1 or C2. If the two forms exist, it matters now where the plus sign sits. A hydrogen atom next to a plus sign has a loose bond, and heavy hydrogen prefers the stiff place (@def:kie-secondary). So one of the two forms becomes a little more common. The two carbon atoms are no longer at the mean, but each a little to its own side.

::: example ex:nor-splitting (How far apart should the lines go?)
*The model.* Let the two places of model A lie $D = 250$ ppm apart, and let the heavy atom make a difference of 0.25 kJ/mol between the two forms. At 123 K the ratio of the forms is
$$ K = \mathrm{e}^{250/(8.314 \times 123)} = 1.28. $$

*The gap.* One carbon atom carries the plus sign in a part $K/(1+K)$ of the time, and the other one in a part $1/(1+K)$. Their lines lie apart by
$$ \delta = D\,\frac{K-1}{K+1} = 250 \times 0.122 = 30 \text{ ppm}. $$

*How safe is it?* With 0.10 kJ/mol it is 12 ppm, and with 0.50 it is 60. So a fast pair gives a gap between about 10 and 100 ppm.

*The result.* The measured gap was smaller than 10 ppm [@wikipedianorbornyl2026]. Model B says that one heavy atom changes a single frame only a little. The test rules out a pair whose forms differ as other known pairs do.
:::

::: figure fig:nor-heavy {fig=o3-14-heavy-partner-test width=1}
The test with one heavy hydrogen, computed for both models. Above, a fast pair: the line of C1 and C2 opens to 30 ppm. Below, one ion with a bridge: the gap stays below the limit of 10 ppm that was measured. The exact gap in the lower drawing is a model.
:::

What a neat idea! The method is slow, and the exchange is fast, and still the slow method sees the pair. You do not need a quicker camera if you can put a weight on one side of the scales.

## Down to five kelvin {#sec:nor-five}

Still, somebody can say: "Then the forms *are* a pair, and only a very fast one." So how high may their pass be? Each degree of cold makes this door smaller.

::: derivation der:nor-cold-limit (The largest pass that a mean allows)
1. Two lines that lie $\Delta\nu$ apart have melted into one if the exchange is at least as fast as $k_\mathrm{c} = \pi\Delta\nu/\sqrt{2}$ (@law:exh-melting-rate).
2. Turn the rate into a height (@eq:exh-hill): $\Delta G^\ddagger = RT \ln (k_\mathrm{B}T/hk)$. The larger the rate, the lower the pass.
3. We see *one* line at the temperature $T$. So $k \ge k_\mathrm{c}$, and the pass cannot be higher than
$$ \Delta G^\ddagger_\mathrm{max} = RT \ln \frac{\sqrt{2}\,k_\mathrm{B}T}{\pi h\,\Delta\nu}. $$ {#eq:nor-limit}
4. $T$ stands in front of the logarithm, and the gap $\Delta\nu$ stands inside it. So the cold does almost all the work, and a stronger magnet does almost nothing.
:::

::: figure fig:nor-limit {fig=o3-14-barrier-against-temperature width=1}
The largest pass that one line allows, against the temperature, for two gaps of 2,500 and 25,000 Hz. The two curves lie close together. The points are the temperatures of this chapter.
:::

::: example ex:nor-five-kelvin (What does 5 K rule out?)
In 1982 Costantino Yannoni, Volker Macho and Philip Myhre took the frozen sample down to 5 K, and C1 and C2 still gave one line [@yannoni1982; @wikipedianorbornyl2026].

*The gap.* We take $\Delta\nu = \qty{2500}{Hz}$. This is 100 ppm in a magnet in which carbon-13 runs at 25 MHz, and a classical pair would have more. So the choice is careful.

*The rate.* $k_\mathrm{c} = 2.22 \times 2500 = \qty{5550}{1/s}$.

*The pass.* With @eq:nor-limit at 5 K:
$$ \Delta G^\ddagger_\mathrm{max} = 0.0416 \times \ln (1.04 \times 10^{11} / 5550) = 0.0416 \times 16.7 = \qty{0.70}{kJ/mol}. $$

*What is left of model A?* A pass of at most 0.70 kJ/mol. At $-\qty{159}{\degreeCelsius}$ it could still have been 19 kJ/mol. A soft bend of a molecule holds about 1.2 kJ/mol already in its lowest state. So a pass this low cannot keep the ion in one of the two valleys. There is no "left form" and no "right form" any more.
:::

::: figure fig:nor-cool-down {fig=o3-14-cool-it-down width=1 interactive=cool-it-down}
You choose the height of the pass and the temperature, and you see one line or two. On paper the same pass of 5 kJ/mol stands at four temperatures. The model has two equal places that lie 2,500 Hz apart.
:::

And a door stays open by the width of a crack. @eq:nor-limit treats the ion as a ball that climbs *over* the pass. At 5 K a light particle can also slip *through* a low hill, as you saw with hydrogen in Chapter 8. Carbon atoms are heavy, and here they move only a short way. So the honest sentence is this: at 5 K one line rules out every pair that a chemist would still call a pair.

## Two quicker cameras {#sec:nor-cameras}

Magnetic resonance is a slow camera. There are quick ones. Light that is scattered by the ion follows each single swing of its atoms. X-rays that knock an electron out of the innermost shell of a carbon atom are quicker still: during this time no atom moves at all. Such a camera catches each ion in the form that it has at this instant.

With the *tert*-butyl ion the quick camera sees one carbon atom that is unlike all the others, the one with the plus sign. With the ion of our case it did not find such an atom [@olah1994]. The friends of model A did not accept these pictures at once. The bands were broad, and people argued about how to take them apart. Later measurements by others agreed.

So in the year 1982 there were five or six witnesses who had looked into the valley, each with another weakness. This is how a strong case looks. It is not one witness who cannot be wrong. It is many who cannot be wrong *in the same way*.

## Before you go on {#sec:nor-check-four}

::: figure fig:nor-check-five {fig=o3-14-check-five-kelvin width=1}
Three cations X, Y and Z, each with the temperature at which one line was still seen. The line shows the largest pass for a gap of 2,500 Hz.
:::

::: check chk:nor-cold
1. Read from @fig:nor-check-five the largest pass for X, Y and Z. For which of them may a pair of forms with a pass of 10 kJ/mol still be there?
2. A sample shows two lines at 100 K and one line at 150 K. Which model does this support, one form or two?
3. Your magnet is replaced by one that is four times as strong. How much smaller does the largest pass become at 5 K?
4. Why does a mean of 121 ppm speak against two classical forms, although it is one line?
:::
