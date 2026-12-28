---
title: A Stick in the Wheel
---

The model oil of @ex:oil-turns lost its first percent in three hours. The walnut oil needed days for this at 40 °C, and an oil in a closed bottle needs months. Something in a real oil stands between the radicals and the chains. Plants put it there. We press it out of the seed together with the oil.

## One hydrogen, and then silence {#sec:oil-stick}

You know the substance from O1. Vitamin E, with the chemical name tocopherol, has an O−H group on a benzene ring (@sec:rad-rest). It gives this hydrogen atom to a peroxyl radical before an oil chain can do so. Here we write $\ce{AH}$ for any antioxidant of this kind:
$$ \begin{aligned} &\ce{ROO^. + AH -> ROOH + A^.} \\ &\ce{ROO^. + A^.} \longrightarrow \text{products without a single electron}. \end{aligned} $$

::: figure fig:oil-stick {fig=e3-07-stick-in-the-wheel width=1}
Vitamin E gives its hydrogen atom to a peroxyl radical. Only the working part is drawn, and the long tail is written as R′.
:::

The first line still makes a hydroperoxide. But the partner that stays behind is not an oil radical. It is $\ce{A^.}$, a quiet one, and it does not look for the next chain. @fig:oil-quiet-radical shows why. Then a second peroxyl radical comes, and both are gone. So one molecule of the antioxidant takes *two* radicals out of the oil. We call this number $n$, and for vitamin E it is 2.

::: figure fig:oil-quiet-radical {fig=e3-07-quiet-radical width=1}
Why the new radical does not go on. The single electron of the ring part can stand at the oxygen atom and at three places of the ring. In a radical $\ce{RO^.}$ it has one place only.
:::

::: example ex:oil-who-wins (One against two thousand)
**Where do the peroxyl radicals go?** *An oil has 2.15 mol/L of linoleic acid and 1.0 mmol/L of vitamin E. The rate constants with a peroxyl radical are 62 L/(mol s) for the chain and $3.5 \times 10^6$ L/(mol s) for the vitamin [@pratt2011]. Which part of the peroxyl radicals goes to the vitamin? At which amount do both get one half?*

*Solution.* The two rates for one radical are
$$ 62 \times \qty{2.15}{} = \qty{133}{s^{-1}}, \qquad \qty{3.5}{} \times 10^{6} \times \qty{1.0}{} \times 10^{-3} = \qty{3500}{s^{-1}}. $$
The vitamin gets $3500/(3500 + 133) = 0.96$ of them, though there are 2000 chains for each of its molecules. Both get one half when $3.5 \times 10^6\,[\ce{AH}] = 133$, that is at $[\ce{AH}] = \qty{3.8e-5}{mol/L}$, or 16 mg of vitamin E in a litre.

*Check.* This is less than one twentieth of the start. So the guard holds nearly to its last molecule, and then it fails all at once. That is the knee in the curve.
:::

## Time that you can compute {#sec:oil-lag-law}

If the guard takes nearly every radical, then we know how fast it is used up. The radicals come at the rate $R_\mathrm{i}$, and each molecule of $\ce{AH}$ takes $n$ of them.

