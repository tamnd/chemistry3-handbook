---
title: Solutions
---

## Check yourself

::: answer chk:one-number-for-each-pattern
Type A gives $1.748/1 = 1.748$ and type B $1.763/1.02 = 1.728$, both in units of $C/r$. So A has the larger pull, by 1.1 %. Before you name the type of the salt you need the small parts too: the push and the pull of the clouds. One percent of the pull is too little to decide by itself.
:::

::: answer chk:sums-that-arrive
For $i = 1$ and $j = 5$ the argument is $\frac{\pi}{2}\sqrt{26} = 8.010$. The term is $12\pi/\cosh^2 8.010 = 0.000017$. Both together add 0.00003 and change the constant from 1.74753 to 1.74756. The friend forgot the twelve ions of his own sign at $\sqrt2$ steps, and all the others behind them. A lattice sum is not finished after one shell.
:::

::: answer chk:the-push
$\ce{LiF}$ is line A, which loses the least volume. Its ions are the smallest and closest, so the pull is the largest, and the push that holds it must be steep. For line B the bulk modulus is about $1/0.038 = \qty{26}{GPa}$, so this is $\ce{NaCl}$.
:::

::: answer chk:what-the-estimate-leaves-out
The sum is −1043.2 kJ/mol, less than 3 kJ/mol from the ladder. The motion lifts it by several kJ/mol, so the last small gap gets a little wider again. The largest share of the clouds is in $\ce{CsI}$: many electrons, held loosely, and eight neighbours close by.
:::

::: answer chk:why-salt-splits-flat
At B, between two layers of fluoride. A packet F, Ca, F has the charge $-1+2-1 = 0$, so both pieces are neutral. At A or C one piece would end with calcium and the other one with fluoride, and the faces would be charged. After the cut at B, both new faces are covered with fluoride.
:::

::: answer chk:where-ions-end
Treat X as a salt of ions. Y shows two signs, a large miss and few neighbours. For Z the estimate misses by 15 %, and that is the first sign: something that is not in the account holds this solid. The number of neighbours cannot tell it. $\ce{AgCl}$ is such a case.
:::

## First steps

::: solution exr:hld-potash-from-the-cell
*(a)* $r_0 = 629.31/2 = \qty{314.66}{pm}$. The pull is $1.7476 \times 138935/314.66 = \qty{771.6}{kJ/mol}$, or $771.6/96.485 = \qty{8.00}{eV}$ for each formula unit.

*(b)* $-771.6 \times (1 - \frac19) = \qty{-686}{kJ/mol}$.

*(c)* $V = 2N_\mathrm{A}r_0^3 = \qty{37.52}{cm^3}$. From @eq:hld-exponent, $B = (n-1)\,\lvert E_\mathrm{pull}\rvert/9V = 8 \times 771.6/337.7 = \qty{18.3}{GPa}$. The measured value near the absolute zero is 19.7 GPa [@doll1997].

*(d)* It loses $0.1/18.3 = 0.55$ % of its volume. The edge loses a third of that, 0.18 %, or about 0.02 mm of 1 cm. You could measure that with a good instrument.
:::

::: solution exr:hld-one-distance
*What one can measure.* The distance $r_0$ in both types, and the energy from heats. For most salts only one type exists without pressure, so the second one must be made by pressure or computed.

*How the ions stand.* Eight neighbours stand at the corners of a cube, and six at the corners of an octahedron. Eight push harder, so they cannot come as close.

*What the formula says.* The pull goes with $M_\mathrm{A}/r_0$. The constant is only 0.9 % larger. If the distance is more than 0.9 % longer, the CsCl type has the smaller pull. "Always" is wrong.
:::

::: solution exr:hld-own-row
*(a)* Two sides: $2 \times 0.6931 = 1.3863$.

*(b)* The row has $1.3863/1.7476 = 79$ % and the layer $1.6155/1.7476 = 92$ %.

*(c)* $C/r_0 = 138935/282.0 = \qty{492.7}{kJ/mol}$. The row pulls with 683, the layer with 796 and the crystal with 861 kJ/mol.
:::

::: solution exr:hld-one-term
*(a)* One step along an edge always changes the sign. To go to $(x, y, z)$ you need $\lvert x\rvert + \lvert y\rvert + \lvert z\rvert$ steps. This is odd exactly when $x + y + z$ is odd, and an odd number of changes gives the other sign.

*(b)* The numbers 2, 1, 0 can be put in 6 orders, and the 2 and the 1 can each have two signs: $6 \times 4 = 24$ ions at the distance $\sqrt5$. The sum 3 is odd, so they pull: $+24/\sqrt5 = +10.73$.

*(c)* There are 3 orders and 8 choices of signs, 24 ions at $\sqrt6$. The sum 4 is even: $-24/\sqrt6 = -9.80$.

*(d)* $(3, 0, 0)$ with 6 ions and $(2, 2, 1)$ with 24 ions, for $4 + 4 + 1 = 9$. Both sums are odd, 3 and 5. The term is $+30/3 = +10$.
:::

