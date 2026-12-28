---
title: Two Predictions
---

This is the last page of the volume with work on it, and it is the milestone. You get three tables and two questions. *How much floor has a white powder into which nobody can look? And how much salt does it take until a cloudy water clears?* Both answers are a number, and you have to defend them.

**Nobody has tried this page yet.** We have done the sums, and a second program has done them again. Ten readers will do it with a clock before the volume is called complete. Until then our guess of an hour and a half is a guess.

## The rules {#sec:fom-milestone-rules}

Take a pencil, a ruler, squared paper and a pocket calculator. You may use every page of the volume except two: the example with the silica (@ex:bet-silica) and the second half of this page. If you have done Chapter 6, you have seen the first half of this work with your own eyes. That is no harm. Do it now without looking. The second half is new.

The grains are only in our tables. Nobody handles a latex for this page, and nobody cools anything to 77 K.

::: figure fig:fom-two-questions {fig=p8-12-two-questions width=1}
What you are asked. Left, a powder in cold nitrogen, and a floor that nobody sees. Right, plastic balls in salt water. They walk in an electric field, and from their speed you foretell the salt at which they clump.
:::

## What you may use {#sec:fom-milestone-given}

**The powder.** A silica, nitrogen at 77 K [@pygaps2026]. $x$ is the pressure divided by the vapour pressure, and $n$ is in mmol for each gram. One nitrogen covers 0.162 nm². Silica weighs 2.2 g/cm³.

| $x$ | $n$ | $x$ | $n$ | $x$ | $n$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.0005 | 0.372 | 0.1755 | 2.197 | 0.5740 | 4.210 |
| 0.0114 | 0.821 | 0.1982 | 2.325 | 0.6216 | 4.516 |
| 0.0290 | 1.078 | 0.2388 | 2.539 | 0.6689 | 4.875 |
| 0.0484 | 1.285 | 0.2871 | 2.778 | 0.7165 | 5.312 |
| 0.0686 | 1.466 | 0.3364 | 3.013 | 0.7630 | 5.851 |
| 0.0892 | 1.631 | 0.3829 | 3.230 | 0.8087 | 6.576 |
| 0.1103 | 1.784 | 0.4305 | 3.453 | 0.8590 | 7.821 |
| 0.1314 | 1.927 | 0.4786 | 3.689 | 0.9092 | 10.36 |
| 0.1534 | 2.063 | 0.5265 | 3.937 | 0.9440 | 15.61 |

**The balls.** Two kinds of latex in table salt at 25 °C [@galli2020data]. One kind has amidine groups and a plus charge, the other sulfate groups and a minus charge. $c$ is the salt in mol/L, and $\mu$ is the mobility, the speed divided by the field, in $10^{-8}\ \mathrm{m^2/(V\,s)}$.

| $c$ | $\mu$, amidine | $\mu$, sulfate | $c$ | $\mu$, amidine | $\mu$, sulfate |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.002 | none | −6.10 | 0.25 | 2.09 | −4.09 |
| 0.008 | 3.65 | −7.20 | 0.35 | 1.44 | −3.04 |
| 0.02 | 4.03 | −8.06 | 0.45 | none | −2.89 |
| 0.05 | 3.25 | −5.60 | 0.5 | 1.42 | −2.53 |
| 0.1 | 2.68 | −4.86 | 1 | 1.07 | −1.62 |
| 0.15 | 2.54 | −4.54 | 1.5 | 0.47 | −1.39 |

Water has $\varepsilon_\mathrm{r} = 78.4$ and $\eta = \qty{0.89}{mPa.s}$, and $\varepsilon_0 = 8.854\times10^{-12}$ F/m. For latex in water take $A_\mathrm{H} = \qty{9.0e-21}{J}$. The cloud has the thickness $\lambda_\mathrm{D} = 0.304\ \mathrm{nm}/\sqrt{c}$ with $c$ in mol/L.

## The way {#sec:fom-milestone-way}

::: lab lab:fom-two-predictions (Two predictions) {kind=data data=P8/nitrogen-on-silica materials=none}

*First the powder.*

