---
title: Solutions
---

## Check yourself

::: answer chk:rfd-what-is-measured
1. A curve: the batch with many dots. A rate after one subtraction and one division: the tank at rest and the thin bed. A sum: the long tube with one dot at its outlet.
2. For the long tube you have two ways. Run it with several flows and take the slope of $c$ against $\tau$. Or make it so short that little reacts.
:::

::: answer chk:rfd-pattern
1. The first one says no. Its points make a bow: above, below, above.
2. The second one has no pattern, and its points lie within the band. This law may stay, as long as nobody finds a better question for it.
3. The third one has no pattern either, but its points are far outside the band. Either the error of a reading is larger than somebody thought, or the runs differ among each other. Find out by repeating one whole run.
:::

::: answer chk:rfd-settled
1. The first one. It has stayed within the band for more than two space times.
2. The second one still falls, slowly and always in the same direction. The points of a tank at rest go up and down round one value. Here each new point is a little lower than the one before.
3. Something in the tank answers with a delay, such as a temperature that rises and falls with the rate. Such a tank has no rest to wait for.
:::

::: answer chk:rfd-first-run-again
1. No. The fall is 15 percent. The error of a difference of two rates is about 4 percent, so this is more than three errors.
2. Higher. The large concentrations were measured late, with a tired catalyst. Their rates are too low, and this makes the order too low.
3. Only if you know how the drift went between the two runs. Two points of the drift do not show this. A repeat in the middle would have helped. The safe way is to do the runs again in mixed order.
:::

## First steps

::: solution exr:rfd-name-the-tool
- *(a)* A batch: one filling gives the whole curve.
- *(b)* A tank at rest, with the flow set so that the outlet is at 0.10 mol/L.
- *(c)* A thin bed. The instrument is sharp enough for a very small step.
- *(d)* The long tube itself, run at that flow. You ask for a sum, and a tube gives a sum.
- *(e)* A tank at rest. It waits for the instrument.
:::

::: solution exr:rfd-order-from-two-rates
- *(a)* $n = \ln(0.034/0.012)/\ln 2 = 1.042/0.693 = 1.50$.
- *(b)* $\sqrt2 \times 0.04/0.693 = 0.08$.
- *(c)* $0.034 \times 2.5^{1.5} = \qty{0.134}{mol/(L.min)}$.
- *(d)* Two points obey every law with two free numbers. At 1.0 mol/L nobody has looked, and the third point is the first one that can say no.
:::

::: solution exr:rfd-slope-with-unit
- *(a)* The tangent meets the left axis at 0.70 mol/L and the lower axis at 80 min. The slope is $-0.70/80 = \qty{-0.0088}{mol/(L.min)}$.
- *(b)* The rate is $\qty{0.0088}{mol/(L.min)}$, or $\qty{1.5e-4}{mol/(L.s)}$.
- *(c)* The difference gets small, and the error of reading the paper does not. It is the short step once more.
- *(d)* The point of contact is at 0.44 mol/L, so $k = 0.0088/0.44 = \qty{0.020}{1/min}$.
:::

::: solution exr:rfd-half-life-from-a-line
- *(a)* $k = \qty{0.0231}{1/min}$, and the half-life is $\ln 2/k = 30$ min.
- *(b)* $\ln 10/k = 100$ min.
- *(c)* $9/k = 390$ min.
- *(d)* $\Delta X = 0.90 \times 0.10 \times 0.05 = 0.0045$. The tank reaches 89.5 percent and not 90. Nobody will notice.
:::

## A little more

::: solution exr:rfd-ea-from-four
- *(a)* $E_\mathrm{a} = 8.314 \times \ln(0.0540/0.0040)/(1/300 - 1/330) = 8.314 \times 2.603/(3.030 \times 10^{-4}) = \qty{71}{kJ/mol}$.
- *(b)* $\sqrt2 \times 8.314 \times 0.05/(3.030 \times 10^{-4}) = \qty{1.9}{kJ/mol}$.
- *(c)* $8.314 \times \ln 2/(1.008 \times 10^{-4}) = \qty{57}{kJ/mol}$, with an error of 5.8. The two values are 14 kJ/mol apart, and the error of this distance is 6. That is a little more than two errors. It can be an accident. We would repeat the two middle runs before we believe in a bend.
- *(d)* From the two outer points $\ln k = \ln 0.0540 + 8590 \times (1/330 - 1/340) = -2.153$, so $k = \qty{0.116}{1/min}$. The tank needs $9/0.116 = 78$ min. The error of $k$ is about 7 percent.
- *(e)* Molecules: how much energy a meeting needs. Line: how steep $\ln k$ falls against $1/T$. Vessel: how much one degree matters. Here it is about 8 percent for each kelvin.
:::

