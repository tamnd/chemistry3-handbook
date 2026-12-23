---
title: Does the label tell the truth?
---

**For a school or university laboratory only.** Nothing in this experiment is a danger as a substance. It needs glass with thin necks, a pipette with a filler and a good balance, and a person who can show you how to use them. This page tells you what the experiment shows, how it works, and how to treat its numbers. The working instructions and the safety plan come from your laboratory. The masses below are simulated: a program made them, and nobody weighed these portions. No person has tested this page yet.

::: lab lab:mak-standard (Does the label tell the truth?) {kind=supervised data=salt-standards}

**What it shows.** Six people each make 250 mL of sodium chloride with 1.000 mol/L. Another person checks the six flasks with a pipette and a balance. Two of the flasks have a mistake that the check can find. Two more have a mistake, and the check says nothing about it.

**The idea.** A standard solution is worth as much as the answer to the question how well it is known (@def:mak-standard-solution). Salt water is heavier than water. A pipette that gives the same volume each time gives 24.92 g of water and 25.94 g of the solution. The gram between them comes from the salt. So a second person needs no chemistry for the check, only the same pipette and the same balance, first with water and then with the solution. From measured densities [@rogers1982] the concentration near 1 mol/L is

$$ c = \qty{1.000}{mol/L} + \frac{m_\text{s}/m_\text{w} - \qty{1.0405}{}}{\qty{0.0395}{}}\ \unit{mol/L}, $$ {#eq:mak-check-by-mass}

where $m_\text{s}$ is the mass of a portion of the solution and $m_\text{w}$ the mass of a portion of water. The formula holds from 0.9 to 1.05 mol/L at 20 °C.

::: safety {ghs=GHS07}

- **The substance:** sodium chloride. Nine of ten reports to the agency for chemicals in Europe give it no hazard class, and the others say that it irritates the eyes [@pubchem2026]. For this the pictogram is the exclamation mark. If it gets into an eye, rinse at once with a lot of running water, call the emergency number or the poison centre while you rinse, and do not stop until they tell you to. Nobody tastes the solution, because the glass of a laboratory has held other things before.
- **Hazard:** thin glass. A pipette or the neck of a flask can break in the hand and cut badly. The trained person shows how the filler goes on, with the hand close to the end of the pipette. For a cut, tell the trained person at once.
- **Never by mouth.** A pipette is filled with a filler, also when there is only salt water in it (@sec:wei-pipette).
- **Wear:** safety glasses the whole time, because other people work in the same room.
- **Throw away:** the laboratory says where the solutions go. Broken glass has its own box.

:::

**The simulated masses.** The portions of one flask were taken one after the other, the first from the top.

| Flask | Salt, as in the notebook, g | First portion, g | Second portion, g |
| --- | --- | --- | --- |
| water | none | 24.914 | 24.917 |
| A | 14.61 | 25.920 | 25.926 |
| B | 14.62 | 25.930 | 25.927 |
| C | 14.61 | 25.874 | 25.947 |
| D | 14.16 | 25.893 | 25.889 |
| E | 14.61 | 25.916 | 25.920 |
| F | 14.61 | 25.915 | 25.916 |

**Your work.**

1. How much salt does each person need? Compute the concentration that each notebook promises.
2. Compute the concentration of all twelve portions with @eq:mak-check-by-mass. For $m_\text{w}$ take the mean of the two portions of water.
3. In one flask the two portions do not agree. What did this person forget? Is the mean of the two portions worth anything?
4. One flask is too weak, and its two portions agree. Look at the notebook. What has happened?
5. The pipette gives the same volume each time within about 0.006 mL. How well does the mean of two portions know the concentration?
6. After the check two people tell what went wrong at their bench. E filled the flask to 3 mm above the ring, in a neck that is 15 mm wide. F did not rinse the beaker and left 1 percent of the salt in it. Could you have seen it in the numbers?
7. How well did A make the solution, if the mass is good to 0.01 g, the flask to 0.12 mL, and the salt is pure to 0.1 percent? Compare this with the answer to question 5.

:::

## Compare

Do your own work first.

- **The plan.** $\qty{1.000}{mol/L} \times \qty{0.250}{L} \times \qty{58.44}{g/mol} = \qty{14.61}{g}$. The notebook of B promises 1.001 mol/L and that of D 0.969 mol/L. The other four promise 1.000.
- **The twelve portions**, in mol/L:

| Flask | First | Second | Mean |
| --- | --- | --- | --- |
| A | 0.995 | 1.001 | 0.998 |
| B | 1.006 | 1.002 | 1.004 |
| C | 0.949 | 1.023 | 0.986 |
| D | 0.968 | 0.964 | 0.966 |
| E | 0.991 | 0.995 | 0.993 |
| F | 0.990 | 0.991 | 0.991 |

- **C was not mixed.** The first portion came from the top and is weak, and the second one is strong. Between them lies 0.074 mol/L, and in the other flasks the two portions differ by 0.006 or less. The program had put 1.000 mol/L into this flask as a whole. But the mean of two portions is not the mean of the flask, so it is worth little. The cure costs a minute: turn the flask over ten times and take two new portions.
- **D weighed the wrong number.** The plan says 14.61 and the notebook says 14.16. Two digits have changed places. The person made the solution well and wrote down honestly what the balance showed, and the check agrees with the notebook: 0.966 against 0.969. The label was wrong, and the notebook was right. If D had written 14.61 because that was the plan, nobody would ever find out why the flask is weak.
- **How good is the check?** 0.006 mL of the solution weigh 6 mg. This changes the ratio by 0.00025, and the concentration by 0.006 mol/L for one portion. The mean of two is better by $\sqrt{2}$, but the water has the same error, and it comes in as well. So the mean is good to about 0.006 mol/L, or 0.6 percent.
- **E and F.** The slip of E makes the solution weaker by 0.2 percent, and that is far below 0.6. The slip of F is 1 percent. Its flask gives 0.991 mol/L, lower by one and a half times the error. You can have a suspicion, as in @fig:mak-lab-check, but the flask of E has nearly the same number. The check cannot tell the two apart.
- **How good is the making?** The shares are 0.07, 0.05 and 0.1 percent, and the rule of the squares gives 0.13 percent. So a careful person makes this solution four or five times better than the second person can check it.

::: figure fig:mak-lab-check {fig=f2-05-lab-standard-check width=1}
The twelve simulated portions. The open rings are the first portions and the full dots the second ones. The cross is what the notebook promises, and the band is the error of a mean of two portions.
:::

What is the check good for, if the making is better? It finds slips. A digit in the wrong place, a flask that was not mixed, the wrong bottle: none of these shows in the sum of small errors, because the sum believes that all was done as planned. The small faults of a careful hand are found in another way. You avoid them at each step, because afterwards nothing in the flask will tell you about them.

## Change one thing

- The six flasks have 0.150 mol/L in place of 1.000 mol/L. One portion now weighs only 0.16 g more than water. The slope of the density is nearly the same. How good is the check in percent? We get about 4 percent.
- Would four portions of water in place of two help? And ten portions of each solution? Which of the two would you ask for first?
- The room is at 20 °C and the solution of A comes from a cupboard at 26 °C. Water grows by 0.14 percent between the two. In which direction does this move the result, and is it more or less than the error of the pipette?
