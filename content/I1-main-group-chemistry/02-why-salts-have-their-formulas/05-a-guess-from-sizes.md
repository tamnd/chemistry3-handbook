---
title: A guess from sizes
---

A friend gives you a formula, $\ce{CaCl2}$, and no other word. No crystal, no X-rays, no pattern. How strongly does it hold? If you could answer this within some percent, you could test every salt that anybody can write down.

It sounds like too much to ask. But look at the ladder and at the table of patterns once more. There are two hints in them.

## Two facts and a short formula {#sec:cyc-short-formula}

The first hint: divide the Madelung constant by the number of ions in the formula, and all patterns look alike. In Section 2.3 we found 0.87, 0.88, 0.82 and 0.84. An unknown pattern will not be far from these.

The second hint: the bracket $(1 - 1/n)$ is always close to 1. For $n$ between 5 and 12 it runs from 0.80 to 0.92. And large ions have the larger $n$. So one can write a bracket that knows only the distance.

Anatoli Kapustinskii put both hints into one formula. He took one constant for all patterns, and for the distance the sum of the sizes of two ions [@libretextskapustinskii2026]. @fig:cyc-guess-without-a-structure shows what is left to do: count the ions, multiply the charges, add two sizes.

::: figure fig:cyc-guess-without-a-structure {fig=i1-02-guess-without-a-structure width=1}
All that the short formula asks for. For CaCl₂: three ions, the charges 2 and 1, and the sizes 104 and 180 pm.
:::

