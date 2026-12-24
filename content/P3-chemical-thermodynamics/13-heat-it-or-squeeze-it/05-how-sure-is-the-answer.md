---
title: How sure is the answer?
---

We have a theory with an error, and we do not know where the error sits. The table of 1923 has 28 points. So far we used one. The other 27 now have to talk.

## Where is the fault? {#sec:sqz-pattern}

For each point we divide the computed share by the measured one, with the gas that was in the tube: 76.2 percent of hydrogen, 23.5 of nitrogen and 0.3 of argon. Then we take the mean at each pressure.

| Pressure in atm | Points | Ideal gases, miss in percent | Real gases, miss in percent |
| ------ | ------ | ------ | ------ |
| 10 | 8 | +5.5 | +6.1 |
| 30 | 7 | +3.8 | +5.3 |
| 50 | 7 | +2.6 | +5.0 |
| 100 | 6 | −1.2 | +3.1 |

A miss of +5 percent means that we compute 10.5 where the tube had 10.0.

Read the two columns downwards. With ideal gases the miss *walks*, from +5.5 to −1.2. It passes through zero on its way, and near this place sits the lucky hit of @ex:sqz-ideal. With real gases the miss stays within +3 and +6 at all pressures. It is worse, and it is nearly *steady*. (It still falls a little. We come back to that in @lab:sqz-ammonia-1923.)

A steady miss is the better one to have. It says that one thing is wrong, and that this thing does not care about pressure. The fugacity coefficients care about pressure more than anything else in the sum, and at 10 atmospheres they have next to nothing to say. But there the miss is largest. So the main fault is not in the gas. It must be in what remains, and what remains is $K$.

A constant that is 11 or 12 percent too large would do it, because the share goes with the root of $K$, or a little less. How can a constant from good tables be 12 percent too large? You know the answer from Chapter 12. It takes little.

## How much is 0.35 kilojoule? {#sec:sqz-doubt}

The tables give the heat of formation of ammonia as −45.90 kJ/mol [@janaf1998]. The committee CODATA says $-45.94 \pm 0.35$ [@cox1989]. Chapter 3 told you where the ±0.35 comes from. Ammonia was burned, the heat of formation is a small difference of large heats, and a thousandth of a large heat is not small any more (@ex:tab-ammonia-by-burning). "We shall pay for these 0.35 kJ", we said there. Here is the bill.

::: example ex:sqz-uncertainty (What the table does not know)
The system is once more the mixture at 450 °C and 100 atmospheres. How far may its share of ammonia lie from our answer, if $\Delta_\mathrm{f}H^\circ$ of ammonia is uncertain by 0.35 kJ/mol? The equation makes two molecules, so $\Delta G^\circ$ is uncertain by 0.70 kJ/mol. In $K$ this is the factor
$$ \mathrm{e}^{\qty{0.70}{}/\qty{6.013}{}} = \qty{1.12}{}. $$
So $K$ lies between $4.4 \times 10^{-5}$ and $5.5 \times 10^{-5}$. @eq:sqz-root gives 15.5 to 16.9 percent for ideal gases. For real gases it is 16.2 to 17.6 percent.

*Second way.* The share goes with $\sqrt{K}$, so 12 percent in $K$ are 6 percent in $q$. The curve bends and leaves seven tenths of it, 4.2 percent of 16.9, which is 0.7. The band is $16.9 \pm 0.7$.
:::

The measured 16.35 lies inside this band. So the better theory was never in conflict with the tube. It said "between 16.2 and 17.6", and we heard "16.9". And the ideal theory said "between 15.5 and 16.9" and hit the middle. An answer without its uncertainty made us ask the wrong question, namely which theory is nearer.

Which doubts are large, and which can you forget? @fig:sqz-budget-of-errors puts them side by side.

::: figure fig:sqz-budget-of-errors {fig=p3-13-budget-of-errors width=1}
What each doubt does to the 16.9 percent at 450 °C and 100 atmospheres, in percentage points. The one percent for the pressure is our guess, because we have no number for the gauge. The others are from the sources named in the text.
:::

## The size of each doubt {#sec:sqz-budget}

Larson and Dodge knew the temperature to 0.5 °C. That is 1.2 percent in $K$ (@ex:sqz-ten-degrees) and 0.07 points in the share. They put the largest error of one of their constants at 3 percent, for everything in the experiment together [@larson1923]. That makes 0.18 points. The heat of formation makes 0.7. *The largest doubt sits in the table and not in the tube.*

This is an odd turn. A gas analysis of 1923, with hot iron and a slow stream, knows $K$ four times better than the calorimeters do. Then why do we use the calorimeter to predict the tube? We could turn the problem round.

## Turn it round {#sec:sqz-turned}

Take the heat of formation as the unknown. Move it by a small $\delta$, compute all 28 points, and look at the misses. Move it until they are as small as they can be (@fig:sqz-enthalpy-that-fits).

::: figure fig:sqz-enthalpy-that-fits {fig=p3-13-enthalpy-that-fits width=1 interactive=enthalpy-that-fits}
The 28 points of 1923 and one number of the table. Each dot is a computed share divided by the measured one, real gases, with the gas of 1923. Here the heat of formation is that of the table, and all dots lie too high.
:::

The best shift is +0.35 kJ/mol. It turns −45.90 into −45.55 kJ/mol. The mean of the misses goes from +5.0 percent to about zero, and the largest is 2.7 percent (@fig:sqz-errors-before-and-after). One number moved, and 28 points came into line.