::: solution exr:rfd-measure-the-product
- *(a)* With A it is $\sqrt2\,a/X$. With B the rate is $c_\mathrm{B}/\tau$, so it is $b$, for every $X$.
- *(b)* Equal means $X = \sqrt2\,a/b = 1.41$. No conversion is as large as this. So with equal percentages B is always the better one.
- *(c)* The floor adds the share $f\,c_0/(c_0X) = f/X$. Together it is $\sqrt{b^2 + (f/X)^2}$. The sketch falls like $1/X$ at small steps and then stays flat at $b$.
- *(d)* A gives the rate at which A disappears, with both products in it. B gives the rate at which B appears, and this is 10 percent less. Both are right, and each answers its own question.
:::

::: solution exr:rfd-repeat-that-does-not-repeat
- *(a)* Runs 1, 4 and 7. From run 1 to run 7 the rate falls to $0.0167/0.0200 = 0.835$ in six steps, and $0.835^{1/6} = 0.970$. So it loses 3 percent with each run. Run 4 agrees: $0.97^3 = 0.913$, and the measured share is 0.915.
- *(b)* Divide by $0.97^{\,i-1}$ for run $i$: 0.0200, 0.0100, 0.0300, 0.0201, 0.0400, 0.0250, 0.0200.
- *(c)* Before: $\ln(0.0354/0.0097)/\ln 4 = 0.93$. After: $\ln(0.0400/0.0100)/\ln 4 = 1.00$.
- *(d)* It assumes that each run costs the same share, whatever its concentration was. If the strong solutions tire the catalyst more, the repair is wrong.
:::

::: solution exr:rfd-three-flows
- *(a)* The space times are 5, 15 and 60 min. The rates are 0.0400, 0.0287 and $\qty{0.0125}{mol/(L.min)}$.
- *(b)* $r/c$ is 0.050, 0.050 and 0.050 per minute. So the order is one, and $k = \qty{0.050}{1/min}$.
- *(c)* Three tanks full for each point: $3 \times 3 \times 3.0 = 27$ L.
- *(d)* One hour is only one space time, so the rule says no. But this reaction helps. What is left of the old state falls as $\mathrm{e}^{-(1/\tau + k)t} = \mathrm{e}^{-4} = 0.02$. The step from 0.57 to 0.25 is 0.32, so 0.006 mol/L is left. You may use the point. To know this you needed $k$, so look again after two hours the first time.
:::

::: solution exr:rfd-stopped-at-thirty
- *(a)* In about 18 of 100 tables.
- *(b)* About 82 percent. If both are equally likely at first, then of 200 such flasks 100 are of each kind. "Second order" comes from 82 of the one kind and from about 18 of the other.
- *(c)* The odds are 82 to 18 for each flask, so they multiply: $(82/18)^3 = 95$ to 1. That is 99 percent.
- *(d)* One flask that goes on to 50 or 60 percent. There the wrong law wins less than once in 100 tables.
:::

::: solution exr:rfd-check-r-squared
- *(a)* It says that a straight line takes up most of the change. It does not say that the misses have no pattern, and it does not say that another law fits worse.
- *(b)* The conversion at 40 minutes. If it was 20 percent, both orders would fit.
- *(c)* From "it fits" to "it is the law". And from "it is the law here" to "it is the law at 95 percent of conversion".
- *(d)* For example: "We followed the reaction for 40 minutes, until 85 percent had reacted. First order leaves misses without a pattern, and second order does not. One run in a small tank at 95 percent gave the rate that the law says."
:::

## Find the way

::: hint exr:rfd-best-step
For (a) expand the logarithm in $t = -\ln(1 - X)/k$. For (b) you need the lowest point of $A/X^2 + BX^2$.
:::

::: solution exr:rfd-best-step
- *(a)* $kt = X + X^2/2 + \dots$, so the mean rate is $c_0X/t = kc_0/(1 + X/2 + \dots) \approx kc_0(1 - X/2)$.
- *(b)* The sum of the squares is $2a^2/X^2 + X^2/4$. Its slope is zero for $-4a^2/X^3 + X/2 = 0$, so $X = (8a^2)^{1/4}$.
- *(c)* At this step $X^4 = 8a^2$. Then $2a^2/X^2 = X^4/(4X^2) = X^2/4$. The two squares are the same.
- *(d)* For $a = 0.01$ it is $X = 0.17$, and each part is 8.4 percent, so 12 percent together. For $a = 0.001$ it is $X = 0.053$, with 2.7 percent each and 3.8 percent together. So the "5 percent" of the textbook is the best step for an instrument that is good to a tenth of a percent.
:::

::: hint exr:rfd-side-reaction-that-hides
What A loses in both ways together has the constant $k_\mathrm{B} + k_\mathrm{C}$. The two products share this loss, and the shares stay the same.
:::

