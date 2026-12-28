---
title: The long way through the product
---

The first layer of spinel lies between the two grains, and it parts them. If nothing went through it, the reaction would now be over, with a skin of a few cells. But the skin does grow. In a volcanic rock from Germany a crystal of aluminium oxide was found with a whole coat of spinel around it [@schuster2023]. So something walks through the wall. Who?

## Who walks? {#sec:mks-who-walks}

The two oxides have three kinds of ions: $\ce{Mg^2+}$, $\ce{Al^3+}$ and $\ce{O^2-}$. The oxide ions are the largest ones, and they form the frame of all three crystals. They stay. Only at the side of the aluminium oxide do their layers shift into another stacking [@li2018spinel]. The small metal ions walk, from one empty place to the next (@def:vac-vacancy).

They walk in *opposite* directions. Magnesium ions go to the side of the aluminium oxide, and aluminium ions go to the side of the magnesium oxide [@li2018spinel]. And they have to keep an account. A magnesium ion carries two charges and an aluminium ion three. If one of each went, each trip would leave one charge too many on one side. A few such trips, and the field would hold everybody back. So three magnesium ions go one way while two aluminium ions go the other way. This makes six charges in each direction (@fig:mks-pass).

::: figure fig:mks-pass {fig=m2-12-ions-pass-each-other width=1}
Three go to the right, two go to the left, and six charges go each way. The oxide ions of the frame are not drawn.
:::

