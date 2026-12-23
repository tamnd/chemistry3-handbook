---
title: The buffer that breathes
---

Every day your food leaves about 1 mmol of acid in you for each kilogram of your body, so 70 to 100 mmol in a grown person [@tucker2025]. Blood holds \qty{24}{mmol/L} of hydrogencarbonate. In five litres, roughly the blood of one person, that makes 120 mmol. Count with the rule of the third section. On the second day the base partner is gone, and the pH breaks (@fig:buf-two-days). It never does. Where is the mistake?

::: figure fig:buf-two-days {fig=p2-09-two-days width=1}
The hydrogencarbonate of five litres of blood in mmol, if the blood stood in a closed flask. The dashed part is what the acid of the day took.
:::

The mistake is the word *flask*. A flask keeps what is in it. Blood does not.

## A buffer with two doors {#sec:buf-two-doors}

The pair in the blood is carbon dioxide and hydrogencarbonate. A proton that comes in meets the base:

$$ \ce{HCO3- + H3O+ <=> CO2 + 2 H2O} $$ {#eq:buf-blood}

You know the product. It is the gas in your breath. @fig:buf-blood-open shows what a body can do with it, and no beaker can.

::: figure fig:buf-blood-open {fig=p2-09-blood-open width=1}
The buffer of the blood with its two doors. The lungs let the acid partner out. The kidneys bring the base partner back.
:::

The first door is the lungs. They work within minutes. The fire of your food makes about \qty{15000}{mmol} of $\ce{CO2}$ in a day [@tucker2025], and all of it goes out through this door. The few millimoles that come from a buffered acid are nothing to it.

The second door is the kidneys. For each proton that was caught, one $\ce{HCO3-}$ is gone, and no breath brings it back. The kidneys make new ones and send the acid out in another form. They need days for a large change. So the lungs hold the $\ce{CO2}$ steady, the kidneys hold the $\ce{HCO3-}$ steady, and the ratio of the two sets the pH.

::: pitfall pit:buf-breath
"We breathe out the acid." Not the proton. It stays in the body, in a molecule of water. What leaves is $\ce{CO2}$, and with it leaves the chance that the reaction goes back.
:::

## The pH of the blood in one line {#sec:buf-blood-ph}

The ratio needs the concentration of the dissolved $\ce{CO2}$. Doctors do not measure it directly. They give the pressure of the $\ce{CO2}$ gas that is in balance with the blood. Twice the pressure means twice as much gas in the liquid, and at the temperature of the body each kilopascal keeps \qty{0.230}{mmol/L} dissolved. @fig:buf-pressure-to-gas has the line for three people whom you will meet in the example. The $\mathrm{p}K_\mathrm{a}$ is 6.105 there [@rocktaeschel2003]. In Chapter 8 it was 6.37, for cool and pure water. Blood is warm and salty, and you met both reasons in @sec:buf-three-conditions.

::: figure fig:buf-pressure-to-gas {fig=p2-09-pressure-to-gas width=0.95}
From the pressure of $\ce{CO2}$ that the doctor reports to the dissolved $\ce{CO2}$ that the ratio needs, at the temperature of the body.
:::

::: example ex:buf-blood (Lungs that work less, and lungs that work more)
A person at rest has \qty{24}{mmol/L} of $\ce{HCO3-}$ and a $\ce{CO2}$ pressure of \qty{5.33}{kPa}, which doctors call 40 mmHg.

*At rest.* The dissolved $\ce{CO2}$ is $0.230 \times 5.33 = \qty{1.23}{mmol/L}$. So
$$ \mathrm{pH} = \qty{6.105}{} + \log_{10}\frac{24}{\qty{1.23}{}} = \qty{6.105}{} + \qty{1.290}{} = \qty{7.40}{}. $$

*A sick lung lets the pressure climb to* \qty{8.00}{kPa}. Now there are \qty{1.84}{mmol/L}, and the pH is $6.105 + \log_{10}(24/1.84) = 7.22$.

*High on Mount Everest, at 8400 m,* the air is thin, and climbers breathe much more air than at home. Doctors took blood there, and the mean pressure of $\ce{CO2}$ was only \qty{1.77}{kPa} [@grocott2009]. That is \qty{0.41}{mmol/L}. If the hydrogencarbonate were still 24, the pH would be $6.105 + \log_{10}(24/0.41) = 7.87$.
:::

Healthy blood stays between 7.35 and 7.45 [@tucker2025]. So 7.87 is far outside, and still these climbers walked. The sum has an "if" in it. Such a climb takes weeks, and in weeks the kidneys can let much hydrogencarbonate go. How far must it fall for a pH of 7.40? The ratio must be 19.5 again, so it is $19.5 \times 0.41 = \qty{8.0}{mmol/L}$, a third of the usual value. (The doctors measured the pH too. We have read only the summary of their paper, and it does not give the number.) @fig:buf-blood-ratios sets the four cases side by side.

::: figure fig:buf-blood-ratios {fig=p2-09-blood-ratios width=1}
The two partners in the blood, on one scale. The amounts are far apart in the first and the last row, but the ratio is the same, and so is the pH. The third row is the sum with the "if".
:::

@fig:buf-blood-map puts all this on one map. The lungs move you from one curve to another. The kidneys move you along a curve.

::: figure fig:buf-blood-map {fig=p2-09-blood-map width=1}
A map of the blood. On each curve the pressure of $\ce{CO2}$ is the same. The coloured dot is a person at rest. Black dots: six rowers in a race of 2000 m, measured at rest, after 2, 4 and 6 minutes, and twice in the rest after it [@nielsen2022]. Salt water ran into a vein during the race, as the trial compared it with another liquid. The arrows are the sum for Everest: first the lungs, then the kidneys.
:::

Now find the rowers of the first page. In six minutes the lactate in their blood rose by \qty{17.4}{mmol/L}, and the hydrogencarbonate fell by \qty{14.0}{mmol/L}. The other protons went to other buffers, such as the proteins of the blood. The kidneys are far too slow for a race. But look at the black dots again. They do not climb to higher pressures of $\ce{CO2}$, although 14 mmol of it were made in each litre. They even go a little down. The rowers breathed it all out.

## Why the open door is worth so much {#sec:buf-open}

What would a closed bottle of the same liquid have done? The \qty{14.0}{mmol/L} would have stayed in as $\ce{CO2}$. The base falls from 25.2 to 11.2, the acid partner grows from 1.2 to 15.2, and the pH is $6.105 + \log_{10}(11.2/15.2) = 5.97$. The rowers had 7.17. @fig:buf-blood-closed-open shows the same for a person at rest.

::: figure fig:buf-blood-closed-open {fig=p2-09-blood-closed-open width=1 interactive=blood-two-doors}
Strong acid goes into a liquid with \qty{24}{mmol/L} of $\ce{HCO3-}$ and \qty{1.23}{mmol/L} of $\ce{CO2}$, computed. Dashed: a bottle with a lid. Solid: the $\ce{CO2}$ leaves until its concentration is the old one. Proteins and other buffers are left out.
:::

By the rule of @sec:buf-capacity-number this is a bad buffer. Its pH stands 1.3 steps from the $\mathrm{p}K_\mathrm{a}$, far down the side of the hill, with twenty parts of base for one of acid. Why does it work so well?

::: derivation der:buf-open (The capacity of an open buffer)
Write $s$ for the concentration of the dissolved $\ce{CO2}$. The lungs keep it fixed.

1. *The acid constant* gives $[\ce{HCO3-}] = K_\mathrm{a}s/h$. Only $h$ can change on the right side.
2. *The charges.* If strong base goes in, its sodium ions need partners, and near pH 7.4 these are $\ce{HCO3-}$. The $\ce{OH-}$ and $\ce{H3O+}$ are fewer than one in ten thousand of them, so we leave them out. The other ions stay as they are. So $c_\mathrm{b} = K_\mathrm{a}s/h$ plus a constant.
3. *Differentiate,* with $\mathrm{d}h/\mathrm{d}\,\mathrm{pH} = -h\ln 10$ as before:
$$ \beta = -\frac{K_\mathrm{a}s}{h^2}\times(-h\ln 10) = \ln 10\,\frac{K_\mathrm{a}s}{h} = \ln 10\,[\ce{HCO3-}]. $$ {#eq:buf-open}
4. *Compare with the closed bottle.* There @eq:buf-capacity gives $\ln 10\,[\ce{HCO3-}]\,s/([\ce{HCO3-}] + s)$. So the open buffer is better by the factor $([\ce{HCO3-}] + s)/s$.
:::

::: lean der:buf-open
**A computer checked this.** Lean checked the slope of step 3 at every pH, and the factor $([\ce{HCO3-}] + s)/s$ of step 4. It took as given that the lungs keep $s$ fixed and that $\ce{OH-}$ and $\ce{H3O+}$ do not count. How well a body holds $s$ is a question for doctors, and not for Lean.
:::

With our numbers the open buffer has $\beta = 2.303 \times 24 = \qty{55}{mmol/L}$, and the closed one has \qty{2.7}{mmol/L}. The factor is $25.23/1.23 = 20.5$. There is no hill any more. The weak side of the closed buffer was the scarce acid partner, which grew by a large factor with each small portion of acid. The open door takes that weakness away (@fig:buf-lid-and-door), and what counts is the store of base.

::: figure fig:buf-lid-and-door {fig=p2-09-lid-and-door width=1}
The two partners before and after \qty{10}{mmol/L} of strong acid, in mmol/L, computed. The base falls by the same amount in both. Through the open door the new $\ce{CO2}$ leaves.
:::

Test it with the figure. Ten millimoles of acid should lower the pH by about $10/55 = 0.18$. The curve falls by 0.23, a little more, because the store gets smaller on the way.

::: simulation sim:buf-blood (The same acid behind a lid and in the open) {sim=blood}
The program computes the two curves. You give it the hydrogencarbonate in mmol/L, the pressure of $\ce{CO2}$ in kPa and the strong acid in mmol/L, and it gives the pH and the capacity of both liquids before and after. Without any change it takes the person at rest and \qty{10}{mmol/L} of acid.

- Let it take the store of a climber, with `-base 8 -pressure 1.77`. The pH at the start is 7.40 again. Guess first: how far does the same acid bring the open blood now, and why does the door not help?
- Give it the numbers of the rowers, `-base 25.2 -acid 14.0`. The open blood of the program ends lower than their 7.17, because it keeps the pressure exactly. What must the rowers have done with the pressure? Find the one that gives 7.17.
- What the program leaves out is large in a real body: the proteins, the red cells and the kidneys. Which of them would make the curve flatter within a minute?
:::

::: check chk:blood
1. The $\ce{CO2}$ pressure in somebody's blood doubles, and the hydrogencarbonate stays the same. By how much does the pH fall? You need no constant.
2. Through an illness the hydrogencarbonate of a person falls to \qty{12}{mmol/L}. Which pressure of $\ce{CO2}$ would keep the pH at 7.40? What do you expect of the breathing?
3. A tube with blood for a pH test is closed at once and has no air above the liquid. Which way would the pH go in an open cup, and why?
4. Why can the lungs not keep somebody well for a month if the kidneys stop?
:::

So a buffer never refuses to change. It changes little, for as long as its partners last. In a glass that is a matter of drops, and in you it lasts as long as you breathe and your kidneys work.
