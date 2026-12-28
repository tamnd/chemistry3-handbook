---
title: The energy of a magnet
---

A speaker needs a field in a gap. How large must the magnet be that fills it? With an answer to this question we can compare the four rivals in cubic centimetres, and a maker can compare them in money.

## A magnet works against itself {#sec:dom-against-itself}

A magnet has two ends, and the field that comes out of them does not know what is inside and what is outside. It fills the space around the magnet, and it runs through the magnet too. There it points from the north end to the south end, against the moments. So each magnet stands all its life in a field that wants to turn it.

This is why iron forgets. A short block of iron with all its moments in line would feel hundreds of kA/m from its own ends, and its coercivity is 0.16 kA/m. No second magnet is needed to turn it. It does this to itself. Old magnets of steel were long bars or horseshoes for this reason: in a long bar the ends are far away, and in a horseshoe they look at each other.

A magnet with a large coercivity stands firm. While the field $H$ against it grows, its magnetization stays the same, and only the flux density falls, on a straight line:
$$ B = B_\mathrm{r} - \mu_0H . $$ {#eq:dom-line}
Here $H$ is the size of the field against the magnet.

## The largest box {#sec:dom-largest-box}

Which point of this line should a magnet work at? The answer comes from the gap.

::: derivation der:dom-gap (What a gap asks from a magnet)
A magnet with the length $l_\mathrm{m}$ and the cross section $A_\mathrm{m}$ sends its flux through iron to a gap with the length $l_\mathrm{g}$ and the section $A_\mathrm{g}$. We leave out losses beside the gap.

*The flux goes round.* What leaves the magnet crosses the gap: $B\,A_\mathrm{m} = B_\mathrm{g}A_\mathrm{g}$.

*No current runs.* Then field times length adds up to zero on a closed way. In soft iron the field is close to zero. So the magnet and the gap balance: $H\,l_\mathrm{m} = H_\mathrm{g}l_\mathrm{g}$, and $H_\mathrm{g} = B_\mathrm{g}/\mu_0$.

*Multiply the two lines.* On the left stands $BH$ times the volume of the magnet $V_\mathrm{m}$, on the right the volume of the gap $V_\mathrm{g}$:
$$ BH\;V_\mathrm{m} = \frac{B_\mathrm{g}^2}{\mu_0}\,V_\mathrm{g} . $$ {#eq:dom-gap}
:::

The right side is the job. The left side is the magnet that does it. For a given job the volume of the magnet is smallest when the product of $B$ and $H$ is largest. So this product is what a maker pays for.

::: definition def:dom-energy-product (Energy product) {lean="none: a definition, with nothing to prove"}
The **energy product of a magnet** is the largest value that $B$ times $H$ reaches while a field against the full magnet brings its flux density from $B_\mathrm{r}$ to zero. It is written $(BH)_\mathrm{max}$, in kJ/m³.
:::

In a picture $BH$ is a box under the line, with one corner at zero and the other on the line. A tall box is too narrow and a wide box is too low. The largest one stands in the middle, at half of $B_\mathrm{r}$. Its other side is $H = B_\mathrm{r}/2\mu_0$, so
$$ (BH)_\mathrm{max} \le \frac{B_\mathrm{r}^2}{4\mu_0} . $$ {#eq:dom-limit}

::: figure fig:dom-best-box-under-a-line {fig=m3-08-best-box-under-a-line width=1}
The line of a hard magnet with 1.2 T, and three boxes under it. The one in the middle is the largest, 286 kJ/m³.
:::

The sign is "at most", and here coercivity enters. The magnet must hold out until the middle of the line. If its coercivity is smaller than $B_\mathrm{r}/2\mu_0$, it breaks down before, and the best box is never reached.

::: example ex:dom-limit (How much can a remanence give?)
*Question.* What is the largest energy product for 1.4 T, and for 0.4 T? What coercivity do they need at least?

*For 1.4 T.* $(BH)_\mathrm{max} \le 1.4^2/(4\times1.2566\times10^{-6}) = \qty{3.90e5}{J/m^3}$, or 390 kJ/m³. The coercivity must be at least $1.4/(2\mu_0) = 557$ kA/m.

*For 0.4 T.* The limit is 32 kJ/m³, and 159 kA/m are needed.

*For iron.* With 2.15 T the limit would be 920 kJ/m³, more than for any other solid of our table. But it asks for 855 kA/m, and iron has 0.16. The product can never be larger than $B_\mathrm{r}$ times $H_\mathrm{c}$, and that is below $2.15 \times 160 = 344$ J/m³. So iron reaches less than 0.4 kJ/m³.

*Look back.* The remanence counts with its square. That is why the ferrite cannot win, however hard it is.
:::

## The rivals in numbers {#sec:dom-rivals-in-numbers}

Now the jury has all numbers. The limit comes from $\mu_0M_\mathrm{s}$ of the first section.

| Rival | limit from the atoms, kJ/m³ | $H_\mathrm{c}$, kA/m | reached, kJ/m³ |
| --- | ---: | ---: | ---: |
| Iron | 920 | 0.16 | below 0.4 |
| Ferrite, 1954 | 44 | 175 | 29 |
| SmCo₅, 1970 | 228 | 2000 | 151 |
| Nd₂Fe₁₄B, 1984 | 516 | 960 | 290 |

The coercivities and the values in the last column are from [@constantinides2012] for the ferrite and for SmCo₅, and from [@sagawa1984] for the first pressed magnet of Nd₂Fe₁₄B. Its best descendants have more than 400 kJ/m³ [@constantinides2012].

::: figure fig:dom-rivals-in-numbers {fig=m3-08-rivals-in-numbers width=1}
Coercivity against saturation for the four rivals. Above the curve a magnet can reach its full box, below it cannot. Each step on the left axis is a factor of ten.
:::

Iron has the first gift and not the second. The ferrite has enough of the second and little of the first. The compounds with a rare earth have both. That settles the question of the opening, and you can now say it in one sentence. *Iron loses because it cannot stand its own field.*

::: example ex:dom-size (The same job, two sizes)
*Question.* A speaker has a gap of 0.1 cm³ and needs 0.8 T in it. Compare a magnet with 320 kJ/m³ and one with 32 kJ/m³. The numbers are chosen by us.

*The job.* $B_\mathrm{g}^2V_\mathrm{g}/\mu_0 = 0.64 \times 10^{-7}/(1.2566\times10^{-6}) = 0.051$ J.

*The magnets.* $V_\mathrm{m} = 0.051/320000 = \qty{1.6e-7}{m^3}$, which is 0.16 cm³. With 32 kJ/m³ it is 1.6 cm³.

*Look back.* The volumes go as the energy products, so the better magnet is ten times smaller. That was the question on the first page. A cube of the first kind has an edge of 5 mm, one of the second kind nearly 12 mm. Real speakers lose much flux beside the gap and need more.
:::

::: figure fig:dom-equal-energy-blocks {fig=m3-08-equal-energy-blocks width=1}
Four blocks that can do the same work, drawn to scale. The values are those of the table. For iron the block would be a tower that does not fit on the page.
:::

## A hundred years of boxes {#sec:dom-hundred-years}

The energy product has a history that you can draw in one curve. In 1931 a good magnet had about 10 kJ/m³. Eighty years later it had more than 400.

::: figure fig:dom-magnets-by-year {fig=m3-08-magnets-by-year width=1}
Energy products of new magnets against the year. Data from a table of Constantinides, after Parker. The line joins the records.
:::

The curve has more to tell than progress. In the thirties came alnico, alloys of iron with aluminium, nickel and cobalt, first made in Japan by Mishima [@wikipediaalnico2026]. Around 1950 came the hard ferrites, found at Philips when somebody made a wrong mixture and looked at it with care [@wikipediaferritemagnet2026]. They are far below the record. Yet about a million tonnes are made in a year, against 140 000 tonnes with rare earths [@coey2020]. They need only iron oxide and a cheap carbonate, and they cannot rust, since they are rust already.

Then came samarium and cobalt. By 1979 the price of cobalt had risen by a factor of six in two years, because most of it came from one country in unrest [@coey2020]. So laboratories looked for a magnet without cobalt. In 1982 two of them found the same compound of neodymium, iron and boron, Sagawa in Japan and Croat in the United States [@coey2020; @sagawa1984; @croat1984]. A shortage helped to make the best magnet of the world.

::: example ex:dom-mass-of-neodymium (What is in a magnet of neodymium?)
*Question.* What share of the mass of Nd₂Fe₁₄B is neodymium?

*Count.* Two atoms of 144.24, fourteen of 55.845 and one of 10.81 give $288.48 + 781.83 + 10.81 = 1081.12$ for one unit.

*Share.* Neodymium has $288.48/1081.12 = 26.7$ percent, iron 72.3 percent and boron 1.0 percent.

*Look back.* The magnet with the name of neodymium is mostly iron. Real magnets have a little more neodymium than the formula, because the layer between the grains needs it.
:::

::: figure fig:dom-mass-shares {fig=m3-08-mass-shares width=1}
One hundred grams of Nd₂Fe₁₄B, sorted by element. The names on a package do not go by mass.
:::

## Two enemies {#sec:dom-two-enemies}

The winner has two weak sides, and both are chemistry.

*Heat.* Its Curie temperature is only 312 °C. Long before that the order gets thin and the axis less strict. So the coercivity falls fast above 100 °C, and simple grades are made for not more than 80 °C [@wikipedianeodymiummagnet2026]. In a hot motor a magnet can lose a part of its order that does not come back on cooling. A little dysprosium or terbium in place of neodymium holds the direction better. Both are much rarer, so makers try to put them only at the borders of the grains, where the turning starts [@coey2020]. Where it is hotter still, SmCo₅ or alnico take the job. Alnico works up to about 540 °C [@wikipediaalnico2026].

*Rust.* The borders of the grains are rich in neodymium, and neodymium reacts with water and air. Without a coat the magnet is eaten along its borders and falls into powder [@wikipedianeodymiummagnet2026]. Therefore it wears a skin of nickel or resin. This skin is a part with a job of its own. Magnets of samarium and cobalt do not need it [@wikipediasamariumcobalt2026].

So the best magnet is not the best for each place. The seal of a fridge door is long, cheap, soft and wet. No jury in the world would give it to neodymium.

::: figure fig:dom-check-size-of-a-magnet {fig=m3-08-check-size-of-a-magnet width=1}
For the first question below. The left magnet does its job. How long must the right one be with the same cross section?
:::

::: check chk:the-energy-of-a-magnet
1. In @fig:dom-check-size-of-a-magnet, the left magnet has 280 kJ/m³ and the right material has 35 kJ/m³. How much volume must the right one have?
2. A new solid has a remanence of 1.0 T and a coercivity of 100 kA/m. Can it reach the limit of @eq:dom-limit?
3. Why does a horseshoe of steel stay a magnet longer than a short block of the same steel?
:::
