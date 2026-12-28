---
title: Answers
---

## The questions of the sections

::: answer chk:the-staircase
1. C is the zero-point energy: methane has nine waves, and most of them are stiff. B is $-TS$, the only step that goes down. A is $pV = RT = 2.5$ kJ/mol, the same for each thin gas. E is the heat, $3RT$ and a little from the waves. D is no step. It is the end, $G$, because $113.4 + 7.5 + 2.5 - 55.6$ is 67.9 with the digits that are not printed.
2. The zero-point energy, the heat and $pV$. The entropy is not in it. Look into the manual whether your program counts the zero-point energy there.
3. A few kJ/mol. Two molecules stand on both sides, so the large flights nearly cancel. The numbers $s$ do not cancel: $\ce{H2}$ and $\ce{I2}$ have 2 and HI has 1, which gives $RT\ln4 = 3.4$ kJ/mol.
:::

::: answer chk:the-table-of-waves
1. CO has $3\times2 - 5 = 1$, $\ce{CO2}$ has $3\times3 - 5 = 4$, water $3\times3 - 6 = 3$, ammonia $3\times4 - 6 = 6$, and butane $3\times14 - 6 = 36$. For the two that lie on a line only two turns are taken away, because a turn about the line moves no atom.
2. One of the numbers that should be zero is 22, and this is nearly as large as 31. The wave may be 31, or 20, or 40. Search the minimum again with a stricter stop and a finer grid before you use its entropy.
3. The method makes the bond much too soft. A perfect harmonic wave of a stretch lies *above* the band, so this one is too low by the whole second gap and some more.
:::

::: answer chk:fly-turn-shake
1. Two bars are easy. B has only a flight, so it is an atom: argon. C has the largest turning and a part of shaking, so it is the long $\ce{CO2}$ with its soft bends. A and D have nearly the same turning. The flight tells them apart: the heavier one, D, is nitrogen, and A is water.
2. The program has forgotten to subtract $R\ln3$. The entropy is 9.1 J/(mol K) too high, and $G$ is 2.7 kJ/mol too low.
3. By less. The bend gives 0.03 J/(mol K) in all, so no change of it can be larger than this when the wave gets stiffer.
:::

::: answer chk:a-constant-from-nothing
1. Too low. At low temperature the energy rules the constant. $K$ is too large there, so the products look too deep, and $\Delta E$ is too negative.
2. The factor is $\mathrm e^{5/(RT)}$. At 298 K this is $\mathrm e^{5/2.479} = 7.5$, and at 1000 K it is $\mathrm e^{5/8.314} = 1.8$.
3. The number $s$ stands in $S$ as $-R\ln s$. In $K = \mathrm e^{\Delta S/R}\,\mathrm e^{-\Delta H/(RT)}$ the entropy has no $T$ beside it, so the factor is $s$ itself at each temperature.
:::

::: answer chk:the-soft-ones
1. The lowest ones, under about 100 cm⁻¹. The others give an entropy near zero, or one that changes little when the wave is off by ten. At 31 cm⁻¹ an error of ten to each side moves $TS$ between 8.2 and 6.5 kJ/mol. At 790 cm⁻¹ the same error moves it by less than 0.02.
2. With @eq:ens-soft the difference is $R\ln(25/12) = \qty{6.1}{J/(mol K)}$, and $TS$ differs by 1.8 kJ/mol.
3. The weight is $w = 1/(1 + (100/1600)^4) = 0.99998$. Nearly everything comes from the spring.
:::

::: answer chk:one-bar-or-one-mole
1. Two become one, so $\Delta n = -1$ and $\Delta G = -5.0 - 7.96 = \qty{-13.0}{kJ/mol}$. The pair is more favoured.
2. A: no change, one molecule stays one. B: two become one, so $\Delta G$ is 7.96 kJ/mol *lower* at 1 mol/L. C: one becomes two, so it is 7.96 kJ/mol higher.
3. The *number* $K_p$ changes when $\Delta n$ is not zero, because it counts pressures in another unit. $\Delta G^\circ$ changes with it. The amounts in the flask stay the same. A number without its standard state is only half a statement.
:::

## The problems

::: answer exr:ens-zero-water
*(a)* 56.4 kJ/mol. *(b)* 53.9 kJ/mol. *(c)* At most 2.5 kJ/mol.
:::

::: solution exr:ens-zero-water
*(a)* The sum is 9424 cm⁻¹, and $\tfrac12\times0.0119627\times9424 = \qty{56.4}{kJ/mol}$.

*(b)* The sum is 9008 cm⁻¹, which gives 53.9 kJ/mol.

