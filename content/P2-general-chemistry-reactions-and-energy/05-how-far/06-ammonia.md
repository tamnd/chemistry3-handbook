---
title: The gas that feeds half of us
---

Plants need nitrogen, and the air is full of it. But they cannot use $\ce{N2}$. Somebody must turn it into another compound first, and the shortest way is
$$ \ce{N2(g) + 3H2(g) <=> 2NH3(g)}. $$ {#eq:far-ammonia}
Around 1900 many chemists tried this, and most of them got nothing. We now have all the tools to see what stood in their way.

## Cold is far {#sec:far-cold-far}

::: example ex:far-ammonia (The constant, cold and hot) {assume="constant-H-S"}
For
$$ \ce{N2(g) + 3H2(g) <=> 2NH3(g)} $$
the table [@wagman1968] has $\Delta_\mathrm{f}H^\circ(\ce{NH3(g)}) = \qty{-46.11}{kJ/mol}$, $\Delta_\mathrm{f}G^\circ(\ce{NH3(g)}) = \qty{-16.45}{kJ/mol}$, and zero for the elements. So
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.06 kJ/mol away -->
$$ \Delta H^\circ = \qty{-92.22}{kJ/mol}, \qquad \Delta G^\circ = \qty{-32.90}{kJ/mol}, $$
and at 25 °C
<!-- chb:allow N006 from the Gibbs energies of the table; its enthalpies and entropies give a value 0.06 kJ/mol away -->
$$ K = \mathrm{e}^{\qty{32.90}{}/\qty{2.479}{}} = \qty{5.8e5}{}. $$
For 450 °C, or 723 K, use @eq:far-van-t-hoff. The difference of $1/T$ is $-1.971\times10^{-3}$ per kelvin:
$$ \ln\frac{K_2}{\qty{5.8e5}{}} = -\frac{\qty{92220}{}}{\qty{8.314}{}} \times \qty{1.971e-3}{} = \qty{-21.86}{}, \qquad K_2 = \qty{1.9e-4}{}. $$
:::

From 25 °C to 450 °C the constant falls by a factor of three thousand million. The reason is the usual one. The reaction gives out heat, and four molecules of gas become two. Its entropy falls, and the hotter it is, the more this loss counts. In @fig:far-ammonia-zero you see the two sides. Near 190 °C $\Delta G^\circ$ goes through zero, and $K$ is 1.

::: figure fig:far-ammonia-zero {fig=p2-05-ammonia-zero width=0.8}
$\Delta G^\circ$ for two moles of ammonia, from the table, with the same $\Delta H^\circ$ and $\Delta S^\circ$ at all temperatures. Cold favours ammonia, and heat favours the two elements.
:::

What do these numbers mean for the gas in a vessel? Let us find the part $y$ of the molecules that are ammonia at the end.

::: derivation der:far-ammonia (The part of ammonia at the end)
Take one part of nitrogen to three parts of hydrogen, as in the equation. They stay in this ratio, because they react in it. If the part $y$ of the gas is ammonia, the rest, $1 - y$, is one quarter $\ce{N2}$ and three quarters $\ce{H2}$. At the total pressure $p$, in bar,
$$ K = \frac{(yp)^2}{\dfrac{(1-y)p}{4}\left(\dfrac{3(1-y)p}{4}\right)^3} = \frac{256}{27}\,\frac{y^2}{(1-y)^4\,p^2}. $$
Take the root and sort:
$$ \frac{y}{(1-y)^2} = \qty{0.325}{}\,p\,\sqrt{K}. $$ {#eq:far-ammonia-part}
:::

::: lean der:far-ammonia
**A computer checked this.** Lean checked that the part $y$ fits the constant exactly when it fits @eq:far-ammonia-part, with the exact number $\sqrt{27}/16$ in the place of 0.325. It also checked that the left side of this equation grows with $y$. So each pressure has one part $y$ at most, and more pressure gives more ammonia. Lean took the gases as ideal, and it did not check how far they are from it.
:::

This is a quadratic equation for $y$. At 25 °C and 1 bar the right side is 247, and $y = 0.94$. Nearly all of the gas would become ammonia. At 450 °C and 1 bar it is 0.0044, and $y$ is 0.4 percent. A chemist who heats the two gases at normal pressure finds next to nothing.

How good is the 0.4 percent? In 1923 Alfred Larson and Richard Dodge led the gases over a catalyst at 450 °C until nothing changed, and they came from both sides [@larson1923]. At 10 atm they found 2.04 percent of ammonia. From this $K = 4.2\times10^{-5}$, about four times *smaller* than ours. Here the line of @eq:far-line is too simple. Over 425 degrees $\Delta H^\circ$ does not stay constant, because the heat capacity of ammonia is not that of its elements. With the heat capacities of the table the computed value becomes $3.6\times10^{-5}$, close to the measurement. From here on we use the measured values. The data lab of this chapter works with them. @fig:far-ammonia-share puts three vessels side by side. In the cold one nearly all is ammonia, and in the hot one next to nothing. The third is as hot as the second, but it stands under 200 bar. Keep it in mind.

::: figure fig:far-ammonia-share {fig=p2-05-ammonia-share width=1}
Five hundred molecules from a vessel at rest, sorted, with ammonia in colour. (a) Computed from the table. (b), (c) Computed with the constant that was measured at 10 atm in 1923.
:::

## Warm is fast {#sec:far-warm-fast}

Cold gives the most ammonia. So why not keep it cold? Because at room temperature nothing happens. You can leave nitrogen and hydrogen together for a lifetime. The bond in $\ce{N2}$ is one of the strongest there is, and Chapter 6 shows how such a hill makes a reaction slow. How far and how fast are two different questions, and here they pull in opposite directions.

Fritz Haber told the story in his Nobel lecture [@haber1920]. Near 1000 °C, with iron as a catalyst, his group got the same amount of ammonia from both sides. It was between 1/200 and 1/80 of a percent. @eq:far-ammonia-part gives about 1/190 percent when we carry the line of Larson and Dodge up to that temperature. At normal pressure one would have to work below about 300 °C, and no catalyst was fast enough there. In 1905 he thought it useless to go on.

@fig:far-far-against-fast shows the way out. There are three moves, and each comes from this chapter.

::: figure fig:far-far-against-fast {fig=p2-05-far-against-fast width=1}
The part of ammonia at the end, for one part of nitrogen to three of hydrogen. The grey bands show where a catalyst was fast enough: iron near 1000 °C in the first trials, osmium and uranium between 500 °C and 600 °C [@haber1920]. The curves are computed from the line through measured constants at 10 atm [@larson1923].
:::

**Press.** Four molecules become two, so pressure helps. In @eq:far-ammonia-part $p$ stands as a factor. At 450 °C 0.2 percent at 1 bar become 24 percent at 200 bar. Haber chose 200 atm because his compressor could do no more. @fig:far-ammonia-yield is a map of all choices.

::: figure fig:far-ammonia-yield {fig=p2-05-ammonia-yield width=1 interactive=ammonia-yield}
Percent of ammonia at the end, like heights on a map. High pressure and low temperature lead uphill. The orange bar shows the choice of the first plants, 200 bar and 500 °C to 600 °C. The map takes the gases as ideal. At 100 bar measured values are about one percentage point higher, and the gap grows with the pressure.
:::

**Find a better catalyst.** It does not change the end, but it makes a lower temperature fast enough. Osmium and uranium worked between 500 °C and 600 °C. Later the works took iron with some additions, and iron is still in use.

**Take the product away and send the rest round again.** One pass over the catalyst gave Haber some 5 percent. That sounds poor. But ammonia turns liquid in the cold, long before the two other gases do. So it can be drawn off, and nitrogen and hydrogen go back to the start. In the end almost all of the gas is used, although no pass goes far. @fig:far-haber-loop follows it round.

::: figure fig:far-haber-loop {fig=p2-05-haber-loop width=1}
The gas goes round. Only ammonia leaves as a liquid, and fresh nitrogen and hydrogen take its place. A works of our time runs the loop at 138 bar to 345 bar and cools to 0 °C to get the ammonia out [@epa1995].
:::

All this happens in thick steel, behind walls. Hydrogen at 200 bar burns when it leaks, and ammonia is poisonous. It is no reaction for a workshop.

## What it is for {#sec:far-what-for}

About three quarters of the ammonia becomes fertilizer [@epa1995, for the United States]. And how many people live on it? One can only estimate this, because nobody can run the world twice. One compares harvests with and without the fertilizer. Such a study found that about 48 of 100 people were fed by it in 2008, and other estimates lie between 40 and 50 [@ritchie2017]. @fig:far-fed-by-ammonia shows them as people.

::: figure fig:far-fed-by-ammonia {fig=p2-05-fed-by-ammonia width=0.8}
One hundred people of the year 2008. The coloured ones were fed by nitrogen from this reaction, by the estimate in [@ritchie2017].
:::

If you eat what most people eat, a good part of the nitrogen in your muscles went over a hot catalyst. Haber got the Nobel Prize for it. He also organised the gas attacks of the German army in the First World War [@nobel1918]. Knowledge of matter does not choose what it is used for. The people who have it do.

::: check chk:ammonia
1. Why does a lower temperature give more ammonia at the end, and why do the works not run at 100 °C?
2. Use @eq:far-ammonia-part with $\sqrt{K} = 0.0038$ for 500 °C. What part of the gas is ammonia at 200 bar?
3. The gas in the loop contains a little argon from the air. What happens to it, if nobody lets some gas out?
:::
