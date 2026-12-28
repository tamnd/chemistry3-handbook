---
title: A Reaction with a Warm Heart
---

## Two questions, two tools {#sec:gba-two-tools}

Our rock has garnet, kyanite, feldspar and quartz, and it has dark mica too. Kyanite by itself tells us little. We want two numbers, so we need two reactions that crossed in this rock.

Which reactions are good? Imagine a reaction as a line on the map of temperature and pressure. On the line it is in balance. If the line stands upright, then the balance says "about 650 °C", whatever the pressure was. If the line lies flat, it says "about 0.9 GPa" and does not care much about the heat. A line somewhere between the two says a little about both, and that is worth less.

::: definition def:gba-geothermometer (Geothermometer) {lean="none: a definition, with nothing to prove"}
A **geothermometer** is a balance between minerals that depends strongly on temperature and only a little on pressure. From the recipes of the minerals one computes the temperature at which they were last in balance.
:::

::: definition def:gba-geobarometer (Geobarometer) {lean="none: a definition, with nothing to prove"}
A **geobarometer** is a balance between minerals that depends strongly on pressure. From the recipes and a temperature one computes the pressure at which they were last in balance.
:::

Both together are called a *thermobarometer*, and this is where the chapter has its name from. In the figures and in the plain text we also say "pressure gauge" for the second.

::: figure fig:gba-steep-or-flat {fig=e4-06-steep-or-flat interactive=steep-or-flat width=1}
Two reactions in one rock. The steep line is the trade of iron and magnesium between garnet and mica. The flat one is the reaction with feldspar that comes in the next section. Where they cross, both are satisfied. The lines are a model for our invented rock. In the moving figure you choose the change of the volume and see the line turn.
:::

## What makes a line steep? {#sec:gba-steep}

You know the answer from ice and steam. The slope of a line of balance is $\Delta S/\Delta V$ (@sec:ice-clapeyron, @eq:ice-clapeyron-s). So read it like this:

- *much* entropy and *little* volume give a steep line, a thermometer;
- *much* volume gives a flat line, a pressure gauge, unless the entropy is large too.

::: figure fig:gba-entropy-and-volume {fig=e4-06-entropy-and-volume width=1}
Entropy, volume and slope for five reactions of this chapter, for the moles in the equation as written, computed from [@robie1995].
:::

The unit needs a moment. One J/K over one cm³ is one MPa for each kelvin. The reactions in @fig:gba-entropy-and-volume have slopes of 1 to 2.5 MPa/K, up or down. An error of 50 °C moves them by about 0.1 GPa, and that is not much. All five are better pressure gauges than thermometers. This surprises many people for graphite and diamond. Its two numbers are both small, but only their ratio counts.

Look at the signs too. Andalusite becomes sillimanite with more entropy and *less* volume. So its line falls to the right in @fig:gba-three-fields. It is the only one in the table that does.

::: check chk:gba-thermometer-or-gauge
@fig:gba-check-thermometer-or-gauge has three invented reactions.

1. Compute the slopes.
2. Which one is the best thermometer, and which one the best pressure gauge?
3. K and M have slopes of the same kind. Their volumes in the table could each be wrong by 0.05 cm³. Which one would you trust?
:::

::: figure fig:gba-check-thermometer-or-gauge {fig=e4-06-check-thermometer-or-gauge width=1}
For the check above. The numbers belong to no real minerals.
:::

## A trade of iron for magnesium {#sec:gba-iron-magnesium}

Now we need a reaction with hardly any change of volume. The best idea is one in which nothing new is built. Two crystals only swap guests.

