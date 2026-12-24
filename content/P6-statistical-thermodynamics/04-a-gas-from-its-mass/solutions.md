---
title: Solutions
---

## Check yourself

::: answer chk:mon-count-the-points
There are 15 points, and the area is 19.6. Row by row: in the row $j_y = 1$ there are 4, in the next one 4, then 4, and then 3. The points $(3,4)$ and $(4,3)$ lie on the curve and count. They have the same energy, for $9 + 16 = 16 + 9$, and they are two different states.
:::

::: answer chk:mon-which-wavelength
Hydrogen is the lightest one, so it has the longest wave, 71 pm. Helium at 25 °C has 50.5 pm. The same helium at 100 °C has a shorter one, 45 pm, because the root of 373/298 is 1.12. Krypton is the heaviest and has 11 pm.
:::

::: answer chk:mon-divide-or-not
*(a)* Divide by $N!$. *(b)* Do not divide. Each atom has its place. *(c)* Divide by the $N!$ of the neon and by the $N!$ of the argon. An exchange of two neon atoms is nothing new, but an exchange of a neon with an argon atom is. *(d)* Do not divide, if they cannot leave their places. If they slide over the surface, divide.
:::

::: answer chk:mon-another-metal
For the road down: the mass of the atom, the vapour pressure at several temperatures near one point, and the heat capacity of the liquid down to the melting point. For the road up: the heat capacity of the solid from the great cold on, and the heat of melting. You do not need the density of the metal, its colour, or the price. If a table offers you the entropy of the vapour, leave it. It was computed with the formula that you want to test.
:::

## First steps

::: solution exr:mon-two-beads
*(a)* $4\times4 = 16$.

*(b)* At most one: $4\times3/2 = 6$. Two allowed: $6 + 4 = 10$.

*(c)* The six lie on one side of the diagonal, and their mirror images lie on the other side. The diagonal has the four ways with both beads in one box. With "at most one" it is empty, and with "two allowed" it counts in full.

*(d)* $16/2 = 8$. The fields off the diagonal are right: twelve fields are six ways. The four fields on the diagonal are counted with one half each. They should count as nothing or as one.
:::

::: solution exr:mon-nitrogen-wave
*(a)* $16.0\times\sqrt{39.95/28.01} = 19.1$ pm.

*(b)* $19.1\times\sqrt{298.15/77.36} = 37.5$ pm.

*(c)* $q = 10^{-3}/(1.910\times10^{-11})^3 = 1.44\times10^{29}$.

*(d)* The wave must grow from 19.1 pm to 3.45 nm, by a factor of 181. So the temperature must fall by the factor $181^2$, which is about 33,000. This is 0.009 K. Long before that nitrogen is a solid.
:::

::: solution exr:mon-xenon-hot
*(a)* $\Lambda = 7.62$ pm. $kT/p = 5.52\times10^{-26}$ m³, and $q/N = 1.25\times10^8$.

*(b)* $8.3145\times(18.643 + 2.5) = 175.8$ J/(K mol).

*(c)* At a fixed pressure $q/N$ grows as $T^{5/2}$. So $\tfrac52R\ln(400/298.15) = 6.11$, and $169.69 + 6.11 = 175.80$ J/(K mol).
:::

::: solution exr:mon-more-states
*(a)* The heavier the atom, the closer lie the levels of its flight. The charge and the electrons are the same, so the three behave alike in nearly everything else.

*(b)* About 1.2 J/(K mol). Computed: $\tfrac32R\ln(21.991/19.992) = 1.19$ J/(K mol).

*(c)* and *(d)* Helium in one litre has $7.75\times10^{27}$ states. Helium in two litres has 2 times as many. Helium at twice the temperature has $2^{3/2} = 2.83$ times as many. Argon in one litre has $(39.95/4.003)^{3/2} = 31.5$ times as many.
:::

## Two ideas at once

::: solution exr:mon-heat-capacity
*(a)* $U = \tfrac32NkT$, so a mole has $C_V = \tfrac32R = 12.47$ J/(K mol). The mass is in $\Lambda$ as a factor that does not change with $T$. In the slope of a logarithm a fixed factor drops out.

*(b)* At a fixed pressure $\ln(kT/(p\Lambda^3)) = \tfrac52\ln T$ and terms without $T$. So $\partial S/\partial T = \tfrac52R/T$ and $C_p = \tfrac52R$.

*(c)* At a fixed volume $\ln(V/(N\Lambda^3)) = \tfrac32\ln T$ and terms without $T$. So $C_V = \tfrac32R$. It fits (a).

*(d)* A heater measures *changes* of the entropy with the temperature. The names add $k\ln N!$, and this is the same at each temperature. One must go down to a state whose number of ways is known, as a crystal near zero.
:::

::: solution exr:mon-cold-argon
*(a)* $\Lambda = 29.6$ pm and $q/N = 4.60\times10^5$. So $S = 8.3145\times(13.040 + 2.5) = 129.2$ J/(K mol).

