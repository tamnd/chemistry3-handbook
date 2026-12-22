---
title: A balance that tests an ammeter
---

**For a school or university laboratory only.** The bath holds copper sulfate and sulfuric acid, and both can destroy an eye. This page tells you what the experiment shows, how it works, and how to treat its numbers. The working instructions and the safety plan come from your laboratory. The readings below are simulated: a program made them, and nobody weighed these plates.

::: lab lab:cor-copper-plates (Two plates of copper) {kind=supervised data=copper-plates}

**What it shows.** One plate gets heavier and the other gets lighter by the same mass, and this mass belongs to the charge. So a balance and a clock can test an ammeter.

**The idea.** Two clean plates of copper hang in a bath with $\ce{Cu^2+}$, as the sheet and the spoon in @fig:cor-plating-section. A steady current of a few tenths of an ampere runs for a known time. On the cathode copper comes out of the bath, and on the anode as much goes in. Both plates are weighed before and after, rinsed and dry, to 1 mg.

$$ \text{at the cathode: } \ce{Cu^2+(aq) + 2e- -> Cu(s)}, \qquad \text{at the anode: } \ce{Cu(s) -> Cu^2+(aq) + 2e-} $$

::: safety {ghs=GHS05,GHS07,GHS09}

- **Hazard:** copper sulfate. It does serious damage to the eyes and is harmful if swallowed. It is a strong poison for everything that lives in water, for a long time [@pubchem2026].
- **Hazard:** sulfuric acid. It causes severe burns of the skin and damage to the eyes [@pubchem2026]. The laboratory prepares the bath. Nobody mixes or thins the acid as a part of this experiment.
- **Hazard:** the source of the current. It gives a few volts, and the laboratory chooses it. Nothing is built from a plug in the wall.
- **Wear:** safety glasses or goggles the whole time, and the gloves and the coat that your laboratory names.
- **The bath stays open**, and the current stays small. With too much current hydrogen comes off beside the copper, so there is no flame near the bath.
- **In an eye:** rinse at once with running water, for at least 15 to 20 minutes, and take out contact lenses. Then call the poison centre [@poisoncontrol2026].
- **Throw away:** the laboratory collects the bath and the first rinsing water. Nothing with copper goes down the sink.

:::

**The simulated readings.**

| Run | Ammeter, A | Time, min | Gain of the cathode, mg | Loss of the anode, mg | Note in the book |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.200 | 10 | 39 | 39 | |
| 2 | 0.200 | 20 | 81 | 80 | |
| 3 | 0.200 | 30 | 122 | 120 | |
| 4 | 0.200 | 40 | 146 | 162 | rinsed under a strong jet, something brown in the sink tray |
| 5 | 0.300 | 20 | 122 | 122 | |

**Your work.**

1. Compute the charge of each run from the ammeter and the clock, and the copper that @eq:cor-faraday promises for it.
2. Plot the ten masses against the charge. Compare runs 3 and 5. What do they say about a small current for a long time and a larger one for a short time?
3. In which run do the two plates disagree? What does the note say, and which of the two masses do you leave out?
4. Fit a line through zero to the nine masses that are left. Its slope is $M/(zF)$. With $z = 2$ and $M = \qty{63.546}{g/mol}$, which $F$ do you get, and with which standard error?
5. Do step 4 again with all ten masses.
6. The value of $F$ is fixed (@sec:cor-coulometer). Your nine masses do not agree with it. What is wrong?

:::

## Compare

Do your own work first.

- **Charge.** The five runs have 120, 240, 360, 480 and 360 C. The law promises 40, 79, 119, 158 and 119 mg.
- **Same charge.** Runs 3 and 5 have the same charge and the same copper within 2 mg. The law knows only the product $It$.
- **Run 4.** The anode lost 162 mg and the cathode gained 146 mg. Atoms do not vanish, so 16 mg of copper must be somewhere, and the note says where to look. Leave out the gain of the cathode. The loss of the anode in the same run is still good.
- **Nine masses.** The slope is 0.3368 ± 0.0011 mg/C, and $F$ comes out as 94,300 ± 300 C/mol.
- **All ten.** Now $F$ is 96,200 ± 1,300 C/mol. This is close to the right number, and it is luck. The lost flake hides the other mistake, and only the larger error gives a sign of it.
- **What is wrong.** Your $F$ is 2 percent too low, seven standard errors away from the fixed value. Look at @fig:cor-lab-copper-line: the more charge, the more copper too much. A balance with a wrong zero cannot do this, because the zero drops out when you subtract two weighings. A balance that shows every mass 2 percent too large could do it, and these five runs cannot tell it from a bad ammeter. So first put a known mass on the balance. In our program the balance is right, and so is the time. What is left is the ammeter, which shows too little. The program had made the true current 2 percent larger than the reading. We also chose a run of the program in which the gap is wide. In 19 others the gap was between two and seven standard errors, so your own five runs may leave you in doubt.

::: figure fig:cor-lab-copper-line {fig=p2-12-lab-copper-line width=1}
The five simulated runs. Left: the copper against the charge that the ammeter gives. On this scale all is well. Right: the same masses less the promise of the law, with a scale that is ten times finer. The line is the fit to nine masses.
:::

A scatter tells you about mistakes that change from run to run. The ammeter made the same mistake each time, so the standard error of 300 C/mol knows nothing of it. You found it because you had a value from somewhere else to compare with. That is what the law of Faraday is good for in a laboratory today: it no longer looks for $F$. It tests ammeters.

## Change one thing

- Real copper baths have a mistake that our program left out. Acid and the oxygen of the air dissolve a little copper from both plates, also with no current. Which way does this move the gain and the loss? How could you see it in runs with the same charge and different times?
- A second ammeter in the same loop shows 0.204 A when the first shows 0.200 A. Which of the two is right? What can you say with the copper, and what without it?
- Suppose that silver plates hang in a silver bath, with the same current for the same time. By which factor do the masses grow, and what does this do to the error of the weighing?
