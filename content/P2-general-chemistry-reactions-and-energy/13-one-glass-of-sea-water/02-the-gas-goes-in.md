---
title: The gas goes in
---

Put your ear close to the glass. You hear nothing. And yet molecules of carbon dioxide are hitting the surface of the water all the time, and some of them stay in it. Others leave. Both go on without an end (@fig:sea-gas-exchange).

::: figure fig:sea-gas-exchange {fig=p2-13-gas-exchange width=1}
Carbon dioxide crosses the surface both ways. When the air gets more of it, more go in than out. The water fills up, and more leave. In the end the two streams are equal. Only a few molecules are drawn, and no water or air.
:::

How much is in the water when the streams are equal? With twice the pressure $p$ of the gas, twice as many go in each second. With twice the amount in the water, twice as many go out. So when the streams are equal, the amount and the pressure are proportional:
$$ [\ce{CO2}] = K_0\,p. $$ {#eq:sea-gas}
For sea water of 25 °C, $K_0 = \qty{0.0284}{mol/(kg.atm)}$ [@dickson2007]. (Sea chemists still use the atmosphere, 1 atm = \const{atm}, and we do as they do in this chapter.) With 425 millionths of an atmosphere above the glass we get
$$ [\ce{CO2}] = \qty{0.0284}{} \times 425\times10^{-6} = \qty{12.1e-6}{}\ \text{mol/kg}, $$
or \qty{12}{\micro mol/kg}. This is little. If the story ended here, the sea could take up hardly anything.

## The rod has to bend {#sec:sea-rod-bends}

But the story goes on, because carbon dioxide reacts with water. You know this from the rain in @sec:pro-rain:
$$ \ce{CO2 + H2O <=> H+ + HCO3-} $$ {#eq:sea-first-step}
We write $\ce{H+}$ here for short, and mean the proton with the water around it.

This step takes time. Most steps with protons are over in a millionth of a second. This one needs 19 seconds for the first half at 25 °C [@johnson1982]. Why so slow? Look at the shapes in @fig:sea-rod-bends. This is more than a proton that hops from one molecule to the next. A new bond must form between carbon and oxygen, and the straight molecule has to bend for it. Few collisions bring enough energy.

::: figure fig:sea-rod-bends {fig=p2-13-rod-bends width=1}
Carbon dioxide is a straight rod. In hydrogencarbonate the carbon has three neighbours in a flat triangle. The time is for sea water of 25 °C [@johnson1982].
:::

## The proton finds a home {#sec:sea-proton-home}

Now there is a new proton in the glass. In pure water it would swim about and make the water sour. What does it do in the sea?

Look again at the coloured bars of @fig:sea-ion-bars. Some of these ions are bases. When a base and a proton meet, they stay together most of the time. The one that matters most is carbonate:
$$ \ce{H+ + CO3^2- <=> HCO3-} $$ {#eq:sea-second-step}
Add @eq:sea-first-step and @eq:sea-second-step. The proton cancels, and this is left:

::: reaction rxn:sea-main (The main reaction of this chapter)
$$ \ce{CO2 + CO3^2- + H2O <=> 2HCO3-} $$
:::

Read it slowly. One carbon dioxide comes in. One carbonate *disappears*. Two hydrogencarbonates are there in the end. Take out your paper from the opening page: more carbon dioxide means *less* carbonate. The gas brings carbon, but it also brings an acid, and the acid uses carbonate up.

How far does it go? Its constant is that of the first step divided by that of the second acid step, because we used the second one backwards. In sea water of 25 °C the two are $\mathrm{p}K_1 = 5.85$ and $\mathrm{p}K_2 = 8.97$ [@dickson2007], so
$$ K = \frac{K_1}{K_2} = 10^{\qty{8.97}{} - \qty{5.85}{}} = 10^{\qty{3.12}{}} = \qty{1.3e3}{}. $$
The number has a plain meaning: $[\ce{HCO3-}]^2$ is 1300 times the product $[\ce{CO2}][\ce{CO3^2-}]$. So carbon dioxide and carbonate cannot both be plentiful in one water. As long as hydrogencarbonate stays nearly the same, one of the two can only go up when the other goes down.

## A hundred molecules {#sec:sea-hundred}

Not every molecule meets a carbonate. Suppose that the air above the sea gets 1 percent more carbon dioxide and we wait until the streams are equal again. A few more molecules have stayed in the water. Count a hundred of these newcomers. @fig:sea-hundred shows where they are now. (You will be able to compute this after the next section.)

::: figure fig:sea-hundred {fig=p2-13-hundred width=1}
What becomes of the next hundred. The widths are to scale. Computed for the water north of Hawaii in 2023, 25.8 °C, with the constants of the guide [@dickson2007].
:::

Out of a hundred, 64 have used up a carbonate, 28 have used up a borate, and 3 a hydroxide. Only 5 still are carbon dioxide. And only these 5 count for the stream that goes back into the air.

So for a small step the sea takes in nearly twenty times as much as you would think from @eq:sea-gas. Check the count of the charge: before, the 64 carbonates had 128 minus charges. Now 128 hydrogencarbonates have 128. The 28 and the 3 are swaps of one for one. The gap of @sec:sea-small-gap is filled as before.

Borate is the ion of boric acid, a weak acid that the sea holds in small amounts. It takes a proton in this way:
$$ \ce{B(OH)4- + H+ <=> B(OH)3 + H2O} $$

Who has the carbon, all in all? @fig:sea-three-species-graph is the graph of @fig:pro-carbonate-fractions again, but this time for sea water.

::: figure fig:sea-three-species-graph {fig=p2-13-three-species-graph width=1 interactive=carbon-at-a-ph}
The three forms of the carbon in sea water of 25.8 °C and salinity 35. The band is the pH that the surface near Hawaii had from 1988 to 2023. The thin dashed curves are for pure water at 25 °C.
:::

In the band of today's sea, 89 percent is hydrogencarbonate, 11 percent carbonate and not even 1 percent carbon dioxide. When the pH goes down, you walk to the left in this graph. The orange curve falls, and that is the carbonate.

Why are the curves of the sea farther left than those of pure water? In the sea each carbonate ion is surrounded by $\ce{Mg^2+}$, $\ce{Na+}$ and $\ce{Ca^2+}$. These plus charges keep it company and lower its energy, so the proton leaves hydrogencarbonate more easily. The constants of pure water are wrong here, by a factor of 23 for the second step. Sea chemists therefore measured new ones, in sea water itself. How one can compute such an effect is a question for volume P3.

## Does the pH care? {#sec:sea-same-dose}

If the sea swallows the protons, does its pH change at all? Try it with a pencil and two glasses. Give each \qty{10}{\micro mol} of carbon dioxide for one kilogram, one with pure water and one with sea water.

In pure water almost nothing takes the protons. The pH goes from 7.00 to 5.73, and the amount of $\ce{H+}$ rises to 19 times what it was. In sea water the pH goes from 8.04 to 8.02. @fig:sea-same-dose has the whole of it.

::: figure fig:sea-same-dose {fig=p2-13-same-dose width=1}
The same dose of carbon dioxide in one kilogram of pure water and of sea water, computed. Sea water has bases that take the protons. Pure water has almost none.
:::

You know such a mixture from Chapter 9. It is a [[buffer-solution>|buffer]], and the figure shows what it is worth. But do not take the flat line for good news. It is flat because carbonate is being spent. A buffer that works is a buffer that is used up. And the dose is not the same in the real sea. Because it hides the gas so well, the sea takes in more of it. If the carbon dioxide in the air of today doubled, a kilogram of sea water would take up between eight and nine times as much new gas as a kilogram of pure water. So its pH falls after all. (Why not twenty times, as before? In a large step the carbonate runs short. And pure water turns a part of its gas into hydrogencarbonate too.)

::: check chk:the-gas-goes-in
1. A friend says: "Carbon dioxide brings carbon. Carbonate is made of carbon. So there will be more of it." At which step does this go wrong?
2. The pressure of carbon dioxide above the glass was 282 millionths of an atmosphere in the year 1800. How much $\ce{CO2}$ was dissolved in a kilogram of sea water at 25 °C?
3. After 57 seconds, how much of the freshly dissolved carbon dioxide has not reacted with water yet, if nothing goes backwards?
4. In @fig:sea-three-species-graph, at which pH is there as much carbonate as hydrogencarbonate in sea water, and what is this number called?
:::