::: model mod:cyc-kapustinskii (The short formula of Kapustinskii) {lean="none: a fit to measured crystals, not a law"}
A formula unit has $\nu$ ions with the charges $z_+$ and $z_-$, and $r$ is the sum of the sizes of the two ions. Then
$$ E_\mathrm{latt} \approx \qty{121380}{kJ.pm/mol} \times \frac{\nu\,\lvert z_+z_-\rvert}{r}\left(1 - \frac{\qty{34.5}{pm}}{r}\right). $$ {#eq:cyc-kapustinskii}
It is a fit. For the salts of lithium to rubidium it comes out 2 to 5 percent too small, and for those of caesium 8 percent. For the fluorides and chlorides of magnesium to barium it is right within 2 percent.
:::

The constant is no mystery. It is $C$ times one half of the Madelung constant of rock salt: $138{,}935 \times 0.874 = 121{,}400$. So the formula treats every crystal as if it were rock salt. The 34.5 pm stand for the push. For salt $34.5/282$ is 0.122, as if $n$ were 8.2.

## Where do the sizes come from? {#sec:cyc-sizes}

X-rays measure distances from nucleus to nucleus, not sizes. P1 showed that the distances of four crystals can be cut into sizes if you agree on one of them, 133 pm for $\ce{F-}$ (@der:pul-ionic-radii). We go on from there and cut more crystals. $\ce{KBr}$ gives the size of $\ce{Br-}$, $\ce{CaF2}$ that of $\ce{Ca^2+}$, and so on.

| Ion | pm | Ion | pm | Ion | pm |
| --- | --: | --- | --: | --- | --: |
| $\ce{Li+}$ | 68 | $\ce{Mg^2+}$ | 74 | $\ce{F-}$ | 133 |
| $\ce{Na+}$ | 99 | $\ce{Ca^2+}$ | 104 | $\ce{Cl-}$ | 180 |
| $\ce{K+}$ | 134 | $\ce{Sr^2+}$ | 118 | $\ce{Br-}$ | 196 |
| $\ce{Rb+}$ | 149 | $\ce{Ba^2+}$ | 135 | $\ce{I-}$ | 219 |
| $\ce{Cs+}$ | 177 | | | $\ce{O^2-}$ | 137 |

Do such numbers mean anything? Test them where they were not used. For $\ce{NaBr}$ they foretell $99 + 196 = 295$ pm, and 298.9 is measured. For $\ce{RbI}$ it is 368 against 367. Good.

For $\ce{LiCl}$ they foretell 248, and the crystal has 257. That is a miss of 9 pm, the largest in our table. @fig:cyc-chlorides-touch shows why. The lithium ion is so small that the chloride ions touch *each other* before they touch it. It rattles in its hole. But then the distance between two chlorides must be twice the size of $\ce{Cl-}$. In $\ce{LiCl}$ it is $\sqrt2 \times 257.0 = \qty{363}{pm}$, and half of this is 182 pm. Our table says 180. Two different ways lead to nearly the same size, and that is the best proof that the idea of a size has some truth in it.

::: figure fig:cyc-chlorides-touch {fig=i1-02-chlorides-touch width=1}
One layer of KCl and one of LiCl, to scale. In KCl unlike ions touch. In LiCl the chlorides touch each other, and the lithium ion has room to spare.
:::

::: example ex:cyc-calcium-chloride (The formula of a friend)
For $\ce{CaCl2}$ we have $\nu = 3$, $\lvert z_+z_-\rvert = 2$ and $r = 103.5 + 180.3 = \qty{283.8}{pm}$. So
$$ E_\mathrm{latt} \approx \qty{121380}{} \times \frac{3 \times 2}{\qty{283.8}{}} \times \left(1 - \frac{\qty{34.5}{}}{\qty{283.8}{}}\right) = 2566 \times \qty{0.878}{} = \qty{2254}{kJ/mol}. $$
The ladder of $\ce{CaCl2}$ has 2255. That it is so close is luck. For $\ce{MgCl2}$ the formula gives 2478, and the ladder 2524.
:::

For salt you now have more than one estimate, so keep them apart. Born and Landé gave 753, with $n = 8$ and the measured distance. The short formula gives 756 with the same measured 282.0 pm. With the sum of the two sizes, 279.0 pm, it gives 762. The ladder stands at 787, and no estimate comes closer than 3 percent.

Now go back to the salt that is not there. In Section 2.2 its lattice was a loan. Ask the short formula instead how small $\ce{Na^2+}$ would have to be. To reach the 4711 kJ/mol that $\ce{NaCl2}$ needs, $r$ has to be 103 pm. But the chloride ion by itself has 180. Even an ion $\ce{Na^2+}$ without any size would not do. So the verdict stands without a loan.

## First the charge, then the size {#sec:cyc-charge-first}

What makes a crystal strong? @fig:cyc-small-and-charged puts the measured lattices of the halides of two groups into one picture. They lie on two curves. Inside a curve, smaller ions hold more strongly. But the step from one curve to the other is larger than anything that size can do.

::: figure fig:cyc-small-and-charged {fig=i1-02-small-and-charged width=1}
The lattice enthalpy against the distance of the neighbours. Below, salts with ions of one charge. Above, fluorides with a metal ion of two charges. The lines are the short formula. For the fluorides the distance is the sum of the two sizes. Data: [@wagman1982; @swanson1953a; @swanson1955a] and the distances of Section 2.4.
:::

You can see it in @eq:cyc-kapustinskii. From $\ce{CsI}$ to $\ce{LiF}$ the distance shrinks from 396 to 201 pm, nearly by half. This gives a factor of 1.7. Doubling both charges gives 4 at once. So when you compare two salts, look at the charges first, then at the number of ions, and then at the sizes. In this way you can rank eight solids in your head:

$$ \ce{CsI} < \ce{KBr} < \ce{NaCl} < \ce{LiF} < \ce{BaCl2} < \ce{CaCl2} < \ce{CaF2} < \ce{MgO}. $$

The formula gives 560, 659, 762, 999, 2054, 2254, 2630 and 3855 kJ/mol for them. The first seven agree with their ladders within 8 percent. The last one cannot be checked by a ladder, since nobody can weigh the free $\ce{O^2-}$.

## What is it good for? {#sec:cyc-melting}

No thermometer shows a lattice enthalpy, but it does show when a crystal melts. In the melt the ions are loose, though still close together, so melting costs only a small part of the lattice. Still, the order may be kept. @fig:cyc-melting-follows-lattice has four sodium salts. From fluoride to iodide the lattice becomes weaker, and the melting point falls from 1269 to 933 K [@janaf2026].

::: figure fig:cyc-melting-follows-lattice {fig=i1-02-melting-follows-lattice width=0.9}
The melting points of four sodium salts against their lattice enthalpies. Data: [@janaf2026; @wagman1982].
:::

Four points in a row are not a law. The order holds best inside such a small family, where only one thing changes. Between families other things count too.

## A rule that is right half of the time {#sec:cyc-size-ratio}

Sizes tempt us to ask for more. Could they also foretell the *pattern*? There is an old rule for it. Think of balls. A small ball among large ones touches four of them, a larger one six, and one of nearly the same size eight. The geometry gives the limits for the ratio small to large: up to 0.414 four neighbours, up to 0.732 six, and above it eight.

It is a fine idea with a clear forecast. @fig:cyc-size-ratio-map tests it with 17 salts of the alkali metals.

::: figure fig:cyc-size-ratio-map {fig=i1-02-size-ratio-map width=1}
The ratio of the two sizes for 17 salts, and the pattern that each one has. In the band where a point lies, the rule foretells the number of neighbours that is written there. Full points obey, open ones do not.
:::

It is right for 10 of 17. Five salts should have eight neighbours and have six, and two should have four and have six. A textbook says the same of the rule: for these salts it gets about half [@libretextsradius2026]. Why does it fail so often? You know the reason already. The Madelung constants for six and eight neighbours differ by less than one percent. Where so little is at stake, small things decide, such as the push between ions of one sign or the leaning clouds. A rule about balls does not see them.

The failure teaches something about models. The estimate of the *energy* is good, since it adds up millions of pulls. The forecast of the *pattern* is poor, since it hangs on a small difference of two large numbers.

And what of ions that are not balls, such as sulfate or an ion with a long tail? They have no size that you could look up. But they fill room, and the volume of one formula unit can take the place of the distance. With this idea a group in 1999 explained why a salt that people had tried to make does not form [@jenkins1999].

::: figure fig:cyc-check-rank-four {fig=i1-02-check-rank-four width=1}
For the check: four crystals, drawn to scale, with the charges of their ions.
:::

::: check chk:a-guess-from-sizes
1. Put the four solids of @fig:cyc-check-rank-four in order of their lattice enthalpies, without a calculator. Give one reason for each step.
2. Estimate the lattice of $\ce{SrCl2}$ with @eq:cyc-kapustinskii and the table of sizes.
3. The size of an ion cannot be measured by itself. What can be measured, and what is agreed?
4. The rule of the size ratio fails for $\ce{KF}$, whose ions are equally large. What does it foretell, and why is the mistake a small one in energy?
:::

So far each miss was a few percent, always the same way, and we could live with it. Now comes a metal ion of the size of sodium and with the charge of sodium. Its salts miss by three times as much.
