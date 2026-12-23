---
title: The product that stays
---

An ion of calcium leaves the stone when the water pulls it out. This does not depend on how many ions are in the water already. The way back is different. To come back, a calcium ion and a carbonate ion must be at the same spot of the stone at about the same time.

How often does this happen? Count the pairs that could meet, as in @fig:sto-meetings. Double the calcium in the water, and twice as many of these meetings happen. Double the carbonate, and it is twice as many again. So the way back goes as the *product* of the two concentrations, $[\ce{Ca^2+}] \times [\ce{CO3^2-}]$. At equilibrium the way back has to match the way out, and the way out never changes. So the product is fixed. The two concentrations are not.

::: figure fig:sto-meetings {fig=p2-10-meetings width=1}
Every line joins two ions that could come to the same spot of the stone. From left to right the calcium doubles, and then the carbonate. The count of the lines is the product of the two numbers.
:::

## One number for each stone {#sec:sto-one-number}

::: law law:sto-ksp (The solubility product) {lean="none: a law of nature, the law of equilibrium for a solid and its ions"}
A salt with $m$ ions $\ce{M}$ and $x$ ions $\ce{X}$ in each unit is at equilibrium with water when
$$ [\ce{M}]^m\,[\ce{X}]^x = K_\mathrm{sp}. $$ {#eq:sto-ksp}
Each concentration is divided by \qty{1}{mol/L}, so that $K_\mathrm{sp}$ is a pure number. It depends on the salt and on the temperature. The law holds as long as some of the solid is there and the solution is thin.
:::

The constant $K_\mathrm{sp}$ is the **solubility product**. It is the equilibrium constant of Chapter 5 for the reaction in which the solid gives its ions. Two things in it may surprise you.

*The solid is not in it.* A stone twice as large sends out twice as many ions, and it also catches twice as many. Its size cancels. You saw this in the game with the pencil.

*The numbers of the ions become powers.* For calcium fluoride, $\ce{CaF2}$, one calcium ion and two fluoride ions must meet, and so $[\ce{Ca^2+}]\,[\ce{F-}]\,[\ce{F-}]$ is what counts:
$$ \ce{CaF2(s) <=> Ca^2+(aq) + 2F-(aq)}, \qquad K_\mathrm{sp} = [\ce{Ca^2+}]\,[\ce{F-}]^2. $$

Our reason with the meetings is a picture. The strict one is in Chapters 4 and 5: at equilibrium the Gibbs energy cannot fall any more, and this gives the same product, whatever the road of the ions is. The numbers come from experiments. The table has some of them at 25 °C, from the list that the U.S. Geological Survey made for its program for natural waters [@ball1991, Table 2].

| Solid | Formula | $\log_{10} K_\mathrm{sp}$ | $K_\mathrm{sp}$ |
| --- | --- | --- | --- |
| gypsum | $\ce{CaSO4.2H2O}$ | $-4.58$ | $2.6 \times 10^{-5}$ |
| lead iodide | $\ce{PbI2}$ | $-8.07$ | $8.5 \times 10^{-9}$ |
| calcite (limestone) | $\ce{CaCO3}$ | $-8.48$ | $3.3 \times 10^{-9}$ |
| silver chloride | $\ce{AgCl}$ | $-9.75$ | $1.8 \times 10^{-10}$ |
| barium sulfate | $\ce{BaSO4}$ | $-9.97$ | $1.1 \times 10^{-10}$ |
| calcium fluoride | $\ce{CaF2}$ | $-10.60$ | $2.5 \times 10^{-11}$ |
| magnesium hydroxide | $\ce{Mg(OH)2}$ | $-11.16$ | $6.9 \times 10^{-12}$ |
| silver bromide | $\ce{AgBr}$ | $-12.27$ | $5.4 \times 10^{-13}$ |
| silver iodide | $\ce{AgI}$ | $-16.07$ | $8.5 \times 10^{-17}$ |

The list writes magnesium hydroxide with the acid that dissolves it, and we turned that line around with the ion product of water. Two lists can also differ. From the Gibbs energies of the National Bureau of Standards [@wagman1968] you get $5.0 \times 10^{-9}$ for calcite, and Chapter 2 used that one. A difference of only \qty{1}{kJ/mol} in the energies makes this factor of 1.5. So read a solubility product as good to its first digit, and not to its third.

## A curve on a map {#sec:sto-map}

A fixed product is a curve. Put the calcium on one axis and the carbonate on the other, as in @fig:sto-hyperbola. Every glass of water that has both ions is a point of this map.

::: figure fig:sto-hyperbola {fig=p2-10-ksp-hyperbola width=1 interactive=ksp-hyperbola}
The map of calcium and carbonate at 25 °C, for calcite. On the curve the product is $K_\mathrm{sp}$. Below it limestone dissolves, above it limestone forms. When it does, both ions change by the same amount, so the glass moves along a line at 45 degrees.
:::

- A point *on* the curve is a saturated solution. There is not one saturated solution of limestone, there are endlessly many. Water with much calcium and a trace of carbonate is one, and so is water with a trace of calcium and much carbonate.
- A point *below* the curve can take more stone. If there is stone, it dissolves until the point reaches the curve or the stone is gone.
- A point *above* the curve has too much. Stone can form until the point is back on the curve.

One point of the curve is special. If the ions come from the stone and from nowhere else, there are as many of the one as of the other, and the point lies on the diagonal. This is the glass of pure water with a stone in it, if nothing else takes the ions. For calcite both would be $\sqrt{3.3 \times 10^{-9}} = 5.8 \times 10^{-5}$, about 6 mg of stone in a litre. @sec:sto-pure comes back to that "if".

## From the product to the grams {#sec:sto-to-grams}

How much of a salt dissolves in pure water? Call it the [solubility]{.idx} $s$, in moles of the salt for each litre. Count the ions that come out, put them into the law, and solve.

::: derivation der:sto-solubility (The solubility in pure water) {lean="none: one square root and one cube root"}
*One to one.* From $s$ moles of $\ce{AgCl}$ come $s$ moles of $\ce{Ag+}$ and $s$ moles of $\ce{Cl-}$. So $K_\mathrm{sp} = s \times s$, and
$$ s = \sqrt{K_\mathrm{sp}}. $$ {#eq:sto-s11}
*One to two.* From $s$ moles of $\ce{CaF2}$ come $s$ moles of $\ce{Ca^2+}$ and $2s$ moles of $\ce{F-}$. The law has the fluoride squared, so $K_\mathrm{sp} = s\,(2s)^2 = 4s^3$, and
$$ s = \sqrt[3]{K_\mathrm{sp}/4}. $$ {#eq:sto-s12}
Here $s$ is a pure number, the solubility divided by \qty{1}{mol/L}. We assume that the ions ignore each other and that nothing else in the water takes them.
:::

Many people stop at the 2 here. Why is it there twice, once as a factor and once as a power? The two have different reasons. The factor counts ions in the water: there are two fluorides for each calcium. The power counts partners at the stone: two fluorides must come to the same spot. @fig:sto-count-ions has both counts.

::: figure fig:sto-count-ions {fig=p2-10-count-ions width=1}
Four units of each salt, dissolved in the same volume. The solubility $s$ is the same. The numbers of the ions are not, and the product counts the ions.
:::

::: example ex:sto-agcl (Silver chloride)
$K_\mathrm{sp} = 1.8 \times 10^{-10}$, one to one:
$$ s = \sqrt{\qty{1.8}{} \times 10^{-10}} = \qty{1.3}{} \times 10^{-5}. $$
So \qty{1.3e-5}{mol/L}. One mole of $\ce{AgCl}$ has 143.32 g, so a litre of water holds 1.9 mg. Chapter 2 gave the same mass and did not say where it came from. Chapter 11 finds this $K_\mathrm{sp}$ with a voltmeter.
:::

::: example ex:sto-caf2 (Calcium fluoride)
$K_\mathrm{sp} = 2.5 \times 10^{-11}$, one to two:
$$ s = \sqrt[3]{\frac{\qty{2.5}{} \times 10^{-11}}{4}} = \qty{1.8}{} \times 10^{-4}. $$
With \qty{78.07}{g/mol} this is 14 mg in a litre. Test it: $[\ce{Ca^2+}] = 1.84 \times 10^{-4}$ and $[\ce{F-}] = 3.68 \times 10^{-4}$, and $1.84 \times 10^{-4} \times (3.68 \times 10^{-4})^2 = 2.5 \times 10^{-11}$.
:::

Look at the two results side by side. The solubility product of calcium fluoride is seven times *smaller* than that of silver chloride. Its solubility is fourteen times *larger*. How can that be?

A product of three small numbers is smaller than a product of two. You compare a volume with an area. Two salts of the same type can be ranked by $K_\mathrm{sp}$, and two of different types cannot. @fig:sto-ksp-not-s shows it for twelve salts.

::: figure fig:sto-ksp-not-s {fig=p2-10-ksp-is-not-solubility width=1}
Twelve salts by their solubility product and by the solubility that follows from it. The salts of type one to one lie on one line, those of type one to two on another. The dashed line goes through two salts that change their order. Computed from @eq:sto-s11 and @eq:sto-s12 with the constants of the U.S. Geological Survey [@ball1991].
:::

What the word "insoluble" hides is in @fig:sto-ladder: from silver iodide to calcium hydroxide there is a factor of four hundred thousand.

::: figure fig:sto-ladder {fig=p2-10-solubility-ladder width=1}
The same twelve salts in milligrams for each litre of water, on a log axis, with ions that ignore each other. The calcium sulfate is gypsum, here and in @fig:sto-ksp-not-s.
:::

## Where the law fails {#sec:sto-gypsum}

Gypsum is the stone from which plaster is made. For it the law gives $s = \sqrt{2.6 \times 10^{-5}} = 5.1 \times 10^{-3}$, so \qty{5.1}{mmol/L}. The measured solubility is 0.209 g of $\ce{CaSO4}$ in 100 g of water at 30 °C [@pubchem2026], and that is \qty{15.4}{mmol/L}. The law misses by a factor of three.

There is no mistake in the arithmetic. Two assumptions break. The first is that ions ignore each other. In this water each calcium ion gathers a cloud of sulfate ions around it, and each sulfate ion a cloud of calcium. The clouds hold the ions back, so the stone catches fewer of them, and more must dissolve before the traffic is even. The second is that all the dissolved salt is ions. Some calcium and sulfate ions travel as a pair, $\ce{CaSO4(aq)}$. A pair has no charge, it is not in the product, and it is dissolved all the same.

The report of the Survey has a formula for the crowd and a constant for the pair [@ball1991]. With both, the free ions rise from 5.1 to \qty{10.5}{mmol/L}, and the pairs add 5.2. The sum is \qty{15.7}{mmol/L}, close to what people measure. (The measured value is for 30 °C and the constants are for 25 °C.) @fig:sto-gypsum-gap adds it up.

::: figure fig:sto-gypsum-gap {fig=p2-10-gypsum-gap width=1}
How much gypsum dissolves. The simple law, then the crowd, then the pairs, and what is measured [@pubchem2026]. The two corrections are computed from the report of the U.S. Geological Survey [@ball1991].
:::

So how far can you trust @eq:sto-ksp with plain concentrations? For silver chloride there are $10^{-5}$ mol of ions in a litre, and the crowd changes nothing that you would see. For gypsum there are a thousand times more. The charge counts too. At \qty{0.001}{mol/L} a salt of single charges is off by a few percent, and a salt of double charges by about a third. So in this chapter the first digit of a result is right in thin water. In water full of ions only the size is right. Chapter 13 has to face this for the sea.

::: check chk:solubility-product
1. Write the product of the ions for lead iodide, $\ce{PbI2}$, and for silver carbonate, $\ce{Ag2CO3}$.
2. $K_\mathrm{sp}$ of barium sulfate is $1.1 \times 10^{-10}$. How many moles dissolve in a litre of pure water?
3. A glass has $[\ce{Ca^2+}] = 10^{-3}$ and $[\ce{CO3^2-}] = 10^{-7}$. Is it below the curve of @fig:sto-hyperbola or above it?
4. Silver bromide and silver chloride: can you say without a calculation which one dissolves more? And silver bromide and lead iodide?
:::