1. **Choose.** Draw $n$ against $x$. Which points will you use for a BET line? Write down the window *and the reason*, before you compute an area (@sec:bet-move-the-ends).
2. **The line.** Compute $x/[n(1-x)]$ for your points, draw it, and read the slope and the cut.
3. **The area.** How many mmol lie in one full layer, and how many square metres are in a gram?
4. **Doubt it.** Choose a second window that you could defend as well. How far does the area move?
5. **See it.** If the powder were made of equal balls without holes, how wide would they be?

*Now the balls.*

6. **From speed to potential.** Compute the zeta potential for each salt from 0.05 mol/L upwards, for both kinds, with @eq:dlv-walk. Is the cloud thin beside a ball there?
7. **From potential to salt.** At the corner the cloud has the thickness of @eq:dlv-corner. Take your zeta potential for $\varphi_*$. For each potential compute this thickness, and from it the salt that would be needed to melt the hill. *Be careful with the letter in the formula: it is the number 2.718 and no charge.* All factors but one are the same for each point, so compute them only once.
8. **Where they cross.** Draw the salt that is *needed* and the salt that is *there* into one picture, for both kinds. Below the crossing the glass has less salt than it needs, and the balls stay apart. Read both crossings. These are your two predictions. Write each one down with a range.
9. **The test.** Only now go on to the second half of the page and compare.
10. **The last question.** Which of your two results would you defend with more courage, the area or the salt? Write three sentences.

:::

*Stop here. The rest of the page has the answers.*

## Open the envelope {#sec:fom-envelope}

| Step | Our result |
| :-- | :-------------------------------------------------- |
| 1 | nine points, $x$ from 0.0686 to 0.2871. In the window $n(1-x)$ still grows, as the rules ask (@sec:bet-the-sentence), and it does so up to $x = 0.34$ |
| 2 | slope 0.429 and cut 0.0217 g/mmol, so $n_\mathrm{m} = 2.22$ mmol/g and $C = 20.8$ |
| 3 | 217 m²/g |
| 4 | 216 m²/g for $x$ from 0.05 to 0.20, and 209 for 0.02 to 0.25 |
| 5 | 12.6 nm, from $6/(\rho A_\mathrm{s})$ |
| 6 | see the next table. At 0.05 mol/L the cloud is 1.4 nm thick, and a ball of latex is many times wider |
| 7 | $\lambda_\mathrm{c} = \qty{0.27}{nm}$ for 41.6 mV. In short, $c_\text{needed} = (\zeta/39.2\ \mathrm{mV})^4$ mol/L |
| 8 | amidine 0.24 mol/L, sulfate 0.50 mol/L |

| Salt there, mol/L | Amidine, mV | Needed, mol/L | Sulfate, mV | Needed, mol/L |
| ---: | ---: | ---: | ---: | ---: |
| 0.05 | 41.6 | 1.27 | 71.8 | 11.3 |
| 0.10 | 34.3 | 0.59 | 62.3 | 6.4 |
| 0.15 | 32.6 | 0.48 | 58.2 | 4.9 |
| 0.25 | 26.8 | 0.22 | 52.4 | 3.2 |
| 0.35 | 18.4 | 0.05 | 39.0 | 0.98 |
| 0.45 | none | none | 37.1 | 0.80 |
| 0.50 | 18.2 | 0.05 | 32.4 | 0.47 |

Table: The size of the zeta potential, and the salt that it would need. The sulfate balls have a minus sign, but the potential stands in the square, so the sign drops out.

::: figure fig:fom-two-crossings {fig=p8-12-two-crossings width=1}
Needed salt against the salt in the glass, both in steps of ten. The straight line is "needed is equal to there". Each kind of ball crosses it once. The bars below show where the clumping was measured to become fast.
:::

*Two things in the picture deserve a second look.* The needed salt goes with the *fourth* power of the potential, so an error of 5 percent in $\zeta$ is one of 20 percent in the salt. And the curves cross the line steeply. So the crossing is much safer than each single point: a potential that is wrong by 5 percent moves it by 5 to 7 percent.

