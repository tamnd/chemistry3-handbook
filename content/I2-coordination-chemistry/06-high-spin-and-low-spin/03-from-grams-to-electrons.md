---
title: From Grams to Electrons
---

The balance gives a pull on one gram. We look for how many electrons in one ion have no partner. Between the two lie three steps: from grams to moles, from one temperature to all temperatures, and from the pull to the number.

## First step: from grams to moles {#sec:spn-from-grams}

Multiply by the mass of one mole. One gram of the green salt has a susceptibility of $41.5\times10^{-6}\ \unit{cm^3/g}$, and one mole of it has a mass of 278.0 g. So one mole has $11{,}537\times10^{-6}\ \unit{cm^3/mol}$.

That is what the balance sees, and it is the sum of a pull and a push. All closed shells in the salt, those of the sulfate and of the water and those deep in the iron, are pushed out. We want to know the pull of the single electrons without them.

::: figure fig:spn-closed-shells {fig=i2-06-closed-shells-push-back width=1}
One mole of ammonium nickel sulfate at 287 K. The closed shells take 195 away from the 4413 of the two single electrons, less than a twentieth.
:::

How big is the push? Take a salt that is built in the same way and has no single electron, and read its value from the same table. Zinc sulfate with seven water has $-0.48\times10^{-6}$ for one gram, or $-138\times10^{-6}$ for one mole. Zinc(II) has nearly the same size as iron(II). So we use the 138 for the green salt too: its iron pulls with $11{,}537 + 138 = 11{,}675$ millionths. It is a correction of about 1 %, and an error in it does no harm.

::: pitfall
**The sign.** The push of the closed shells is negative, and the balance has already counted it. To get the part of the single electrons, *take the negative number away*, which means: add its size. If your corrected value is smaller than the one from the balance, the sign went wrong.
:::

## Second step: cold makes it stronger {#sec:spn-cold}

::: figure fig:spn-cold {fig=i2-06-cold-is-stronger width=1}
One mole of the manganese salt $\ce{(NH4)2Mn(SO4)2.6H2O}$ between 15 and 290 K, from the table of 1929 [@ict1929]. The grey curve is 4.375 divided by the temperature.
:::

In the laboratories of a hundred years ago people put such tubes into liquid air and into liquid hydrogen. What they found is in @fig:spn-cold. At 15 K the pull is twenty times as strong as in a warm room.

The reason is the one from the end of @sec:spn-not-like-a-nail. The field gets only a small surplus out of the crowd, because the heat works against it. With less heat the surplus is larger. How much larger? Twenty times colder gives twenty times more. So the pull times the temperature should always be the same number.

::: figure fig:spn-flat {fig=i2-06-times-temperature-is-flat width=1 interactive=times-temperature-is-flat}
Susceptibility times temperature for four salts with the same crystal and four different metals. The dashed lines are the values for two, three, four and five single electrons. In the moving figure you choose the number of single electrons and the temperature.
:::

::: law law:spn-curie (Law of Curie) {lean="none: a law of measurement, with a reason for one electron below"}
When the ions of a substance do not influence each other, their number of single electrons stays the same, and the pull comes from the spins only, $\chi_\mathrm{m}T$ does not depend on the temperature.
:::

Look at @fig:spn-flat with this law in mind. Manganese is as flat as you can wish, from 15 K up to a warm room. Nickel is nearly flat. But iron climbs by a fifth, and cobalt by more than half. In these two the pull does not come from the spins only, so the last condition of the law is not met. We come back to this in @sec:spn-orbit.

## Third step: from the pull to the number {#sec:spn-staircase}

The four dashed lines in @fig:spn-flat are at 1, 1.875, 3 and 4.375. Multiply each by 8. You get 8, 15, 24 and 35, and these are $2\times4$, $3\times5$, $4\times6$ and $5\times7$. The number of single electrons times this number plus two. It is a strange rule, and it has a reason.

::: derivation der:spn-where-the-rule-comes-from (Where one over T and n times n plus two come from) {lean="none: a reasoning with small fields; the sum over all n is only checked for five numbers"}
*Step 1: one electron has two positions.* Its magnet is as strong as one *Bohr magneton* $\mu_\mathrm{B}$, and in a field $B$ it is found along the field or against it. Along the field its energy is lower by $\mu_\mathrm{B}B$, and against it higher by the same.

