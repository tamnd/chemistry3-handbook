---
title: Three tests
---

A model with one free number can be tested in a simple way. Measure the number twice, by two roads. If the two results agree, trust it a little more. Here are three roads: heat, length and colour.

## Heat {#sec:huc-heat}

Add hydrogen to a double bond, and heat comes out. Add it to three double bonds that do not notice each other, and you get three times as much. Benzene gives less, because it has already spent a part. The missing heat is the gain of the cloud, and you may count it in units of $\beta$.

::: example ex:huc-beta-from-heat (β from two heats)
*Which β do benzene and butadiene give?*

*Benzene.* Benzene with three $\ce{H2}$ gives 206.0 kJ/mol, computed from the heats of formation [@linstrom2026]. Cyclohexene, with one double bond in the same ring, gives 118.8 kJ/mol, and three times the exact value is 356.3. The missing part is 150.3 kJ/mol. In the model it is $2\beta$. So the size of $\beta$ is 75 kJ/mol.

*Butadiene.* Butadiene with two $\ce{H2}$ gives 235.9 kJ/mol. 1-butene gives 126.5, and twice the exact value is 252.9. The missing part is 17.0 kJ/mol. In the model it is $0.472\beta$. So the size of $\beta$ is 36 kJ/mol.
:::

Two molecules, one letter, and a factor of two (@fig:huc-heats-of-six). The error is not in the measurements. O1 has the same heat with a better value for butane and finds 15.6 kJ/mol in place of 17.0 (@ex:cjg-fifteen). This would make $\beta$ smaller still, 33 kJ/mol. In the lab at the end of the chapter you compute all of this yourself and look for the reason (@lab:huc-what-is-beta).

::: figure fig:huc-heats-of-six {fig=q1-12-heats-of-six width=1}
Heat that comes out when hydrogen is added, for four molecules. The pale part is missing against separate double bonds. Heats of formation of the gases from the NIST Chemistry WebBook [@linstrom2026].
:::

## Length {#sec:huc-length}

The second test does not ask for $\beta$ at all. A bond with a higher order should be shorter. In @fig:huc-order-against-length nine bonds from five substances stand against their lengths. They lie on a line,
$$ \ell = \qty{154.9}{pm} - p \cdot \qty{22.7}{pm}, $$ {#eq:huc-length}
and no bond is off by more than 3 pm. That is a good result for a table of zeros and ones. With it you can guess the length of a bond that nobody has measured.

::: figure fig:huc-order-against-length {fig=q1-12-order-against-length width=1}
Bond order from the model against measured length. Data for the molecules from the geometry tables of NIST [@nistgeometry2022], for graphite from Trucano and Chen [@trucano1975]. The line is a fit to the nine points.
:::

Look also at the point that is off the most. It is the middle bond of butadiene, longer than the line says. In truth this molecule has a stronger change of short and long bonds than the model thinks. The table made all the neighbours equal, and a chain is not so. Keep this in mind for the next test.

## Colour {#sec:huc-colour}

The third road is light. If the cloud of ethene takes up light, one electron goes from $\alpha + \beta$ to $\alpha - \beta$. This step is $2\beta$ high. A wave of 1239.84 nm carries 1 eV, so a wave of the length $\lambda$ carries 1239.84 nm/$\lambda$ in eV.

::: example ex:huc-beta-from-colour (β from two colours)
*Which β do ethene and butadiene give if you look at the light that they take in?*

*Ethene.* The strongest band is at 171 nm [@clark2023], and this is 7.25 eV. The step is $2\beta$, so $\beta$ has the size 3.63 eV, or 350 kJ/mol.

*Butadiene.* The band is at 217 nm, and this is 5.71 eV. The step at the border is $2 \cdot 0.618\beta = 1.236\beta$. So $\beta$ has the size 4.62 eV, or 446 kJ/mol.
:::

Now the disagreement is no longer a factor of two. Light gives a $\beta$ that is about five to twelve times that from heat. And from molecule to molecule it moves again: hexatriene, with its band at 252 nm, gives 5.5 eV (@fig:huc-one-letter-four-values).

::: figure fig:huc-one-letter-four-values {fig=q1-12-one-letter-four-values width=1}
One letter and four values. The size of $\beta$ from two heats and from two colours, in kJ/mol and in eV.
:::

What do the chains say when they get long? @fig:huc-colours-of-chains has the energy of the light against the gap of the model. If the model were right, the points would lie on a line through zero. They come down with the gap, but far too slowly, and they do not point to zero. An endless chain has no gap in the model, and in truth it has one. Its bonds are short and long by turns [@wikipediapolyacetylene2026], and this keeps the two border levels apart, as in the rectangle of @sec:huc-square-gives-way.

::: figure fig:huc-colours-of-chains {fig=q1-12-colours-of-chains width=1}
Energy of the light that is taken in, against the gap at the border in units of $\beta$, for ethene and three chains. The dashed lines go through zero, one with $\beta$ from the heat of benzene and one with $\beta$ from the light of ethene. Data from two open pages [@clark2023; @wikipediaconjugated2026].
:::

## What the letter hides {#sec:huc-what-beta-hides}

$\beta$ is not a constant of nature like the charge of the electron. It is a *place* where the model puts all that it does not say: the push of the electrons, the frame that gives way, the length of the bonds, the overlap. A heat compares two molecules in their lowest states, and in the difference much of this cancels. Light compares two states of one molecule. There two electrons that shared one function sit in two different ones afterwards, and the push changes a lot. So other things go into the letter, and another number comes out.

This does not make the letter useless. Take $\beta$ from one kind of measurement, and use it for the same kind and for similar molecules. The heat of naphthalene gives a $\beta$ of 71 kJ/mol, close to the 75 of benzene [@linstrom2026]. For the colour of naphthalene both are worth nothing. @fig:huc-check-beta asks you to choose.

::: check chk:huc-beta
1. For each question in @fig:huc-check-beta, say which of the values of $\beta$ you would take.
2. The gain of naphthalene is $3.683\beta$ against five separate double bonds. What do you expect in kJ/mol?
3. Use @eq:huc-length for the bond between the two rings of azulene. Its order is 0.401. The measured length is 148.4 pm.
4. Somebody writes "$\beta$ is −75 kJ/mol" in a table of constants. What would you write beside it?
:::

::: figure fig:huc-check-beta {fig=q1-12-check-beta width=1}
For @chk:huc-beta. Four questions, and four values that each came from another measurement.
:::