## One more idea

::: solution exr:hld-double-chain
*(a)* The constant is the same, 1.386, since the pattern of signs and the ratios are the same. The pull is $2 \times 2 = 4$ times as large.

*(b)* The −1 ions pull and the +2 ions push: $+1,\ +\frac12,\ -\frac23,\ +\frac14,\ +\frac15,\ -\frac26$.

*(c)* After three terms 0.833, after six 0.950, after nine 0.996. A group of −1, −1, +2 has no charge. If you stop inside a group, the piece of the row that you have added carries a charge, and the sum is far off.

*(d)* 0.103 is missing, about 9 %. This sum arrives slowly, like the row of @sec:hld-order.
:::

::: solution exr:hld-two-rows
*(a)* 1.3863.

*(b)* $1 - \frac{2}{\sqrt2} + \frac{2}{\sqrt5} - \frac{2}{\sqrt{10}} + \frac{2}{\sqrt{17}} - \frac{1}{\sqrt{26}} = 0.137$.

*(c)* $1.3863 + 0.118 = 1.504$.

*(d)* The nearest ion pulls, but the two beside it are only 1.41 times as far away and push with 1.41 together. From a little distance a row of plus and minus looks like no charge at all. This is the layer of @sec:hld-layer-by-layer once more, with one direction less.
:::

::: solution exr:hld-lithium-fluoride
*(a)* $9VB = 9 \times 9.71 \times 69.9 = \qty{6109}{kJ/mol}$. Divided by 1211 it is 5.04. So $n = 6.0$, and $r_0/\ell = 7.04$, which gives $\ell = \qty{28.5}{pm}$.

*(b)* With $n$: $1211 \times (1 - 1/6.04) = \qty{1011}{kJ/mol}$, 3.4 % short. With $\ell$: $1211 \times (1 - 1/7.04) = \qty{1039}{kJ/mol}$, 0.7 % short. These are the second and the third dot.

*(c)* Yes, 6.0 against 6. Do not make a law of it. For $\ce{KCl}$ the table has 9 and the squeeze 9.4.
:::

::: solution exr:hld-magnesia-squeezed
*(a)* $B = 6 \times 4611/(9 \times 11.26) = \qty{273}{GPa}$.

*(b)* $9VB = 9 \times 11.26 \times 160 = \qty{16210}{kJ/mol}$, and divided by 4611 it is 3.52. So $n = 4.5$, and $\ell = 210.65/5.52 = \qty{38}{pm}$.

*(c)* 3590 and 3775 kJ/mol, about 185 apart. With the borrowed numbers of @ex:hld-magnesia it was 42.

*(d)* Magnesia is much softer than two full charges and a hard push allow. Either the oxide ion has a soft cloud that no table of neon-like ions describes, or the charges are not full, or both. The squeeze gives one number, and it cannot tell these two apart. The formula itself is under suspicion here.
:::

::: solution exr:hld-face-of-one-kind
*What you see.* Broken grains are boxes with right angles. Pieces from cuts along $(111)$ would have the faces of an octahedron, and one does not find them after a knock.

*What the ions do.* The layers along this direction have one kind of ion each. One piece would end with sodium ions only, the other one with chloride ions only.

*What the energy says.* One face is plus and the other one minus. Two large charged plates pull each other just as strongly at a wide gap as at a narrow one, so the price grows with the gap. For $(100)$ it is paid after one step.
:::

::: solution exr:hld-check-a-sentence
First, no sodium ion has one partner. It has six equal neighbours, and the sum runs on. Second, 787 kJ/mol is not the energy of one bond. It is the energy of all ions together, from the crystal to the gas. Third, breaking a crystal does not take it apart into ions. It makes new faces, and these cost about 0.3 J/m². And salt is not hard to break in the first place: it splits.

Right would be: "In salt each ion is held by all the others, and it takes 787 kJ to take one mole apart into ions. A crystal splits easily, since a cut between two flat layers takes away only a small part of this."
:::

## A long evening

::: hint exr:hld-when-eight-wins
At the bottom the push is one $n$-th of the pull. So the energy is the pull times the same factor $(1-1/n)$ in both types.
:::

::: solution exr:hld-when-eight-wins
*(a)* Let $N$ be the number of contacts. $E = -MC/r + Nb/r^n$ has its lowest point where $MC/r^2 = nNb/r^{n+1}$, so $r^{n-1} = nNb/(MC)$. Divide the two cases. $n$, $b$ and $C$ drop out, and $(r_8/r_6)^{n-1} = 8M_6/(6M_8)$ stays.

*(b)* $(1.3333 \times 0.99143)^{1/7} = 1.0407$. The energy goes with $M/r$, so the ratio is $1.0086/1.0407 = 0.969$. The CsCl type has 3.1 % less, about 23 of 753 kJ/mol.