*(c)* The two differ by 2.5 kJ/mol. The true value lies between them, so a perfect method with springs is wrong by less than that.

*Look back.* 2.5 kJ/mol are as much as $RT$. In a reaction a large part of it cancels, if both sides have the same number of bonds to hydrogen.
:::

::: answer exr:ens-larger-entropy
*(a)* CO, by its turning. *(b)* Argon, by its flight. *(c)* Ethane, by all three. *(d)* The vapour at 1000 K, by all three.
:::

::: solution exr:ens-larger-entropy
*(a)* Both have the mass 28.01 u, so the flight is equal. Nitrogen shows the same picture after half a turn, $s = 2$, and CO does not. This gives CO $R\ln2 = \qty{5.8}{J/(mol K)}$ more. The constants of turning are nearly the same. The tables have 191.6 and 197.7 J/(mol K) [@cox1989].

*(b)* Argon is heavier. Atoms do not turn and do not shake.

*(c)* Ethane is heavier, it is longer, so its constants of turning are smaller, and it has a soft twist. Methane also has the large $s = 12$, and ethane has 6.

*(d)* All three parts grow with $T$. The flight grows fastest, because the gas also gets more room at the same pressure.

*Look back.* Ask in this order: which is heavier, which is longer, which has more equal turns, which has a soft wave.
:::

::: answer exr:ens-neon-argon
*(b)* 146.33 and 154.85 J/(mol K), so argon has 6 % more. *(c)* Nothing: only the mass counts.
:::

::: solution exr:ens-neon-argon
*(a)* 5 % is the best of the three.

*(b)* Neon: $12.472\times\ln20.18 + 108.86 = 12.472\times3.0047 + 108.86 = \qty{146.33}{J/(mol K)}$. Argon: $12.472\times3.6876 + 108.86 = \qty{154.85}{J/(mol K)}$. Argon has $8.5/146.3 = 6\ \%$ more.

*(c)* No electron and no wave stands in this sum. A program gets the right entropy of argon with the worst method that it has, or with no method at all.

*Look back.* Twice the mass gives $\tfrac32R\ln2 = 8.64$, and argon has a little less than twice the mass of neon.
:::

::: answer exr:ens-one-litre
*(b)* 7.96 kJ/mol and 11.7 kJ/mol. *(c)* No, the logarithm grows too.
:::

::: solution exr:ens-one-litre
*(a)* A mole at $p$ has the volume $RT/p$, and at $c$ it has $1/c$. The number of places falls by the factor $RTc/p$. So $\Delta S = -R\ln(RTc/p)$, and $\Delta G = -T\Delta S$ because $H$ of a thin gas does not feel the volume.

*(b)* At 298.15 K the factor is 24.79, and $2.479\times3.2104 = \qty{7.96}{kJ/mol}$. At 400 K a mole at 1 bar fills 33.26 litres, and $3.3258\times3.5044 = \qty{11.65}{kJ/mol}$.

*(c)* From $RT$ by itself it would be $7.96\times400/298.15 = \qty{10.68}{kJ/mol}$. The other 0.98 kJ/mol come from the larger room of the warm gas.

*Look back.* A program that adds 7.96 at each temperature is wrong. Look which number it takes.
:::

::: answer exr:ens-ammonia-flat
*(a)* 3 and 6. *(b)* The entropy is lower by 5.76 J/(mol K), and $G$ is higher by 1.72 kJ/mol. *(c)* The umbrella. It is left out of all sums. *(d)* 86.3 kJ/mol. The hill is lower by 5.7 kJ/mol.
:::

::: solution exr:ens-ammonia-flat
*(a)* The bent form shows the same picture after 0, 120 and 240 degrees about its axis, so $s = 3$. The flat form has two equal faces. You can also turn it over about each of the three bonds. That gives three more, so $s = 6$.

*(b)* $-R\ln6 + R\ln3 = -R\ln2 = \qty{-5.76}{J/(mol K)}$, and $-T\Delta S = \qty{1.72}{kJ/mol}$. The constants of turning change a little, too, but this part is only the count.

*(c)* It is the motion of the umbrella. The flat form stands on the top of the hill in this direction, so the curvature is negative there. The wave has no levels, and the program leaves it out.

*(d)* The sum of the six bands is $3337 + 950 + 2\times3444 + 2\times1627 = \qty{14429}{cm^{-1}}$. Half of it times 0.0119627 is 86.3 kJ/mol. The flat form lacks the wave at 950, so it has $\tfrac12\times0.0119627\times950 = \qty{5.7}{kJ/mol}$ less. The hill is lower by this. To test the "suppose", compute the waves of both forms with one method and compare the other five one by one.

