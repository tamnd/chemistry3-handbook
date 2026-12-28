---
title: The order of going
---

Of three grains in the same rain, one is gone in two months and one sees the ice ages come and go. Nobody has waited for the second one. How can anybody know?

## A rate for each square metre {#sec:wea-rate}

You cannot wait for the end, but you can catch the beginning. A chemist puts the powder of a mineral into a beaker with much water of a known pH and stirs it. She knows the face of the powder in square metres. From time to time she measures how much of the mineral is in the water. There is so much water that it never comes near to being full. The result is a *rate of dissolving* $k_\mathrm{r}$: the moles that leave one square metre in one second.

Such measurements have been made for many minerals, at many pH values and temperatures. In 2004 two geochemists collected them and put each mineral into one formula [@palandri2004]:
$$ k_\mathrm{r} = k_\mathrm{a}\,\mathrm{e}^{-\frac{E_\mathrm{a}}{R}\left(\frac1T-\frac1{T_{25}}\right)}\,10^{-n\,\mathrm{pH}} + k_\mathrm{n}\,\mathrm{e}^{-\frac{E_\mathrm{n}}{R}\left(\frac1T-\frac1{T_{25}}\right)} . $$ {#eq:wea-rate}
Two ways run side by side. In the first, the *acid way*, hydrogen ions take part, so it becomes faster when the pH falls. The second, the *neutral way*, works with water only. At 25 °C, where $T = T_{25}$, both exponentials are 1. For many minerals there is a third way in a strong base, which rain does not need. For calcite the third way goes with carbon dioxide instead. At the little carbon dioxide of the air it would add only about 5 percent, so we leave it out.

| Mineral | $\log k_\mathrm{a}$ | $n$ | $\log k_\mathrm{n}$ | $E_\mathrm{n}$, kJ/mol | $\log k_\mathrm{r}$ at pH 5.6 |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Calcite | −0.30 | 1.000 | −5.81 | 23.5 | −5.55 |
| Anorthite | −3.50 | 1.411 | −9.12 | 17.8 | −9.12 |
| Labradorite | −7.87 | 0.626 | −10.91 | 45.2 | −10.78 |
| Andesine | −8.88 | 0.541 | −11.47 | 57.4 | −11.34 |
| Oligoclase | −9.67 | 0.457 | −11.84 | 69.8 | −11.69 |
| Biotite | −9.84 | 0.525 | −12.55 | 22.0 | −12.35 |
| K-feldspar | −10.06 | 0.500 | −12.41 | 38.0 | −12.28 |
| Albite | −10.16 | 0.457 | −12.56 | 69.8 | −12.33 |
| Muscovite | −11.85 | 0.370 | −13.55 | 22.0 | −13.40 |
| Quartz | | | −13.34 to −13.99 | 88 to 90 | −13.34 to −13.99 |

Table: Rates of dissolving in the laboratory, in mol/(m² s), at 25 °C. The first five columns are from [@palandri2004], the last one is computed with @eq:wea-rate. Labradorite, andesine and oligoclase lie between anorthite, the feldspar with calcium, and albite, the one with sodium.

Look at the last column. From calcite to quartz it falls by about eight units. That is a factor of a hundred million.

## The life of a grain {#sec:wea-life-of-a-grain}

A rate for one square metre is hard to picture. The life of a grain is easier, and one step leads from one to the other.

::: derivation der:wea-life (How long a round grain lasts) {lean="none: a layer that goes at an even speed and one division, with the steps in the text"}
In a short time $\Delta t$, an amount of $k_\mathrm{r}\,\Delta t$ leaves each square metre. One mole has the volume $V_\mathrm{m}$. So the face moves inwards by
$$ \Delta x = k_\mathrm{r}V_\mathrm{m}\,\Delta t . $$
In this the size of the grain does not appear. The face of a large grain and the face of a small one move at the same speed, in millimetres for each thousand years. The grain is gone when the face has come from the outside to the middle, over the distance $d/2$:
$$ t = \frac{d}{2\,k_\mathrm{r}V_\mathrm{m}} . $$ {#eq:wea-life}
:::

::: example ex:wea-life-of-a-grain (Two months and many million years)
*Question.* How long do a grain of calcite and a grain of quartz last at 25 °C and pH 5.6, when each is 1 mm across?

*Work.* Calcite has $V_\mathrm{m} = \qty{36.9e-6}{m^3/mol}$ and $k_\mathrm{r} = 10^{-5.55} = \qty{2.81e-6}{mol/(m^2 s)}$:
$$ t = \frac{\qty{1e-3}{m}}{2\times\qty{2.81e-6}{mol/(m^2 s)}\times\qty{36.9e-6}{m^3/mol}} = \qty{4.8e6}{s} , $$
and that is 56 days. Quartz has $V_\mathrm{m} = \qty{22.7e-6}{m^3/mol}$ and, from two sets of experiments, $\log k_\mathrm{r} = -13.34$ or $-13.99$. The same step gives $\qty{4.8e14}{s}$ or $\qty{2.2e15}{s}$, which is 15 or 68 million years.

*Check.* The rates differ by a factor of $10^{7.8}$ to $10^{8.4}$, and the lives must differ by about the same factor. Fifteen million years are $\qty{5.5e9}{d}$, and that over 56 days is $10^{8.0}$. The smaller molar volume of quartz explains the small difference.

*What it means.* Two careful sets of experiments on quartz differ by a factor of more than four. Such a number is good to one figure at best. "Tens of millions of years" is what you may say.
:::

::: figure fig:wea-ladder {fig=e4-09-ladder-of-lives width=1}
The lives of eleven grains of 1 mm in a beaker with water of pH 5.6 at 25 °C. The olivine is added from the same source. The dashed end of quartz shows how far its two sets of experiments lie apart. Each step of the scale is a factor of ten. Computed from laboratory rates [@palandri2004].
:::

The formula has a simple use. Half the size is half the life, and a grain of 0.1 mm lasts a tenth as long as a grain of 1 mm. This is the reason why it helps the acid when frost breaks a stone.

::: figure fig:wea-half-size {fig=e4-09-half-the-size-half-the-life width=1}
Life against size for three minerals in the beaker. On axes with powers of ten the three lines are parallel, because in @eq:wea-life the size stands with the power one.
:::

The *diameter* of a grain shrinks evenly. Its volume does not. It goes with the third power of the diameter, so half of the volume is gone after only a fifth of the life, and the last crumb takes its time.

::: figure fig:wea-shrinks {fig=e4-09-a-grain-gets-smaller interactive=wea-a-grain-gets-smaller width=1}
The diameter of three grains of 1 mm against time, in the beaker at pH 5.6 and 25 °C. The lines are straight, because the face moves at the same speed until the end.
:::

## One granite, three times {#sec:wea-one-granite}

Take the minerals of a granite together. Which of them is there after a season, after 10,000 years, after a million?

::: figure fig:wea-granite-over-time {fig=e4-09-granite-over-time interactive=wea-granite-over-time width=1}
The share of each mineral that is left when grains of 1 mm lie in the beaker. After a season nothing has happened. After 10,000 years a third of the andesine is left. After a million years there is only quartz and some muscovite. The clay that forms is not drawn as a grain. Computed.
:::

::: misconception mis:wea-stones-do-not-change (Stones do not change)
*"A stone is the thing that stays the same."* In a season you see no change, and in a life hardly any. In a million years, the beaker leaves of a granite some quartz and a little pale mica (@sec:wea-one-granite). A human life is too short to watch, and so we call "for ever" what is only slow.
:::

Now the joint under the church step makes sense. The feldspar of a granite gets rough and weak first, and it loosens what it held. The quartz falls out nearly whole. The step is not hollow because the quartz dissolved. Its neighbours left.

## Why this order? {#sec:wea-why-this-order}

Look at the feldspars only. From anorthite over labradorite, andesine and oligoclase to albite, the life grows from 200 to 340,000 years. The five have the same framework. They differ in how much of the silicon in it is replaced by aluminium: a half in anorthite, a quarter in albite.

A simple picture explains much of this. The acid opens the bonds between *aluminium* and oxygen more easily than those between silicon and oxygen. In anorthite each silicon atom has only aluminium groups as its neighbours. When these are taken out, the silicon has nothing left to hold on to, and it goes too. In albite there are still chains of silicon and oxygen after the aluminium is gone. In quartz there is no aluminium at all, and each bond is one of the strong kind.

In 1938 S. S. Goldich found the same order in the field, from soils and the rocks below them: first olivine and the plagioclase with much calcium, then the dark minerals and the plagioclase with much sodium, then potassium feldspar, muscovite, and quartz as the last [@wikipediagoldich2026]. He noticed that this is also the order in which the minerals grow in a cooling melt. What forms at the highest temperature is the least at home in cold water.

The beaker and the field agree in the order, with one exception that you can find in the table. In the beaker biotite, potassium feldspar and albite are so close to each other that their order depends on the pH and on the sample. No law hides in that.

::: figure fig:wea-check-next {fig=e4-09-check-which-goes-next width=1}
Three grains with their rates and sizes. The molar volume is 100 cm³/mol for all three. Which goes first?
:::

::: check chk:wea-the-order-of-going
1. Compute the three lives of @fig:wea-check-next and give the order.
2. By how many micrometres does the face of an andesine grain move in 1000 years? It lives for 34,000 years at a size of 1 mm.
3. A friend says: "The big grain is protected inside, so its face moves more slowly." Which line of @der:wea-life answers this?
4. Sand on a beach is often nearly pure quartz. Give one reason with force and one with reaction.
:::
