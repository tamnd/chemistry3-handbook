---
title: Joules in a kilogram
---

A ray that goes through you and comes out as it went in has done nothing. Only what it leaves behind can matter. So the first question about a dose is a question about energy: how much of it stays?

## The same energy, two bodies {#sec:dse-energy-over-mass}

In @fig:dse-energy-over-mass the same 0.04 J from rays stay in two bodies. In the small one 20 kg share them, in the large one 80 kg. Each kilogram of the small body gets four times as much.

::: figure fig:dse-energy-over-mass {fig=p10-06-energy-over-mass width=1}
The same energy in a small and in a large body. The dose asks what each kilogram gets. Drawn.
:::

::: definition def:dse-absorbed-dose (Absorbed dose) {concept=absorbed-dose lean="none: a definition, with nothing to prove"}
The **absorbed dose** $D$ is the energy that rays leave in a piece of matter, divided by the mass of the piece:
$$ D = \frac{\text{energy that stays}}{m} \qquad \qty{1}{Gy} = \qty{1}{J/kg} $$ {#eq:dse-gray}
Its unit is the gray.
:::

The gray does not ask which matter it is. Water, lead and a person can all have a dose of 1 Gy. It also does not ask how long it took. So a dose without a time is only half a sentence.

::: example ex:dse-warming (How warm is a gray?)
*Given.* One kilogram of water takes up 1 J from rays, so it gets 1 Gy. The heat capacity of this water is 4184 J for each degree. *How much warmer does it get?*

*Compute.* $\qty{1}{J}/(\qty{4184}{J/K}) = \qty{0.00024}{K}$.

*Look back.* That is a quarter of a thousandth of a degree. No fever thermometer sees it. Compare it with a sip of tea: 20 g of tea at 50 °C cool down to 37 °C in a person of 70 kg. If the body warmed like water, it would get $20 \times 13/70{,}000 = 0.0037$ degrees warmer. One sip of tea warms you as much as 16 gray would. That does not make 16 gray small. It is more than a hundred times the highest rung of the ladder in @sec:dse-rungs. Warmth is the wrong measure for rays.
:::

::: figure fig:dse-warming {fig=p10-06-warming-that-nobody-feels width=1}
How much a body of water gets warmer, from one gray and from a sip of tea for a person of 70 kg. Computed.
:::

One gray is a large unit. Nearly all doses in this chapter are thousandths of it (milligray, mGy) or millionths (microgray, µGy). And still nobody worries about tea, and everybody has rules about rays. So warmth cannot be the point.

## A few breaks in the wrong place {#sec:dse-few-breaks}

Heat gives a tiny push to *every* molecule. Share 1 Gy among all molecules of water, and each one gets about $2\times10^{-7}$ eV. To tear a bond takes some electronvolts, more than ten million times as much. Heat of this size tears nothing.

A ray does not share. The mean electron from potassium-40 carries 0.56 MeV [@iaealivechart2026], and it hands this energy over in many single blows along a short path. Where a blow lands, an electron is torn off or a bond breaks (@fig:dse-few-breaks). Nearly all molecules notice nothing. A few are broken.

::: figure fig:dse-few-breaks {fig=p10-06-few-breaks-in-the-wrong-place width=1}
The same energy in two forms. Left: each molecule shakes a little more. Right: one path with a few broken places, and one of them lies on the long molecule. Drawn, not to scale.
:::

A cell has a lot of water and only two copies of most of its plans. If a water molecule breaks, others are there. A break in the DNA is another thing, because the plan is damaged. Cells are good at repairing this. But when a repair goes wrong, the cell can die, or after years it can become a cancer [@epafacts2026].

So harm by rays is no burning by heat. It is damage to information, and it has two forms. When a large dose comes in a short time, so many cells die that organs fail. Doctors know much about this, and this book leaves it to them. When the dose is small, nearly always nothing follows, and once in a while a cancer. This second form is a matter of *chance*, and the rest of the chapter is about it.

::: remark (Energy sets the scale, and the packet does the harm)
A dose counts joules in a kilogram. It is a good measure because each joule brings a certain number of blows. It is no measure of warmth.
:::

## From becquerel to gray {#sec:dse-becquerel-to-gray}

How do you get a dose when all you know is how often a source decays? You follow the energy.

::: derivation der:dse-from-activity (A dose from an activity) {lean="none: a product of numbers with their units"}
*How many decays?* A source with the activity $\mathcal{A}$ has $\mathcal{A}\,t$ decays in the time $t$, as long as the activity stays the same.

*How much energy?* Of each decay a certain energy stays in the body. Call it $q$. It is never more than the energy of the decay, and often much less, because some rays fly away. In all this is $\mathcal{A}\,t\,q$.

*For how much matter?* Divide by the mass $m$:
$$ D = \frac{\mathcal{A}\,t\,q}{m} $$ {#eq:dse-from-activity}
:::

Look at what stands between the becquerel and the gray: a time, an energy and a mass. Whoever knows only the becquerels lacks three numbers.

::: example ex:dse-own-potassium (The potassium in your own body)
*Given.* In an adult of 70 kg about 4400 nuclei of potassium-40 decay in each second (@sec:dec-you). *How large is the dose in one year?*

*The energy that stays.* In 89.3 percent of the decays an electron flies out, with 0.560 MeV on average. It stays in the body. In 10.7 percent a gamma ray of 1.461 MeV comes [@iaealivechart2026]. Some of these rays leave the body. We guess that half of their energy stays:
$$ q = \qty{0.893}{}\times\qty{0.560}{} + \qty{0.107}{}\times\frac{\qty{1.461}{}}{2} = \qty{0.58}{MeV} = \qty{9.3e-14}{J} $$

*The dose.* A year has $\qty{3.16e7}{s}$. So
$$ D = \frac{\qty{4400}{s^{-1}}\times\qty{3.16e7}{s}\times\qty{9.3e-14}{J}}{\qty{70}{kg}} = \qty{1.8e-4}{J/kg} = \qty{0.18}{mGy} $$

*Check it another way.* The committee of the United Nations on radiation gives 0.17 mSv in a year for potassium-40 in the body [@unscear2024annexb]. For electrons and gamma rays the two units have the same number, as you will see. And our guess of one half does not matter much: with none or all of the gamma energy the result is 0.16 or 0.21.
:::

That is a dose which nobody can leave out. Potassium is in each living cell, and a person without it is not alive.

::: figure fig:dse-check-unit {fig=p10-06-check-which-unit width=1}
Five questions. For which of them do you need becquerel, for which gray and for which sievert?
:::

::: check chk:joules-in-a-kilogram
1. Fill in the last column of @fig:dse-check-unit. For the sievert a guess is enough, for it comes in the next section.
2. A piece of plastic of 50 g takes up 0.1 J from a beam. How large is its dose?
3. Somebody says: "Rays burn you from inside, as a microwave oven does." What is right about the energy, and what is wrong about the harm?
4. Two samples have 1000 Bq each. In one the rays are electrons that stay in the sample, in the other most rays are gamma rays that fly away. Which sample gives *itself* the larger dose?
:::