*Step 2: count the surplus.* Heat sends electrons to both positions, and a few more to the lower one. As long as $\mu_\mathrm{B}B$ is small beside $k_\mathrm{B}T$, the surplus is the share $\mu_\mathrm{B}B/k_\mathrm{B}T$ of all. For 1 tesla and 300 K this is 0.0022.

*Step 3: multiply.* Each electron of the surplus adds $\mu_\mathrm{B}$. So the mean magnet of one electron is $\mu_\mathrm{B}^2B/k_\mathrm{B}T$. The temperature is below the line. That is the law of Curie.

*Step 4: several single electrons.* Electrons side by side with equal spins turn as one large magnet. With $n$ of them it has $n+1$ positions along the field, with the strengths $n$, $n-2$, and so on down to $-n$. The reckoning of steps 2 and 3 gives the mean of the *squares* of these strengths in place of 1.

*Step 5: take the mean of the squares.* For $n = 1$ it is 1. For $n = 2$ the strengths are 2, 0 and $-2$, and the mean is $8/3$. For $n = 3$ they are 3, 1, $-1$ and $-3$, and the mean is $20/4 = 5$. For 4 it is $40/5 = 8$, and for 5 it is $70/6 = 35/3$. Each of these is $n(n+2)/3$.

*Step 6: put it together.*
$$\chi_\mathrm{m}T = \frac{N_\mathrm{A}\mu_\mathrm{B}^2}{3k_\mathrm{B}}\,n(n+2) = \qty{0.125}{}\,n(n+2)\ \unit{K.cm^3/mol}.$$
The number 0.125 comes from the constants of nature in the old units, and that it is so near to one eighth is an accident.
:::

Chemists like to give the result as the strength of one magnet, in Bohr magnetons. It is a second way to write $\chi_\mathrm{m}T$, and nothing new is in it.

::: law law:spn-spin-only (The spin-only moment) {lean="none: it is used here as a rule to compare with measurements"}
The *effective moment* of an ion is computed from a measured susceptibility by
$$\mu_\mathrm{eff} = \qty{2.828}{}\,\sqrt{\chi_\mathrm{m}T},$$
with $\chi_\mathrm{m}$ in $\unit{cm^3/mol}$ and $T$ in kelvin. The answer is in Bohr magnetons. If only the spins of $n$ single electrons are at work, it is the **spin-only moment**
$$\mu_\mathrm{eff} = \sqrt{n(n+2)}.$$
:::

::: figure fig:spn-staircase {fig=i2-06-staircase-of-moments width=1}
The steps are the spin-only moments for 0 to 7 single electrons. The points are nine salts near room temperature, computed from the table of 1929 [@ict1929].
:::

::: example ex:spn-manganese-moment (Five electrons in manganese)
*The question.* One gram of $\ce{(NH4)2Mn(SO4)2.6H2O}$ has $37.8\times10^{-6}\ \unit{cm^3/g}$ at 289.8 K. One mole has a mass of 391.2 g, and the closed shells have $-195\times10^{-6}\ \unit{cm^3/mol}$. How many single electrons has the manganese?

*To moles.* $37.8 \times 391.2 = 14{,}787$, and with the closed shells $14{,}787 + 195 = 14{,}982$, all in millionths.

*Times the temperature.* $0.014982 \times 289.8 = 4.342$.

*To the moment.* $2.828 \times \sqrt{4.342} = 5.89$.

*To the number.* The nearest step in @fig:spn-staircase is 5.92, for $n = 5$. Four would give 4.90 and six 6.93.

*What it says.* Manganese(II) has five d electrons, and all five are single. With six water around it, it has high spin. The balance has counted this without looking at any electron.
:::

::: example ex:spn-ferricyanide (Iron(III) with six cyanide)
*The question.* The salt $\ce{K3[Fe(CN)6]}$ has $7.08\times10^{-6}\ \unit{cm^3/g}$ at 294 K, a mass of 329.3 g/mol, and $-119\times10^{-6}\ \unit{cm^3/mol}$ for the closed shells. High spin or low spin?

*Computation.* $7.08 \times 329.3 + 119 = 2450$ millionths, times 294 K is 0.720, and the moment is $2.828 \times \sqrt{0.720} = 2.40$.

