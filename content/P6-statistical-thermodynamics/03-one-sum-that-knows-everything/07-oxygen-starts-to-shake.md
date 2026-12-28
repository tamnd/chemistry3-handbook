---
title: Oxygen starts to shake
---

In @ex:prt-oxygen we did one column of a table. Now you do all of it, in the other direction too. You begin with a heater and end with the step of a bond.

The gas flowed through a tube with an electric heater. The authors measured the power of the heater, the flow, and by how much the gas got warmer. The quotient is a heat capacity at a fixed pressure. The gas was not ideal, so they took away a small part for it. They did this with two different equations and printed both results.

::: lab lab:prt-oxygen-starts-to-shake (A bond, weighed with a heater) {kind=data data=P6/oxygen-heats-1947}

All the work is with numbers. The table is from the paper of 1947 [@wacker1947, p. 655], in its own unit, the calorie. In this unit the authors take $R = 1.98714$. The last line is not measured. It was computed from spectra, by other people, and the authors print it to compare.

| Temperature in °C | −30 | 40.04 | 90 |
| -------------------------------------------- | ------: | ------: | ------: |
| Heat capacity, first equation, cal/(mol K) | 6.972 | 7.038 | 7.113 |
| Heat capacity, second equation, cal/(mol K) | 6.973 | 7.040 | 7.114 |
| Computed from spectra, cal/(mol K) | 6.9765 | 7.0396 | 7.1209 |

The step of the bond from the spectrum is $\varepsilon/k = 2239$ K [@huberherzberg2026].

1. *Take away what does not shake.* Divide each measured value by 1.98714, and take away $\tfrac72$. How large is the rest, in $R$?
2. *Count.* What share of the molecules is on the second step at each temperature, when the step is 2239 K?
3. *Two states.* Put the step into @eq:prt-hump, and compare with the rest.
4. *A ladder.* Do the same with @eq:prt-ladder-heat. Can the three points tell which of the two oxygen is?
5. *Turn it round.* Suppose that you do not know the step. Find it from each of the three temperatures: try values between 2000 K and 2500 K until the formula gives the measured rest.
6. *How sure are you?* The authors estimate a probable error of about 0.07 %, which is 0.0025 $R$. Move each rest up and down by this, and find the step again. Which temperature is the best one for this job?

:::

Finish your own work first. @fig:prt-oxygen has the points and the line.

::: example ex:prt-oxygen-back (The step from the heat at 90 °C)
The two values are $7.113/1.98714 = 3.5795$ and $7.114/1.98714 = 3.5800$. The mean less $\tfrac72$ is 0.0798. We look for $x$ with
$$ \frac{x^2\,\mathrm{e}^{x}}{(\mathrm{e}^{x}+1)^2} = \qty{0.0798}{}. $$
For $x = 6$ the left side is 0.0888, and for $x = 6.3$ it is 0.0726. So $x$ lies between them, and a few more tries give 6.16. Then
$$ \frac{\varepsilon}{k} = \qty{6.16}{}\times\qty{363.15}{K} = \qty{2237}{K}. $$

*Look back.* The spectrum says 2239 K. So near a result is luck, for the error of the heat by itself moves it by 17 K to each side.
:::

| Temperature in K | 243.15 | 313.19 | 363.15 |
| ------------------------------------------- | ------------: | ------------: | ------------: |
| Rest in $R$, mean of both equations | 0.0088 | 0.0423 | 0.0798 |
| Step from it, two states, in K | 2228 | 2216 | 2237 |
| Step from it, ladder, in K | 2228 | 2217 | 2242 |
| With the rest moved by 0.0025 $R$, in K | 2150 to 2331 | 2190 to 2242 | 2220 to 2254 |

**The step.** All three temperatures give the step of the spectrum within their errors. The steps for two states and for a ladder are nearly equal, so you need not know which is right.

**Two states or a ladder?** The points cannot say it. At 363 K the two formulas differ by 0.0007 $R$, and the error is more than three times as large. This is the first pile of your paper lab: in the cold nobody can see the third step. To tell them apart you must go to a much higher temperature. There the ladder goes on to a full $R$, and the hump of two states never gets above 0.44.

**The last line of the table.** The value from spectra at 90 °C is 7.1209, and this is 3.5835 $R$. Our ladder gives 3.5802. So the people who computed it had more in their sum than equal steps for the shaking and $\tfrac72R$ for the rest. We did not look up what they added. The mean of the two equations lies 0.10 % below their value and 0.01 % below ours. That is no reason to be proud. The better calculation is theirs, and a part of our close agreement is luck.

**The best temperature.** The warmest one. In the cold the rest is small, and the same error is a large part of it. The heat at −30 °C can be measured as well as the others, and still it fixes the step five times less well.

**Whose error?** Look where an error comes from before you use it. The authors have two estimates. One is 0.06 %, from all that could be wrong in the apparatus. The other is 0.07 %, and it comes from the comparison with the spectra. For our question only the first one counts. If you take the size of the error *from* the agreement, you cannot prove the agreement with it. The two are nearly the same here, so nothing changes.

**Is this a test?** For the *foot of the hump*, yes. The factor went in, the step came from light, the heat came from a heater, and nothing was fitted. For the $\tfrac72R$ it is only half a test. We took it as given. But if it were wrong by one part in a hundred, the three rests would give three different steps.

## Six numbers are not six points {#sec:prt-lab-six}

The table has six measured values. It is tempting to draw six points. But the two lines come from the *same* measurement, treated with two equations for the gas. Their difference says how sure the treatment is. It does not say how sure the heater was. So there are three points here, and each has the error that the authors estimate. If somebody shows you a small spread, ask what was repeated.
