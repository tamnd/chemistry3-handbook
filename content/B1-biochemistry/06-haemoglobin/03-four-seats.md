---
title: Four seats
---

A molecule of haemoglobin has four chains: two α chains with 141 residues and two β chains with 146 [@wikipediahemoglobin2026]. Each chain is folded like myoglobin and holds one haem. So there are four seats in one molecule, and it weighs 64,458 g/mol, about four times as much as myoglobin. Are four seats in one molecule more than four molecules with one seat?

## The curve of blood {#sec:hbn-curve-of-blood}

In 2022 a group in Austria and Italy measured the blood of thirty healthy people, fifteen women and fifteen men. A thin film of blood lay under a gas. The oxygen in the gas was taken away slowly, and an instrument read the share of taken seats from the colour [@woyke2022].

::: figure fig:hbn-blood-measured {fig=b1-06-blood-curve-measured width=1}
The binding curve of the blood of thirty people at 37 °C, drawn from the mean half pressure and the mean shape. In the pale band lie about two of three people. The thin line is a carrier with one seat and the same half pressure.
:::

The curve is an S. At low pressure it is *lower* than the curve of one seat with the same half pressure. At high pressure it is *higher*. It crosses the lazy curve in the middle and is steeper there. This is what a carrier needs.

::: example ex:hbn-delivery (What a muscle gets)
Standard blood has $p_{50}$ = 3.55 kPa (26.6 mmHg). Its saturation is 0.97 at 13.3 kPa, 0.75 at 5.3 kPa and 0.32 at 2.7 kPa. A carrier with one seat and the same half pressure has 0.79, 0.60 and 0.43. How much does each of them deliver at rest and in hard work?

*Solution.* At rest blood gives $0.97 - 0.75 = 0.22$. In hard work it gives $0.97 - 0.32 = 0.65$. The carrier with one seat gives $0.79 - 0.60 = 0.19$ and $0.79 - 0.43 = 0.36$.

*Check.* In hard work blood delivers $0.65/0.36 = 1.8$ times as much, and it beats even the best carrier with one seat, 0.38 (@fig:hbn-poor-carrier). At rest the two are nearly alike. The S curve earns its price when the muscle works.
:::

This also settles your guess from the start of the chapter. The two carriers had the same half pressure, and the one with the S curve delivers more. It wins at both ends. It is fuller in the lung and emptier in the muscle.

## Not four different seats {#sec:hbn-not-four}

How does a molecule make an S? A first idea is this: there is a weak seat, a better one, a good one and the best one, and they fill up one after another. The idea is wrong, and it is worth seeing why. If the four seats had four fixed strengths, the *best* one would fill first, at the lowest pressure. The curve would rise early and then go on slowly. It would be flatter than the curve of one seat, and not steeper. No mixture of fixed seats gives an S.

So the seats must *change*. The hold of a seat depends on what its neighbours do.

::: figure fig:hbn-four-together {fig=b1-06-four-seats-together width=1}
Nine molecules with four seats each, at three pressures (drawn, not measured). A square has a loose hold, and a round one has a firm hold. A molecule with guests is more often round, and in a round one the free seats hold more firmly. So most molecules are nearly empty or nearly full.
:::

Look at the middle picture of @fig:hbn-four-together. Half of all seats are taken, but few *molecules* are half full. A molecule exists in two shapes. The square one holds oxygen loosely, and the round one holds it firmly. Without a guest nearly all are square. Each guest makes the round shape more likely, and with the shape *all four* seats change. The first guest finds a bad seat. The last guest finds a good one.

::: definition def:hbn-cooperative-binding (Cooperative binding) {lean="none: a definition, with nothing to prove"}
The binding of a guest is **cooperative binding** when a guest in one seat changes how firmly the other seats of the same molecule hold. In haemoglobin the first guests make the hold of the others firmer.
:::

Nothing in the molecule plans this. The word *cooperative* says only that the seats do not act each by itself.

## One number for the S {#sec:hbn-hill-number}

How strong is the working together? Take the most extreme case first. All $n$ guests come at once, or none: $\mathrm{Hb} + n\,\ce{O2} \rightleftharpoons \mathrm{Hb}(\ce{O2})_n$. The law of mass action has $p$ to the power $n$ in it, because $n$ guests are needed. If you follow the steps of @der:hbn-one-seat with $p^n$ in the place of $p$, you get