*(b)* $1555.0\times4.184/87.30 = 74.5$ J/(K mol), with an error of 0.2.

*(c)* $129.2 - 74.5 = 54.7$ J/(K mol). For a test one needs the heat capacity of solid argon from the great cold up to its melting point, the heat of melting, and the heat capacity of the liquid up to 87.30 K. This is the road up. We did not look for these numbers.

*(d)* Smaller. Atoms that attract each other are more often close together than chance would have it. So fewer places are used evenly, and there are fewer ways.
:::

::: solution exr:mon-mixing
*(a)* Before: $\frac{q_1^N}{N!}\times\frac{q_2^N}{N!}$. After, each atom has twice the room: $\frac{(2q_1)^N}{N!}\times\frac{(2q_2)^N}{N!}$. The factor is $2^{2N}$. So the entropy grows by $2Nk\ln2$, or $R\ln2 = 5.76$ J/(K mol) for each mole of atoms.

*(b)* After: $\frac{(2q)^{2N}}{(2N)!}$. With $\ln N! = N\ln N - N$ both logarithms are $2N\ln(q/N) + 2N$. Nothing grows.

*(c)* With names the factor is $2^{2N}$ in both cases. For (a) this is right, for (b) it is wrong. Put the wall back in case (b), and all is as it was at the beginning. An entropy that has grown for good cannot come back in this way.

*(d)* No. As long as there is *any* difference, by which one could sort the atoms, the entropy grows by the full $R\ln2$. When the last difference is gone, it does not grow. The answer jumps. This is strange only if you think that the mass can change step by step. In nature atoms are of one kind or of two.
:::

::: solution exr:mon-air-of-a-room
*(a)* $N = pV/(kT) = 10^5\times50/(4.12\times10^{-21}) = 1.2\times10^{27}$. $q = 50/(1.91\times10^{-11})^3 = 7\times10^{33}$.

*(b)* About six million.

*(c)* From half a litre to 50,000 litres is a factor of 100,000. It raises the entropy of this molecule by $k\ln10^5 = 11.5\,k$. (This is for a molecule that you could know again, a marked one. For the air as a whole nothing happens if the breath is like the air of the room.)

*(d)* They hardly ever want the same state. So in the *count* they are not in each other's way. They still hit each other all the time, because they have a size.
:::

::: solution exr:mon-sodium
*(a)* $\Lambda = 21.1$ pm, and $S = 147.95$ J/(K mol).

*(b)* Two states with the same energy double $q$. This adds $R\ln2 = 5.76$ J/(K mol).

*(c)* $147.95 + 5.76 = 153.72$. It fits. (And again it is no test. The table took the same road.)

*(d)* In argon the electrons sit in pairs with opposite spins, and all shells are full. There is only one way to do this. The next level of the electrons is so high that its factor is nothing.
:::

::: solution exr:mon-is-this-a-test
*(a)* 154.85 and 174.97 J/(K mol).

*(b)* The gases were computed from the mass and the constants. Their doubt is the doubt of these. The liquid was found with heats, or with heats and the vapour together, and heats have larger errors.

*(c)* Only the liquid can. You need the vapour pressure and its slope too, so that you can go from the liquid to the vapour without the formula. You must also ask how the 75.90 was found. If the vapour was used for it, it is no witness either.

*(d)* For example: "The table computes argon with this formula. For mercury the formula agrees with heats to about 1 J/(K mol) in 190."
:::

## An evening each

::: hint exr:mon-flat-gas
Two directions multiply in place of three. Then go through @der:mon-sackur-tetrode again and look where a 3 was.
:::

::: answer exr:mon-flat-gas
*(a)* Each direction gives $L/\Lambda$. Two of them give $L^2/\Lambda^2 = A/\Lambda^2$.

*(b)* $\ln Q = N(\ln(q/N) + 1)$ as before. Now $q$ grows as $T$, so $U = NkT$. $S = U/T + k\ln Q = Nk(\ln(q/N) + 2)$.

*(c)* $\Lambda^2 = 2.56\times10^{-22}$ m², so $q/N = 10^{-17}/(2.56\times10^{-22}) = 39{,}100$. $S = 8.3145\times(10.573 + 2) = 104.5$ J/(K mol). This is 50 less than in the gas at 1 bar.

*(d)* $kT\,\partial\ln Q/\partial A = NkT/A$. It is a force for each metre of an edge, with the unit N/m. A film pushes against a bar that swims on the surface in the same way.
:::

::: hint exr:mon-column
Cut the column into thin layers. Each layer is a small box, and its atoms carry the factor $\mathrm{e}^{-mgz/(kT)}$.
:::

::: answer exr:mon-column
*(a)* A layer of the thickness $\mathrm{d}z$ gives $\frac{A\,\mathrm{d}z}{\Lambda^3}\,\mathrm{e}^{-mgz/(kT)}$. The area under this curve from zero up is $kT/(mg)$. So $q = Az_0/\Lambda^3$. The column counts as a box with the height $z_0$. At this height the gas has $1/\mathrm{e}$ of the density that it has below.