::: solution exr:rfd-side-reaction-that-hides
- *(a)* $-\ln 0.46/60 = 0.0129$, and the other two times give 0.0131 and 0.0132. So about 0.013 per minute.
- *(b)* Both have a right number for a wrong question. The first constant is for all ways in which A is lost. The second number is $0.18/20 = \qty{0.009}{mol/(L.min)}$, a mean rate of B. Given to the mean concentration of A, 0.885 mol/L, it gives $0.0102$ per minute.
- *(c)* 0, 0.05, 0.10 and 0.12 mol/L. It grows in step with B, at about 0.3 of it. So it is a second product made from A, and not one made from B.
- *(d)* B gets $0.42/0.54 = 0.78$ of the loss, and the other times give the same within the errors. So $k_\mathrm{B} = 0.010$ and $k_\mathrm{C} = 0.003$ per minute.
- *(e)* With both ways $c_\mathrm{B} = 0.77\,(1 - \mathrm{e}^{-0.013\tau})$. This is 0.70 for $\mathrm{e}^{-0.013\tau} = 0.09$, so $\tau = 185$ min. The first student thinks that all of A turns into B and says $-\ln 0.30/0.013 = 93$ min. The second one says $-\ln 0.30/0.009 = 134$ min. Both tubes are too short.
:::

::: hint exr:rfd-agree-in-one-vessel
Put $X = 0.5$ into the balance of the tank for each law. Then use the same numbers in the balance of the tube.
:::

::: solution exr:rfd-agree-in-one-vessel
- *(a)* Order one: $k\tau = X/(1 - X) = 1$. Order two: $k_\mathrm{II}c_0\tau = X/(1 - X)^2 = 2$.
- *(b)* Order one: $X = 1 - \mathrm{e}^{-1} = 0.632$. Order two: $X = 2/(1 + 2) = 0.667$. The gap is 0.035, so three to four errors of a reading. It can be done, with a repeat.
- *(c)* Order one: $9\tau$. Order two: $0.9/0.1^2 = 90$, divided by 2, so $45\tau$.
- *(d)* For example the same tank with a ninth of the flow. Order one says 90 percent. Order two says $c/c_0 = (-1 + \sqrt{1 + 4 \times 18})/(2 \times 18) = 0.21$, so 79 percent. The gap is eleven errors.
- *(e)* In a first-order reaction a molecule needs no partner, and it does not care how thin the liquid is. In a second-order one it must find a partner. In a tank at a tenth of the concentration it finds one ten times less often.
:::

::: hint exr:rfd-same-dye-later
Compare the two losses first, and then ask by how much they could differ without your noticing it.
:::

::: solution exr:rfd-same-dye-later
- *(a)* Run 1003 loses $50.90 - 43.07 = 7.83$ µmol/L, and run 802 loses $50.76 - 42.92 = 7.84$.
- *(b)* Run 1003 would lose less in the same time, because it holds product.
- *(c)* The same: its enzyme is 36 s older, so it would be slower.
- *(d)* The two are equal within a tenth of a percent. But this is partly luck. Two runs differ by about $\sqrt2 \times 5 = 7$ percent. So a slowing by 20 percent is ruled out, and one by 5 percent is not.
- *(e)* In a tank the enzyme sits in the mixture of the outlet all the time, with much product, and it gets old there. The test asks for both at once. For the tank of the lab the product would be 58 µmol/L and not 13. So the test must go further than these runs did.
:::

::: hint exr:rfd-how-many-for-two
@ex:rfd-ea-from-two has the error of one pair. The error of a mean of $N$ pairs is smaller by $\sqrt N$.
:::

::: solution exr:rfd-how-many-for-two
- *(a)* One pair gives 6.0 kJ/mol. You need $(6.0/2)^2 = 9$ pairs, so 18 runs.
- *(b)* With 20 K between them one pair gives 3.0 kJ/mol, so 2.3 and thus 3 pairs. With 30 K it is one pair. With 40 K one pair gives 1.5 kJ/mol.
- *(c)* The number of runs falls with the square of the distance.
- *(d)* Something else may rule at one end, and two temperatures will not show it. Use one more in the middle.
- *(e)* Four pairs halve the error. So one pair must give 4 kJ/mol, and the constant must be good to $5 \times 4/6.0 = 3.3$ percent.
:::

::: hint exr:rfd-warm-thermometer
The true temperatures are 320 K in (a), and 305 and 335 K in (b). For (c) look at the right side of @eq:rfd-error-of-ea: how does a slope in $1/T$ change with $T$?
:::

::: solution exr:rfd-warm-thermometer
- *(a)* You measure $k(320)$ and write 321. The true $k(321)$ is larger by the factor 1.10. So your number is 9 percent too low.
- *(b)* $E = 80 \times \dfrac{1/305 - 1/335}{1/306 - 1/336} = \qty{80.5}{kJ/mol}$.
- *(c)* $E_\mathrm{a}$ comes from $R\,T_1T_2\ln(k_2/k_1)/(T_2 - T_1)$. The distance does not change. The product $T_1T_2$ grows by the share $2\delta/T$, and this is $2/320 = 0.6$ percent.
- *(d)* No. At a reading of 321 K the works has the true 320 K too, and there the constant is what you measured.
- *(e)* The two instruments must agree with each other more than with the truth. When the works gets a new thermometer, somebody must hold the old one beside it.
:::
