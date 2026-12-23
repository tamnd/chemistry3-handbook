---
title: What is in the glass
---

You cannot see what is in sea water. Everybody who has swum in the sea knows that it is salty. How much salt is that? A glass of 250 mL holds 256 g of sea water, because a litre weighs 1.025 kg. In one kilogram there are 35.2 g of salt [@ioc2010], so
$$ m = \qty{0.256}{} \times \qty{35.2}{} = \qty{9.0}{}\ \text{g}. $$
That is a teaspoon and a half. If you could take away all the water and nothing else, this would lie on the bottom. @fig:sea-salt-in-a-glass sorts it.

::: figure fig:sea-salt-in-a-glass {fig=p2-13-salt-in-a-glass width=1}
The salt of one glass, sorted by its ions. The bar has the 9.0 g to scale. Six ions have 99.4 percent of the mass. Everything else is the black line at the end. Numbers from the Reference Composition [@ioc2010].
:::

Six kinds of ion are nearly everything. Chloride and sodium come first, as in your kitchen salt. Sulfate, magnesium, calcium and potassium follow. The shell takes its calcium from here, and there is plenty.

But where is the other half of the shell, the carbonate? It is in the thin black line, 0.06 g together with everything else. So is the carbon dioxide. Our whole question is about this line, and a bar with a normal scale cannot show it. @fig:sea-ion-bars uses a scale where each step up means ten times as much.

::: figure fig:sea-ion-bars {fig=p2-13-ion-bars width=1}
All solutes of the Reference Composition [@ioc2010], in millimoles for one kilogram of sea water. Each line on the scale is ten times the one below. In colour are the solutes that can take a proton or give one: the family of carbon dioxide, and boric acid $\ce{B(OH)3}$ with its ion, borate $\ce{B(OH)4-}$.
:::

Look at the coloured bars. They stand far down on the scale. For each carbonate ion there are 43 calcium ions and 2300 chloride ions. For each molecule of dissolved carbon dioxide there are 180 hydrogencarbonate ions, $\ce{HCO3-}$. Remember these three ratios. They come back in the next sections.

## One sea, one recipe {#sec:sea-one-recipe}

Does this recipe hold for *your* beach? A sea near a river tastes less salty, and a warm bay with little rain tastes more so. The amount of salt in a kilogram is the [salinity]{.idx} of the water, $S$. For the open sea it is near 35, which means 35 grams in a kilogram. (The exact definition uses the electric current that the water lets through, and 35 on that scale is 35.165 g [@ioc2010].)

Think about what rain does. It adds water, and no ions. What the sun does is the same thing backwards: water leaves, the ions stay. Both change the amount of *all* ions by the same factor, so the shares of the ions stay as they were (@fig:sea-same-ratio).

::: figure fig:sea-same-ratio {fig=p2-13-same-ratio width=1}
Rain and sun change how much salt a kilogram of water holds. They do not change what the salt is made of. The three amounts are examples.
:::

This is handy. Measure one number, the salinity, and you know the calcium: it is $293.86\,S$ in micromoles for a kilogram [@jiang2015]. With $S = 35$ this is 10,285 µmol/kg, or 10.3 mmol. The rule holds for the six large ions of the open sea. It does not hold for the carbon in the coloured bars, because living things and the air take carbon out and put it in. The carbon we must measure.

In this chapter each amount belongs to *one kilogram of sea water*, as sea chemists do it. A litre of water grows when it gets warm, and a kilogram stays a kilogram.

## The small gap {#sec:sea-small-gap}

Now do the account of the charge, as in @lab:sol-charge-balance. There you found that plus and minus are equal, in the sea as in a bottle of mineral water. This time we do it in two steps, and the order matters.

First take only the ions that do not care about acids. $\ce{Na+}$ and $\ce{Cl-}$ stay what they are, whether the water is sour or not. The same holds for $\ce{Mg^2+}$, $\ce{Ca^2+}$, $\ce{K+}$, $\ce{Sr^2+}$ and $\ce{Br-}$, and near enough for $\ce{SO4^2-}$ and $\ce{F-}$. For one kilogram the table gives

| charge | ions | mmol |
| --- | --- | --- |
| plus | $\ce{Na+}$, $\ce{Mg^2+}$, $\ce{Ca^2+}$, $\ce{K+}$, $\ce{Sr^2+}$ | 605.55 |
| minus | $\ce{Cl-}$, $\ce{SO4^2-}$, $\ce{Br-}$, $\ce{F-}$ | 603.25 |

They are not equal! The plus side is ahead by \qty{2.30}{mmol}. It is a small gap, 0.4 percent. But a glass of sea water does not give you an electric shock. Something else must carry 2.30 mmol of minus charge, and @fig:sea-charge-gap shows what.

::: figure fig:sea-charge-gap {fig=p2-13-charge-gap width=1}
The account of charge for one kilogram of sea water, in millimoles. The gap at the right end is filled by ions that can take a proton. Carbonate counts twice, because it has two charges.
:::

The gap is filled by the ions that *can* take a proton: hydrogencarbonate, carbonate twice, borate, and a trace of hydroxide. Their sum is $1.72 + 0.48 + 0.10 + 0.01 = 2.31$, and with more digits exactly 2.304, the gap.

Now read this backwards. The big ions fix the size of the gap. Nothing that carbon dioxide does can change the number of sodium ions. So whatever the gas does, and as long as the shell neither grows nor dissolves, the ions that fill the gap must always add up to 2.30 mmol of charge. They can trade places with each other. They cannot change their sum. (A shell that dissolves brings $\ce{Ca^2+}$ and makes the gap larger. @sec:sea-two-knobs follows this.)

@fig:sea-three-views-sea puts the shell into this water. The rest of the chapter plays on this small stage.

::: figure fig:sea-three-views-sea {fig=p2-13-three-views-sea width=1}
The shell in the glass, in three views. Ions leave the solid and ions come back. The number $\Omega$ in (c) says which of the two is ahead. You will meet it again in @sec:the-shell.
:::

::: check chk:what-is-in-the-glass
1. A glass of water comes from a bay where it rained an hour ago. Its salinity is 28. How much calcium is in one kilogram?
2. Sulfate has 0.70 g in the glass and magnesium only 0.33 g. Which of the two has more ions?
3. Somebody pours a few drops of hydrochloric acid into the sea water. What happens to the gap, and which ions will feel it?
:::
