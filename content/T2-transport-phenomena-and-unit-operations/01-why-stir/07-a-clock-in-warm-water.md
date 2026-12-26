---
title: A clock in warm water
---

Volume F1 took the diffusion of water, its viscosity and its temperature and made a length out of them (@lab:uni-hidden-length). Here you use the same measured numbers for another question. Can one measurement at 25 °C foretell the clock at every other temperature?

::: lab lab:stw-water-from-self (One measurement and a rule) {kind=data data=F1/water-diffusion}

**The numbers.** One group measured $D$ of water in water between 0 and 100 °C, with an error of 0.2 % [@dietrich2018]. The viscosity $\eta$ says how thick a liquid is, and Chapter 2 is about it. In this lab it is a number from a table.

| $t$ in °C | 0 | 10 | 20 | 25 | 30 | 40 | 50 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $T$ in K | 273.15 | 283.15 | 293.15 | 298.15 | 303.15 | 313.15 | 323.15 |
| $D$ in 10⁻⁹ m²/s | 1.130 | 1.536 | 2.022 | 2.296 | 2.590 | 3.240 | 3.968 |
| $\eta$ in mPa s | 1.792 | 1.306 | 1.002 | 0.890 | 0.797 | 0.653 | 0.547 |

**The rule.** A thick liquid holds a molecule back, and warmth pushes it on. So try the guess that $D\eta/T$ is the same at all temperatures.

1. Compute $D\eta/T$ for the seven columns. By how many percent does it fall from the first to the last? By which factor does $D$ grow in the same range?
2. Now act as if only $D$ at 25 °C had been measured. Foretell the other six with the rule: $D(T) = D(25\,\text{°C})\times\dfrac{0.890}{\eta}\times\dfrac{T}{298.15}$.
3. Compute the error of each forecast in percent. Where is the rule good, and where is it worst? Is the error larger than the error of the measurement?
4. Use the rule for something that was not measured here. For sugar take $5.2\times10^{-10}$ m²/s at 25 °C. What does it foretell for tap water of 10 °C and of 50 °C?
5. How long does sugar need for 1 cm at 10, 25 and 50 °C?
6. Write one sentence that says what the rule can do, and one that says what it cannot.

:::

## What the numbers say {#sec:stw-warm-answer}

Cover this part until you have your own table.

The products are 7.41, 7.08, 6.91, 6.85, 6.81, 6.75 and 6.71, in units of $10^{-15}$ m² Pa/K. So $D\eta/T$ falls by 9.5 % while $D$ grows 3.5 times. The forecasts from the one point at 25 °C miss by −7.5 % at 0 °C, −3.3 % at 10 °C, −0.8 % at 20 °C, +0.6 % at 30 °C, +1.5 % at 40 °C and +2.1 % at 50 °C. The measurement is good to 0.2 %. So the rule is *wrong* in the strict sense, and it is still good enough for each clock in this chapter.

For sugar the rule foretells 3.4 at 10 °C and 9.2 at 50 °C, in 10⁻¹⁰ m²/s. That makes 41 hours, 27 hours and 15 hours for 1 cm. Nobody measured the sugar in this lab. The rule was tested with water in water, and a larger molecule may follow it better or worse. Write such a sentence beside every number that comes from a rule and not from a measurement.

Volume P4 has the reason behind the rule: a ball that is dragged through a liquid (@eq:cro-stokes-einstein). There you will find why the size of the molecule stands in it, too.
