---
title: Solutions
---

## Check yourself

::: answer chk:err-judge
1. A and D are fair. B compares an energy $E$ with a Gibbs energy. C compares a perfect spring with a band. E has two temperatures. F has a molecule in the gas on one side and a liquid on the other.
2. $d = -3$. Turn the sign of every number before you copy it into your list.
3. The program answers for a perfect spring, so $d = 2450 - 2358.6 = +91$ cm⁻¹. Beside the band it would look like +120.
4. The measurement knows nature with all its small effects, and only it can show that a whole theory leaves something out. The calculation can have the same frozen structure as yours, so the gap is the error of the method and of nothing else.
:::

::: answer chk:err-numbers
1. ME $= 0$, MAE $= 10/4 = 2.5$, RMSE $= \sqrt{34/4} = 2.9$, and the worst case is 4.
2. The first person adds up many molecules, so the errors with different signs cancel, and he needs the ME. The second has one molecule and needs the worst case, or the size that 95 of 100 errors do not pass. The third wants to know a usual error and takes the MAE.
3. All errors have the same sign, plus. The method is always too high. If the errors are also nearly equal, take 5.0 off, or use the method for differences only.
4. The errors of both methods for each of the 15 molecules. Look at the difference of the two sizes for each molecule and at the scatter of these differences. Two mean values are not enough to decide it, because each is uncertain by about 0.6.
:::

::: answer chk:err-cancels
1. $12 - 9 = +3$ kJ/mol, and $12 - (-9) = +21$ kJ/mol.
2. B has equal bonds: two $\ce{C-C}$ and twelve $\ce{C-H}$ on both sides. A turns one $\ce{C=C}$ into two $\ce{C-C}$. C breaks $\ce{H-H}$ and one $\ce{C-O}$. Repair C with $\ce{H2O}$ in place of $\ce{H2}$: $\ce{CH3OCH3 + H2O -> 2 CH3OH}$ has six $\ce{C-H}$, two $\ce{C-O}$ and two $\ce{O-H}$ on both sides.
3. $\sqrt{16 + 16 - 2 \times 0.5 \times 16} = 4$ kJ/mol, the same as for one molecule. At $r = 0.5$ nothing is won and nothing is lost.
4. Ethanol and ethyl acetate. Their errors are +6.7 and −3.4, and the difference is wrong by 10.1 kJ/mol, more than each of them.
:::

::: answer chk:err-list
1. The alkanes speak about a longer alkane, but look if the error grows with the size. The neutral molecules say nothing about an ion. The pairs of molecules that lean on each other say nothing about a pass. The amines speak about a new amine.
2. "What is the error for molecules that had no part in the fit?" If there is no such list, leave one molecule out after the other and fit each time again.
3. $(30 \times 6.0 - 10 \times 2.8)/40 = +3.8$ kJ/mol. The program is the same, and the mean error has nearly tripled.
4. Because the one that is left out is again an alkane. The test shows how well alkanes foretell an alkane, and it never meets an alcohol.
:::

::: answer chk:err-interval
1. In the order of the figure: the uncertainty of the mean, the standard deviation of the list, the uncertainty of the measurement, the chance in one run, and the interval for a new molecule. Only the last one fits as it stands. The second can be used if you multiply it by about two.
2. $t = 2.3$ for ten cases, so $2.26 \times 1.5 \times \sqrt{1.1} = 3.6$. Subtract the mean error: $-30.0 + 2.0 = -28.0 \pm 3.6$ kJ/mol.
3. Only a little. The factor $t\sqrt{1 + 1/n}$ goes from 2.37 to 1.96, and $s$ stays about the same. So 3.6 becomes about 2.9 kJ/mol. The mean is known much better, but the next molecule still scatters.
4. The interval assumes that the new molecule comes out of the same bag as the old ones. An alcohol has an $\ce{O-H}$ group, and no alkane has one. The formula cannot know this.
:::

::: answer chk:err-doubt
1. A: the table. Three different methods agree, and the source is weak. Open the source, and do the same for some lines that agree. B: the cheap method, because the better one sides with the table. C: nobody. The gap is smaller than the bar. D: the comparison. The two numbers are for a gas and for a liquid. Correct this first.
2. Because its approximations can push the energy of the molecule in one direction only. Whatever was missing, the true energy for taking $\ce{H2}$ apart had to be as large as the computed value or larger. The measured one was smaller.
3. "Did you also check the lines that agreed with your method, and how many of them?"
4. The two measured energies differ by 0.4 kJ/mol. That is much less than the usual error of the program, and less than the bar of the measurement.
:::