*(b)* 6.33 km for argon and 9.02 km for nitrogen, with $g = 9.81$ m/s².

*(c)* $q$ grows as $T^{3/2}\times T$. The slope of $\tfrac52\ln T$ gives $\tfrac52kT$ for each atom, and a heat capacity of $\tfrac52R$ for a mole.

*(d)* A warm column gets taller. It lifts its own weight, as the gas in the vessel lifts the piston. In both cases $kT$ for each atom goes into the lifting.
:::

::: hint exr:mon-pressure-of-a-metal
Write the entropy of the vapour as $S_\mathrm{m} + \Delta H/T$, and put it into @eq:mon-sackur-tetrode.
:::

::: answer exr:mon-pressure-of-a-metal
*(a)* $R(\ln\frac{kT}{p\Lambda^3} + \tfrac52) = S_\mathrm{m} + \Delta H/T$. So $\ln\frac{p\Lambda^3}{kT} = \tfrac52 - \frac{S_\mathrm{m}}{R} - \frac{\Delta H}{RT}$. Take $\mathrm{e}$ to both sides.

*(b)* $\Lambda = 7.14$ pm, so $kT/\Lambda^3 = 1.13\times10^{13}$ Pa. The exponent is $2.5 - 9.129 - 24.761 = -31.390$. This gives $p = 0.264$ Pa.

*(c)* $1.935\times10^{-3}\times133.32 = 0.258$ Pa. The two differ by 2 %. (The paper used the same formula and other heats. So this compares the heats, and not the formula.)

*(d)* $\mathrm{e}^{0.12/8.3145} = 1.0145$, so 1.5 %. And $\mathrm{e}^{40/(8.3145\times298.15)} = 1.016$, so 1.6 %.
:::

::: hint exr:mon-cold-helium
In (a) each state of the pair with two *different* boxes appears twice in $q^2$, and each one with the same box once. The sum over the pairs in the same box has the factors $\mathrm{e}^{-2\varepsilon/(kT)}$.
:::

::: answer exr:mon-cold-helium
*(a)* $q(T)^2$ counts each pair of different states twice and each double state once. Half of it counts the double states with one half, and they should count in full. So one more half of them must be added. The sum over the double states is $\sum\mathrm{e}^{-2\varepsilon/(kT)}$, and this is $q$ at the temperature $T/2$.

*(b)* $q$ goes as $T^{3/2}$.

*(c)* $\ln Q = \ln\frac{q^N}{N!} + \frac{N^2}{2}\times\frac{1}{2^{3/2}q}$, because $\ln(1+x) \approx x$. The last term is $\frac{N^2\Lambda^3}{2^{5/2}V}$. Its slope against $V$ is $-\frac{N^2\Lambda^3}{2^{5/2}V^2} = -\frac{N}{V}\times\frac{N}{2^{5/2}q}$. Multiply by $kT$ and add it to the old pressure.

*(d)* $1/(5.66\times7.5) = 0.024$, so 2.4 %. With the true, larger density it is 3.4 %. The measured gas is denser by 46 %. So nearly all of this is not the counting. The atoms attract each other, and the gas is just about to become a liquid. The estimate of (c) is good only while the correction is small. For the counting it is.
:::

::: hint exr:mon-electrons
Compare the mass of the electron with that of argon. $\Lambda$ goes as $1/\sqrt m$.
:::

::: answer exr:mon-electrons
*(a)* 4.32 nm.

*(b)* $2/(8.5\times10^{28}\times(4.32\times10^{-9})^3) = 2.9\times10^{-4}$.

*(c)* $q/N$ goes as $T^{3/2}$ at a fixed density. So $T$ must grow by $(1/2.9\times10^{-4})^{2/3} = 227$, to about 68,000 K. As long as copper is a metal, the formula of this chapter never holds for its electrons.

*(d)* They fill the lowest states one by one, two in each state of the flight with opposite spins. They reach up to energies far above $kT$. An electron deep below finds the next states full, so it cannot take a small packet. Only the few at the top can.
:::

::: hint exr:mon-find-h
Go backwards through @ex:mon-mercury. The entropy gives a logarithm, the logarithm gives $q/N$, and $q/N$ gives $\Lambda$.
:::

::: answer exr:mon-find-h
*(a)* $191.30/8.3145 - 2.5 = 20.508$, and $\mathrm{e}^{20.508} = 8.06\times10^8$.

*(b)* $kT/p = 8.581\times10^{-26}$ m³. Divided by $8.06\times10^8$ this is $1.064\times10^{-34}$ m³, and the third root is 4.74 pm.

*(c)* $h = \Lambda\sqrt{2\pi mkT} = 6.39\times10^{-34}$ J s. This is 3.5 % too small.

*(d)* $h$ is in the entropy as $-3R\ln h$. One J/(K mol) is $1/(3\times8.3145) = 0.040$ in $\ln h$, or 4 %. So the gap of (c) is as large as one expects.
:::
