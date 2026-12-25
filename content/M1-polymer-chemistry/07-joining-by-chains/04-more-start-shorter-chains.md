---
title: More Starts, Shorter Chains
---

A kettle is too slow. What do you do? You give more starter, or you make it warmer. Both work, and both cost something. This section says what.

## Four times as much starter {#sec:rdc-four-times}

Look at @eq:rdc-living once more. The initiator stands under a root. Four times as much of it gives four times as many births in a second, but only *twice* as many living chains. So the speed doubles.

And the length? The living chains are twice as many, so each of them meets a partner twice as soon. It lives half as long, and it takes up half as many units. The mean length falls to a *half*.

Did you choose "twice" and "half" on the first page? Then you have seen the heart of it. If you chose "four times" for the speed, you counted the births and forgot the deaths. If you chose "longer" for the length, you are in the trap of @mis:rdc-more-starter.

::: figure fig:rdc-root {fig=m1-07-rate-with-the-square-root width=1}
Speed and length against the amount of initiator, both as multiples of the first flask, on axes that go in equal factors. One line climbs with the slope 1/2, the other falls with the slope −1/2. Computed.
:::

::: figure fig:rdc-double {fig=m1-07-double-the-starter interactive=double-the-starter width=1}
**Slide the starter.** The amount goes from a quarter of the first flask to four times as much. The bars show the births, the living chains, the speed, the life and the length. First guess which bars grow, and then slide.
:::

There is a way to say this without a formula. Think of a town with a fixed heap of bricks, and of builders who come in, build towers, and leave in pairs as soon as two of them meet. More builders lay more bricks in an hour. But they also meet more often, so each tower is left sooner. The heap gets used up faster, and the towers are lower.

## The price in one line {#sec:rdc-price}

Multiply speed and length. In $r$ stands $[\mathrm{M}\bullet]$ above the line, and in $\nu$ it stands below. So

$$ r \, \nu = \frac{k_\mathrm{p}^2}{2k_\mathrm{t}} [\mathrm{M}]^2 . $$ {#eq:rdc-price}

The starter is gone from this equation. For a given monomer at a given temperature and concentration, the product of speed and length is *fixed*. Whoever wants chains that are ten times longer must wait ten times longer. It does not matter which starter you take. There is only one way out of this bargain: a radical that cannot meet a second one. One can lock each radical in a tiny drop of its own, and this is what the makers of latex do. The books call it emulsion polymerization, and we leave it with this one sentence.

## Heat {#sec:rdc-heat}

Now the flask gets warmer. All three constants grow, but not by the same factor, for their hills have different heights (@fig:rdc-hills). What does the mixture of them do?

A constant follows the law of Arrhenius, $k = A\,\mathrm{e}^{-E_\mathrm{a}/RT}$ (P4 Chapter 4). If you multiply two constants, their energies add. If you divide, they subtract. And a root takes a half. So you can read the energy of the speed from @eq:rdc-rate:

$$ E(r) = E_\mathrm{p} + \tfrac{1}{2}\left(E_\mathrm{d} + E_e\right) - \tfrac{1}{2}E_\mathrm{t} . $$ {#eq:rdc-heat-rate}

In @eq:rdc-units the living chains stand below the line, so the birth changes its sign:

$$ E(\nu) = E_\mathrm{p} - \tfrac{1}{2}\left(E_\mathrm{d} + E_e\right) - \tfrac{1}{2}E_\mathrm{t} . $$ {#eq:rdc-heat-length}

$E_e$ is a small term of 5.7 kJ/mol. The efficiency grows a little with the temperature too, because warm radicals leave their cage more easily.

::: example ex:rdc-heat (Ten degrees more)
*What we have for styrene.* $E_\mathrm{p} = 32.5$, $E_\mathrm{d} = 130.2$, $E_e = 5.7$ and $E_\mathrm{t} = 25 \pm 6$ kJ/mol [@alghamdi2024].

*The speed.* $32.5 + 68.0 - 12.5 = \qty{88.0}{kJ/mol}$. From 60 to 70 °C this is a factor of 2.5.

*The length.* $32.5 - 68.0 - 12.5 = \qty{-48}{kJ/mol}$. The sign is the news. From 60 to 70 °C the length falls to 0.60 of what it was.

*Compare.* The paper has six measured speeds of styrene between 50 and 85 °C. A straight line through them gives 88.7 kJ/mol (@fig:rdc-against-heat). It must come near to 88.0, because the 25 was computed from these speeds.

*Look back.* A test from outside is the length. The top of the *measured* curve of the masses moves with $-55 \pm 2$ kJ/mol for styrene and with $-52 \pm 6$ for methyl methacrylate, while our sum gives $-48 \pm 3$ and $-65 \pm 6$. The sign is right, and the size is right within about a quarter. More we should not claim.
:::

::: figure fig:rdc-against-heat {fig=m1-07-measured-against-heat width=1}
Styrene and methyl methacrylate from 50 to 90 °C. Left: the constant of the speed, each point measured. Right: the mean length, computed in the paper from these speeds. The lines are our fits.
:::

::: figure fig:rdc-three-energies {fig=m1-07-three-energies-make-one width=1}
How the energies of styrene add up, for the speed on the left and for the length on the right, in kJ/mol. The large birth stands on both sides, once with plus and once with minus.
:::

So the two sums differ only in the sign of the birth. *Heat makes the birth much faster, and the birth helps the speed and hurts the length.* That is why warm kettles give short chains.

If you find 9 kJ/mol for the end of styrene in another table, do not be surprised. This is the value for two radicals with one unit each. Real chains get longer when it is colder, and long chains meet more slowly. The number 25 has this in it. Put a 9 into the sum, and you get 96 kJ/mol, which does not fit the points.

::: check chk:rdc-hotter (Warmer, or more?)
::: figure fig:rdc-check-hotter {fig=m1-07-check-hotter width=1}
Four changes, and two empty columns.
:::

1. Fill in the table of @fig:rdc-check-hotter: does it get faster or slower, longer or shorter?
2. Two changes make the reaction faster *and* the chains longer or keep them from getting shorter. Is there one among the four?
3. You want chains that are three times as long, and you change only the starter. How much do you take, and how long do you wait?
:::
