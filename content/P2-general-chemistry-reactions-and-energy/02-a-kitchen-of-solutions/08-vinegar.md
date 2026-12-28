---
title: How much acid is in the vinegar?
---

**For a school or university laboratory only.** Sodium hydroxide destroys skin and eyes. This page tells you what the experiment shows, how it works, and how to treat its numbers. The working instructions and the safety plan come from your laboratory. The readings below are simulated: a program made them, and nobody measured them.

::: lab lab:sol-vinegar (Five titres of vinegar) {kind=supervised data=vinegar-titration}

**What it shows.** A colour that comes with one drop can test the label of a bottle to better than one percent.

**The idea.** 10.00 mL of vinegar go into a volumetric flask and are made up to 100.0 mL. For each titration a pipette takes 25.00 mL of this into a conical flask, with a few drops of phenolphthalein. Sodium hydroxide with 0.100 mol/L comes from the burette, until one drop leaves a pale pink that stays for half a minute. @fig:sol-dilute-first follows the acid through the glasses.

::: figure fig:sol-dilute-first {fig=p2-02-dilute-first width=1}
The acid on its way. The flask makes the vinegar ten times thinner, and one filling is enough for three titres. The colours are drawn darker than those of vinegar.
:::

::: safety {ghs=GHS05,GHS08}

- **Hazard:** sodium hydroxide, solid or in water. It is worst for the eyes. The pictogram, corrosion, is that of the solid and of concentrated solutions.
- **Hazard:** phenolphthalein. Most companies that report it in the EU label the pure substance H350 (may cause cancer), H341 (suspected of causing genetic defects) and H361 (suspected of damaging fertility or the unborn child) [@pubchem2026]. Its pictogram is health hazard (GHS08). You use a few drops of a thin solution. Keep it off your skin, and do not taste it. The solution contains alcohol, which burns, so keep the bottle away from flames.
- **Wear:** safety glasses or goggles the whole time, and the gloves that your laboratory names. Fill the burette below the height of your eyes, through a funnel.
- **Use a pipette filler.** Nobody sucks at a pipette.
- **In an eye:** rinse at once with much running water. Contact lenses come out if this is easy, and the water goes on. Somebody calls the poison centre or the emergency number while you rinse. Do not stop until they tell you to. If nobody can call, rinse for at least 15 to 20 minutes first [@poisoncontrol2026]. Then a doctor looks at the eye [@pubchem2026]. **On the skin:** take off wet clothes and rinse for at least 15 minutes [@pubchem2026].
- **Throw away:** the laboratory collects the waste. Nothing with phenolphthalein goes down the sink.

:::

**The simulated readings.** Each titration has two readings of the burette. @fig:sol-burette-reading has three of them for practice.

::: figure fig:sol-burette-reading {fig=p2-02-burette-reading width=1}
Read each scale at the lowest point of the curve, to half of the smallest division. The numbers grow downward. The first two are the start and the end of titration 4.
:::

| Titration | Start, mL | End, mL | Note in the book |
| --- | --- | --- | --- |
| Trial | 0.00 | 21.6 | fast, strongly pink |
| 1 | 0.10 | 21.00 | |
| 2 | 21.00 | 41.85 | |
| 3 | 0.05 | 20.90 | |
| 4 | see (a) | see (b) | |
| 5 | 21.20 | 42.15 | first pink went away, one more drop |

**Your work.**

1. Read (a), (b) and (c). For what is the trial good, and why is it not in the mean?
2. Compute the five titres, their mean and its standard error.
3. Compute the concentration of the diluted vinegar, then of the vinegar in the bottle, then the grams of ethanoic acid in 100 mL.
4. Give each error of the table below as a percentage. Which one is the largest? Then add them.
5. The label says 5 g in 100 mL. Is it right?
6. A classmate leaves out titration 5 because it lies far from the others. May he?

| Tool | Burette | Pipette | Vinegar | Flask | Sodium hydroxide |
| --- | --- | --- | --- | --- | --- |
| Amount | 20.87 mL | 25.00 mL | 10.00 mL | 100.0 mL | 0.1000 mol/L |
| Error | 0.05 mL | 0.06 mL | 0.02 mL | 0.1 mL | 0.0005 mol/L |

We chose these errors. Your glassware has its own numbers on it.

:::

## Compare

- **Readings.** (a) is 0.40 mL, (b) is 21.20 mL and (c) is 41.95 mL. The trial tells you where to slow down. It ran past the end by an unknown amount.
- **Titres.** 20.90, 20.85, 20.85, 20.80 and 20.95 mL. The mean is 20.87 mL, and its standard error is 0.03 mL.
- **Concentration.** The diluted vinegar has \qty{0.0835}{mol/L}, and the bottle has \qty{0.835}{mol/L}. That is 5.01 g in 100 mL. The program that made the readings put in 0.834 mol/L.
- **Errors.** In percent: burette 0.24, pipette 0.24, vinegar 0.2, flask 0.1, sodium hydroxide 0.5. Add their squares and take the root: 0.64 percent. The scatter adds 0.12 percent, and that changes almost nothing. So the result is $5.01 \pm 0.03$ g. In @fig:sol-tool-errors you see why the small ones hardly count.
- **The label** agrees with this. It would agree with 4.95 g too, because a label with one digit says little.
- **Titration 5.** It lies 0.10 mL from the most frequent value, and the standard deviation is 0.06 mL. That is no reason to drop it. The note is a reason to look: a first pink that goes away belongs to the work, and the extra drop was right. Keep it.

::: figure fig:sol-tool-errors {fig=p2-02-tool-errors width=1}
Errors that have nothing to do with each other add as areas. The side of each square is the error in percent. The sodium hydroxide has six tenths of the last square.
:::

**What five good titres hide.** The mean scatters by 0.12 percent, and the whole uncertainty is five times larger. The largest part comes from a number on a bottle, the 0.100 mol/L of the sodium hydroxide. No sixth titration makes that better. A better bottle does, or a titration of the sodium hydroxide against a weighed acid.

## Change one thing

- Put the vinegar into the flask with no dilution. The titre would be over 200 mL, so one would take less vinegar. What does 2.50 mL do to the error of step 4?
- An apple vinegar is brown, and the pink is hard to see. How would you find the end?
- Somebody rinses the conical flask with water before the vinegar goes in, and somebody else rinses the pipette with water. Which of the two spoils the result?
