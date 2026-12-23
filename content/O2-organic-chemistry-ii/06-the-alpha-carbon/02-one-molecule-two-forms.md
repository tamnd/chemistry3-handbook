---
title: One Molecule, Two Forms
---

The bottle of the opening holds two substances that turn into each other. In this section you give both a name, draw the way from one to the other, and compute from one constant how many molecules stand on each side.

## A hydrogen atom moves house {#sec:alp-tautomers}

@fig:alp-three-views has the two forms of ethanal. In the *keto form* the hydrogen atom is on the alpha carbon, and there is a C=O bond. In the *enol form* the hydrogen atom is on oxygen, and there is a C=C bond. The word *enol* says what it is: *-en-* for the double bond and *-ol* for the OH.

::: figure fig:alp-three-views {fig=o2-06-three-views-enol width=1}
Three views of one liquid. The eye sees a clear liquid at rest. The molecules change all the time. The middle view has one enol so that you can see it. In a real glass it is one molecule in 1.7 million. The equation has two arrows, for the change goes both ways.
:::

::: definition def:alp-tautomers (Tautomers) {lean="none: a definition, with nothing to prove"}
**Tautomers** are two forms of a compound that differ in the place of one hydrogen atom and of one double bond, and that turn into each other. Between them stands the sign $\rightleftharpoons$, for they are two substances in balance.
:::

This is the place where many people slip, so look at @fig:alp-resonance-or-tautomer with care. The enolate had *two drawings*. The ketone and the enol are *two molecules*. How can you tell the cases apart? Lay one drawing on the other and compare the atoms. If each atom is where it was, and only pairs and double bonds have moved, the two are drawings of one particle, and the sign is $\leftrightarrow$. If a hydrogen atom has moved, the two are different substances, and the sign is $\rightleftharpoons$.

::: figure fig:alp-resonance-or-tautomer {fig=o2-06-resonance-or-tautomer width=1}
Above, two drawings of one ion: no atom has moved. Below, two substances: one hydrogen atom has moved from carbon to oxygen. Each has its own sign between them.
:::

You could put enol molecules in one box and ketone molecules in another, if they would only hold still. With the two drawings of an ion you could never do that, not even in thought.

## Two ways across {#sec:alp-two-ways}

How does the H atom get from carbon to oxygen? It does not jump inside the molecule. Something carries a proton away at one end, and something brings one to the other end. In water or in alcohol there are always carriers.

With an acid, a proton comes to oxygen *first*. This makes the carbon atom of C=O poorer, and it pulls harder at the pair of the C−H bond. Then even a weak base such as water can take the alpha hydrogen (@fig:alp-in-acid).

::: figure fig:alp-in-acid {fig=o2-06-keto-enol-in-acid width=1}
The way with acid. First a proton comes to oxygen, then water takes one from the alpha carbon. The $\ce{H3O+}$ of the start is there again at the end.
:::

With a base, the proton goes from carbon *first*. The enolate is a real stop on the way. Then water gives a proton to its oxygen atom (@fig:alp-in-base).

::: figure fig:alp-in-base {fig=o2-06-keto-enol-in-base width=1}
The way with base. First the hydroxide ion takes a proton from the alpha carbon, then water gives one to oxygen. The $\ce{OH-}$ is there again at the end.
:::

In both cases the helper comes back, so it is a catalyst. It makes the change fast. It does not move the balance. Look for the ions that never appear: in the acid there is no enolate, and in the base there is no molecule with a plus. A frame that shows both is wrong.

## How much enol? {#sec:alp-how-much}

The amount is given by a constant, the enol over the keto form:

