---
title: The shell
---

The shell has waited long enough. Its surface is a crowd of $\ce{Ca^2+}$ and $\ce{CO3^2-}$. All the time some of them leave and others arrive. Which stream is ahead?

What leaves does not depend on the water. What arrives does: a new bit of solid needs both ions, so the stream grows with the product of the two. When the streams are equal, this product has a fixed value, the [[solubility-product|solubility product]] $K_\mathrm{sp}$ of @law:sto-ksp. The number that compares the water with it is
$$ \Omega = \frac{[\ce{Ca^2+}]\,[\ce{CO3^2-}]}{K_\mathrm{sp}}. $$ {#eq:sea-omega}
This is the saturation ratio of @sec:sto-will-it-fall. For short we call it the [saturation]{.idx} of the water. Above 1 the solid can grow. Below 1 it dissolves (@fig:sea-pitted-shell).

::: figure fig:sea-pitted-shell {fig=p2-13-pitted-shell width=1}
Green arrows are ions that arrive, red ones are ions that leave. The thicker arrow wins. A drawing, not a photograph.
:::

One more thing we have to know. Calcium carbonate has two common crystals with the same formula, calcite and aragonite. Many shells and all reef corals that build today are made of aragonite, and it dissolves more easily. In this chapter $\Omega$ always is the one of aragonite.

::: example ex:sea-omega-today (Is the shell safe today?)
In the water near Hawaii in 2023 the calcium is $293.86 \times 35.00 = 10{,}285$ µmol/kg and the carbonate 215.4 µmol/kg. For aragonite at 25.75 °C and salinity 35, $K_\mathrm{sp} = 6.46\times10^{-7}$ [@jiang2015]. So
$$ \Omega = \frac{(\qty{10.285e-3}{})(\qty{215.4e-6}{})}{\qty{6.46e-7}{}} = \qty{3.43}{}. $$
The product is more than three times as large as it has to be. The shell does not dissolve.
:::

So answer 1 of the vote is wrong for this glass: an acid gas went in, and the shell is still safe. But is it as safe as before?

## Why carbonate falls {#sec:sea-why-carbonate-falls}

The calcium does not change. All depends on the carbonate. In @sec:the-gas-goes-in we read from one equation that it falls. That was a good guess and not yet a proof, because several reactions go on at the same time. Here is the proof, and it needs no calculus.

::: derivation der:sea-why-carbonate-falls (More carbon dioxide, less carbonate)
The amounts are pure numbers again. Write $x$ for $[\ce{CO2}]$, $y$ for $[\ce{CO3^2-}]$ and $z$ for $[\ce{HCO3-}]$. First leave out borate and the ions of water.

1. *The equilibrium of @rxn:sea-main holds:* $z^2 = K\,x\,y$, with $K = K_1/K_2$.
2. *The alkalinity is fixed:* $z + 2y = A$. The gas brings no charge.
3. *Let $x$ grow, and suppose that $y$ does not fall.* Then by 2, $z$ cannot grow, and so $z^2/y$ cannot grow. But by 1, $z^2/y = K x$, and this did grow. The two do not fit together. So $y$ must fall.
4. *By how much?* Take a change so small that percentages add. By 1, twice the percentage of $z$ is the sum of those of $x$ and $y$. By 2, what $z$ gains is twice what $y$ loses. Put the second into the first, and
$$ \frac{\Delta y}{y} = -\,\frac{1}{1 + 4y/z}\;\frac{\Delta x}{x}. $$ {#eq:sea-fall}
With $y = 215$ and $z = 1776$ the factor is $1/1.485 = 0.67$.
5. *Now put the borate back.* Suppose that $x$ grows by a factor $q^2$ and $y$ stays. Then $K_1K_2 = h^2y/x$ says that $h$ grows by the factor $q$, and $z = K_1x/h$ grows by $q$ too. Borate and hydroxide shrink, but at most by the factor $q$. In sea water $z$ is 1776 and those two are 98 together. The gain is far larger than the loss, so there would be more charge than the gap has room for. To bring the charge down, $h$ must grow more, and then $y = K_1K_2\,x/h^2$ is smaller than before. Again carbonate falls.
:::

::: lean der:sea-why-carbonate-falls
**A computer checked this.** Lean checked that carbonate falls, with the borate in the account, and for a change of any size. It needed one condition: at the start, hydrogencarbonate must be at least as much as borate, hydroxide and the free protons together. In the sea it is 18 times as much. Lean did not check the percentages of step 4.
:::

With borate in the account the factor is 0.62 and not 0.67, because borate takes a part of the protons. So keep one sentence. **1 percent more carbon dioxide in the air gives 0.6 percent less carbonate in the water.** The total carbon grows by 0.10 percent in the same change, and the pH falls by 0.0035.

This decides the vote. Answer 2 said that more carbon means more carbonate. It has the wrong sign. @fig:sea-seesaw shows both curves.

::: figure fig:sea-seesaw {fig=p2-13-seesaw width=1}
Carbon dioxide and carbonate when the total carbon grows and the alkalinity stays at 2305 µmol/kg. One goes up when the other goes down. Computed for 25.75 °C.
:::

There is a short way to remember it. Take the sum $A = z + 2y$ and subtract $C_\mathrm{T} = x + y + z$. What is left is $y - x = A - C_\mathrm{T}$. (Here $A$ is the part of the alkalinity that belongs to the carbon. In the example it is 2206 and not 2305, because borate and hydroxide have the other 98. So the lead is $2206 - 2002 = 204$.) The gas raises $C_\mathrm{T}$. It leaves $A$ as it is, or with borate in the water raises it by less than a third as much. So the lead of carbonate over carbon dioxide shrinks. In the figure the two curves come closer.

## How far down? {#sec:sea-how-far-down}

Now we can follow the shell through time. Keep the water at 25 °C, salinity 35 and alkalinity 2305 µmol/kg, and change only the air above it.

| $p\ce{CO2}$, µatm | when | pH | carbonate, µmol/kg | $\Omega$ |
| --- | --- | --- | --- | --- |
| 282 | the air of 1800 | 8.16 | 262 | 4.2 |
| 330 | the sea near Hawaii in 1988 | 8.11 | 239 | 3.8 |
| 406.5 | the same place in 2023 | 8.04 | 211 | 3.3 |
| 560 | twice the air of 1800 | 7.92 | 170 | 2.7 |
| 800 | if it goes on | 7.79 | 132 | 2.1 |

The whole curve is in @fig:sea-omega-against-co2.

::: figure fig:sea-omega-against-co2 {fig=p2-13-omega-against-co2 width=1}
The saturation of warm sea water against the carbon dioxide above it, computed at 25 °C. In the red strip aragonite dissolves. The line meets it near 1970 µatm.
:::

The curve says two things. The first calms: in warm water the air would need more than four times its carbon dioxide of today before the shell dissolves. The second does not: from 1800 to 2023 the saturation went from 4.2 to 3.3, so one fifth of it has gone. (The real water of 2023 was a little warmer than 25 °C, and this is why the example above has 3.4.)

And warm water is the best case. Cold water holds more gas. Put the same water at 2 °C under the air of today, and the model gives $\Omega = 1.4$. This is what ships find: in many places near the poles the surface is below 1.5 [@jiang2015]. There the margin is small.

## What does a shell do near 1? {#sec:sea-near-one}

Near the Antarctic there are sea butterflies, small snails that swim. The young ones are 0.3 mm long. Their shells are of aragonite. Researchers put living ones into waters with different saturation and looked at the shells after 14 days [@bednarsek2014]. @fig:sea-shell-loss has the result.

::: figure fig:sea-shell-loss {fig=p2-13-shell-loss width=1}
How much of the shell was gone after 14 days, as the authors estimate it. The bars show one standard deviation. Data of the second table of Bednaršek and others [@bednarsek2014].
:::

Nobody can weigh what such a small shell has lost. The researchers looked at it with an electron microscope and measured how much of its surface was damaged. The loss is computed from this area, with a depth that they assumed.

Look at the middle column. At a saturation of about 1 our rule says that nothing happens. But 7 percent of the shell was gone, with an error of 4. A part of this may come from the water, because its saturation went up and down, $1.06 \pm 0.2$, and at times it was below 1. The authors see another part. The rule speaks of the whole water and a clean crystal. A living shell has weak spots, and the water between its layers is not the water of the bottle. The rule tells you where to look. It does not tell you everything about an animal. To build is also more work in such a water, and nothing of this is in $\Omega$.

## The place where it dissolves already {#sec:sea-deep}

You do not have to wait for another century to see a shell dissolve. You can let it sink. On 28 and 29 December 2023 the ship closed its bottles at 15 depths, down to the bottom [@hotbottles2025]. From the two counts of each bottle we compute $\Omega$. This time the constants also need the pressure [@orr2015]. @fig:sea-depth-profile is the way down.

::: figure fig:sea-depth-profile {fig=p2-13-depth-profile width=1}
The saturation of aragonite under the ship of cruise 348 [@hotbottles2025]. Left the upper kilometre, right the whole way down. In the red strip aragonite dissolves. One dbar of the instrument is taken as one metre.
:::

Down to 100 metres the water is well mixed, and all is as at the surface. Then the saturation falls, and it passes 1 at about 460 metres. From there on down it is about 0.6. A shell that sinks past this depth is in water that takes it apart.

Why is it so different down there? Three causes work together. Follow the bottle from 600 metres. At 25 °C under the air of the year 1800, this water would have $\Omega = 4.2$.

*Cold.* The water has 5.5 °C, and cold water took in more gas when it was last at the surface. Under the same old air this brings $\Omega$ down to 2.2.

*Breath.* Everything that dies above sinks and is eaten on the way, and those who eat it breathe out carbon dioxide, which stays there. It is the same main reaction, driven by breath and not by chimneys. With the carbon that the ship found in the bottle, $\Omega$ is 0.7.

*Pressure.* Dissolved ions take less space than the solid with its water around, so a high pressure helps the solid to dissolve. At 600 metres this does little, from 0.69 to 0.61. At 4500 metres it decides: without the pressure $\Omega$ would be 1.2 there, and with it, it is 0.5.

So the sea has a floor for shells, a depth below which they do not last. When more gas goes in from above, this floor comes up.

::: check chk:the-shell
1. A water has 10.3 mmol/kg of calcium and 60 µmol/kg of carbonate. Is $\Omega$ of aragonite above 1 at 25 °C, where $K_\mathrm{sp} = 6.48\times10^{-7}$?
2. The carbon dioxide of the air grows by 5 percent. By how much does the carbonate change, about?
3. Why does $\Omega$ hardly depend on the calcium, though calcium stands in its formula?
4. In step 3 of the proof, which law stops $z$ from growing?
:::
