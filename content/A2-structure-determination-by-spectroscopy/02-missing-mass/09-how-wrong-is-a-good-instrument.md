---
title: How Wrong Is a Good Instrument?
---

## Eleven peaks with a name {#sec:mas-empa-peaks}

You need a calculator, and you touch no substance. The peaks come from two records of the collection of Empa: ethanal and propane, both gases measured pure on the same kind of instrument [@empaei2025]. For eleven of the peaks the formula is not in doubt, because the molecule has few atoms and nothing else fits. So they can test the instrument.

::: lab lab:mas-empa-gases (How wrong is a good instrument?) {kind=data data=empa-ei}

| Record | Ion | Computed, in u | Measured, in u |
| --- | --- | --- | --- |
| ethanal | $\ce{C2H2^+}$ | 26.01510 | 26.01599 |
| ethanal | $\ce{CHO^+}$ | 29.00219 | 29.00321 |
| ethanal | $\ce{C2H2O^+}$ | 42.01002 | 42.01073 |
| ethanal | $\ce{C2H3O^+}$ | 43.01784 | 43.01845 |
| ethanal | $\ce{C2H4O^+}$ | 44.02567 | 44.02619 |
| propane | $\ce{C2H3^+}$ | 27.02293 | 27.02240 |
| propane | $\ce{C2H5^+}$ | 29.03858 | 29.03818 |
| propane | $\ce{C3H3^+}$ | 39.02293 | 39.02236 |
| propane | $\ce{C3H5^+}$ | 41.03858 | 41.03797 |
| propane | $\ce{C3H7^+}$ | 43.05423 | 43.05362 |
| propane | $\ce{C3H8^+}$ | 44.06205 | 44.06131 |

1. *Compute.* Choose one ion of the list and add up its mass yourself, with the table of isotopes in @sec:mas-not-a-count and one electron less. Do you get the third column?
2. *Compute.* Use @eq:mas-ppm for the five peaks of ethanal, and then for as many of propane as you like. Keep the sign.
3. *Draw.* Plot $\Delta$ against the mass, with one sign for ethanal and another one for propane.
4. *Look.* Is this scatter, like darts around the middle of a board? Or does the drawing have a system?
5. *Decide.* You get a new peak from this instrument near 28 u, from the record of ethanal. How wide do you open the net? Write the number down before you read on.
6. *Use it.* The record of ethanal has a peak at 28.00645 with 4 percent. The candidates are $\ce{CO^+}$ (27.99437), $\ce{N2^+}$ (28.00560), $\ce{CH2N^+}$ (28.01818) and $\ce{C2H4^+}$ (28.03075). Who stays on the list?

:::

## Compare {#sec:mas-empa-compare}

**The errors.** For ethanal you get +34, +35, +17, +14 and +12 ppm. For propane they are −20, −14, −15, −15, −14 and −17 ppm.

::: figure fig:mas-empa-errors {fig=a2-02-lab-empa-errors width=1}
The error of eleven peaks with a known formula. Every ring is a peak of ethanal, and every square is a peak of propane. Measured: Empa, records ACETALDEHYDE and PROPANE of MassBank, CC BY; the errors are ours.
:::

**This is no scatter.** All errors of ethanal are positive and all those of propane are negative. If they were pure chance, like a coin that is thrown eleven times, this would hardly happen. In ethanal the error also grows towards the small masses. The two gases were measured in different runs, and in each run the mass scale was a little off in its own way. So the peaks of one record are wrong *together*. F3 calls this a systematic error, and it is good news: what is wrong together can be corrected together.

**The net.** The brochure of an instrument gives one number. You have a better one. In the record of ethanal, near 28 u, the peaks lie about 32 to 35 ppm too high. A careful person takes a net of 40 ppm to each side, and that covers everything you have seen. A clever person moves the net first: subtract 33 ppm from the measured mass, and then 10 ppm to each side are enough. Both are right if they write down what they did.

**The peak at 28.** The errors of the four candidates are:

| Ion | $\Delta$, in ppm | In a net of 40 ppm? |
| --- | --- | --- |
| $\ce{CO^+}$ | +432 | no |
| $\ce{N2^+}$ | +30 | yes |
| $\ce{CH2N^+}$ | −419 | no |
| $\ce{C2H4^+}$ | −867 | no |

Remember the good idea from @sec:mas-ethanal: ethanal loses $\ce{CH4}$ and leaves $\ce{CO^+}$ with 28 u. The clue excludes it. The only one left is nitrogen, and +30 ppm is just the error that this record has near 28 u. But ethanal has no nitrogen atom! So this peak does not come from ethanal at all.

**Where does the nitrogen come from?** Air is the first thought, and @lab:mas-instrument told you why. But test the thought before you like it. Air has one molecule of oxygen for four of nitrogen, so at 31.99 there should be a peak with about 1 percent. The list shows peaks down to a tenth of a percent, and it has nothing at 32. So plain air does not fit well. Did the oxygen react on a hot part, or did the people who made the list take it out, or did the nitrogen come with the gas from the bottle? The record does not say, and we have not asked. The file stays open at this place.

**What else is open.** The list of ethanal has small peaks at 28.96, 42.96 and 41.95, just to the left of the strong ones, and no formula of C, H, N and O fits them. We do not know what they are. A shadow that a strong peak throws in the detector is one idea. Every real spectrum has some lines that nobody has explained. An honest report names them.

## Change one thing {#sec:mas-empa-change}

Correct the record of propane. Its errors lie near −16 ppm, so add 16 ppm to each measured mass and compute the errors again. How wide a net would you take now? Then ask the uncomfortable question. You used the same peaks to find the correction and to test it. Which peak could you leave out of the first step, to have an honest witness for the second?