## First steps

::: solution exr:err-eight-ketones
*(a)* The sum is 6.8, so ME $= 0.85$. The sum of the sizes is 7.4, so MAE $= 0.93$. The squares add to 8.46, so RMSE $= \sqrt{8.46/8} = 1.03$. The worst case is 1.5 kJ/mol.

*(b)* $0.85 \le 0.93 \le 1.03 \le 1.5$. All four are close together, because only one error has another sign and none is much larger than the rest.

*(c)* The errors are now +0.35, +0.65, +0.65, +0.25, −0.45, +0.05, −0.35 and −1.15. ME $= 0$, MAE $= 0.49$, RMSE $= 0.58$, and the worst case is 1.15.

*(d)* The errors that are left are far smaller than 2.5 kJ/mol. So the list cannot say how much of them belongs to the program. If the bar of the table is right, and all eight share it, then the ME of 0.85 may belong to the table as well.
:::

::: solution exr:err-fair-or-not
*(a)* Not fair. The heat at 298 K also has the zero-point energy and the motion of the molecules in it. Add them to the computed value.

*(b)* Not fair. The band is lower than the wavenumber of a perfect spring. Compare with the measured value for the perfect spring, if several bands were measured.

*(c)* Not fair. The gas has all shapes at once. Compute all of them and take the mean with their shares.

*(d)* Fair. It shows the error of the cheap method for this structure, but only as well as the better one is right.

*(e)* Fair. Both are the lowest point of the curve.
:::

::: solution exr:err-two-methods
*(a)* A: ME $= 0$ and MAE $= 3.0$. B: ME $= +6.0$ and MAE $= 6.0$ kJ/mol.

*(b)* B, and subtract 6.0 from its result. The errors that are left are between −1 and +1, with an MAE of 0.4. For A there is nothing to take off.

*(c)* B again. The +6.0 stands in both reactions and goes out of the difference. The errors of A have different signs and add up in bad cases to 10.

*(d)* That the eleventh is of the same kind as the ten. And the ten must not have been used to make the method.
:::

::: solution exr:err-factor
*(a)* 1.5, 2.2, 7.5 and 56.

*(b)* $RT\ln 2 = 2.479 \times 0.693 = 1.7$ kJ/mol.

*(c)* $T = 5000/(8.314 \times 0.693) = 868$ K. When it is hot, the same error matters less.

*(d)* Too low, by 5.7 kJ/mol. A lower Gibbs energy of the products means a larger constant.
:::

## Two ideas, or a graph

::: solution exr:err-order
*(a)* For two errors with different signs a part of one cancels a part of the other in the sum, and in the sum of the sizes nothing cancels. In general the size of a sum is never larger than the sum of the sizes, $|\sum d_i| \le \sum |d_i|$. Divide by $n$.

*(b)* $\frac1n\sum (a_i - \bar a)^2 = \frac1n\sum a_i^2 - 2\bar a\,\frac1n\sum a_i + \bar a^2 = \frac1n\sum a_i^2 - \bar a^2 \ge 0$. The first term is RMSE² and $\bar a$ is the MAE. So $\mathrm{MAE}^2 \le \mathrm{RMSE}^2$, and both are positive.

*(c)* Every $d_i^2$ is at most the square of the worst case. So their mean is, too.

*(d)* When all $(a_i - \bar a)^2$ are zero. Then all errors have the same size, and only their signs can differ.
:::

::: solution exr:err-gap-of-two
*(a)* $s = 6\sqrt{2(1-r)}$ gives 8.5, 6.0, 2.7 and 0.85 kJ/mol.

*(b)* From $r = 0.5$ on.

*(c)* Two shapes of one molecule have the same bonds, only turned. So nearly all of the error stands in both energies, and $r$ is close to 1. In the energy to atoms all bonds break, and nothing cancels.

*(d)* The better method gives $2\sqrt2 = 2.8$ and the cheap one $6\sqrt{0.06} = 1.5$ kJ/mol. For this question the cheap one wins.
:::

