---
title: The soap that dies
---

Two sisters buy the same soap, and each washes a wool pullover in a basin. One lives in the hills, where the water comes off granite. She rubs the bar in the water, and soon the lather stands up like whipped cream. The other lives in a town on chalk. She rubs and rubs. The water goes grey, small flakes swim in it, and there is no foam. "Your soap is bad," she says on the telephone. It is from the same box.

@fig:soa-three-jars has the test from the beginning of the chapter, with three waters.

::: figure fig:soa-three-jars {fig=e1-01-three-jars width=1}
The same soap in three waters, after the same shakes. Rain water: foam. Tap water from a town with hard water: grey flakes and no foam. The same tap water with washing soda: foam again. A drawing of what we expect, not a photograph.
:::

What is in the second water? You cannot see it. It is a mineral, dissolved, in ions.

::: definition def:soa-hard-water (Hard water) {lean="none: a definition, with nothing to prove"}
**Hard water** is water with many calcium and magnesium ions, $\ce{Ca^2+}$ and $\ce{Mg^2+}$. Its hardness is given as the mass of calcium carbonate that would hold as many of these ions, in milligrams for a litre.
:::

The definition sounds odd, because nobody put calcium carbonate into the glass. It is an agreement, so that calcium and magnesium can be added up in one number. Calcium carbonate is chalk and limestone, and also the white crust in a kettle. For us one line is enough: 100 mg/L of hardness means 1.00 thousandth of a mole of these ions in a litre.

Is your water hard? @fig:soa-hardness-scale has the classes of a public office in England. Other countries draw the lines at other numbers, so look at the number and not at the word.

::: figure fig:soa-hardness-scale {fig=e1-01-hardness-scale width=1}
Five classes of hardness, in milligrams of calcium carbonate for a litre of water [@dwihardness2026].
:::

## One takes two {#sec:soa-one-takes-two}

A calcium ion has two plus charges, and a soap ion has one minus. So one calcium ion holds two soap ions (@fig:soa-calcium-takes-two).

::: figure fig:soa-calcium-takes-two {fig=e1-01-calcium-takes-two width=1}
One calcium ion and two soap ions. Before: three ions, each held by water. After: a piece with no charge, and water has little left to hold.
:::

