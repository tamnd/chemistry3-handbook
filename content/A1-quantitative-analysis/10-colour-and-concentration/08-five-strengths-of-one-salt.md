---
title: Five Strengths of One Salt
---

## A salt for testing instruments {#sec:bee-five-strengths}

How do you find out whether an instrument tells the truth about a light? You put something into it whose absorbance is known. In the 1970s the National Bureau of Standards of the United States sold a salt for this, potassium dichromate, $\ce{K2Cr2O7}$. Before they could sell it, somebody had to measure it as well as it could be done, with an instrument that the bureau had built itself. The result stands in a report of 1977 [@nbs26054], and it has a surprise in it.

The report gives the absorbance in a cell of 1 cm divided by the concentration in g/kg. We call this number $a$. If the law of Beer and Lambert holds, $a$ is the same for each concentration. It is the slope of the line, and a slope has nothing to do with how far you walk on it. One question leads you: *does the line bend, and if so, who bends it, the instrument or the salt?*

You need a pencil and a calculator. Compounds of chromium(VI) are poisonous, and they can cause cancer. So nobody handles this salt for this lab. You work with the numbers only.

::: lab lab:bee-five-strengths (Five strengths of one salt) {kind=data data=nbs-dichromate}

Each number is the mean of six solutions. The unit is kg/(g cm). The solvent is water with a little perchloric acid.

| Salt (mg/kg) | 235 nm | 257 nm | 313 nm | 322 nm | 345 nm | 350 nm |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 20.180 | 12.263 | 14.263 | 4.803 | 5.854 | 10.608 | 10.674 |
| 40.363 | 12.302 | 14.317 | 4.814 | 5.852 | 10.600 | 10.681 |
| 60.417 | 12.346 | 14.371 | 4.815 | 5.843 | 10.596 | 10.688 |
| 80.668 | 12.394 | 14.448 | 4.822 | 5.839 | 10.602 | 10.704 |
| 100.713 | 12.435 | 14.484 | 4.826 | 5.832 | 10.602 | 10.712 |

A single solution scatters by 0.002 to 0.013 in these units.

1. *Look.* By how many percent does $a$ change from the first row to the last, at each of the six wavelengths? Where does it rise, where does it fall, and where does it stand still?
2. *Is it luck?* Take 235 nm. How large is the scatter of a mean of six, at most? How many times larger is the change?
3. *Guess.* Stray light and a broad band make a reading too low, and more so in a dark sample. Which columns of the table can they explain? Which not?
4. *The two forms.* In water with a little acid two ions share the chromium:
$$ \ce{2 HCrO4^- <=> Cr2O7^2- + H2O} . $$
Which side wins when the solution gets stronger? The report computes the share of the chromium that sits in $\ce{Cr2O7^2-}$, from an equilibrium constant that others had measured: 0.90, 1.78, 2.62, 3.44 and 4.23 percent. Draw $a$ at 235 nm and at 257 nm against this share. What do you see?
5. *Go on along the line.* Read off where the line for 235 nm meets the share 0. What is this number? And what would the line give at 100 percent?
6. *A good wavelength.* You have to test how straight an instrument is, with this salt. Which of the six wavelengths do you take, and why?

:::

::: figure fig:bee-lab-dichromate {fig=a1-10-lab-five-strengths width=1}
Axes for step 4, with the change of $a$ in percent since the first row. The points for 345 nm are drawn for you. Data from [@nbs26054].
:::

## Compare {#sec:bee-strengths-compare}

**Look.** From 20 to 100 mg/kg the change is +1.40 percent at 235 nm, +1.55 at 257, +0.48 at 313, −0.38 at 322, −0.06 at 345 and +0.36 at 350 nm.

**Luck.** A mean of six scatters by $0.013/\sqrt6 = 0.005$ at most. The change is 0.172, more than thirty times as large. And it goes up in each step. This is no luck. But it is small! A calibration line drawn by hand would not show it.

**The guess.** Stray light and a broad band can only make $a$ smaller when the salt gets stronger. So they could explain 322 nm. They cannot explain a rise. One might say: "The instrument is wrong in one way at 235 nm and in another at 322 nm." But the same five solutions went into the same instrument. The simpler answer is that the solutions themselves are not the same substance at five strengths.

**The two forms.** In a strong solution two ions meet more easily, so more of the chromium is in $\ce{Cr2O7^2-}$. Drawn against the share, the points for 235 nm lie on a straight line, and none is further from it than 0.004. That is within the scatter. For 257 nm it is 0.013, more than the scatter allows. A change of 3 percent in the *shares* is enough, because the second ion takes more light than the first at some wavelengths, and less at others.

**Along the line.** At the share 0 the line for 235 nm gives 12.21. This is the salt when all of it is $\ce{HCrO4^-}$, a solution so thin that nobody could measure it. At 100 percent it gives about 17.5, for a solution that is all $\ce{Cr2O7^2-}$. But this is a walk from 4 percent to 100 percent along a line that you know for 3 percent of its length. If you change one point by 0.005, the end moves by about 0.1. So believe the first number, and write the second one with one digit less.

**A good wavelength.** Take 345 nm. There $a$ stays the same within about 0.1 percent, so a straight instrument must show a straight line, and the report recommends this test. It is close to a crossing point, as in @fig:bee-two-forms, where both ions take the same light for each atom of chromium.

But look at who is quiet here. Some light goes back and forth between the walls of the cell, and this makes the reading a little too high, more so for a pale sample. For this reason by itself $a$ would *fall* from the first row to the last, at each wavelength. At 345 nm it does not. The authors conclude that the second ion takes slightly more light there than the first, and that the two small effects cancel [@nbs26054, pp. 41-42]. So the true crossing point lies at a slightly shorter wavelength than 345 nm, and the other one slightly below 322 nm. *The instrument or the salt?* Here it is both, and a flat row does not prove that nothing happens.

**What stays open.** The shares are computed and not seen. The authors took the constant, 32.9 kg/mol, from an older paper. If you compute the shares yourself from it, you get 0.89 percent for the first row and 4.14 for the last one. The report does not say why its numbers are a little higher. (@exr:bee-dichromate-share does the sum.)

## Change one thing {#sec:bee-strengths-change}

Suppose that the instrument had 0.1 percent of stray light and that the salt did nothing. At 257 nm the five absorbances would be near 0.29, 0.58, 0.86, 1.15 and 1.44, all with the slope of the first row. What would the instrument read? Use @eq:bee-stray, and compute the change of $a$ from the first to the last in percent. Is it larger or smaller than the 1.55 percent of the table, and which sign has it? So how dark must an instrument be before anybody can see the chemistry in this salt?

Do the sum before you read on. The instrument reads 0.2874, 0.5745, 0.8590, 1.1449 and 1.4252. So $a$ *falls* by 0.64 percent, less than half of the 1.55 and with the other sign. A real rise of 1.55 percent would look like one of 0.86, and the chemistry would seem too weak. With 0.01 percent of stray light the fall is only 0.07 percent, and then you can trust what you see of the salt.