*Look back.* This is the reason why a barrier in a paper should say whether the zero-point energy is in it.
:::

::: answer exr:ens-three-temperatures
*(a)* $-20.47$, $-13.07$ and $-3.02$ kJ/mol. *(b)* $\Delta H = -37.9$ kJ/mol and $\Delta S = -34.9$ J/(mol K). The middle point lies 0.4 kJ/mol above the line. *(c)* 2.5, 1.9 and 1.0 kJ/mol. *(d)* Both: the energy is too high by 4.0 kJ/mol, and the entropy is too high by 3.0 J/(mol K).
:::

::: solution exr:ens-three-temperatures
*(a)* $\Delta G = -RT\ln K_p$. At 500 K this is $-4.157\times4.925 = \qty{-20.47}{kJ/mol}$. At 700 K it is $-5.820\times2.245 = -13.07$, and at 1000 K it is $-8.3145\times0.3633 = -3.02$.

*(b)* The line climbs by 17.45 kJ/mol in 500 K, so $\Delta S = -17450/500 = \qty{-34.9}{J/(mol K)}$. At 0 K it has $-20.47 - 17.45 = \qty{-37.9}{kJ/mol}$, and this is $\Delta H$. At 700 K the line has $-37.9 + 24.4 = -13.5$, and the table has $-13.07$. The true curve is bent, because $\Delta H$ and $\Delta S$ change with the temperature.

*(c)* $\delta = -RT\ln(K_\text{computed}/K_\text{table})$. At 500 K: $-4.157\times\ln(75.5/137.7) = 2.50$. At 700 K: $-5.820\times\ln(6.81/9.443) = 1.90$. At 1000 K: $-8.3145\times\ln(1.275/1.438) = 1.00$.

*(d)* The three points lie on the line $\delta = 4.0 - 0.0030\,T$. Its start is the error of the energy, $+4.0$ kJ/mol. Its slope is $-\delta S$, so the entropy is too high by 3.0 J/(mol K).

*Look back.* At 1000 K the constant is wrong by only 11 %. A reader who sees this one temperature will praise the method.
:::

::: answer exr:ens-sign-of-state
$\Delta G(\qty{1}{mol/L}) = \Delta G(\qty{1}{bar}) - \qty{7.96}{kJ/mol}$. *(d)* C is favoured by the small box.
:::

::: solution exr:ens-sign-of-state
*Pictures.* In one litre the molecules are 24.79 times as crowded, so an A meets a B 24.79 times as often. A lonely C falls apart as often as before. The small box favours C.

*Symbols.* Each gas climbs by $RT\ln24.79$:
$$ \Delta G(\qty{1}{mol/L}) = [G_C + \qty{7.96}{}] - [G_A + \qty{7.96}{}] - [G_B + \qty{7.96}{}] = \Delta G(\qty{1}{bar}) - \qty{7.96}{kJ/mol}. $$

*Curve.* The pair of free molecules has the slope $2RT$ and C has $RT$. Two molecules lose places, and C loses them once. So the line of the pair is steeper, and the lines come apart in favour of C, or C comes down below the pair.

*(d)* The sign is minus in all three. The usual error is to count the step for the product only, and then the sign is plus.

*Look back.* Remember the picture of the box, and you never need to remember the sign.
:::

::: answer exr:ens-odd-wave
*(a)* The last wave is 1306, not 130.6. *(b)* 7.0 kJ/mol too low. *(c)* $TS$ is 3.6 kJ/mol too high. *(d)* $G$ is about 8.9 kJ/mol too low.
:::

::: solution exr:ens-odd-wave
*(a)* A point stands in a list of whole numbers. And methane has the shape of a regular body with four equal corners, so its waves come once, twice and three times: 1306 must stand there three times.

*(b)* $\tfrac12\times0.0119627\times(1306 - 130.6) = \qty{7.03}{kJ/mol}$ are missing.

*(c)* $x = 130.6/207.22 = 0.6303$, and @eq:ens-shake gives 12.29 J/(mol K). The right wave gives 0.11. The error is 12.18 J/(mol K), or 3.63 kJ/mol in $TS$.

*(d)* $-7.03 + 1.8 - 3.63 = \qty{-8.9}{kJ/mol}$. A constant is wrong by the factor $\mathrm e^{8.9/2.479} = 36$.

*Look back.* The sum of the entropy by itself would have shown it: 198.5 in place of the 186.4 J/(mol K) of the table. Always compare $S$ with a table before you use $G$.
:::

