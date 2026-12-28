---
title: The Push, From a Squeeze
---

## Two shapes for one push {#sec:hld-two-shapes}

Charges pull, and something must stop them. When the electron clouds of two ions begin to overlap, the energy goes up steeply. In @sec:cyc-how-sudden the push had the shape $b/r^n$, and the Born exponent $n$ came from a table: 8 for salt. The table gives a round number for each kind of ion. No measurement on salt went into it.

Two things are not nice here. The number is borrowed. And quantum theory gives no reason for a power of $r$. The clouds of electrons thin out towards the outside like an exponential, and so the overlap of two clouds should do the same. In 1932 Max Born and Joseph Mayer wrote the push in this form [@bornmayer1932]:

$$ E(r) = -\frac{M_\mathrm{A}C\,\lvert z_+z_-\rvert}{r} + b\,\mathrm{e}^{-r/\ell}. $$ {#eq:hld-born-mayer}

The length $\ell$ says how fast the push dies. After each piece $\ell$ it has fallen to about 37 %. For many salts $\ell$ is near 30 pm, about one ninth of the distance between the ions. A small length means a hard ion.

::: figure fig:hld-two-kinds {fig=m2-06-two-kinds-of-push width=1}
The energy of salt with the two shapes of the push. Both have their lowest point at the measured distance, because we put it there. The depths differ by 10 kJ/mol.
:::

At the bottom of the curve the pull and the push hold each other. As in @der:cyc-born-lande this gives the depth. For the exponential it is

$$ E = -\frac{M_\mathrm{A}C\,\lvert z_+z_-\rvert}{r_0}\left(1-\frac{\ell}{r_0}\right). $$ {#eq:hld-born-mayer-bottom}

So $\ell/r_0$ has taken the place of $1/n$. The shape is better, but we still need a number. Where does one get it without a table?

## How hard is it to squeeze? {#sec:hld-squeeze}

Press on a crystal from all sides. The ions come closer, and the push fights back. A steep push gives a crystal that hardly moves. So the number that we need is hidden in a quantity that can be measured with a press and a ruler.

::: definition def:hld-bulk-modulus (Bulk modulus) {lean="none: a definition, with nothing to prove"}
The **bulk modulus** $B$ tells how hard a solid or a liquid is to squeeze from all sides. It is the pressure for each relative loss of volume, taken for a small loss:
$$ B = -V\,\frac{\mathrm{d}P}{\mathrm{d}V}. $$
Its unit is that of a pressure, GPa. One GPa is 10,000 bar.
:::

Salt has $B = \qty{23.7}{GPa}$ at 25 °C [@decker1972]. If you want to take away 1 % of its volume, you need about 1 % of this, 0.24 GPa, or 2,400 bar. The air around you presses with one bar, and it takes from salt one part in 237,000.

::: figure fig:hld-squeeze-curve {fig=m2-06-squeeze-a-crystal width=1}
The volume of salt under pressure at 25 °C, as a part of the volume at the start. The dots come from work with X-rays [@decker1972]. The last one lies beyond the measured range. The straight line keeps the bulk modulus of the start. The curve is a model of ours in which $B$ grows by 4 GPa for each GPa.
:::

The dots leave the straight line soon. The more you squeeze, the harder it gets, as one would expect from a push that climbs steeply. In @lab:hld-squeeze you will find the 23.7 from the dots yourself.

## From the squeeze to the exponent {#sec:hld-from-squeeze}

A curve has a depth and a bend. The depth is the energy. The bend at the bottom is the stiffness.

::: figure fig:hld-slope {fig=m2-06-slope-and-curve width=1}
Two things in one curve. (a) One depth, two bends: the narrow one is the hard crystal. (b) One bend, two depths. Drawn, not measured.
:::

::: derivation der:hld-born-exponent (The Born exponent from the bulk modulus) {lean="none: a model of physics with a measured input; the calculus is written out"}
*Step 1. From volume to distance.* Let $V$ be the volume of one mole. When all distances grow by one factor, $V$ goes with $r^3$. So
$$ \frac{\mathrm{d}V}{\mathrm{d}r} = \frac{3V}{r}. $$

*Step 2. Stiffness is the bend of the energy.* At low temperature the pressure is $P = -\mathrm{d}E/\mathrm{d}V$. Put this into the definition of $B$:
$$ B = V\,\frac{\mathrm{d}^2E}{\mathrm{d}V^2}. $$

*Step 3. Go over to $r$.* At the bottom the first derivative of $E$ is zero, so only the second one counts, and each $\mathrm{d}V$ brings a factor $3V/r_0$:
$$ B = V\,\frac{E''(r_0)}{(3V/r_0)^2} = \frac{r_0^2\,E''(r_0)}{9V}. $$

*Step 4. The bend for a power.* Write $E = -A/r + b/r^n$. The bottom at $r_0$ demands $b = A\,r_0^{\,n-1}/n$. Then
$$ E''(r_0) = -\frac{2A}{r_0^3} + \frac{(n+1)A}{r_0^3} = \frac{(n-1)A}{r_0^3}. $$

*Step 5. Put it together.* $A/r_0$ is the size of the pull, $\lvert E_\text{pull}\rvert$. So $9VB = (n-1)\,\lvert E_\text{pull}\rvert$, and
$$ n = 1 + \frac{9VB}{\lvert E_\text{pull}\rvert}. $$ {#eq:hld-exponent}

*For the exponential* step 4 gives $E''(r_0) = (r_0/\ell - 2)\,A/r_0^3$, and so
$$ \frac{r_0}{\ell} = 2 + \frac{9VB}{\lvert E_\text{pull}\rvert}. $$ {#eq:hld-length}
:::

The motion of the ions is left out in step 2. At room temperature it adds a little to the pressure, and so our $n$ is not exact.

::: example ex:hld-exponent (The exponent of salt from a press)
One mole of salt fills $V = \qty{27.01}{cm^3}$. A handy fact: one GPa times one cm³ is one kJ. So
$$ 9VB = 9 \times \qty{27.01}{} \times \qty{23.7}{} = \qty{5761}{kJ/mol}. $$
The pull is 861.0 kJ/mol. @eq:hld-exponent gives
$$ n = 1 + \frac{5761}{\qty{861.0}{}} = \qty{7.7}{}. $$
The table says 8. A press and a list of ions agree.

The estimate of the energy is $-861.0 \times (1 - 1/7.69) = \qty{-749}{kJ/mol}$. With the round 8 it was −753.
:::

::: example ex:hld-exponential (The same squeeze, the other shape)
@eq:hld-length gives $r_0/\ell = 2 + 6.69 = 8.69$. So $\ell = 282.0/8.69 = \qty{32.4}{pm}$, and
$$ E = -\qty{861.0}{} \times \left(1 - \frac{1}{\qty{8.69}{}}\right) = \qty{-762}{kJ/mol}. $$
The ladder of heats gives −787 (@sec:cyc-one-ladder). The better shape has cut the gap from 38 to 25 kJ/mol, and no number was chosen to fit an energy.
:::

## Six salts {#sec:hld-six-salts}

Is that luck? Take six salts whose edges and bulk moduli were measured near the absolute zero [@doll1997].

| Salt | $r_0$ in pm | $B$ in GPa | pull | $n$ | $\ell$ in pm | estimate with $\ell$ | from heats |
| --- | --: | --: | --: | --: | --: | --: | --: |
| $\ce{LiF}$ | 200.5 | 69.9 | 1211 | ? | ? | 1039 | 1046 |
| $\ce{LiCl}$ | 255.3 | 35.4 | 951 | 7.7 | 29.3 | 842 | 861 |
| $\ce{NaF}$ | 230.4 | 51.4 | 1054 | 7.5 | 27.2 | 929 | 928 |
| $\ce{NaCl}$ | 279.8 | 26.6 | 868 | 8.3 | 30.2 | 774 | 787 |
| $\ce{KF}$ | 265.6 | 34.2 | 914 | 8.6 | 27.7 | 819 | 826 |
| $\ce{KCl}$ | 312.4 | 19.7 | 777 | 9.4 | 30.1 | 702 | 718 |

The energies are in kJ/mol and without their minus sign. The two open boxes for $\ce{LiF}$ are for you (@exr:hld-lithium-fluoride).

::: figure fig:hld-six {fig=m2-06-six-salts-again width=1}
By how much three estimates miss the value from heats. With $n$ from a table they are 3 to 6 % short, with the exponential push about 2 % or less.
:::

Look at the column $\ell$. The distances run from 200 to 312 pm, and $\ell$ stays between 27 and 30 pm. The exponent $n$ wanders from 6 to 9. A number that stays the same from salt to salt has caught something of the real push. A number that wanders has to be looked up.

One honest remark. The heats are for 25 °C, and the distances for a few kelvin. The shorter cold distance is a part of the good result: for $\ce{NaCl}$ it makes the pull 7 kJ/mol larger.

## Four times the pull {#sec:hld-magnesia}

::: example ex:hld-magnesia (What double charges do to magnesia)
$\ce{MgO}$ has the pattern of salt, $r_0 = \qty{210.65}{pm}$ [@swanson1953a], and the charges 2 and 2. Its pull is
$$ \qty{1.7476}{} \times \frac{138935 \times 4}{\qty{210.65}{}} = \qty{4611}{kJ/mol}, $$
5.4 times that of salt. A factor 4 comes from the charges, and a factor 1.34 from the distance.

With $n = 7$ the estimate is 3952 kJ/mol, and with $\ell = \qty{32}{pm}$ it is 3910. The two shapes differ by 42 kJ/mol. For salt they differed by 10. We cannot say which one is right, for no beaker holds free oxide ions, and the ladder needs a computed number there (@sec:pul-second-electron). In @exr:hld-magnesia-squeezed you ask the squeeze.
:::

::: check chk:the-push
@fig:hld-check-harder shows how three salts lose volume under pressure. They are $\ce{LiF}$, $\ce{NaCl}$ and $\ce{KCl}$ near the absolute zero.

1. Which line is $\ce{LiF}$? Take the reason from distances, and not from the table.
2. Line B loses 3.8 % at 1 GPa. Which bulk modulus is that, roughly?
:::

::: figure fig:hld-check-harder {fig=m2-06-check-harder-salt width=1}
Three salts under pressure. Straight lines, computed from the bulk moduli at 4.2 K [@doll1997].
:::