::: law law:soa-two-for-one (Two for one) {evidence=lab:soa-my-water lean="none: a count from the formula of the solid; the evidence is the ring in the bath and the lab"}
In hard water each calcium ion takes two soap ions with it into a solid that does not dissolve:
$$ \ce{Ca^2+(aq) + 2 C17H35COO-(aq) -> Ca(C17H35COO)2(s)}. $$ {#eq:soa-scum}
Magnesium ions do the same.
:::

The heads were what the water held, and now the heads hold the calcium. What remains is a bundle of tails, and water does not hold those well. The bundles pile up in layers and fall out as grey flakes. This is [scum]{.idx}, and it makes the ring in the bath (@fig:soa-scum-three-views).

::: figure fig:soa-scum-three-views {fig=e1-01-scum-in-three-views width=1}
The ring in the bath in three views. In the middle: layers of tails with calcium between the heads.
:::

So the soap is not weak in hard water. Part of it is gone before it can wash anything. Only when each calcium ion has its two soap ions does the next bit of soap stay in the water, gather at the surface and make a foam. That is why the second jar needs so many portions, and why it then foams like the others.

## How much soap is lost? {#sec:soa-lost}

This you can compute, and the result is a surprise.

::: example ex:soa-basin (A basin of hard water)
A basin holds $V = \qty{5.0}{L}$ of water with a hardness of 250 mg/L. The mineral in it, counted as calcium carbonate, weighs 1.25 g, a quarter of a teaspoon.

**How many calcium ions?** A mole of calcium carbonate weighs \qty{100.09}{g}. So the basin has
$$ n = \frac{\qty{1.25}{g}}{\qty{100.09}{g/mol}} = \qty{0.0125}{mol}. $$

**How much soap do they take?** Two soap ions each. A mole of sodium stearate weighs \qty{306.47}{g}:
$$ m = 2 \times \qty{0.0125}{mol} \times \qty{306.47}{g/mol} = \qty{7.66}{g}. $$

**How much scum falls out?** A mole of it weighs \qty{607.03}{g}, so $\qty{0.0125}{mol} \times \qty{607.03}{g/mol} = \qty{7.59}{g}$.
:::

Nearly eight grams of soap are lost before the first lather stays. Compare this with @est:soa-one-drop: a hundredth of a gram would be enough for the fat of the dinner. In this basin the soap works for the calcium first, and hundreds of times as much goes there. Real soap is a mixture of tails, and the bar has water in it, so your own number is a little different. The size stays.

You can keep one line in your head:

$$ \text{soap lost} \approx \qty{0.6}{g} \text{ for each litre and each } \qty{100}{mg/L} \text{ of hardness}. $$ {#eq:soa-rule}

@fig:soa-soap-lost has the basin in four towns. The bars grow in step with the hardness, as they must: twice the calcium, twice the soap. On the website you can put in your own water.

::: figure fig:soa-soap-lost {fig=e1-01-soap-lost-in-a-basin width=0.9 interactive=hardness-chooser}
Soap that is lost in 5 L of water before a lather stays, computed as in @ex:soa-basin for four hardnesses.
:::

## Send somebody else {#sec:soa-washing-soda}

People knew a cure long before they knew about ions. They put washing soda into the water and waited, and only then the soap.

Washing soda is sodium carbonate, $\ce{Na2CO3}$. It irritates the eyes, and its pack carries a warning sign [@clp2026]. It stays closed and out of the reach of children. Its carbonate ion, $\ce{CO3^2-}$, has two minus charges, and it holds calcium firmly. The two fall out together as fine chalk (@fig:soa-washing-soda):
$$ \ce{Ca^2+(aq) + CO3^2-(aq) -> CaCO3(s)}. $$ {#eq:soa-soda}

::: figure fig:soa-washing-soda {fig=e1-01-washing-soda-goes-first width=1}
Carbonate goes first. Left: hard water with carbonate from washing soda. Middle: the calcium is in the chalk. Right: soap comes, and it stays free. The sodium ions are left out.
:::

One carbonate ion does the work of two soap ions, and it is a much lighter thing. For the basin of @ex:soa-basin the sum gives 0.0125 mol of it, or 1.3 g of dry washing soda, and 7.7 g of soap would be saved. This is a sum and not a recipe for your wash. A powder for the laundry has washing soda or a relative of it in it already, and Chapter 8 takes such powders apart. A [water softener]{.idx} takes the calcium out in another way. It lets the water run over small beads that hold sodium ions, and they swap them for calcium.

And dish liquid? Many of its surfactants have a sulfate head, $\ce{ROSO3-}$, where R is the tail, and calcium holds this head less firmly than the head of a soap. So the second sister gets a foam from her dish liquid and none from the bar. It is a smaller foam than in the hills, because hard water takes some of the lather there too [@dwihardness2026].

## Where the calcium comes from {#sec:soa-rain}

Rain has nearly none. It left its minerals behind in the sea. On its way down it takes up some carbon dioxide from the air, and more from the soil, and this makes it a little acidic. Where the ground is chalk or limestone, such water dissolves some of the stone and carries the calcium along. On granite it finds little to dissolve (@fig:soa-rain-has-none).

::: figure fig:soa-rain-has-none {fig=e1-01-rain-has-none width=1}
The way of the water. Rain falls soft. Through granite it stays soft, and through limestone it gets hard.
:::

So the lather in your hand tells you something about the rock under your town. The sisters could have found out who lives on limestone without a map.

::: check chk:the-soap-that-dies
1. How many soap ions do five calcium ions take?
2. Water A has 80 mg/L and water B has 320 mg/L. How many times more soap is lost in B?
3. You use twice as much soap in hard water, and now it foams. Where is the soap that did not foam?
4. Somebody puts the soap in first and the washing soda after it. Why is that the wrong order?
:::