Iron and magnesium are such guests. Both ions have the charge 2+ and nearly the same size, so they can sit in the same seats. Garnet has seats for them, and so has biotite, the dark mica. If one magnesium ion goes from garnet to mica, one iron ion comes back. That is the way of cooling. Heat drives the trade the other way, and we write it in that direction:
$$ \ce{Fe3Al2Si3O12 + KMg3AlSi3O10(OH)2 <=> Mg3Al2Si3O12 + KFe3AlSi3O10(OH)2}. $$ {#eq:gba-trade}
On the left stand the iron garnet and the magnesium mica, on the right the magnesium garnet and the iron mica. The volume grows by only 2.45 cm³, less than one percent [@robie1995].

::: figure fig:gba-iron-magnesium-swap {fig=e4-06-iron-magnesium-swap width=1}
Cooling, told with eight seats in each crystal. Garnet gives magnesium away and takes iron. No seat stays empty and none is added. In a real rock the change is smaller than in this small picture.
:::

Magnesium costs less energy in the mica. In the cold nearly all of it sits there. When it gets hot, the entropy of mixing pushes towards an even spread, and more magnesium goes into the garnet. So the garnet of a hot rock is richer in magnesium than that of a cooler one, beside the same mica. You find the same rule in every trade of guests.

How do we put this into one number? For each crystal take the ratio of magnesium to iron. Then divide the ratio of the garnet by that of the mica:
$$ K_\mathrm{D} = \frac{(\ce{Mg}/\ce{Fe})_\text{garnet}}{(\ce{Mg}/\ce{Fe})_\text{mica}}. $$ {#eq:gba-kd}
It does not matter if you count grams or moles, as long as you do the same in both crystals. It also does not matter how much garnet the rock has.

## Two numbers from the oven {#sec:gba-two-numbers}

Tables of energy are not good enough here. The doubts of four large energies would swallow the small effect. So John Ferry and Frank Spear measured it directly in the 1970s. They kept small amounts of mica with much garnet at 0.207 GPa and between 500 and 800 °C. After 13 to 56 days they looked at how the mica had changed. Their points lie on a straight line [@wikipediagarnetbiotite2026]:
$$ \ln K_\mathrm{D} = -\frac{2109}{T} + 0.782. $$ {#eq:gba-thermometer}
Here $T$ is in kelvins. You know the form: it is $\ln K$ against $1/T$ from Volume P3, with one number for the enthalpy and one for the entropy. They took much garnet for a good reason. It changes slowly, so they let the quick mica do the work.

::: example ex:gba-two-ratios (A temperature from two ratios)
In our rock the microprobe finds magnesium to iron as 0.18 in the garnet and as 0.81 in the mica. The microprobe is a beam of electrons that makes a tiny spot of a crystal send out its X-rays. How hot was the rock?

*The trade.* $K_\mathrm{D} = 0.18/0.81 = 0.222$, and $\ln K_\mathrm{D} = -1.504$.

*The temperature.* From @eq:gba-thermometer $T = 2109/(0.782 + 1.504) = \qty{922}{K}$, which is 649 °C. We say 650.

*How exact?* If $K_\mathrm{D}$ is wrong by 5 percent, the temperature moves by 20 °C. That is the good part of the doubt.

*And the pressure?* The experiment was done at 0.207 GPa. What about 0.9 GPa? The slope of the line for a fixed recipe is about 23 MPa for each kelvin, and the next lines show why. So 0.69 GPa more shift the answer by 30 °C. For a thermometer this is little. In @exr:gba-two-lines you put it right.
:::

Where do the 23 MPa/K come from? For a real recipe the slope is $(\Delta S - R \ln K)/\Delta V$. The recipe brings its own entropy. For @eq:gba-trade the two numbers of the oven and our recipe give 57 J/K, and 57 over 2.45 is 23. The volume is a small difference of large ones, and the table gives even the iron mica a doubt of 0.5 cm³. So the slope can be 20 or 30. It is steep in any case.

## How warm was it in truth? {#sec:gba-how-warm}

@eq:gba-thermometer is simple because its crystals were simple: garnet with only iron and magnesium, mica with few other guests. Nature is less tidy. Garnet takes calcium and manganese. Mica takes aluminium and titanium. Each of them disturbs the trade a little. A list of the studies that measured or repaired this thermometer has twenty entries, from 1976 to 2003 [@wikipediagarnetbiotite2026].

One of the new versions says that it is right to within 25 °C. For rocks of one kind in Maine it gives 574 °C where an older one gave 530 °C [@holdaway1997]. So the same crystals can give answers 44 °C apart. The crystals did not change between the two papers. The model did.

For our simple version we shall carry a doubt of 75 °C. This number is our own choice, on the safe side. Keep it in mind: it will turn into kilometres.
