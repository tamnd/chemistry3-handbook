---
title: The ion that cannot cross
---

Put a soft gel into salt water. A gel is a net of long threads full of water. The threads of this gel carry minus charges, and they are tied to each other, so they cannot swim away. Small ions can go in and out as they like. No wall stands between the gel and the water. You could think that nothing divides them. But after an hour the two waters are different, and there is a voltage between them.

## Two rules that disagree {#sec:wal-two-rules}

Call the concentration of the charges on the threads $c_\mathrm{X}$, and let each have the charge number $z_\mathrm{X} = -1$. Outside is potassium chloride with the concentration $c$.

*The first rule comes from the last section.* The inside is neutral, as far as anybody can count. The minus charges of the threads need partners. So inside there must be more $\ce{K+}$ than $\ce{Cl-}$, and the difference is $c_\mathrm{X}$.

*The second rule comes from mixing.* An ion that can go everywhere goes more often from the crowded to the empty side. This would make each concentration equal inside and outside.

Both cannot hold. The way out is a voltage. A few $\ce{K+}$ too many leave the gel, as in @ex:wal-count, and the gel becomes a little negative. This voltage holds $\ce{K+}$ back in the gel and keeps $\ce{Cl-}$ out. It grows until both ions are at rest.

::: figure fig:wal-gel-in-salt {fig=p7-08-gel-in-salt width=1}
A gel with fixed minus charges in salt water. The threads stay. Potassium is crowded in the gel, chloride is rare there, and the sum of the charges is zero on both sides. The numbers of particles are chosen for the picture: 13 plus ions, 5 minus ions and 8 fixed charges in the gel, 8 and 8 outside.
:::

::: definition def:wal-donnan-equilibrium (Donnan equilibrium) {lean="none: a definition"}
Two solutions touch, and at least one ion cannot go from one to the other. When all ions that *can* cross have the same electrochemical potential on both sides, the solutions are in **Donnan equilibrium**. The voltage between them is the *Donnan potential*.
:::

A wall is one way to keep an ion in its place. A net of threads is another, and a protein that is too large for the holes of a bag is a third.

## Equal products {#sec:wal-equal-products}

