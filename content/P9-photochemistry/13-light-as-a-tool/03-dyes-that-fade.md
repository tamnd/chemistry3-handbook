---
title: Dyes That Fade
---

A red curtain has hung in the sun for ten summers. The folds that lay in the shade are still red. The rest is pink. Nobody wanted this, and still it is a picture: the curtain has written down where the light was. *Can one draw with it on purpose?*

## Prints from petals {#sec:lgt-petals}

One can, and it was tried early. In 1816 Henri August Vogel in Paris took the colours of red carnations, violets and corn poppies. Behind blue glass they turned white in a few days. Behind red glass they did not change in the same time [@wikipediaanthotype2026]. Think about this with the first rule of Chapter 1 (@law:mea-only-absorbed-light). A red colour looks red because it takes the other colours and throws red back. So red light cannot do anything to it.

From 1839 on John Herschel in England tried the juices of many plants on paper, and he described the prints in 1842. In 1845 Mary Somerville wrote to him about her own trials, and he brought her letter before the Royal Society with her name on it [@wikipediaanthotype2026]. Such a print is called an *anthotype*, a picture from flowers. It needs days, and it cannot be fixed. The light that you need to look at it goes on with its work.

::: figure fig:lgt-leaf {fig=p9-13-leaf-on-a-print width=1}
How a print with plant juice should look. Under the leaf the paper keeps its colour, and around it the colour has faded. This is a drawing. We will put a photograph here when a person has made such a print and gives it to us.
:::

## How many photons for one dye? {#sec:lgt-bleach}

A film needs four photons for a billion atoms. What does a print need? Let us count. The yield of bleaching is, like every yield (@sec:qyd-four-yields),

$$ \Phi_\mathrm{bl} = \frac{\text{dye molecules that lose their colour}}{\text{photons that the dye takes}} . $$ {#eq:lgt-bleach}

::: example ex:lgt-cabbage-print (A yield from a sheet of paper)
*The question.* A sheet is coloured with the juice of red cabbage, so that it takes 90 percent of the green light. It fades in some days. How large is the yield?

*Guess first.* One in ten, one in a thousand, or less?

*Work.* To take 90 percent the layer needs the absorbance $A = 1$ (@def:sol-absorbance). We assume that its dye has $\varepsilon = 20{,}000$ L/(mol cm), as many strong dyes have. The amount of dye on a square centimetre is $A/\varepsilon$, turned into square centimetres:
$$ \frac{1}{20{,}000\ \mathrm{L/(mol\,cm)}} \times \frac{1\ \mathrm L}{1000\ \mathrm{cm^3}} = 5 \times 10^{-8}\ \mathrm{mol/cm^2} $$
Now the light. We assume a summer day that brings $3.7 \times 10^{-3}$ mol of visible photons to each square centimetre. This is as much as 5.2 hours of full sun. So for each dye molecule there arrive
$$ \frac{3.7 \times 10^{-3}}{5 \times 10^{-8}} \approx 75{,}000 \ \text{photons in a day.} $$
The dye takes only a part of them, because it takes only some colours. If the sheet fades in five days, and if the dye takes a quarter of all the photons, then $5 \times 75{,}000 / 4 \approx 90{,}000$ photons are needed to bleach one molecule. The yield is about $10^{-5}$.

*Look back.* Our sheet, our day and our quarter are guesses, so the result is good to a factor of ten and not better. But the message is safe. One photon in a hundred thousand does it, more or less. All the others end as heat.
:::

Is this a bad dye? No, it is a good one. A dye that gave its colour away for each hundredth photon would be gone in minutes. A flower or a cloth can only be coloured because its dye takes a photon, warms up a little, and is ready again a moment later. So a yield of $10^{-5}$ is a sign of quality for the curtain, and the reason why a print takes days.

What happens to the one that does not come back? There are two common ways. The excited dye loses an electron or gets one, and the odd molecule that is left reacts on. Or it turns its spin and hands its energy to oxygen, and the singlet oxygen attacks a dye molecule (@sec:aft-next). In both cases the row of double bonds is cut. A shorter row does not take visible light any more. *Bleached* does not mean that the molecule is gone. It means that you do not see it any more.

## The dark fades too {#sec:lgt-dark-fades}

Before you blame the light, look at the strip that stayed in the drawer. Plant colours also fade by themselves, with water, warmth and air.

A team in Romania followed water from red cabbage for ten days at 25 °C, one bottle in light and one in the dark [@hututui2026]. They had made it sour, so it was red and not blue. @fig:lgt-fades has the results.

| Day | in light, mg in 100 g | share | in the dark, mg in 100 g | share |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 74.3 | 1 | 74.8 | 1 |
| 5 | 44.7 | 0.60 | 58.2 | 0.78 |
| 10 | 38.5 | 0.52 | 49.4 | 0.66 |

: The colour that is left, from the text of the paper. Milligrams of dye, counted for 100 g of cabbage. The shares are ours.

::: figure fig:lgt-fades {fig=p9-13-why-a-curtain-fades width=1}
The dye of red cabbage in water at 25 °C. Dots: measured, one bottle in light and one in the dark [@hututui2026]. Curves: a model with one rate constant each, 0.073 and 0.046 for a day, as the authors give them. The band between the curves is the share that belongs to the light.
:::

Two streams leave, one that needs light and one that does not. Their rate constants add up (@der:jab-shares). So the light by itself has $0.073 - 0.046 = 0.027$ for a day. *Even in the light the larger part of the loss came from the dark reaction.* Whoever looks only at the bottle in the window would blame the light for all of it.

Be careful with this small set. It is one bottle of each kind. The paper does not say how strong the light was, or we did not find it. And the points do not lie well on the curves, as you see: the loss is faster at first and slower later. The set says that a comparison in the dark is needed. It does not tell you what your sheet of paper will do.

::: figure fig:lgt-check-who {fig=p9-13-check-who-faded width=1}
For @chk:lgt-who. Four strips of the same red cloth after a month. Each lay in another place.
:::

::: check chk:lgt-who
Four strips of one cloth lay for a month in four places (@fig:lgt-check-who).

1. Which two strips do you compare to find what light does?
2. Strip C lay behind red glass and strip B behind clear glass. Why did C fade less?
3. Strip D lay in light, but in a jar without air. It kept its colour. Which of the two ways of this section does this speak for?
4. Somebody says: "Light destroys the cloth." Say it better, in one sentence.
:::

*Who takes the photon?* The dye. *The first step?* A bond in its row is cut, once in a hundred thousand photons or so. *What makes it large?* Nothing. There is no gain at all, and only patience helps. You can try it in the lab at the end of this chapter.