::: figure fig:sqz-errors-before-and-after {fig=p3-13-errors-before-and-after width=1}
The mean miss at each pressure, before and after a shift of one heat by +0.35 kJ/mol, the same in both pictures. With ideal gases the same trick fails: whatever the shift, the misses go on walking with the pressure.
:::

Is that a triumph of fitting, in which one free number explains everything? Ask what the fit could *not* do. A shift of a heat changes $K$ by nearly the same factor everywhere. It can lift or lower all dots together. It cannot flatten a slope. With ideal gases the misses walk by 6.7 points between 10 and 100 atmospheres before the shift, and still by 5.5 after the shift that suits them best. They came flat only when we put in $\phi$. So the 28 points gave us two answers: the real gas was right to be there, and the heat is a little too large.

## Flames against tubes {#sec:sqz-three-heats}

We asked for −45.55, and the table says −45.90. Have we found something? Somebody was there before us. Open the page of ammonia in the JANAF tables themselves [@janaf1998]. The makers took the yields of Larson and Dodge and of three other groups, and computed the heat from them as we did, with better tools for the gas. Beside these they put the calorimeters: heats of combustion, and heats that flowed out of a stream of gas while it reacted. @fig:sqz-three-values-of-one-heat has their list and our number.

::: figure fig:sqz-three-values-of-one-heat {fig=p3-13-three-values-of-one-heat width=1}
The heat of formation of ammonia at 25 °C. At the top the two values that tables print, with their bands. In the middle what calorimeters gave, and below them what the balance in four tubes gave, all from the page of ammonia in the JANAF tables. At the bottom, our own fit. Three heats of the nineteenth century, from −47.7 to −50.6, are left out. Data: [@cox1989; @janaf1998].
:::

For Larson and Dodge they have −45.52. The other three tubes gave −45.44, −45.40 and −45.48, and two of these stood at a pressure of 1 atmosphere. There $\phi$ has no say at all. So the second witness that we should ask for exists: other people, other tubes, no trouble with the real gas, and the same heat within 0.15. The four calorimeters say −45.90 to −46.44. The two crowds do not overlap.

What did the makers of the table do? They kept −45.90, the number of the calorimeter with the smallest stated error, and gave it a band of ±0.4. And they wrote that the difference of 0.1 kilocalories between tubes and calorimeters "remains unresolved" [@janaf1998]. That is 0.4 kJ/mol. A printed number is a decision, and this one was made by people who knew both sides.

Our value lies inside their band and 0.04 kJ/mol outside the band of CODATA. That is no conflict. A band of this kind is no wall, and our own number has a doubt too. How large? We can name parts of it. A constant that is 3 percent off moves the heat by 0.09 kJ/mol. If we had taken ideal gases, the best value would be −45.67, so an error in $\phi$ of a tenth would cost about 0.01.

And the entropies? A shift of 1 J/(K mol) in $\Delta S^\circ$ looks at 700 K like a shift of 0.35 kJ/mol in the heat of formation. But CODATA knows the three entropies at 25 °C to 0.05, 0.004 and 0.003 J/(K mol) [@cox1989]. Together this is 0.1 in $\Delta S^\circ$, or 0.04 kJ/mol. They cannot be the culprit. The heat capacity of hot ammonia is no better suspect. The page gives it, and the entropy too, to 0.025 J/(K mol) even at 1000 K [@janaf1998]. And yet it has a small warning: with Larson and Dodge a drift with the temperature is left over, 1.0 ± 0.6 J/(K mol) of entropy for one mole of ammonia.

Can our own points tell a heat from an entropy? In principle they can. An entropy moves $\ln K$ by the same amount at all temperatures, and a heat moves it more in the cold. Before the shift the misses are 7.2 percent at 325 °C and near 4 percent at the hot end, so they point to the heat. But at 325 °C there is one point. We would not build a house on it.

So here is a sentence that we can defend: *The yields of 1923, the entropies of the tables and the equation of Peng and Robinson fit together if ammonia is formed with about 45.55 kJ/mol. Three other tubes say nearly the same. The calorimeters say 0.4 more, and nobody we read has told us why.* It is weaker than "the table is wrong". It is also much more than "theory and experiment agree".

## What would you measure next? {#sec:sqz-what-next}

More ammonia from another tube has been tried, and it agrees with the first. So the next witness must share no tool with the tubes and none with the flames. Light would be one: Volume P6 shows how one gets energies and entropies of molecules from their spectra.

Good chemistry often looks like this. The theory is right, each experiment is careful, and between them there are four tenths of a kilojoule that nobody ordered. You can wave them away with "good agreement". Or you can ask to whom they belong. This time the question led from a steel tube to a flame of ammonia in a calorimeter, and to a sentence in small print that most users of the table never read.

::: check chk:how-sure
1. A theory misses by +8, +4, 0 and −4 percent at four pressures. Another one misses by +5, +6, +5 and +6. Which one do you repair first, and where do you look for the fault?
2. The heat of formation of ammonia is uncertain by 0.35 kJ/mol. What does this do to $K$ at 25 °C, in percent? Why is it more than at 450 °C?
3. @fig:sqz-check-what-to-measure lists four new experiments. Which of them can tell a wrong heat from a wrong $\phi$? Which would tell a wrong heat from a wrong entropy?
4. A friend says: "You moved the heat until it fitted. That proves nothing." Which part of this is right?
:::

::: figure fig:sqz-check-what-to-measure {fig=p3-13-check-what-to-measure width=1}
For question 3. Four plans for new experiments, on paper.
:::