::: answer exr:ens-heavy-hydrogen
*(a)* 3113 cm⁻¹ and 18.6 kJ/mol. *(b)* $\ce{D2}$, by 7.7 kJ/mol. *(c)* $\Delta E = 0$ and $\Delta E_0 = \qty{0.66}{kJ/mol}$. *(d)* The new mass, and no electrons.
:::

::: solution exr:ens-heavy-hydrogen
*(a)* The curvature is the same, so $\tilde\nu$ goes with $1/\sqrt\mu$. The factor is $\sqrt{1.00783/2.01410} = 0.70738$, and the wave is $\qty{3113.3}{cm^{-1}}$. Half of it in energy is $\tfrac12\times0.0119627\times3113.3 = \qty{18.6}{kJ/mol}$.

*(b)* Both molecules must climb to the same height, where the atoms are free. $\ce{D2}$ starts lower, by $26.3 - 18.6 = \qty{7.7}{kJ/mol}$. So its bond needs more.

*(c)* The three molecules have the same curve, so $\Delta E = 0$. For HD, $1/\mu = 1/1.00783 + 1/2.01410$, and the wave is 3812.1 cm⁻¹ with 22.801 kJ/mol. Then $\Delta E_0 = 2\times22.801 - 26.325 - 18.622 = \qty{0.655}{kJ/mol}$, or 0.66. The answer is a small rest of three large numbers, so each of them needs three decimals here.

*(d)* It needs the masses. The curvatures come from the electrons, and the electrons do not notice the mass of the nuclei in this model (@sec:ens-curvature).

*Look back.* P6 finds the constant of this reaction from measured spectra. It is not far from 4, and the 4 is only counting: HD has $s = 1$ and the others have 2.
:::

::: answer exr:ens-guess-the-error
*(b)* A $-1.72$, B $-2.48$, C $+0.18$, D $+0.03$ and E $-13.9$ kJ/mol. *(c)* A $-1.72$, B zero and D zero.
:::

::: solution exr:ens-guess-the-error
*(b)* A: the entropy is too high by $R\ln2 = \qty{5.76}{J/(mol K)}$, so $G$ is too low by 1.72 kJ/mol. B: $RT = \qty{2.48}{kJ/mol}$ is missing. C: the zero-point energy is too high by $\tfrac12\times0.0119627\times30 = 0.18$, and the entropy does not notice. D: the gas has less room, so $G$ is higher by $RT\ln1.01325 = 0.03$. E: $\tfrac12\times0.0119627\times2330 = 13.9$ is missing. The order from large to small is E, B, A, C, D.

*(c)* A: the factor of the products is $2\times2 = 4$ and that of the reactants is $1\times2 = 2$. So $\Delta S$ is too high by $R\ln(4/2)$, and $\Delta G$ is too low by 1.72 kJ/mol. B and D: two molecules stand on both sides, so these errors cancel.

*(d)* D and C are too small to be seen. The pressure stands in the output, and you should read it there. For C compare the wave with the one in the file.

*Look back.* The slip that looks worst in a list, a wrong wave, is nearly the smallest.
:::

::: answer exr:ens-spring-limit
*(b)* 14.37 against 14.45 J/(mol K). *(c)* It can fly away, or it can turn freely. *(d)* Each motion has a roof: the wall of the flask, or one full turn.
:::

::: hint exr:ens-spring-limit
For small $x$ you may write $\mathrm e^x - 1 \approx x$ and $1 - \mathrm e^{-x} \approx x$. For (d) ask how far the atoms of such a spring would swing.
:::

::: solution exr:ens-spring-limit
*(a)* The first term is $x/(\mathrm e^x - 1) \to 1$. In the second $1 - \mathrm e^{-x} \to x$, so $-\ln(1-\mathrm e^{-x}) \to -\ln x$. Together $S/R \to 1 - \ln x$.

*(b)* $x = 100/207.22 = 0.4826$, and $\qty{8.3145}{J/(mol K)}\times(1 + 0.7286) = \qty{14.37}{J/(mol K)}$. The full formula has 14.45. The error is only half a percent, although $x$ is not so small.

*(c)* Nothing pulls back. Then the part flies away, as when a weak pair falls apart, or it turns about a bond without a hill.

*(d)* A softer spring swings farther. At last the swing is as wide as the flask, or as wide as one whole turn, and then the parabola has nothing to do with the motion any more. The entropy of a flight in a flask and that of a free turn are both finite.

*Look back.* The endless value is the fault of the parabola. No gas is to blame.
:::