*Compare.* High spin with five single electrons would give 5.92, and low spin with one gives 1.73. The value is nearer to 1.73, and far away from 5.92. Low spin.

*What it says.* But 2.40 is not 1.73. It is not even on a step. If you round it to 2.83 you get two single electrons, and that cannot be: five electrons leave one or three or five without a partner, and never two. So this ion has one single electron *and something more*.
:::

::: figure fig:spn-cyanide {fig=i2-06-cyanide-takes-four-away width=1}
Iron(III) with six water and with six cyanide. Four single electrons are gone, and still the measured moment is higher than that of one spin only.
:::

## The something more {#sec:spn-orbit}

::: figure fig:spn-orbit {fig=i2-06-orbit-adds-something width=1}
Measured moment minus the spin-only moment for six ions near room temperature, computed from the table of 1929 [@ict1929].
:::

In @fig:spn-orbit chromium(III) and manganese(II) are close to zero. Nickel(II) and copper(II) are a little above it. Iron(II) and above all cobalt(II) are far above it.

An electron is a small magnet by its spin. If it can also go round the nucleus, it is a small ring of current, and that is a magnet too. In a free ion this *orbital part* is large. Among six ligands most of it disappears, since the clouds are held in their directions. But in some fillings a part of it stays. It is large when the lower shelf is not evenly filled, as in iron(II), in cobalt(II) with high spin and in iron(III) with low spin. Why just these, and how much, is told in volume I6. Here you need only this: *a value that is somewhat too high does not mean one more electron*.

::: example ex:spn-nickel-too-high (Three point two in nickel)
*The question.* $\ce{(NH4)2Ni(SO4)2.6H2O}$ has $10.68\times10^{-6}\ \unit{cm^3/g}$ at 286.6 K, 395.0 g/mol, and $-195\times10^{-6}\ \unit{cm^3/mol}$ for the closed shells. Two single electrons, or three?

*Computation.* $10.68 \times 395.0 + 195 = 4414$ millionths, times 286.6 K is 1.265, and the moment is 3.18.

*Compare.* Two single electrons give 2.83, three give 3.87. The value is 0.35 above the first and 0.69 below the second.

*A better argument.* Nickel(II) has eight d electrons. An even number of electrons leaves an even number without partners. So three is impossible, whatever the balance shows.

*What it says.* Two single electrons and a small orbital part. Before you ask which step is the nearest, ask which steps the ion can have at all.
:::

::: figure fig:spn-table {fig=i2-06-table-of-eight width=1}
Eight salts near room temperature, computed from the table of 1929 [@ict1929]. For the salts of copper and chromium the table gives no temperature, and we took 293 K.
:::

::: example ex:spn-gadolinium (Seven electrons in gadolinium)
*The question.* In $\ce{Gd2(SO4)3.8H2O}$ the value at 290 K is $72.9\times10^{-6}\ \unit{cm^3/g}$. The mass that holds *one* mole of gadolinium is 373.4 g, and the closed shells of this mass have $-137\times10^{-6}\ \unit{cm^3/mol}$. How many single electrons?

*Computation.* $72.9 \times 373.4 + 137 = 27{,}358$ millionths, times 290 K is 7.93, and the moment is 7.97.

*Compare.* Seven single electrons give $\sqrt{7 \times 9} = 7.94$.

*What it says.* The rule works also outside the d block. Gadolinium(III) has seven electrons in seven f orbitals, one in each, and the ligands do not change that. The f clouds lie deep inside the ion, so any gap is tiny beside the price of a pair. Watch the mass in this example. One formula holds two gadolinium ions, and we divided by two at the start.
:::

::: figure fig:spn-check-which-ion {fig=i2-06-check-which-ion width=1}
Three salts, each with one kind of metal ion among six neighbours. The three ions are chromium(III), manganese(II) and copper(II).
:::

::: check chk:spn-which-ion
Look at @fig:spn-check-which-ion.

1. Write the number of single electrons on each card.
2. Which ion is it on each card?
3. One of the three is a high-spin complex. Which one, and why are the words "high spin" of no use for the other two?
4. By which factor is the pull on one mole of A stronger than on one mole of C at the same temperature?
:::
