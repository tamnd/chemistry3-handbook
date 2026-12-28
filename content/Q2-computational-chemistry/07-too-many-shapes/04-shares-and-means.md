---
title: Shares and means
---

You have a list of shapes with their energies. What is in the flask? Not the first line of the list. All lines are there, each with its share.

## The share of a shape {#sec:cnf-shares}

O1 has made shares from energies (@sec:trn-shares). There each valley counted the same. Now we take the Gibbs energy $G_i$ of each shape, which holds its vibrations and its turning too (Chapter 6). And we count how often each line of the list occurs.

::: law law:cnf-share (The share of a shape) {lean="none: the shares by the store, with equal shapes counted together"}
A molecule has shapes with the Gibbs energies $G_1, G_2, \dots$ for one mole. Shape $i$ occurs $g_i$ times, for example $g = 2$ for a pair of mirror images. In equilibrium its share is
<!-- chb:allow U004 the energies are given for one mole -->
$$ w_i = \frac{g_i\,\mathrm e^{-G_i/RT}}{\sum_j g_j\,\mathrm e^{-G_j/RT}}. $$ {#eq:cnf-share}
:::

::: figure fig:cnf-mirror {fig=q2-07-mirror-shapes-count width=1}
The two gauche shapes of butane and a mirror between them. The energy is the same. A search often returns only one of them, and then you must count it twice.
:::

There is a trap in the count. Some programs already put the symmetry of a shape into its entropy: anti butane looks the same after half a turn about one axis, and so does gauche. If the program did it, do not do it again. The two mirror images are never in the entropy of one shape. You always have to count them yourself.

## Sixty percent {#sec:cnf-sixty}

::: example ex:cnf-butane (The prediction)
*In the gas the gauche shape of butane lies $2.76 \pm 0.09$ kJ/mol above anti [@balabin2009]. What is the share of anti at 298.15 K? We take the energy in place of $G$, because the vibrations of the two shapes are much alike.*

*The factor.* $\mathrm e^{-2.76/2.479} = 0.328$ for each gauche shape.

*The sum.* $1 + 2 \times 0.328 = 1.657$.

*The share.* $1/1.657 = 60.4$ percent anti, and 19.8 percent for each gauche shape.

*The error.* With 2.67 and 2.85 kJ/mol you get 59.5 and 61.2 percent. The measured error moves the share by 1 of 100.

*Read it.* More than half is anti, but not much more. If you forgot the second gauche shape, you would get 75 percent.
:::

::: figure fig:cnf-shares-t {fig=q2-07-shares-of-butane width=1}
The share of anti butane against the temperature, for 2.76 kJ/mol. In the cold it goes to 1. In great heat it goes to one third, because then only the number of shapes counts.
:::

At 100 K anti has 93.3 percent, and at 1000 K 41.1 percent. A jet of gas in an experiment can be colder than 10 K, and the flask on the table has 298 K. A sentence about shares needs a temperature.

## When 1 kJ/mol decides nothing {#sec:cnf-one-kilojoule}

Now the second part of the prediction. Move the 2.76 by 1 kJ/mol up or down. The share of anti goes to 69.5 or to 50.4 percent.

::: figure fig:cnf-error-share {fig=q2-07-error-into-share width=1}
What an error of the energy does to the share of anti butane at 298 K. The bars are for errors of 1, 2 and 4 kJ/mol to both sides.
:::

An error of 1 kJ/mol moves the share by about 10 of 100, 2 kJ/mol by about 20, and 4 kJ/mol leaves everything open between 23 and 88 percent. Good methods have errors of about 1 kJ/mol for such shapes. So "60 percent" from a calculation means "between 50 and 70". And if two shapes differ by less than 1 kJ/mol, the calculation does not say which one is lower. Write this sentence into the report. It is not a weakness of your work.

::: example ex:cnf-price-of-one (Two books, two shares)
*Older textbooks give 3.8 kJ/mol for the gauche shape of butane, and measurements in the gas give 2.8. How much of the gas is bent at 298 K by each?*

*With 3.8:* $2 \times 0.216/(1 + 2 \times 0.216) = 30$ percent.

*With 2.8:* $2 \times 0.323/(1 + 2 \times 0.323) = 39$ percent.

*Read it.* The difference of 1 kJ/mol is one bent molecule in eleven.
:::

## The mixture lies lower {#sec:cnf-mixture}

What is the Gibbs energy of butane? It is not that of the best shape. The molecules are spread over three shapes, and spreading is entropy.

::: derivation der:cnf-mixture (The Gibbs energy of a mixture of shapes) {lean="none: a logarithm of a sum, checked in the text with numbers"}
1. Call the sum in the share $Z = \sum_j g_j\,\mathrm e^{-G_j/RT}$. The share of *one* copy of shape $i$ is $p_i = \mathrm e^{-G_i/RT}/Z$, and all copies together have $w_i = g_ip_i$.
2. Take the logarithm of $p_i$ and solve for the energy: $G_i = -RT\ln p_i - RT\ln Z$.
3. Multiply by $w_i$ and add up all shapes. The shares add up to 1, so
$$ -RT\ln Z = \sum_i w_iG_i + RT\sum_i w_i\ln p_i. $$
4. The last sum is an entropy with its sign turned (@der:thr-shares): $S_\mathrm{shapes} = -R\sum_i w_i\ln(w_i/g_i)$.
5. So the mixture has
<!-- chb:allow U004 the energies are given for one mole -->
$$ G = -RT\ln\sum_i g_i\,\mathrm e^{-G_i/RT} = \sum_i w_iG_i - TS_\mathrm{shapes}. $$ {#eq:cnf-mixture}
:::

::: definition def:cnf-entropy (Conformational entropy) {concept=conformational-entropy lean="none: a name for one term of a sum"}
The **conformational entropy** is the part of the entropy that comes from the spread of the molecules over their shapes, $S_\mathrm{shapes} = -R\sum_i w_i\ln(w_i/g_i)$.
:::

::: example ex:cnf-entropy (How much lower?)
*How far does butane at 298.15 K lie below its anti shape?*

*The entropy.* The shares are 0.604, 0.198 and 0.198. This gives $S_\mathrm{shapes} = -8.314 \times (0.604\ln 0.604 + 2 \times 0.198\ln 0.198) = 7.87$ J/(mol K).

*The mean energy.* $0.396 \times 2.76 = 1.09$ kJ/mol above anti.

*Together.* $1.09 - 298.15 \times 0.00787 = -1.25$ kJ/mol.

*The short way.* $-2.479 \times \ln 1.657 = -1.25$ kJ/mol. It is the same.

*Read it.* The mixture is higher in energy than the best shape and lower in Gibbs energy. For a chain with ten such bonds it is already about 12 kJ/mol. A calculation with one shape misses it.
:::

::: figure fig:cnf-mixture-lower {fig=q2-07-mixture-lies-lower width=1}
Butane at 298 K, all measured from the anti shape. The mean energy of the mixture lies above it, and the entropy of the shapes pulls the mixture below it.
:::

If two sides of a reaction have the same number of bonds that turn, most of this cancels. If a chain closes to a ring, it does not: the ring has lost its shapes.

## One poor shape and a crowd of them {#sec:cnf-crowd}

A shape that lies 5 kJ/mol higher has the factor 0.133. It looks as if one could forget it. But what if there are twenty of them?

::: figure fig:cnf-many-poor {fig=q2-07-many-poor-against-one-good interactive=many-poor-against-one-good width=1}
One low shape against many that lie higher, at 298 K. On the screen you can change the number of the higher shapes and their energy. The bars are the two shares.
:::

Twenty times 0.133 is 2.66. Now 73 percent of the molecules are in the high shapes, and only 27 percent are in the best one. In a long molecule the high shapes are always many. This is why a long chain is a ball and not a stick (@sec:trn-decane).

## A property is a mean {#sec:cnf-mean}

You measure the dipole moment of a gas, the place of a line or the heat of a reaction. The number belongs to all shapes together. If the shapes change into each other faster than you measure, you see the mean
$$ \langle A\rangle = \sum_i w_iA_i. $$ {#eq:cnf-mean}

::: figure fig:cnf-mean-length {fig=q2-07-mean-of-a-property width=1}
The length of pentane, from the first carbon atom to the last, in each of its shapes, against the energy of the shape. The area of each circle is the share of all its copies at 298 K. Energies and shapes were computed by others [@gruzman2009; @goerigk2017]. The shares are computed here.
:::

::: example ex:cnf-pentane-length (How long is pentane?)
*The shape aa has 5.07 Å from end to end, a+ has 4.54, ++ has 3.67 and +− has 3.39. They lie at 0, 2.57, 4.02 and 11.77 kJ/mol. What is the mean length at 298.15 K, if the vibrations are left out?*

*The copies.* They are 1, 4, 2 and 4. The last number is not the 2 of @sec:cnf-equal. In the real molecule one bond of +− has about 60° and the other about 95°, and each of the two can be the wide one.

*The weights.* $1$, $4 \times 0.355 = 1.419$, $2 \times 0.198 = 0.395$ and $4 \times 0.0087 = 0.035$. Their sum is 2.848.

*The shares.* 35.1, 49.8, 13.9 and 1.2 percent.

*The mean.* $0.351 \times 5.07 + 0.498 \times 4.54 + 0.139 \times 3.67 + 0.012 \times 3.39 = 4.59$ Å.

*Read it.* No shape has this length. And the shape with the lowest energy is not the most common line of the list. Half of the molecules have one bend, because there are four ways to make it.
:::

Look at the measurement before you take a mean. If the experiment is fast, it shows each shape as a line of its own, and there is no mean at all. Microwaves are like this. And the signal of a dipole moment grows with its square, so there you need the mean of $\mu^2$ and not the square of the mean.

::: check chk:cnf-shares
1. @fig:cnf-check-share has three shapes and three shares, in the wrong order. Which share belongs to which shape?
2. The energies of all shapes are too high by 3 kJ/mol. What happens to the shares?
3. A paper says: "The most stable shape has the dipole moment 1.2 D, so the gas has 1.2 D." What is missing?
:::

::: figure fig:cnf-check-share {fig=q2-07-check-share width=1}
For question 1 of @chk:cnf-shares. Shapes at 298 K, with the number of copies of each.
:::
