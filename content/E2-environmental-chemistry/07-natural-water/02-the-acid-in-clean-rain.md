---
title: The Acid in Clean Rain
---

## A glass that stands open {#sec:rvr-open-glass}

Think of the purest water that a laboratory can make. In a closed bottle without any air it has pH 7.0 at 25 °C. Now somebody opens the bottle and goes to lunch. An hour later the pH is a good deal lower, and nobody has put anything in.

Something came in by itself. The air over the water has 425.6 molecules of carbon dioxide in a million [@noaaaggi2026], and some of them go into the water. There a few of them meet a water molecule and turn into an acid, which gives a proton away. @fig:rvr-co2-drop shows the three steps.

::: figure fig:rvr-co2-drop {fig=e2-07-co2-goes-into-a-drop width=1}
What the carbon dioxide does at the edge of a drop. Some molecules dive in, most of these stay as they are, and a few give a proton to the water. All steps go both ways at once. A drawing: in a real drop millions of water molecules stand round each of them.
:::

Rain has all the time that it needs for this. A drop is small and falls for minutes. So your prediction has its answer: clean rain is a little *below* 7. How much below? You can compute it from two constants. We did this in P2 (@ex:pro-rain) as one example among others. Here it is the foundation for all that follows, so we do it slowly.

::: derivation der:rvr-root (The hydrogen ions of a water that has nothing else in it)
Three things are true in the drop at the same time.

*The gas.* Henry's law (@law:mvl-henry) gives the carbon dioxide in the water from its pressure $p$ in the air, $[\ce{CO2}] = K_\mathrm{H}\,p$. In this chapter $K_\mathrm{H}$ is counted in mol/(L atm), because the papers on water do so.

*The acid.* Some of it gives away a proton, $\ce{CO2 + H2O <=> H+ + HCO3-}$, with
$$ K_\mathrm{a} = \frac{[\ce{H+}]\,[\ce{HCO3-}]}{[\ce{CO2}]} . $$

*The charge.* The drop has no charge as a whole. Each $\ce{H+}$ has its $\ce{HCO3-}$. So $[\ce{H+}] = [\ce{HCO3-}]$. The hydroxide is left out: at pH 5.6 there is less than one of it for each 600 hydrogen ions.

Put the first and the third into the second, and the drop gives up its secret:
$$ [\ce{H+}]^2 = K_\mathrm{a}\,K_\mathrm{H}\,p . $$ {#eq:rvr-rain}
:::

::: example ex:rvr-clean-rain (The pH of clean rain)
What is the pH of rain in the air of 2025? And what was it around 1750, when the air had 278 ppm? At 25 °C, $K_\mathrm{H}$ is 0.0345 mol/(L atm) [@sander2023] and $K_\mathrm{a}$ is $4.45\times 10^{-7}$.

A guess first. The air has little of this gas, and the acid is a weak one. Will it come to pH 6.9, or 6, or 5?

The sum. The pressure is $425.6\times 10^{-6}$ atm, so
$$ [\ce{CO2}] = 0.0345 \times 425.6\times 10^{-6} = 14.7\times 10^{-6}\ \mathrm{mol/L}, $$
$$ [\ce{H+}] = \sqrt{4.45\times 10^{-7} \times 14.7\times 10^{-6}} = 2.56\times 10^{-6}\ \mathrm{mol/L}. $$
The pH is 5.59. With 278 ppm you get $2.07\times 10^{-6}$ mol/L and pH 5.68.

*What this means:* clean rain has 26 times as many hydrogen ions as pure water. It is sour by itself, and it was sour before the first chimney. All the new carbon dioxide has moved the pH by less than a tenth.
:::

## One in seven {#sec:rvr-one-in-seven}

Look once more at the two numbers of the example. A litre of rain has taken up 14.7 µmol of carbon dioxide that stays as it is, and 2.56 µmol more that has turned into ions. So of seven molecules that dived in, one has split (@fig:rvr-one-in-seven). The other six swim about as a dissolved gas, as oxygen does.

::: figure fig:rvr-one-in-seven {fig=e2-07-one-in-how-many width=1}
Of 100 molecules of carbon dioxide that a drop of clean rain has taken up, 85 stay as they are. Fifteen have become a hydrogencarbonate ion and a hydrogen ion. Calculated, for the air of 2025 at 25 °C.
:::

This share is not fixed. In a stronger soda, one in hundreds splits. In thinner water it is more. You met this in P2: the thinner a weak acid, the larger the part that splits (@sec:pro-more-water).

And think of how thin all this is. For one hydrogen ion there are more than twenty million water molecules. No tongue finds it. But a river has time, and a mountain cannot move out of the way.

## Four times the gas, twice the acid {#sec:rvr-root}

@eq:rvr-rain has a square in it, so the hydrogen ions grow with the *root* of the pressure. Four times the gas gives twice the hydrogen ions, and this moves the pH by 0.30.

::: figure fig:rvr-rain-slider {fig=e2-07-rain-from-seven-to-five-six width=1 interactive=rain-with-a-slider}
The pH of water that has nothing in it but the carbon dioxide of the air. Each step to the right is a factor of ten. The dots are the air of 1750 and of 2025 and the air in a soil with 2 percent of the gas. In the moving figure you set the gas yourself. Calculated with @eq:rvr-rain at 25 °C.
:::

| Where | CO₂, ppm | pH |
| --- | ---: | ---: |
| the air of 1750 | 278 | 5.68 |
| the air of 2025 | 425.6 | 5.59 |
| twice the air of 1750 | 556 | 5.53 |
| four times the air of 1750 | 1112 | 5.38 |
| the air in a soil, 2 percent | 20,000 | 4.76 |
| pure CO₂ at 1 atm, as over a flat soda | 1,000,000 | 3.91 |

So carbon dioxide by itself does not make *acid rain*. To get the rain from 5.6 down to 4.3 with it, you would need 400 times as much of it in the air. Something else did that (@sec:rvr-two-acids). The new carbon dioxide does change the pH of the sea, and there a tenth counts for much. Chapter 8 goes into that.

## Is 5.6 a border? {#sec:rvr-no-border}

The environmental office of the USA writes that normal rain has a pH of about 5.6 and that acid rain mostly lies between 4.2 and 4.4 [@epa2026]. It is easy to make a border out of the first number: above it clean, below it not. Nature does not know this border. Butler and Likens give a pH of 5.1 to 5.2 for rain that is far from people [@butler2012]. (We read the summary.) The sea, volcanoes and plants give off small amounts of other acids, too. And the wind can lift dust. Where the dust has limestone in it, it takes the acid away, and rain above pH 6 falls from a sky that nobody would call cleaner. In 2024 the grid of the American rain network has 6.1 for Minneapolis and 5.2 for the forest of Hubbard Brook in New Hampshire [@nadp2026].

So 5.6 is not a border. It is a sum: the pH of water *if* the air had nothing in it but carbon dioxide. Such a sum is worth much. When a measured pH lies elsewhere, you know that something else is in the rain, and you can go and look for it.

::: check chk:rvr-rain
Use @fig:rvr-check-rain.

1. Read the pH of clean rain in the last ice age, when the air had 190 ppm.
2. A closed bottle of pure water has pH 7.0. Somebody opens it, waits for an hour and closes it again. Does the pH go back to 7?
3. How much carbon dioxide would the air need for a clean rain of pH 5.0? Read it off, and then compute it.
:::

::: figure fig:rvr-check-rain {fig=e2-07-check-rain width=1}
For @chk:rvr-rain. The same line as in @fig:rvr-rain-slider, on squared paper and without its dots. Calculated.
:::