*(c)* The CsCl type wins when $\dfrac{M_8}{M_6} > \dfrac{r_8}{r_6}$. With *(a)* this becomes $\left(\dfrac{M_8}{M_6}\right)^n > \dfrac86$, so $n > \ln 1.3333/\ln 1.00865 = 33$. The table ends at 12, for the ions with the cloud of xenon. No such ion exists.

*(d)* The clouds, the motion, and the push between ions of the same sign. The clouds help the CsCl type, because its second neighbours are close (@sec:hld-caesium-chloride). The push between like ions works against it for the same reason.
:::

::: hint exr:hld-one-percent
Near the bottom the curve is a parabola: the energy rises by $\frac12E''(r_0)\,(\Delta r)^2$. The bend stands in step 4 of @der:hld-born-exponent.
:::

::: solution exr:hld-one-percent
*(a)* $\frac12(n-1)\,\lvert E_\mathrm{pull}\rvert\,(\Delta r/r_0)^2 = \frac12 \times 7 \times 861 \times 0.0001 = \qty{0.30}{kJ/mol}$. In the figure it goes from −753.4 to −753.1.

*(b)* The pull falls by 1 %, that is 8.5 kJ/mol. The push falls by nearly the same, from 107.6 to 99.4. At the bottom the two changes cancel. That is what "bottom" means.

*(c)* About 1 %, that is 7.5 kJ/mol. Here the person does not walk along one curve. A wrong $r_0$ gives another curve, for the push is chosen anew so that the bottom lies at the wrong place.

*(d)* $3013\,x^2 = 2.5$ gives $x = 0.029$, about 3 %. In a real crystal each ion moves by itself, and that is another sum. But the size is right: ions in warm salt move by a few percent of their distance.
:::

::: hint exr:hld-squeeze-into-eight
In *(c)* write both volumes with the $r_0$ of the NaCl type. The CsCl type gets the factor $1.041^3$.
:::

::: solution exr:hld-squeeze-into-eight
*(a)* The dots give about 0.665 at 26.6 GPa. That is $0.665 \times 27.01 = \qty{18.0}{cm^3}$, and 5 % of it are 0.90 cm³.

*(b)* $26.6 \times 0.90 = \qty{24}{kJ/mol}$.

*(c)* The first volume is 27.0 cm³. The CsCl type has $\frac{1.5396}{2} \times 1.0407^3 = 0.868$ of it, 23.4 cm³. The fall is 3.6 cm³, and $23/3.6 = \qty{6}{GPa}$.

*(d)* The true pressure is four times as high. Our program also let both volumes shrink, and then the model gives 8 GPa, which does not save it. The model knows that salt prefers six neighbours, and it does not know by how much. It leaves out the push between two chloride ions. They come closer in the CsCl type, and that makes this type more expensive. We did not test whether this is the whole reason.

It looks good that *(b)* gives 24 and the model 23. This is luck. The two numbers belong to different pressures.
:::

::: hint exr:hld-silver-for-and-against
Look at the pattern, at the distance, at the size of the miss and at the row from fluoride to iodide.
:::

::: solution exr:hld-silver-for-and-against
*For.* It has the pattern of salt, with six neighbours for each ion. Its distance, 277.5 pm, is close to that of salt. And the pull of the charges, 875 kJ/mol, is still by far the largest part of the 916.

*Against.* The simple estimate gives 783 and misses by 15 %, where salt misses by 4 %. The better estimate still misses by 75 kJ/mol. And in the row from $\ce{AgF}$ to $\ce{AgI}$ the missing part grows, until the iodide leaves the pattern and takes four neighbours.

*A verdict.* Our own: mostly ions, with a share in the electron pairs that one should not leave out. A map of the electrons between silver and chlorine could change it. So could a better computed push, for a part of the gap might be the fault of the estimate.
:::

::: hint exr:hld-split-magnesia
The pull on one ion across the cut is a fixed number times $z^2C/r_0$. How many ions stand in one square metre?
:::

::: solution exr:hld-split-magnesia
*(a)* One ion of the face takes the area $r_0^2$, so one square metre has $1/r_0^2$ of them. Each gives an energy that goes with $z^2/r_0$. Together it is $z^2/r_0^3$.

*(b)* $4 \times (282.0/210.65)^3 = 9.6$. So $0.283 \times 9.6 = \qty{2.7}{J/m^2}$. The measured value is half of it.

*(c)* The ratio measured is 4.6. $z^2 = 4.6/2.40 = 1.9$, so $z = 1.4$.

*(d)* $160/23.7 = 6.75$ and $(282.0/210.65)^4 = 3.21$. $z^2 = 2.1$, so $z = 1.45$.

*(e)* No. That two ways give nearly the same number is a strong hint that something is wrong with two full charges and the push of salt. But both ways took the push of salt and its clouds over to magnesia. A soft oxide ion could lower both numbers in the same direction. "The simple model works better with 1.4 than with 2" is a sentence that you may write.
:::