::: law law:oil-lag (The lag of a protected oil) {lean="none: an account of radicals, true while the guard takes nearly all of them"}
The lag is the number of radicals that the antioxidant can take, divided by the rate at which they come:
$$ t_\mathrm{lag} = \frac{n\,[\mathrm{AH}]_0}{R_\mathrm{i}}. $$ {#eq:oil-lag}
Here $n$ is about 2 for vitamin E. The law holds while the antioxidant takes nearly every radical, and while the starts come at a steady rate.
:::

It is the law of a tank with a leak. The amount divided by the flow gives the time. The law is used in laboratories the other way round. One measures the lag, and finds $R_\mathrm{i}$ or $n$ from it [@baschieri2021].

::: example ex:oil-lag (Twelve days of quiet)
**How long does one millimole hold?** *An oil at 40 °C has 1.0 mmol/L of an antioxidant with $n = 2$. New radicals come at $\qty{2e-9}{mol/(L s)}$. How long is the lag?*

*Solution.*
$$ t_\mathrm{lag} = \frac{2 \times \qty{1.0}{} \times 10^{-3}}{2 \times 10^{-9}} = \qty{1.0e6}{s} = \qty{278}{h}, $$
that is 11.6 days.

*Check.* Compare it with the 3 hours for one percent in @ex:oil-turns. The starts are the same in both. One molecule of antioxidant for 2000 chains has turned 3 hours into 12 days. If the bottle in a kitchen holds for two years, then its starts must be much rarer, about $\qty{3e-11}{mol/(L s)}$ for the same amount.
:::

Now take out the sheet from the start of the chapter. What did you draw for twice as much protection?

::: figure fig:oil-twice {fig=e3-07-twice-as-much-twice-as-late width=1 interactive=twice-as-much-twice-as-late}
Hydroperoxide in a model oil with 0, 0.5, 1 and 2 mmol/L of an antioxidant. The model has the rate constants of @ex:oil-turns and @ex:oil-who-wins, and enough air. The steep parts are parallel.
:::

In @fig:oil-twice twice as much gives a lag that is twice as long. And then? Then the oil runs as steeply as the others. The antioxidant does not slow the rancid part down, for when that part begins, there is no antioxidant left. It buys time. If your two curves had different slopes from the first day on, you are in good company, and you have found the most common wrong picture of an antioxidant.

::: example ex:oil-tocopherol (What the seed gives along)
**How many radicals can a crude oil take?** *A crude cottonseed oil had 1016 mg of tocopherols in a kilogram, and a refined one 23 mg [@he2026oil]. Count all of it as alpha-tocopherol, 430.7 g/mol. How many millimoles of radicals can each oil take?*

*Solution.* The crude oil has $1016/430.7 = \qty{2.36}{mmol}$ in a kilogram. With $n = 2$ it can take 4.7 mmol of radicals. The refined oil has 0.053 mmol, and it can take 0.11 mmol.

*Check.* The ratio of the two is 44, the same as that of the milligrams. If each oil had the same starts, the crude one should have a lag 44 times as long. In @lab:oil-45-days you will see what became of this forecast.
:::

## Where the law breaks {#sec:oil-law-breaks}

If a little is good, is more always better? The law says yes, without a limit. The walnut oil says no.

In the same study the group added vitamin E to the oil, 0.2 percent in one set of dishes and 2 percent in another. The first is 2 g in a kilogram, about twice as much as the crude cottonseed oil of @ex:oil-tocopherol had. The oil with 0.2 percent did *not* hold longer at 40 °C. It lost its linoleic acid three times as fast as the plain oil from the first day on, and its knee came on day 30 and not on day 45 [@canoochoa2022]. The vitamin had harmed the oil.

How can a stick push the wheel? The hydrogen of vitamin E costs 323 kJ/mol, and the weak hydrogen of the oil costs 320. The quiet radical $\ce{A^.}$ can take a hydrogen atom from an oil chain, but slowly. When there is much vitamin and there are few peroxyl radicals, $\ce{A^.}$ waits a long time for a partner, and then it does carry the chain on [@lamberson2014]. @sec:rad-more-not-better told you the same from the side of the energy. And much vitamin that is itself attacked by oxygen brings radicals of its own.

::: pitfall pit:oil-lag-law-limit (A law has an address)
@law:oil-lag is a good law for a small amount of antioxidant and a steady stream of radicals. It does not know that the quiet radical can wake up. So do not put 2 percent into it and be happy about the long time. Older studies on soybean oil found the best amount near 0.01 percent of vitamin E [@canoochoa2022], and above it more was worse.
:::

## Two guards in a row {#sec:oil-two-guards}

Some mixtures hold longer than the sum of their parts. Vitamin C can give a hydrogen atom to $\ce{A^.}$ and make $\ce{AH}$ of it again. Then one molecule of vitamin E takes many radicals, and its $n$ seems to be larger than 2 [@baschieri2021]. It is vitamin C that pays. When it is used up, vitamin E begins to go.

There is a second kind of helper, and it never touches a peroxyl radical. It binds the traces of iron and copper that break hydroperoxides (@sec:dark-cold-and-full). It does not make $n$ larger. It makes $R_\mathrm{i}$ smaller, and in @eq:oil-lag this helps as much.

::: check chk:a-stick-in-the-wheel
1. @fig:oil-check-more shows the same oil with three amounts of one antioxidant. Which curve has the most of it, and how much more than the least?
2. An oil has a lag of 20 days. Somebody moves it to a place where radicals come three times as fast. How long is the lag now?
3. Why are the steep parts of the curves in @fig:oil-twice parallel?
4. Hydroperoxide also forms during the lag. How much is it for each molecule of antioxidant that is used?
:::

::: figure fig:oil-check-more {fig=e3-07-check-which-has-more width=1}
For the check question 1. One oil with three amounts of the same antioxidant. Invented data.
:::