$$ K_\mathrm{E} = \frac{[\text{enol}]}{[\text{keto}]}, \qquad \text{share of enol} = \frac{K_\mathrm{E}}{1 + K_\mathrm{E}}. $$ {#eq:alp-enol-share}

The second formula is that of @sec:trn-shares. The whole is the keto form with one part and the enol with $K_\mathrm{E}$ parts, so the enol has $K_\mathrm{E}$ out of $1 + K_\mathrm{E}$.

::: example ex:alp-one-enol-in-how-many
**One enol in how many?** *For ethanal in water $K_\mathrm{E} = 5.8 \times 10^{-7}$ [@wikipediaenol2026]. How many molecules do you look at until you meet one enol? And how much energy does the change cost?*

*Solution.* The share is $5.8 \times 10^{-7}$, for the 1 in the denominator is so much larger. One over this number is 1.7 million. The energy is $-RT\ln K_\mathrm{E} = \qty{35.6}{kJ/mol}$ at 25 °C.

*Check.* One power of ten is worth \qty{5.71}{kJ/mol}. The constant is a little more than six powers below one, and $6.24 \times 5.71 = 35.6$. (In water more than half of the ethanal has taken up water, as you saw in Chapter 2. These molecules are left out of this count. It compares only the two forms.)
:::

@fig:alp-crowd shows how thin this is.

::: figure fig:alp-crowd {fig=o2-06-one-enol-in-a-crowd width=1}
One enol of ethanal and its crowd. Each small square stands for 1000 molecules, and there are 1724 squares. The red one has the enol in it, one molecule out of its thousand.
:::

Why so little? Count the bonds. In the keto form there are C−H and C=O, and in the enol C=C and O−H. The double bond between C and O is one of the strongest that carbon makes, and the molecule gives it up for a C=C. The stronger O−H bond pays back only a part.

You may ask why a chapter should care for one molecule in 1.7 million. The reason is that the share does not run out. When something catches the enol, the balance makes a new one. A shop with one window can serve a whole town, if the queue moves.

## When the enol wins {#sec:alp-ring-of-hydrogen}

And yet the bottle of the opening has more enol than ketone. What is different in pentane-2,4-dione? Draw its enol, and turn it so that the OH looks at the other oxygen atom (@fig:alp-ring).

::: figure fig:alp-ring {fig=o2-06-enol-in-a-ring-of-hydrogen-bond width=1}
The enol of pentane-2,4-dione. The H atom of OH reaches the other oxygen atom. The dashed line closes a ring of six atoms.
:::

Three things help this enol. The OH makes a hydrogen bond inside its own molecule. The C=C bond stands beside the second C=O, so four atoms in a row share a π cloud (@def:cjg-conjugation). And only one of the two C=O groups is given up, while the other one stays.

Now you can foretell what the liquid does. In a solvent that offers no hydrogen bonds, the enol is well off, because it brings its own. In water the keto form is better off, because water makes hydrogen bonds to both of its free C=O groups. The measured numbers say the same [@wikipediaacetylacetone2026]:

| Surroundings | $K_\mathrm{E}$ | Share of enol | $-RT\ln K_\mathrm{E}$ in kJ/mol |
| -------------------- | ------------ | ------------ | ------------ |
| cyclohexane | 42 | 98 % | −9.3 |
| gas | 11.7 | 92 % | −6.1 |
| toluene | 10 | 91 % | −5.7 |
| tetrahydrofuran | 7.2 | 88 % | −4.9 |
| $\ce{CDCl3}$ | 5.7 | 85 % | −4.3 |
| dimethyl sulfoxide | 2 | 67 % | −1.7 |
| water | 0.23 | 19 % | +3.6 |

Table: The two forms of pentane-2,4-dione in different surroundings. {#tbl:alp-solvents}

The energies are for 25 °C, and the source does not give the temperature of each row. For water another list has 0.27, which is 21 % [@wikipediaenol2026]. So say "one fifth". From cyclohexane to water the energy moves by \qty{13}{kJ/mol}. That is less than the strength of one hydrogen bond in water, and it is enough to turn 98 % into 19 %.

::: figure fig:alp-enol-share {fig=o2-06-enol-share width=1 interactive=enol-share}
Choose the molecule and its surroundings. The bar shows the share of enol, and the scale shows the energy. Ethanal is there too: look for its bar.
:::

## Two sets of lines {#sec:alp-two-sets}

How does the instrument see two forms? In A2 you met protons that change their place so fast that only a mean is seen (@sec:exh-mean-place). Here the change is slow for the instrument. Each form lives long enough to give its own lines. @fig:alp-spectrum shows where they are.

::: figure fig:alp-spectrum {fig=o2-06-acac-spectrum width=1}
The proton spectrum of pentane-2,4-dione, drawn from the places and heights of an open spectrum [@commonsacac2020]. Blue lines belong to the enol, brown lines to the ketone. The OH of the enol stands far to the left, at 15.3 ppm. It is low and wide, and we drew its height by eye.
:::

The enol has a $\ce{CH}$ at 5.3 ppm, two $\ce{CH3}$ groups that look alike at 1.8 ppm, and its OH at 15.3 ppm. An H atom in a strong hydrogen bond is poor in electrons, so it stands that far to the left. The ketone has its $\ce{CH2}$ at 3.4 ppm and its $\ce{CH3}$ groups at 2.0 ppm.

Areas count protons (@law:shi-area-counts). To compare two *molecules*, divide each area by the number of H atoms that make it (@fig:alp-areas).

::: figure fig:alp-areas {fig=o2-06-areas-to-share width=1}
From two areas to a share. The blue line comes from one H atom, the brown one from two. Halve the brown area first, and then compare. The areas are drawn for the 85 % of the table.
:::

You do this with a real sheet in the data lab of this chapter.

::: check chk:alp-forms
1. For each of the four pairs in @fig:alp-check-same say: two drawings, tautomers, or two substances that do not turn into each other by one hydrogen atom.
2. Draw the enol of acetone. Then draw the two enols of pentan-2-one, without counting *E* and *Z* apart.
3. For phenylethanone $K_\mathrm{E}$ is $1 \times 10^{-8}$ in water. How many molecules are there for one enol?
4. An acid is added to pentane-2,4-dione in water. Does the share of enol grow?
5. A drop of the liquid goes from cyclohexane into water. In which direction does the balance move, and what do the molecules of water do for the winner?
:::

::: figure fig:alp-check-same {fig=o2-06-check-same-or-different width=1}
Four pairs for @chk:alp-forms. Compare the places of the atoms first.
:::