$$Y = \frac{p^{\,n_\mathrm{H}}}{p^{\,n_\mathrm{H}} + p_{50}^{\,n_\mathrm{H}}} . $$ {#eq:hbn-hill}

With four seats that fill all at once the exponent would be 4. Archibald Hill tried this equation on the curves of blood in 1910 [@hill1910; @wikipediacooperative2026], and it fitted well. But the exponent was not 4. For human blood it is *2.7* [@boning2023].

::: definition def:hbn-hill-number (Hill number) {lean="none: a definition, with nothing to prove"}
The **Hill number** $n_\mathrm{H}$ is the exponent that makes @eq:hbn-hill fit a measured binding curve near its middle. It is 1 when each seat acts by itself. It can be as large as the number of seats only when all of them fill at once.
:::

Read this with care. Nobody has seen 2.7 molecules of oxygen arrive together. The equation of Hill is a *fit*: a formula with a good shape. It says how steep the curve is, and not what the molecule does. A value of 2.7 between 1 and 4 says that the seats work together strongly, but not all or none.

::: figure fig:hbn-slide-hill {fig=b1-06-slide-hill width=1 interactive=hill-of-blood}
Binding curves with the same half pressure and four Hill numbers. On the web page you can step through them and read what is delivered.
:::

::: example ex:hbn-factor-81 (From nearly empty to nearly full)
By which factor must the pressure rise to bring a carrier from 10 to 90 percent? Compare one seat with blood.

*Solution.* Solve @eq:hbn-one-seat for the pressure: $p = p_{50}\,Y/(1 - Y)$. At $Y = 0.9$ it is $9\,p_{50}$. At $Y = 0.1$ it is $p_{50}/9$. The factor is $9 \times 9 = 81$. With a Hill number the same steps give $p^{\,n_\mathrm{H}}$ in the place of $p$, so the factor is $81^{1/n_\mathrm{H}}$. For 2.7 this is *5.1*.

*Check.* For a Hill number of 4 it is $81^{1/4} = 3$, for $3^4 = 81$. Blood lies between 81 and 3, as it should. The step from muscle to lung, 2.7 to 13.3 kPa, is a factor of 4.9. That is about the width of the curve of blood, and it is far too small for a carrier with one seat.
:::

::: figure fig:hbn-factor-81 {fig=b1-06-factor-81 width=1}
From 10 to 90 percent, on a scale of powers of ten. The bar is short for a carrier whose seats work together. The grey band is the range between the working muscle and the lung.
:::

::: figure fig:hbn-delivery-bars {fig=b1-06-delivery-bars width=1}
What 100 seats deliver at rest and in hard work, for myoglobin, for the best carrier with one seat, and for blood.
:::

## How much is that? {#sec:hbn-how-much}

::: example ex:hbn-per-litre (Oxygen in a litre of blood)
A litre of blood has about 150 g of haemoglobin. How much oxygen can it bind? How much would be dissolved in it without a carrier? At 13.3 kPa about 0.14 mmol of oxygen dissolve in a litre [@wikipediabloodgas2026].

*Solution.* $150/64{,}458 = 2.33 \times 10^{-3}$ mol of haemoglobin, and each molecule has four seats. So it is *9.3 mmol* of oxygen, about 209 mL as a gas at 0 °C and 1 atm.

*Check.* The share $9.3 \times 0.97/0.14 = 65$ says that the carrier brings sixty-five times as much as the liquid. Another source has "about seventy times" [@wikipediahemoglobin2026]. The two agree within the doubt of the 150 g.
:::

A litre of air has about 9 mmol of oxygen too. So a litre of blood carries as much oxygen as a litre of air. Without haemoglobin the heart would have to pump sixty-five times as much for the same work.

::: check chk:hbn-which-carrier
@fig:hbn-check-carrier has three carriers X, Y and Z. Each of them is loaded in the lung at 12 kPa and unloaded in a tissue at 4 kPa.

1. Which of them have seats that work together? How do you see it?
2. Which one delivers most between 12 and 4 kPa?
3. Which one would be a good store that gives its oxygen only at the lowest pressures?
4. One of the three has $n_\mathrm{H}$ = 1. By which factor must the pressure rise to bring it from 10 to 90 percent?
:::

::: figure fig:hbn-check-carrier {fig=b1-06-check-which-carrier width=1}
For @chk:hbn-which-carrier. Three carriers, invented for this page.
:::
