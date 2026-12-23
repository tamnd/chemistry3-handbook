---
title: Partners with charges
---

So far the partners did not notice each other until they touched. Ions do. A plus ion and a minus ion pull at each other from a distance, and two plus ions push each other away. In a crowd this changes who finds whom. By how much?

## How far does a charge reach? {#sec:cro-reach}

Take two ions with the charge numbers $z_\mathrm{A}$ and $z_\mathrm{B}$ at the distance $r$. Coulomb's law gives their energy, as in P1 (@eq:bon-coulomb). In a liquid the molecules between them weaken it by a factor $\varepsilon$, the *relative permittivity*. For one mole of pairs
$$ E(r) = \frac{z_\mathrm{A}z_\mathrm{B}\,e^2 N_\mathrm{A}}{4\pi\varepsilon_0\,\varepsilon\,r}. $$ {#eq:cro-coulomb}
Water has $\varepsilon$ = 78.4 at 25 °C [@iapws2011], so an ion in water is 78 times weaker than in an empty space. Is anything left?

The right ruler for this question is $RT$. An energy that is small against $RT$ is lost in the pushes of the crowd. So ask for the distance at which the pull is *exactly* as large as $RT$. For single charges,
$$ r_\mathrm{c} = \frac{e^2 N_\mathrm{A}}{4\pi\varepsilon_0\,\varepsilon\,RT} = \qty{0.72}{nm} \quad\text{in water at 25 °C}. $$ {#eq:cro-reach}
The books call it the Bjerrum length [@wikipediabjerrumlength2026]. It is two or three water molecules wide (@fig:cro-reach). Inside this distance the charge rules, and outside it the crowd does.

::: figure fig:cro-reach {fig=p4-12-where-pull-equals-heat width=1}
The distance at which the pull of two single charges is as large as $RT$. In water it is 0.72 nm, and some water molecules are drawn to the same scale. In hexane, with $\varepsilon$ = 1.89, it is 30 nm, more than forty times as far.
:::

@fig:cro-pull-push has the energy as a curve. At the touching distance of two ions with their water, about 0.5 nm, the pull is 3.5 kJ/mol, so it is a little more than $RT$. In water ions feel each other, but only at the last moment.

::: figure fig:cro-pull-push {fig=p4-12-pull-and-push width=0.95}
The energy of two single charges against their distance, in water at 25 °C. Below, opposite signs: a slope towards each other. Above, equal signs: a hill. The shaded band is $\pm RT$. Computed from @eq:cro-coulomb.
:::

## A factor for the limit {#sec:cro-factor}

Now go back to the stream to a ball. With charges, each B is not only pushed about at random. It also slides down the slope of the energy, or up. Peter Debye put both into one equation, and the end of it is short [@eigen1967; @wikipediadiffusioncontrolled2026].

::: law law:cro-charge-factor (Charges and the limit) {lean="none: a law of nature; ions as points in a smooth liquid without salt"}
For partners with the charge numbers $z_\mathrm{A}$ and $z_\mathrm{B}$ the limit is
$$ k_\mathrm{D} = 4\pi Dd\,N_\mathrm{A}\cdot f, \qquad f = \frac{x}{\mathrm{e}^{x}-1}, \qquad x = z_\mathrm{A}z_\mathrm{B}\,\frac{r_\mathrm{c}}{d}. $$ {#eq:cro-charge-factor}
The number $x$ is the energy at the touch, divided by $RT$.
:::

Test it before you use it. Without charge $x$ goes to 0, and then $f$ goes to 1. With a strong pull $x$ is large and negative, $\mathrm{e}^x$ is nearly 0, and $f$ becomes $-x$. Then $d$ drops out of the product $d \cdot f$, and what is left is $|z_\mathrm{A}z_\mathrm{B}|\,r_\mathrm{c}$. *The ion catches everything that comes within its reach.* With a strong push $f$ is nearly $x\,\mathrm{e}^{-x}$, and there is the hill of Arrhenius again.

::: example ex:cro-ions (Three pairs of ions)
Two ions in water react at a distance of 0.75 nm, with a layer of water still between them. How does the limit change if the product of the charges is −1, +1 or −2?

*Solution.* For −1, $x = -0.715/0.75 = -0.953$, and $f = -0.953/(0.386 - 1) = 1.55$. For +1, $x = +0.953$ and $f = 0.953/(2.594 - 1) = 0.60$. For −2, $x = -1.91$ and $f = -1.91/(0.149 - 1) = 2.24$.

*Look at the sizes.* These are not powers of ten. In water a single pair of charges changes the limit by about one half, up or down. Water hides charges so well that ions meet nearly like neutral molecules.
:::

@fig:cro-bars has all products from −4 to +4. The two sides are not alike. The pull gives at most a factor of four. The push goes on to divide, and at +4 only a twelfth of the limit is left.

::: figure fig:cro-bars {fig=p4-12-charge-factor-bars width=0.95}
The factor $f$ for the products of charges from −4 to +4, at a distance of 0.75 nm in water at 25 °C. Without charges it is 1. Computed from @eq:cro-charge-factor.
:::

## The two that are faster {#sec:cro-two-protons}

Now the prediction from the first page. In water $\ce{H3O+}$ and $\ce{OH-}$ make two molecules of water. You have one half of the answer: the product of the charges is −1, so the pull gives a factor of 1.55 at 0.75 nm. From 7 billion this would make 11 billion.

And what was measured? $1.4 \times 10^{11}$ L/(mol s) at 25 °C [@eigen1967, page 193]. This is *twelve times* more. Eigen needed a new method to see so fast a reaction at all. Where does the other half come from?

::: example ex:cro-proton (The other half)
How well an ion carries current in water tells how fast it walks, by the law $D = RT\lambda/F^2$. Here $\lambda$ is its molar conductivity, 349.8 S cm²/mol for $\ce{H3O+}$ and 198.6 for $\ce{OH-}$, while most other ions have 40 to 80 [@wikipediamolarconductivity2026]. What is the limit for the two?

*Solution.* For $\ce{H3O+}$, $D = 2479 \times 349.8 \times 10^{-4}/96{,}485^2 = 9.31 \times 10^{-9}\ \mathrm{m^2/s}$. For $\ce{OH-}$ it is $5.29 \times 10^{-9}$. Together they are $1.46 \times 10^{-8}$, *seven times* the sum of two small molecules. With $d$ = 0.75 nm the neutral limit is $4\pi \times 1.46 \times 10^{-8} \times 0.75 \times 10^{-9} \times N_\mathrm{A} = 8.3 \times 10^{10}$ L/(mol s). The pull makes $1.55 \times 8.3 \times 10^{10} = 1.3 \times 10^{11}$.

*Check.* The measured value is $1.4 \times 10^{11}$. We took the 0.75 nm so that it fits, so the agreement is no proof. But no size of a molecule would fit without the fast walk.
:::

These two ions walk like nothing else in water. How? They do not carry themselves. A proton in water sits on an oxygen atom and has a hydrogen bond to the next one. It moves over along this bond, and now *another* proton on the far side is the one too many. It moves on too, and so on down the chain. Each proton takes one short step, and the *charge* has gone a long way. It is like a bucket that passes down a row of people while the people stand still. In S14 you met the hydrogen bond (@sec:one-gives-one-takes). Here it is a road. In @fig:cro-protons you turn the chain and look along it.

::: figure fig:cro-protons {fig=p4-12-protons-hand-to-hand width=1 interactive=protons-hand-to-hand}
A chain of water molecules with one proton too many at the left. The dashed lines are hydrogen bonds. If each marked proton moves over to its neighbour, the extra charge is at the right end, and no molecule has left its place. Computed positions, an ideal chain. In the reader you turn it.
:::

This also tells you why 0.75 nm is not a silly distance. The two ions need not touch. As soon as a chain of water molecules stands between them, the proton runs along it. Eigen says that each meeting leads to the reaction, and that the proton passes through a whole chain of hydrogen bonds [@eigen1967, page 193]. He gives no distance there, so the 0.75 nm is our choice.

And now a pair that shows the limit of the limit. The electron in water and $\ce{H3O+}$ pull at each other and walk fast. By the law they should come to about $10^{11}$ L/(mol s). Measured is $2.3 \times 10^{10}$ [@buxton1988]. So here the act is *not* free, and the way is no prediction. It is an upper limit and nothing more.

::: check chk:partners-with-charges
1. In @fig:cro-check-charges there are three pairs of ions of the same size. Put them in the order of their limits, from the lowest to the highest.
2. Two ions with a charge product of −1 react in a liquid with $\varepsilon$ = 20. Is the factor $f$ larger or smaller than in water?
3. $\ce{H3O+}$ carries current about seven times as well as a sodium ion. Does one $\ce{H3O+}$ swim seven times as fast through the water?
4. Why does the size $d$ drop out of the limit when the pull is strong?
:::

::: figure fig:cro-check-charges {fig=p4-12-check-charges width=1}
For check question 1. Three pairs of ions in water with their charges.
:::