**The test.** The same people measured how fast the balls clump [@galli2020; @galli2020data]. $W$ is the stability ratio, and at $W = 1$ each meeting ends in a lump (@def:dlv-stability-ratio).

| Amidine: salt, mol/L | $W$ | Sulfate: salt, mol/L | $W$ |
| ---: | ---: | ---: | ---: |
| 0.12 | 35 | 0.25 | 53 |
| 0.15 | 7.3 | 0.30 | 14 |
| 0.18 | 2.5 | 0.35 | 1.9 |
| 0.20 | 1.6 | 0.40 | 1.4 |
| 0.35 | 0.9 | 0.50 | 1.04 |

A straight line through the falling points, as in @lab:dlv-latex, meets $W = 1$ at 0.21 mol/L for the amidine balls and at 0.39 for the sulfate balls. We foretold 0.24 and 0.50. *One is too high by a sixth, and the other by more than a quarter.* The authors use the same formula and draw a smooth curve between the points, and they print 0.23 and 0.46 as computed, against 0.20 and 0.40 as measured [@galli2020].

Is this good? Think of what went in: a speed, a formula, and one number for the pull, which comes from theory and was the same for both. Nobody told the sum how fast the balls clump. It says that the second kind needs about twice the salt of the first, and it does. But it does not say 0.39.

You can ask where the rest comes from. If you do not take $\zeta$ itself but the smaller potential of @eq:dlv-seen, the crossings come down to 0.23 and 0.49. That is the right direction and too little.

*And now a bad surprise.* Put two latex balls under an instrument that feels the pull, and you find only 2 to 3 times $10^{-21}$ J in place of $9.0\times10^{-21}$, perhaps because the balls are rough [@galli2020]. $A_\mathrm{H}$ stands in the needed salt with its square. With $2.5\times10^{-21}$ J our crossings would lie at about 0.5 and 1.0 mol/L, more than twice too high. *So a part of our good result may be two errors that cancel.* An honest report says this, too.

## The last question {#sec:fom-last-question}

There is no single right answer. Here are two good ones.

*"I defend the area."* My second window moved it by less than four percent, and my line has nine points. Anybody who takes the same window and the same 0.162 nm² gets my number again. I do not say that the powder *has* 217 m². I say that its BET area is 217 m²/g for this window, and this sentence will still be true in ten years.

*"I defend the salt."* The area was never tested. It hangs on one number that people agreed on, and for one solid the results of 61 laboratories, all from the same file, lay between 1757 and 9341 m²/g (@sec:bet-one-case). Nobody can say who is right, because there is no second way to look. The salt was foretold from a speed and tested with a clock. It was wrong by a quarter, *and I know that it was wrong by a quarter.*

A weak answer gives only the size of the error. A strong one says what the number *means*, and how somebody could show that it is false.

## Twenty points {#sec:fom-milestone-points}

| Part | Points |
| :---------------------------------------- | ---: |
| A window, with a reason that was written before the area | 3 |
| The line with its slope and its cut | 2 |
| The area with its unit | 2 |
| A second window and how far the area moves | 2 |
| The width of the balls | 1 |
| The potentials | 2 |
| The needed salt | 2 |
| Both crossings, each with a range | 3 |
| The comparison with the measured salt | 1 |
| The last question: 1 for a side, 1 for a reason that names a test | 2 |
| Together | 20 |

If your area lies between 205 and 220, take the full points for it. A crossing counts when it lies between 0.21 and 0.27 for the first kind, and between 0.45 and 0.55 for the second.

- *20 points.* You can take a curve of somebody else and turn it into a number that you stand for. That is what this volume wanted.
- *About 15.* Look where the points are missing. If they are in the first half, read @sec:bet-make-it-straight and @sec:bet-the-sentence again. If they are in the second half, read @sec:dlv-where-it-ends and do @lab:dlv-latex.
- *10 or fewer.* You had both ideas in front of you for the first time, or it was late in the evening. Do Chapter 6 and Sections 2 to 4 of Chapter 11 once more with a pencil, and come back in a week. The tables will wait.
