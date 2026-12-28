---
title: Which Elements?
---

## An electron falls {#sec:lok-electron-falls}

The fourth letter came for free, nearly. While the beam was drawing the grey picture, a counter for X-rays stood beside it. For fast electrons do more than turn round or knock slow ones out. Now and then one of them hits an electron in the innermost shell of an atom and throws it out.

::: figure fig:lok-line {fig=m3-03-line-of-an-element width=1}
An inner electron leaves, another one falls into its place, and an X-ray carries the difference away. The atom is aluminium with 2, 8 and 3 electrons. A drawing, not to scale.
:::

The hole does not stay. An electron from the next shell falls in, and the energy that is left over leaves as an X-ray. How large it is depends on the pull of the nucleus, so on the element, and hardly at all on the neighbours of the atom. This is the staircase that Moseley climbed in 1913 [@moseley1913]. In S13 you drew it with the root of the frequency (@law:mos-line), and in A3 it became an energy (@eq:flm-moseley):

::: law law:lok-moseley (Moseley's rule as an energy) {evidence=xp:mos-ten-metals lean="none: an empirical law"}
The strongest X-ray line of an element with the proton number $Z$ has about the energy
$$E_\mathrm{ph} \approx \qty{10.2}{eV}\,(Z-1)^2.$$ {#eq:lok-moseley}
:::

The 10.2 is the step from the second level to the first in hydrogen, and one of the $Z$ charges is hidden behind the electron that stayed.

::: example ex:lok-aluminium-line (Where is aluminium?)
*Where does the rule put the line of aluminium, and how good is it?*

*Work it out.* $Z = 13$, so $E_\mathrm{ph} = 10.2 \times 12^2 = \qty{1469}{eV}$. The table has 1486.7 eV [@xraybooklet2026; @nistxray2026]. The rule is 1.2 percent too low.

*Is that good enough to name an element?* The neighbours are magnesium with 1254 eV and silicon with 1740 eV. They are more than 200 eV away, and the rule is wrong by 18. So yes.

*Look back.* For oxygen the rule gives 500 eV and the table 525, so it is 5 percent low. For a rule with one number in it, this is a good day's work. To name a line in earnest, take the table.
:::

::: figure fig:lok-moseley {fig=m3-03-moseley-again width=1}
The root of the energy against the number of the element, for sixteen elements [@xraybooklet2026]. The line is the rule @eq:lok-moseley, a model. The names of the elements from the plate stand beside their points.
:::

## The fourth letter {#sec:lok-fourth-letter}

::: figure fig:lok-al-o {fig=m3-03-aluminium-and-oxygen width=1}
The fourth letter: two peaks, at 525 and 1487 eV. The places are from the table [@xraybooklet2026]. The heights and the widths are a model and carry no message.
:::

The lower peak is oxygen, the higher one aluminium. No third peak stands above the noise. So the plate has aluminium and oxygen in it, and chromium oxide and quartz are out.

Can you say *how much*? The formula says that alumina is 47.1 percent oxygen by mass. But you must not read it from the heights. The X-ray of oxygen has a low energy, and the plate takes most of it back before it gets out. X-rays of 1000 eV, twice that of oxygen, already lose two thirds of their strength on 0.9 µm of alumina [@hubbell2004]. So programs correct for the way out, and for the light elements the correction is larger than the signal.

## The elements that are missing {#sec:lok-light}

Which element has the lowest line? Go down the staircase. Carbon has 277 eV. Below it the X-rays are so soft that hardly anything gets out of the sample and into the counter. And helium and hydrogen have no line at all: to have one, an atom needs an electron in the second shell that can fall.

Think about what this means for the bag of powder. $\ce{Al2O3}$, $\ce{AlO(OH)}$ and $\ce{Al(OH)3}$ differ by hydrogen, and hydrogen is silent. The three give *the same two peaks*. The number of oxygen atoms for one aluminium differs, 1.5, 2 and 3, but that is exactly the number that is hard to get.

So remember: *no peak* means "not found", and only for some elements does it mean "not there".

::: figure fig:lok-check-line {fig=m3-03-check-name-the-line width=1}
For @chk:lok-line. A white solid with three peaks. The places are from the table [@xraybooklet2026], the heights are a model.
:::

::: check chk:lok-line
1. Use the rule to name the three elements in @fig:lok-check-line. Turn it round first: $Z = 1 + \sqrt{E_\mathrm{ph}/10.2}$, with the energy in electronvolts.
2. The sample was covered with a film of carbon. Which of the three peaks does this make doubtful?
3. Write two solids that you know with these three elements or with two of them.
4. Would the balance in the oven help you to decide between your two solids?
:::