::: solution exr:err-acetone
*(a)* Acetone: one $\ce{C=O}$, two $\ce{C-C}$, six $\ce{C-H}$. Acetaldehyde: one $\ce{C=O}$, one $\ce{C-C}$, four $\ce{C-H}$. Formaldehyde: one $\ce{C=O}$, two $\ce{C-H}$.

*(b)* $\ce{2 CH3CHO -> (CH3)2CO + H2CO}$. Both sides have two $\ce{C=O}$, two $\ce{C-C}$ and eight $\ce{C-H}$.

*(c)* By @law:hea-hess, $x = \Delta_\mathrm f H(\text{acetone}) + (-108.7) - 2 \times (-170.7)$. So $\Delta_\mathrm f H(\text{acetone}) = x - 232.7$ kJ/mol.

*(d)* Acetaldehyde stands twice, and it is the *same* measured number. So its uncertainty counts twice: $\sqrt{(2 \times 1.5)^2 + 0.5^2} = 3.0$ kJ/mol. The best computer in the world cannot make this smaller.

*(e)* $x = -217.1 + 232.7 = +15.6$ kJ/mol.
:::

::: solution exr:err-one-bad-line
*(a)* Before the repair: ME 3.9, MAE 5.1, RMSE 8.4, worst case 25.4. After it: ME 1.4, MAE 3.0, RMSE 3.7, worst case 6.7 kJ/mol.

*(b)* The worst case changes most, by a factor of 3.8. Then come the ME with 2.9 and the RMSE with 2.3. The MAE changes least, by 1.7.

*(c)* Before the repair the sixth of eleven is 2.9, and after it 2.6. The median hardly notices the bad line.

*(d)* The worst case finds it. To describe the method while bad lines may still be there, take the median of the sizes, and say so.
:::

::: solution exr:err-ions
*(a)* A thick heap near zero, and three lonely points far away.

*(b)* MAE $= (60 \times 3 + 3 \times 40)/63 = 4.8$ kJ/mol. RMSE $= \sqrt{(60 \times 9 + 3 \times 1600)/63} = 9.2$ kJ/mol.

*(c)* The RMSE. It is twice the MAE, and that is a sign of a few large errors.

*(d)* It falls to $(1800 + 120)/603 = 3.2$ kJ/mol. The method is the same as before. Only the list has changed.

*(e)* For example: "The mean absolute error is 3 kJ/mol for 60 neutral molecules and 40 kJ/mol for three ions; do not use the method for ions."
:::

::: solution exr:err-accuracy-words
*(a)* The *mean* error is given, and not the mean absolute error or the worst case. A correlation says nothing about the size of the errors. There are only 12 reactions, and nobody tells which. One reaction was left out, and its error is not given. Nothing is said about reactions with catalysts, and "therefore" jumps over it. A sixth point is the word "chemical accuracy", which stands for a factor of five in a constant.

*(b)* There is no single right answer. We would ask for the reaction that was left out. If its error was large, all other numbers of the paragraph change.

*(c)* For example: "For 13 reactions of small organic molecules [*list invented*] the mean error is +1.2, the mean absolute error 1.9 and the worst case +6.0 kcal/mol [*invented*]. The worst case is the reaction with a doubtful measured value; without it the numbers are 0.8, 1.6 and 3.1 [*invented*]. No reaction with a metal was tested."
:::

## Three stars

::: hint exr:err-how-many-cases
For (d) add the squares of the two uncertainties, and set the difference 0.4 equal to twice the root.
:::

::: solution exr:err-how-many-cases
*(a)* $\sqrt{1 - 0.637} = 0.603$, in units of $\sigma$.

*(b)* $0.603\,\sigma/\sqrt n$ divided by $0.798\,\sigma$ is $0.755/\sqrt n$.

*(c)* $0.755/\sqrt n = 0.1$ gives $n = 57$. Many test lists in papers are shorter than this.

*(d)* The uncertainties are $0.755 \times 3.0/\sqrt n$ and $0.755 \times 3.4/\sqrt n$, together $3.42/\sqrt n$. Twice this must be 0.4, so $\sqrt n = 17$ and $n \approx 290$.

