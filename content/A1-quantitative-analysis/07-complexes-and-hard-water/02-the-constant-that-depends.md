---
title: The Constant That Depends
---

In the table of constants, calcium and EDTA stand with $K = 10^{10.69}$. A friend of yours takes this number, adds EDTA to hard water at pH 4, and most of what he adds stays free. He checks the bottle, the table and the calcium. All three are right.

## The hands are busy {#sec:edt-protons}

The constant in the table belongs to $\ce{Y^4-}$, the claw with six empty hands. How much of the EDTA in a flask is that?

EDTA is an acid with several protons. Four of them sit on the oxygens of its arms and two on the nitrogens. The six constants are p$K_\mathrm{a}$ = 0.0, 1.5, 2.0, 2.66, 6.16 and 10.24 [@harveyformation2026; @harveyedta2026]. The first four leave in water that is still sour. The last two are held on the nitrogens, and one of them hangs on until pH 10. A proton sits exactly where the metal would sit (@fig:edt-compete). So the claw has two callers, the metal and the proton, and there are only six hands.

::: figure fig:edt-compete {fig=a1-07-proton-and-metal-compete width=1}
The same calcium and the same EDTA at pH 5 and at pH 10. At pH 5 both nitrogens of nearly every free claw hold a proton. Each claw in the figure stands for 5 percent of the EDTA, 2 mmol/L in all, and the water is left out.
:::

With the ladder of Chapter 4 the share of each form is quick to find (@eq:spc-shares). We need only the last one, the share $\alpha$ of $\ce{Y^4-}$ in all the EDTA that does not hold a metal.

| pH | share $\alpha$ of $\ce{Y^4-}$ | $\log_{10}\alpha$ |
| --- | --: | --: |
| 3 | $2.7 \times 10^{-11}$ | $-10.58$ |
| 4 | $3.8 \times 10^{-9}$ | $-8.42$ |
| 5 | $3.7 \times 10^{-7}$ | $-6.43$ |
| 6 | $2.3 \times 10^{-5}$ | $-4.63$ |
| 7 | $5.0 \times 10^{-4}$ | $-3.30$ |
| 8 | $5.6 \times 10^{-3}$ | $-2.25$ |
| 9 | 0.054 | $-1.26$ |
| 10 | 0.365 | $-0.44$ |
| 11 | 0.85 | $-0.07$ |
| 12 | 0.98 | $-0.01$ |

At pH 4, of 260 million free claws only one has all hands empty (@fig:edt-share). That is what happened to your friend.

::: figure fig:edt-share {fig=a1-07-share-of-y4 width=1}
The share of $\ce{Y^4-}$ against the pH. On the left the axis goes in powers of ten. On the ordinary axis on the right you see nothing at all below pH 8.
:::

## One constant for one pH {#sec:edt-conditional}

You could now carry six protons through each calculation. Nobody does. You do it once, for the pH of your buffer, and put the result into the constant.