Now follow the two small ions. Both may cross, and both are at rest. So each of them fits the voltage by itself @eq:pot-balance-voltage. Use the short sign
$$ u = \frac{F\,\Delta\varphi}{RT}, $$ {#eq:wal-u}
the voltage counted in steps of $RT/F$, 25.7 mV at 25 °C. Then
$$ c_{\ce{K}}^\mathrm{in} = c\,\mathrm{e}^{-u}, \qquad c_{\ce{Cl}}^\mathrm{in} = c\,\mathrm{e}^{u}. $$ {#eq:wal-two-ions}
Look at the signs. If the gel is negative, then $u < 0$. The first exponential is larger than 1 and the second is smaller. Multiply the two, and the voltage drops out:
$$ c_{\ce{K}}^\mathrm{in}\,c_{\ce{Cl}}^\mathrm{in} = c^2. $$ {#eq:wal-products}
*The product of the two concentrations is the same inside and outside.*

::: figure fig:wal-products-are-equal {fig=p7-08-products-are-equal width=1}
All pairs of concentrations with the same product as in the salt water outside, 0.1 mol/L of each. The straight lines are the pairs that are neutral together with the fixed charges. The gel sits where its line meets the curve. Computed for 25 °C.
:::

Two conditions, two unknown concentrations. @fig:wal-products-are-equal solves the problem with a pencil. A few lines solve it with letters.

::: derivation der:wal-donnan (The voltage of a gel) {lean="none: two balances and one sum of charges, with thin solutions"}
*What we look for:* $\Delta\varphi$ and the concentrations inside, from $c$, $c_\mathrm{X}$ and $z_\mathrm{X}$.

*Neutral inside.* All charges add to zero:
$$ c_{\ce{K}}^\mathrm{in} - c_{\ce{Cl}}^\mathrm{in} + z_\mathrm{X}c_\mathrm{X} = 0. $$

*Put in the two balances*, @eq:wal-two-ions:
$$ c\,(\mathrm{e}^{u} - \mathrm{e}^{-u}) = z_\mathrm{X}c_\mathrm{X}. $$
The bracket is $2\sinh u$, which is only a name for this difference. The function that undoes it is called arsinh. So $u = \operatorname{arsinh}(z_\mathrm{X}c_\mathrm{X}/2c)$, and
$$ \Delta\varphi = \frac{RT}{F}\,\operatorname{arsinh}\frac{z_\mathrm{X}c_\mathrm{X}}{2c}. $$ {#eq:wal-donnan}
With $u$ you get both concentrations from @eq:wal-two-ions.

*What we assumed.* The solutions are thin, so concentrations stand for activities. The salt has ions with one charge each. The gel is neutral in its middle: only a thin layer at its edge is not.
:::

::: figure fig:wal-path-to-arsinh {fig=p7-08-path-to-arsinh width=1}
The way of the derivation: two ions at rest and one sum of charges give one voltage and two concentrations.
:::

If your calculator has no arsinh, use $\operatorname{arsinh}x = \ln(x + \sqrt{x^2+1})$.

::: example ex:wal-donnan (One gel in two waters)
A gel has 0.10 mol/L of fixed minus charges. It lies in 0.10 mol/L of potassium chloride at 25 °C, and then in 0.010 mol/L. Find the voltage and the ions inside.

*First water.* $z_\mathrm{X}c_\mathrm{X}/2c = -0.50$, and $u = \operatorname{arsinh}(-0.50) = -0.481$. So $\Delta\varphi = 25.69 \times (-0.481) = \qty{-12.4}{mV}$. Inside are $0.10\,\mathrm{e}^{0.481} = 0.162$ mol/L of $\ce{K+}$ and $0.10\,\mathrm{e}^{-0.481} = 0.062$ mol/L of $\ce{Cl-}$.

*Check.* $0.162 - 0.062 = 0.100$, so it is neutral. $0.162 \times 0.062 = 0.0100$, the product outside.

*Second water.* $u = \operatorname{arsinh}(-5.0) = -2.312$, so $\Delta\varphi = \qty{-59.4}{mV}$. Inside are 0.101 mol/L of $\ce{K+}$ and only 0.00099 mol/L of $\ce{Cl-}$.
:::

The same gel has five times the voltage in the thinner water. This surprises many people, because "less salt" sounds like "less effect". But what counts is the ratio of the fixed charges to the salt. Much salt hides the threads. Little salt leaves each charge of a thread with little more than its own partner.

::: figure fig:wal-donnan-dial {fig=p7-08-donnan-dial width=1 interactive=p7-donnan-dial}
The voltage of a gel with 0.10 mol/L of fixed minus charges against the salt outside. In much salt it is close to zero. In little salt it follows a straight line with 59 mV for each factor of ten. Computed for 25 °C.
:::

Look at the two ends of @fig:wal-donnan-dial. On the left, in little salt, the gel behaves like a wall for $\ce{K+}$ only, and the voltage follows @eq:pot-balance-voltage. On the right it chooses nothing. The change from one to the other lies where $c$ and $c_\mathrm{X}$ have the same size.

## A sheet that lets plus through {#sec:wal-exchange-sheet}

Make the gel into a thin sheet, crowd the fixed charges to 1 mol/L or more, and put it between two waters. This is an ion-exchange membrane. People use such sheets in fuel cells and to take salt out of water [@wikipediaionmembrane2026]. One well-known kind, Nafion, has threads like those of Teflon, with groups of $\ce{-SO3^-}$ on side chains [@wikipedianafion2026].

In water with 0.010 mol/L of salt on both sides, a sheet with 1 mol/L holds 1.0 mol/L of plus ions and 0.0001 mol/L of minus ions. For one minus ion there are ten thousand plus ions. Now send a current through. Who carries it? The ions that are there (@def:mob-transport-number). So nearly all of the current is plus ions, although the holes of the sheet are wide enough for both kinds. *The sheet does not sort by size. It sorts by charge.*

::: figure fig:wal-plus-goes-through {fig=p7-08-why-a-membrane-lets-plus-through width=1}
A sheet with fixed minus charges between two waters. Plus ions walk from one fixed charge to the next. A minus ion hardly gets in. The numbers of particles are invented.
:::

The choice has a limit. Put the same sheet into salt water with 3 mol/L. Inside are now 3.5 mol/L of plus and 2.5 mol/L of minus ions, and the sheet has almost stopped choosing. So a sheet that works well in tap water can fail in strong acid or strong lye.

## Water follows {#sec:wal-water-follows}

Count all small ions, not only the charges. In the first water of @ex:wal-donnan the gel holds $0.162 + 0.062 = 0.224$ mol/L, and outside there are 0.200. The gel is stronger by 0.024 mol/L. So water goes in, and the gel swells (@fig:wal-swollen-gel). With @eq:osm-van-t-hoff the pressure is
$$ \Pi = RT\,\Delta c = 2479\ \text{J/mol} \times \qty{23.6}{}\ \text{mol/m}^3 = \qty{5.9e4}{Pa}, $$
more than half of the pressure of the air. In the thinner water it is $2.0\times10^5$ Pa. The threads stretch until their pull is as strong.

::: figure fig:wal-swollen-gel {fig=p7-08-swollen-gel width=1}
One gel in strong and in weak salt water. In weak salt water it has more ions than its neighbour, water goes in, and it is larger. The sizes are invented.
:::

So the size of a gel is a kind of meter for the salt around it. It needs no wire.

::: figure fig:wal-check-protein-bag {fig=p7-08-check-protein-bag width=1}
For question 2. Bags with small holes in salt water. A large ion in the bag cannot leave.
:::

::: check chk:the-ion-that-cannot-cross
1. A gel has fixed *plus* charges. Which sign has $\Delta\varphi$? Which small ion is crowded inside?
2. In which bag of @fig:wal-check-protein-bag is $\ce{Cl-}$ rarest, compared with the water outside? In which bag is there no voltage?
3. You add salt to the outside until $c$ is a hundred times $c_\mathrm{X}$. Use $\operatorname{arsinh}x \approx x$ and estimate the voltage at 25 °C.
4. Is a gel in Donnan equilibrium an empty battery or a charged one? Think of what happens if you wait for a year.
:::

In this section all small ions came to rest. One voltage was right for each of them. In a living cell this is not so. Potassium would come to rest at −86 mV and sodium at +67. No voltage lets both of them rest.