*(e)* A reaction that is hard for one method is often hard for the other as well. The errors go together, and in the difference of the two sizes for *each reaction* a large part goes out. So far fewer cases are enough. It is the friend with the same tape on both sides.
:::

::: hint exr:err-own-test
A straight line has two free numbers and hits every two points.
:::

::: solution exr:err-own-test
*(a)* The curve bends through all ten points, or nearly. The eleventh point can lie anywhere, and the curve swings between the points.

*(b)* Ten. With eight he is not far from it. So 0.3 kJ/mol says more about the eight numbers than about chemistry.

*(c)* The 4 kJ/mol. The other number may stand beside it, with its name: "on the reactions of the fit".

*(d)* No longer. He has *chosen* with the ten reactions, 40 times, and the best of 40 was partly lucky. He needs a second list that had no part in the choice (@law:err-two-lists).
:::

::: hint exr:err-is-it-a-result
The share of A is $1/(1 + e^{-g/RT})$, where $g$ is how far A lies below B.
:::

::: solution exr:err-is-it-a-result
*(a)* For example: "By this method A lies 1.2 ± 2.0 kJ/mol below B (95 of 100 cases), so the order of the two is not settled."

*(b)* The gap $g$ lies between −0.8 and +3.2 kJ/mol. The share of A is then between 42 and 78 percent. At 1.2 it is 62 percent.

*(c)* The standard deviation is 1.0, so zero lies 1.2 of them away from the middle. A is the lower one with a probability of about 0.89.

*(d)* The interval also holds 1, 2 and 3 kJ/mol. Zero is not special in it. "We cannot tell them apart" is right, and "they are equal" is a claim that nobody has tested.

*(e)* Take a better method for both shapes. Or find a list of pairs of shapes like these two, and use it to learn the mean error and a smaller scatter for such gaps.
:::

::: hint exr:err-three-witnesses
Read the errors along the rows and along the columns.
:::

::: solution exr:err-three-witnesses
*(a)* Method P: +3, +4, +12, +3, +3, +4. Method Q: −3, −3, +6, −4, −4, −3. Method R: +1, +1, +10, +1, +13, +1.

*(b)* Reaction 3 has a doubtful reference. All three methods are off by about 9 more than they usually are, and in the same direction. In reaction 5 only R is off, and the other two are as usual. So R is weak there. A fault of the table shows in a *row*, and a fault of a method in one *cell*.

*(c)* Take off the usual error of each method. P: $-75 - 3.4 = -78.4$. Q: $-81 + 3.4 = -77.6$. R: $-77 - 1 = -78$. So we expect −78, with a range of about ±1 kJ/mol.

*(d)* Little more than one witness. Two programs with the same weakness make the same error. Here R is the one that counts as a second voice.

*(e)* @law:err-same-test. Open the papers behind the other lines too, or behind some of them that you draw by lot *before* you look at their errors.
:::

::: hint exr:err-with-the-size
Every carbon atom has four bonds. If you add them all, the $\ce{C-C}$ bonds are counted twice.
:::

::: solution exr:err-with-the-size
*(a)* The chain has $n - 1$ bonds of the type $\ce{C-C}$ and $2n + 2$ of the type $\ce{C-H}$, together $3n + 1$. All of them break on the way to the atoms, so the energy for taking the molecule apart is too small by $(3n + 1)\,\varepsilon$.

*(b)* Methane: $4 \times 1.5 = 6$ kJ/mol. Decane: $31 \times 1.5 = 47$ kJ/mol. A list of small molecules gives an MAE of perhaps 10, and the long molecule is wrong by nearly five times as much.

*(c)* On the left $3n + 1 + 4(n - 2) = 7n - 7$ bonds, and $n - 1$ of them are $\ce{C-C}$. On the right $7(n - 1)$, and $n - 1$ are $\ce{C-C}$. The two sides are equal, so the error $\varepsilon$ goes out completely.

*(d)* No. The groups of a long chain are near each other, and in the small molecules on the other side there are no such pairs. The method leaves out something that holds the chain together. So the chain comes out too high in energy and too weakly bound, and the more so the longer it is.

*(e)* Draw the error of the reaction in (c) against $n$. If the method has only the first error, the points lie on a level line at zero. If it has the second one, they go away from zero, further with each $n$. Here they go down: the long chain stands on the left and comes out too high, so the computed energy of reaction is too low.
:::