What happens at the two ends? Write both equations and check them.
$$ \ce{2 Al^3+ + 4 MgO -> MgAl2O4 + 3 Mg^2+} $$ {#eq:mks-left}
$$ \ce{3 Mg^2+ + 4 Al2O3 -> 3 MgAl2O4 + 2 Al^3+} $$ {#eq:mks-right}

At the side of the magnesium oxide one spinel is made, and at the side of the aluminium oxide three. The ions that leave one side are just those that the other side needs. Add the two equations, and all ions cancel. What is left is four times @eq:mks-spinel.

This says something that one could look for. The old border between the grains does not stay in the middle of the new layer. A quarter of the spinel lies on one side of it and three quarters on the other. It follows from the count of charges, and it was found under the microscope. In layers of more than 10 µm the part on the side of the magnesium oxide was about 25 percent of the whole, and the other part about 75 percent [@li2018spinel].

## Slower with each step {#sec:mks-root}

A walk through a thin wall is quick, and one through a thick wall is slow. But the wall is made of the product. So the more you have, the slower it goes. How exactly?

::: derivation der:mks-root-of-time (The square root of time) {lean="none: a model with one constant, integrated once"}
*The model.* A flat layer of product has the thickness $\ell$. At its two faces the solids are in balance with their neighbours, so the difference that drives the ions from one face to the other is fixed. The walk is slow, and the reaction at the faces is fast.

*Step 1.* By Fick's law the flux goes with the slope (@law:stw-fick). A fixed difference over the thickness $\ell$ has a slope that goes as $1/\ell$.

*Step 2.* Each ion that arrives makes the same piece of new layer. So the layer grows as fast as ions arrive:
$$ \frac{\mathrm{d}\ell}{\mathrm{d}t} = \frac{D_\mathrm{eff}}{\ell} . $$ {#eq:mks-rate}
All that is constant has gone into $D_\mathrm{eff}$: the diffusion coefficients, the difference, and the volume of new solid for each ion. It has the unit m²/s.

*Step 3.* Bring $\ell$ to the left and add up from the start, where $\ell = 0$:
$$ \int_0^{\ell} \ell'\,\mathrm{d}\ell' = \int_0^t D_\mathrm{eff}\,\mathrm{d}t' , \qquad \frac{\ell^2}{2} = D_\mathrm{eff}\,t . $$
$$ \ell^2 = 2 D_\mathrm{eff}\, t $$ {#eq:mks-root}

*Look back.* This is the clock of @eq:stw-clock, with the layer in the place of the way. In that chapter a crowd spread by chance. Here a wall grows and slows its own builders. Both give a square root, because in both the way is made by walks that cancel most of their steps.
:::

::: figure fig:mks-wall {fig=m2-12-product-is-the-wall width=1 interactive=product-is-the-wall}
The product is the wall. After four times the time it is twice as thick. On screen you move the time, and you see how the layer and its speed change. A model with $D_\mathrm{eff} = \qty{1e-15}{m^2/s}$.
:::

::: example ex:mks-twice-as-thick (Twice as thick)
A layer is 2 µm thick after one hour. When is it 4 µm thick, and when 20 µm?

By @eq:mks-root the time goes with the square of the thickness. Twice as thick needs $2^2 = 4$ hours. Ten times as thick needs $10^2 = 100$ hours, four days.

*Look back.* The first 2 µm took an hour. The *next* 2 µm take three hours. The step from 18 to 20 µm takes 19 hours, for $10^2 - 9^2 = 19$. All of these steps add the same amount of solid.
:::

How would you see this law in a set of measured points? A curve that gets flatter could be many things. So plot the thickness against $\sqrt t$. If the law holds, the points lie on a straight line through zero (@fig:mks-root).

::: figure fig:mks-root {fig=m2-12-root-of-time width=1}
The same layer drawn twice: against the time, and against the root of the time. On the right the law is a straight line, and an eye can check a straight line.
:::

## The clock of a grain {#sec:mks-clock}

Now put a number in. Which $D_\mathrm{eff}$? In solids it can be nearly anything (@sec:stw-solid), and it grows fast with the temperature. We choose $\qty{1e-15}{m^2/s}$. This is a *model value of ours*, not the value of spinel, and we take it because it gives times that a person can feel.

::: example ex:mks-grains (Three grains and one formula)
How long does it take until the layer is as thick as a grain?
$$ t = \frac{\ell^2}{2D_\mathrm{eff}} $$ {#eq:mks-time}

| Grain | Time in seconds | Time to feel |
| --- | ---: | --- |
| 1 µm | $5 \times 10^2$ | 8 minutes |
| 10 µm | $5 \times 10^4$ | 14 hours |
| 1 cm | $5 \times 10^{10}$ | 1600 years |

*Look back.* It is one substance, one temperature and one $D_\mathrm{eff}$. Only the distance changes, and the answer goes from a tea break to the time since the end of the Roman Empire.
:::

::: figure fig:mks-time {fig=m2-12-time-against-grain width=1 interactive=time-against-grain}
The time against the size of the grain, on paper with powers of ten on both axes. One step to the left is a grain ten times smaller, and the time falls by two steps. On screen you move the grain and the diffusion coefficient. The value $\qty{1e-15}{m^2/s}$ is a model.
:::

*Your prediction.* Grains that are ten times smaller are done a hundred times sooner. If you said ten times, you thought of a walk with a steady pace. If you said a thousand times, you counted the grains. There are a thousand times more of them, it is true, but they all react at the same time, side by side. If you said "as soon as before", you thought of the amounts, and the amounts tell only how much there is to win.

A smaller grain has a second gift. More of it is surface.

::: example ex:mks-faces (The faces of one gram)
One gram of MgO is cut into cubes with the edge $a$. How large are all the faces together?

One cube has the volume $a^3$ and the faces $6a^2$. For each volume this is $6/a$. The density is $40.304/11.25 = \qty{3.58}{g/cm^3}$, or $\qty{3.58e6}{g/m^3}$. So one gram has
$$ \frac{6}{\rho a} = \frac{6}{\qty{3.58e6}{g/m^3} \times \qty{10e-6}{m}} = \qty{0.17}{m^2/g} . $$
For cubes of 1 µm it is 1.7 m². For a single cube of one gram it is 0.0003 m², or 3 cm².

*Look back.* Ten times smaller gives ten times more face. The faces grow only ten times, and the time falls a hundred times. So it is mostly the *way* that counts, and not the surface. When somebody says that a fine powder reacts faster "because of its large surface", this is only one half.
:::

## Where the law ends {#sec:mks-law-ends}

Three things are not in the model.

*A thin layer at the start.* When the wall is thin, the walk is quick, and the reaction at the faces becomes the slow part. Then the layer grows with a steady pace. This has been watched in spinel: layers from 20 to 400 nm grew as straight lines against the time, while layers of 10 to 100 µm follow the root [@li2018spinel].

*A round grain.* On a round grain the layer gets smaller as it moves inwards, and at the end the two sides meet. So "one grain needs $\ell^2/2D$" is good to a factor of a few. For the difference between a tea break and an empire this does not matter.

*The temperature.* It hides in $D_\mathrm{eff}$. Each step of an ion has a small hill to climb, so $D_\mathrm{eff}$ grows with heat, as any rate does (@eq:bol-factor). This is why people make such solids hot. But heat costs, and some solids do not bear it, as you will see in @sec:mks-heat-destroys.

::: figure fig:mks-check-half {fig=m2-12-check-half-the-grain width=0.75}
Grain and time for one powder. One point is known.
:::

::: check chk:mks-half-grain
1. In @fig:mks-check-half a powder with grains of 10 µm needs 14 hours. Which of the marks a, b and c belongs to grains of 5 µm?
2. A layer grew to 3.0 µm in 9 hours. How thick was it after 1 hour, and how thick will it be after 36 hours?
3. Somebody stops the reaction halfway, grinds the powder again and goes on. Why does this help, although no grain gets much smaller?
4. A laboratory wants the same reaction done ten times sooner, and only the size of the grains can change. How fine must they be?
:::