::: answer exr:ens-methyl-group
*(a)* 1.363. *(b)* 6.91 J/(mol K). *(c)* 0.2 kJ/mol against the spring and 1.5 kJ/mol against the free turn. *(d)* Under the hill the states come in threes.
:::

::: hint exr:ens-methyl-group
$\mathrm e^{-E/207.22}$ with $E$ in cm⁻¹. The mean energy is the sum of $E\,\mathrm e^{-E/207.22}$ over all states, divided by the sum of $\mathrm e^{-E/207.22}$. For (d), the lowest level lies 151 cm⁻¹ above the bottom of the curve.
:::

::: solution exr:ens-methyl-group
*(a)* The factors are 1, 0.2491, 0.0721, 0.0268, 0.0231, 0.0140, 0.0098, 0.0049, 0.0022 and 0.0008. With the numbers of states the sum is 4.090, and a third of it is 1.363.

*(b)* The mean energy is $0.521\,kT$. So $S = \qty{8.3145}{J/(mol K)}\times(\ln1.363 + 0.521) = \qty{6.91}{J/(mol K)}$.

*(c)* The spring is 0.72 J/(mol K) lower, or 0.21 kJ/mol in $TS$. The free turn is 5.18 higher, or 1.5 kJ/mol.

*(d)* The top of the hill lies at $1024 - 151 = \qty{873}{cm^{-1}}$ in this table. The levels 0, 288 and 545 have three states each, one for each valley, and the three hardly feel each other. From about 750 on they spread into two and one. High above the hill the states come in twos: the group turns to the left or to the right.

*Look back.* For a hill of $5RT$ the spring is good. The levels cost us a small program, and they saved 0.2 kJ/mol. For a hill of $1RT$ it would be another story.
:::

::: answer exr:ens-hidden-error
$\Delta S$ is too high by 12.0 J/(mol K). *(d)* 2.6 times too small at 300 K, and 2.1 times too large at 1000 K. *(e)* One temperature tests one sum of two errors.
:::

::: hint exr:ens-hidden-error
At 500 K the two errors give zero together: $\delta E - T\,\delta S = 0$.
:::

::: solution exr:ens-hidden-error
*Symbols.* $\delta S = \qty{6.0}{kJ/mol}/\qty{500}{K} = \qty{12.0}{J/(mol K)}$.

*Curve.* $\delta(T) = 6.0 - 0.0120\,T$ in kJ/mol. This is a line that falls from 2.4 at 300 K through zero at 500 K to $-6.0$ at 1000 K.

*Pictures.* In the computed staircase the first step ends too high, by 6.0. The last step down is too long, by the same 6.0 at this one temperature. Both end on one floor.

*(d)* At 300 K the factor is $\mathrm e^{-2.4/2.494} = 0.38$. At 1000 K it is $\mathrm e^{6.0/8.314} = 2.06$.

*(e)* Ask for a second temperature, or for $\Delta S$ against a table. One agreement can be two errors that cancel.

*Look back.* An error of 12 J/(mol K) is easy to make: one wrong $s$ of 4, or one soft wave.
:::

::: answer exr:ens-methods-paragraph
*(a)* The waves come from another method than the structure. *(c)* By 7.96 kJ/mol, or 1.9 kcal/mol.
:::

::: hint exr:ens-methods-paragraph
Go through the staircase step by step. For each step ask which method, which temperature, which pressure or concentration, and which rule.
:::

::: solution exr:ens-methods-paragraph
*(a)* The second sentence. A structure of B3LYP is no minimum of Hartree-Fock. The slope there is not zero, so the waves are curvatures at a side of a valley (@law:ens-minimum-only). The words "found to be minima" say nothing then.

*(b)* Missing are: the temperature as a number; the pressure or the concentration of $G$; the rule for the low waves with its limit; the scale factor of the waves, or the word that there was none; the program with its version; the stop rule and the grid; a correction for the pull between large distances, which a pair needs. Four of these are enough.

*(c)* $\Delta n = -1$, so 1 mol/L in place of 1 bar makes the binding better by 7.96 kJ/mol, or 1.9 kcal/mol. This is more than half of the number that the paragraph is proud of.

*(d)* One way: "Structures and harmonic waves were computed with B3LYP-D4/def2-SVP; all waves were real. Energies at these structures come from PBE0-D4/def2-TZVP. Gibbs energies are for 298.15 K and 1 mol/L in the gas. The entropy of waves was mixed with that of a free turn, with the limit 100 cm⁻¹. No scale factor was used." Then come the program, the version, the stop rule and the grid.

*Look back.* Every missing word is a choice that somebody made, or that the program made without telling.
:::