::: definition def:edt-conditional-constant (Conditional constant) {lean="none: a definition; the algebra stands in the derivation below"}
The **conditional constant** $K'$ of a metal with EDTA is the constant for *all* EDTA that does not hold a metal, whatever number of protons it has:
$$ K' = \frac{[\ce{MY}]}{[\ce{M}]\,[\mathrm{Y}']} , \qquad [\mathrm{Y}'] = [\ce{Y^4-}] + [\ce{HY^3-}] + [\ce{H2Y^2-}] + \dots $$ {#eq:edt-conditional}
It holds for one pH.
:::

::: derivation der:edt-conditional (From the table to the flask) {lean="none: a derivation on paper, two lines of algebra"}
The constant of the table is $K = [\ce{MY}]/([\ce{M}][\ce{Y^4-}])$. The share $\alpha$ says that $[\ce{Y^4-}] = \alpha\,[\mathrm{Y}']$. Put the second into the first:
$$ K = \frac{[\ce{MY}]}{[\ce{M}]\,\alpha\,[\mathrm{Y}']} = \frac{K'}{\alpha} . $$
So
$$ K' = \alpha K , \qquad \log_{10} K' = \log_{10} K + \log_{10}\alpha . $$ {#eq:edt-alpha-k}
:::

The constant $K$ has not changed. A constant depends on the temperature, and pH does not touch it. What has changed is the number of claws that are ready. $K'$ carries both in one number, and this is why it is called conditional: it is true on one condition.

::: example ex:edt-conditional (Calcium at three pH values)
For calcium $\log_{10} K = 10.69$ [@harveyformation2026].

*At pH 10:* $\log_{10} K' = 10.69 - 0.44 = 10.25$. Hardly anything is lost.

*At pH 7:* $10.69 - 3.30 = 7.39$. A factor of two thousand is gone.

*At pH 4:* $10.69 - 8.42 = 2.27$. Now $K'$ is only 186. In a flask with equal amounts of calcium and EDTA, 2 mmol/L of each, 78 percent of the calcium is still free.

**Control.** For the last one, write $x$ for the free part of the calcium. With equal amounts the free EDTA is $x$ too, so $(1 - x)/x^2 = 186 \times 0.002 = 0.37$. The value $x = 0.78$ fits: $0.22/0.61 = 0.36$.
:::

@fig:edt-lines has this for four metals. All curves have the same shape, because all of them wait for the same claw. A metal with a larger constant is only lifted higher.

::: figure fig:edt-lines {fig=a1-07-conditional-lines interactive=ph-slider-metals width=1}
The conditional constant against the pH, for four metals. Above the dashed line at 8 a titration works. Iron(III) crosses it at pH 1, magnesium only near pH 9.5. In the web edition you move the pH, and the metals above the line light up.
:::

## The protons have to go somewhere {#sec:edt-buffer}

Something else follows from the crowd of forms, and it has spoiled many first attempts. At pH 8 nearly all free EDTA is $\ce{HY^3-}$. When it takes a calcium ion, its proton has to leave:

$$ \ce{Ca^2+ + HY^3- + H2O -> CaY^2- + H3O+} . $$ {#eq:edt-gives-protons}

Each claw that closes makes the water a little more acidic. Take 2 mmol/L of calcium and as much $\ce{HY^3-}$, in water that holds no protons itself. The pH falls to 4.4, and then the reaction stands still, with half of the calcium free. It has switched itself off. So nobody titrates with EDTA without a buffer (@def:buf-buffer). The buffer catches the protons, the pH stays, and $K'$ is the same from the first drop to the last.

For hardness the buffer is ammonia with ammonium chloride, at pH 10. This is the laboratory's choice and a sharp one, for ammonia attacks eyes and lungs. The supervised page at the end of the chapter says more about it.

## The buffer holds on, too {#sec:edt-ammonia}

Ammonia is a partner of metals itself. It has one hand, but in this buffer there is a lot of it. So a part of the metal is not free either (@fig:edt-ammonia).

::: figure fig:edt-ammonia {fig=a1-07-ammonia-also-holds width=1}
Two factors for one constant. The protons take a share of the claws, and the ammonia takes a share of the metal. For zinc at pH 10 with 0.1 mol/L of ammonia, both together cost nearly six powers of ten.
:::

The same trick works once more. Let $\alpha_\mathrm{M}$ be the share of the metal that is free of ammonia. Then
$$ K'' = \alpha\,\alpha_\mathrm{M} K . $$ {#eq:edt-two-shares}

For 0.1 mol/L of ammonia the shares are 0.94 for calcium, 0.85 for magnesium, $3.7 \times 10^{-6}$ for zinc and $4.6 \times 10^{-10}$ for copper [@harveyedta2026, Table 9.3.3].

| Metal | $\log_{10} K$ | $\log_{10} K'$ at pH 10 | with ammonia, 0.1 mol/L |
| --- | --: | --: | --: |
| Mg | 8.79 | 8.35 | 8.28 |
| Ca | 10.69 | 10.25 | 10.23 |
| Zn | 16.50 | 16.06 | 10.63 |
| Cu | 18.80 | 18.36 | 9.03 |

Calcium and magnesium do not care. Zinc and copper pay a high price, and they can afford it. The price buys something, too: without the ammonia, zinc would fall out as its hydroxide at this pH, and there would be nothing left to titrate.

## Which metal, from which pH? {#sec:edt-lowest-ph}

Now turn the question round. For a clean end, $K'$ should be about $10^8$ or more. You will see in the next section where this number comes from. Which pH is then the lowest one for each metal? You read it off @fig:edt-lines, where a curve crosses the dashed line.

| Metal | $\log_{10} K$ | lowest pH for $K' = 10^8$ |
| --- | --: | --: |
| $\ce{Fe^3+}$ | 25.1 | 1.1 |
| $\ce{Zn^2+}$ | 16.50 | 4.0 |
| $\ce{Al^3+}$ | 16.3 | 4.1 |
| $\ce{Ca^2+}$ | 10.69 | 7.6 |
| $\ce{Mg^2+}$ | 8.79 | 9.5 |
| $\ce{Ba^2+}$ | 7.86 | never |

So magnesium is the shy one. It needs a basic solution, and this is why hardness is titrated at pH 10 and not at 8. And barium never reaches the line, because even with all claws free its constant is below $10^8$.

::: check chk:edt-lowest-ph
@fig:edt-check-ph has the curve of a metal X and the line of 8.

1. What is the lowest pH for X?
2. How large is $\log_{10} K$ of X? Read it at the right end of the curve.
3. At pH 6, X and calcium are in one flask. Which of the two will hold the claws?
4. You raise the pH from 10 to 13. How much does $K'$ of calcium gain?
:::

::: figure fig:edt-check-ph {fig=a1-07-check-lowest-ph width=1}
For the check. The conditional constant of a metal X, and calcium for comparison.
:::

At pH 4 your friend's EDTA is not broken. It is busy. But why should $10^8$ be enough and $10^4$ too little? For this you have to look at the whole curve.
