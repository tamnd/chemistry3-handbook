---
title: The shift
---

The gas from the tube has hydrogen in it, and it also has carbon monoxide. For ammonia the carbon monoxide must go. You could try to take it out. The better idea is to let it work once more.

## One more hydrogen {#sec:rfm-one-more}

::: definition def:rfm-water-gas-shift (Water-gas shift) {lean="none: a definition, with nothing to prove"}
The **water-gas shift** is the reaction of carbon monoxide with steam to carbon dioxide and hydrogen:
$$ \ce{CO + H2O <=> CO2 + H2} , \qquad \Delta H^\circ = \qty{-41.2}{kJ/mol} , \quad \Delta S^\circ = \qty{-42.1}{J/(K.mol)} . $$ {#eq:rfm-shift}
:::

An oxygen atom moves over from water to carbon monoxide. The water has lost its oxygen, and what stays is hydrogen. In the end the plant gets this hydrogen out of *water*. That was the second place in the picture on the first page.

Now look at the signs again. Both are minus, and that is the opposite of reforming. The heat votes for "go", and the entropy votes for "stay". So the shift wins in the cold. With @eq:rfm-turning the turning temperature is 705 °C, and the products win below it. (With the heat capacities it is about 820 °C. The line of the shift lies so flat that a small fault in its height moves the crossing far.)

Two molecules go in, and two come out. So the pressure can do nothing here. In the law
$$ K = \frac{p_{\mathrm{CO_2}}\; p_{\mathrm{H_2}}}{p_{\mathrm{CO}}\; p_{\mathrm{H_2O}}} $$ {#eq:rfm-shift-law}
twice the pressure makes the top four times as large, and the bottom as well. The fraction stays what it was.

The reaction is old. Felice Fontana found it in 1780, when nobody had a use for it. For a long time after that people made their hydrogen from steam and iron, and the iron turned into iron oxide on the way. Only when the ammonia plants came and wanted much hydrogen at a low price did the shift get its place [@wikipediawatergasshift2026].

## Hot and quick, or cool and complete {#sec:rfm-hot-or-cool}

::: figure fig:rfm-shift-equilibrium {fig=t4-03-shift-equilibrium width=1}
The constant of the shift. Each line of the grid stands for ten times as much. Above the dark line the products win.
:::

At 850 °C, in the tube, $K$ is 0.91 (@fig:rfm-shift-equilibrium). Much of the carbon monoxide stays what it is. At 400 °C it is 12, and at 200 °C it is 236. So the plant should do the shift as cold as possible.

But in the cold everything is slow. That is the old quarrel of chemistry: *for the equilibrium it should be cool, and for the clock it should be hot.* A catalyst helps the clock, and it cannot change the equilibrium. Every catalyst has its own lowest temperature at which it still works fast enough.

There is a second difficulty. The shift makes heat. If the bed loses none, the gas gets hotter while it reacts, and by getting hotter it spoils its own equilibrium.

::: figure fig:rfm-two-beds {fig=t4-03-two-beds-in-a-row width=1}
The gas of the tube on its way through two beds. The temperatures stand above, and the carbon monoxide stands below.
:::

The answer has two beds and a cooler between them (@fig:rfm-two-beds). The first bed is hot. It has iron oxide with some chromium oxide, works between 310 and 450 °C, and takes most of the carbon monoxide quickly. Then the gas is cooled. The second bed has copper, works between 200 and 250 °C, and takes most of the rest. Less than one percent of carbon monoxide is left [@wikipediawatergasshift2026].

Why not only the cool bed? Copper works at 200 °C, and it suffers when it gets too hot: its small grains grow together. If all the gas of the tube reacted there, the bed would warm itself up to almost 300 °C. The first bed takes away the great heat, so that the second one can stay cool. Copper is also harmed by sulfur, more than iron oxide is.

::: example ex:rfm-two-beds (How warm does the first bed get?)
*The question.* The gas of @ex:rfm-tube-at-25-bar goes at 350 °C into the first bed. It leaves with 0.135 mol of carbon monoxide. How hot is it then? The heat capacity of all the gas is 191 J/K here, the shift gives 38.2 kJ/mol at 400 °C, and no heat is lost. Is it at rest?

*The carbon monoxide that reacted.* $0.491 - 0.135 = 0.356$ mol.

*The heat.* $0.356 \times 38.2 = 13.6$ kJ.

*The rise.* $13{,}600 / 191 = 71$ K. So the gas leaves at 421 °C.

*Is it at rest?* Now there is $0.311 + 0.356 = 0.667$ mol of carbon dioxide, $2.717 + 0.356 = 3.073$ mol of hydrogen, and $1.887 - 0.356 = 1.531$ mol of steam. The volume and the pressure cancel, so moles are enough:
$$ \frac{\qty{0.667}{} \times \qty{3.073}{}}{\qty{0.135}{} \times \qty{1.531}{}} = \qty{9.9}{} . $$
At 421 °C the constant is 9.9. It fits.

*Look back.* Rise and equilibrium belong together. More reaction means more heat, and more heat means less reaction. The bed finds the one temperature where both agree.
:::

Do you see the pattern? A reaction that takes heat needs a fire along the whole way. A reaction that gives heat needs a rest and a cooler. In Chapter 4 the ammonia bed has the second pattern, and in Chapter 6 the bed for sulfur trioxide has it four times in a row.

::: figure fig:rfm-check-one-bed {fig=t4-03-check-one-bed width=1}
Check question. The carbon monoxide that is left, if the gas of the tube comes to rest at the temperature on the lower axis.
:::

::: check chk:rfm-shift
1. A plant has only one bed, and the gas leaves it at 400 °C. Read from @fig:rfm-check-one-bed how much carbon monoxide is left. How much would it be at 250 °C?
2. Somebody proposes to raise the pressure so that more carbon monoxide reacts in the shift. What do you say?
3. Somebody else proposes more steam. Does this help? Look at @eq:rfm-shift-law.
4. Reforming needs heat, and the shift goes far only when it is cool. Why does a plant not put both catalysts into one tube at 600 °C?
:::
