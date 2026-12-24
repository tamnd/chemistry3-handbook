---
title: Weigh What You Cannot See
---

The label of a mineral water says that there are 400 mg of sulfate in a litre. How can anybody know? The water is clear, and the sulfate is in it as single ions among some $10^{25}$ water molecules.

## Give the ion a partner {#sec:grv-partner}

Here is the oldest idea of chemical analysis. Give the ion a partner with which it cannot stay in the water. For sulfate this is the barium ion:
$$ \ce{Ba^2+(aq) + SO4^2-(aq) -> BaSO4(s)}. $$
Water over solid barium sulfate holds only about 2.5 mg of it in a litre. So nearly all of the sulfate falls out as a white powder, as soon as there is enough barium.

A powder can be handled. A filter catches it. A wash takes the solution out of it. Heat drives out the water, and the balance does the rest (@fig:grv-three-views).

::: figure fig:grv-three-views {fig=a1-09-three-views-silver-chloride width=1}
A white cloud in three views, here with silver and chloride. The ions that stay in the water are left out of the equation.
:::

::: definition def:grv-gravimetry (Gravimetry) {lean="none: a definition, with nothing to prove"}
**Gravimetry** is chemical analysis by weighing. An analyte is brought into a pure solid with a known formula, all of it, and the mass of the solid says how much analyte there was. The solid that falls out of a solution is called a *precipitate*.
:::

There is a second way, without a precipitate. A solid is heated, something in it leaves as a gas, and the loss of mass says how much it was. You meet it in @sec:grv-heat.

Now the balance shows a mass. But it is the mass of the barium sulfate, and the question was about the sulfate.

## The factor {#sec:grv-factor}

The way from one to the other goes through the amount, as always (@fig:grv-path). The mass of the solid gives its amount in moles. The formula says how many ions are in one unit of the solid. The amount of the ion gives its mass.

::: figure fig:grv-path {fig=a1-09-path-of-the-factor width=1}
From the solid to the ion in three steps, and the same way in one step. Below it is a line for a solid with two atoms of the analyte in its formula.
:::

These three steps are the same each time. So chemists do them once, for one gram, and keep the result.

::: definition def:grv-gravimetric-factor (Gravimetric factor) {lean="none: a definition, with nothing to prove"}
The **gravimetric factor** $F$ of an analyte in a solid is the mass of the analyte in one gram of the solid. If one unit of the formula holds $n$ units of the analyte, then
$$ F = \frac{n\,M(\text{analyte})}{M(\text{solid})}. $$ {#eq:grv-factor}
:::

::: law law:grv-solid-of-known-formula (The solid of known formula) {evidence=lab:grv-silver-of-1905 lean="none: the first half is a claim about real solids, tested by measurement; the second half is a multiplication"}
If all of an analyte is in a pure solid of known formula, then the mass of the analyte is
$$ m(\text{analyte}) = F\,m(\text{solid}), $$ {#eq:grv-mass}
and $F$ holds for each portion, large or small, whoever has made it.
:::

It sounds like bookkeeping. It is more than that. It says that nature makes the same solid each time, with the same proportions. In @lab:grv-silver-of-1905 you can test it with ten portions, and it holds to two parts in a hundred thousand.

::: example ex:grv-sulfate (The sulfate in a mineral water)
A laboratory takes 250.0 mL of a mineral water and brings all of its sulfate into barium sulfate. The dry solid weighs 0.2453 g. How much sulfate is in a litre?

One unit of $\ce{BaSO4}$ holds one sulfate ion. With $M(\ce{SO4}) = 96.06$ g/mol and $M(\ce{BaSO4}) = 233.38$ g/mol the factor is
$$ F = \frac{\qty{96.06}{}}{\qty{233.38}{}} = \qty{0.4116}{} . $$
So the solid holds $0.4116 \times \qty{245.3}{mg} = \qty{101.0}{mg}$ of sulfate. This came from a quarter of a litre, and one litre holds
$$ \frac{\qty{101.0}{mg}}{\qty{0.2500}{L}} = \qty{404}{mg/L} . $$
*Look back.* A little less than half of the solid is sulfate, because the barium atom is heavy. That fits.
:::

@fig:grv-one-gram shows the factor for six solids that laboratories weigh every day [@harveyac21grav, Section 8.2]. Look at iron. The solid is $\ce{Fe2O3}$, so there are *two* iron atoms in one unit, and $n = 2$. Whoever forgets this finds half of the iron.

::: figure fig:grv-one-gram {fig=a1-09-one-gram-of-solid width=1}
One gram of each of six solids, and how much of it is the thing that was asked for. The nickel and the potassium have a large organic partner.
:::

## Why a heavy partner helps {#sec:grv-heavy}

You would perhaps like a solid that is nearly all analyte. For the balance it is the other way round.

A good balance in a laboratory is sure of a difference to about 0.2 mg. This error sits in the mass of the *solid*. In the mass of the ion it is $F$ times as large, and $F$ is always smaller than one. With a small factor, much solid comes from little analyte, and the same 0.2 mg count for less (@fig:grv-heavy-partner).

::: figure fig:grv-heavy-partner {fig=a1-09-lighter-share-better width=1}
What an error of 0.2 mg on the balance does to 10 mg of the analyte, for solids with different factors. The nickel is caught by a large organic partner. The point for potassium is the best of these, with 0.2 percent.
:::

The potassium salt in the figure is a good example. The partner is a boron atom with four rings of carbon and hydrogen round it. From 10 mg of potassium the chemist gets 92 mg of solid, and that is easy to weigh.

From the same reasoning comes a rule for planning. If a result shall be good to one part in a thousand, and the balance is good to 0.1 mg, then there must be at least 100 mg on the pan [@harveyac21grav, Section 8.2]. For 100 mg of silver chloride you need 25 mg of chloride. A trace in river water is far away from that. So gravimetry is a method for the main parts of a sample, and other methods are for the traces.

But the smallest factor does not always win. The solid has to pass four tests:

1. It hardly dissolves, so that all of the analyte is in it.
2. It is pure, or it can be made pure.
3. Its grains are large enough for a filter.
4. On the pan it has *one* known formula.

Sections 9.2 and 9.3 are about the second test and the third. The check is about the fourth.

::: check chk:grv-which-solid
@fig:grv-check-solids shows three solids that hold magnesium.

1. A sample holds 10.0 mg of magnesium. How many milligrams of each solid can come from it?
2. The balance is good to 0.2 mg. How large is this error in percent, for each of the three?
3. Chemists precipitate the third solid, heat it strongly, and weigh the second one. Why do they not weigh the third one, which has the smallest factor?
:::

::: figure fig:grv-check-solids {fig=a1-09-check-which-solid width=1}
For the check. Three solids with magnesium, and what happens to each of them in heat.
:::
