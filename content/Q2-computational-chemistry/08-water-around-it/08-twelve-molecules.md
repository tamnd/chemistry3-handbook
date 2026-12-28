---
title: Twelve molecules
---

**A lab with stored numbers.** You need squared paper and a calculator. It takes about an hour.

## The question

@sec:sur-table compared ten molecules with their measured values. Two more were kept back. Can you say *before* you see it how wrong the model will be for them?

::: lab lab:sur-ten-molecules (Ten that you know, two that you do not) {kind=data data=hydration-12}

You need the table of @sec:sur-table. All its numbers are $\Delta G_\mathrm{hyd}$ in kJ/mol, for the step from the gas into $\ce{H2O}$. The two new molecules are ethane, a gas that burns, and acetic acid, which burns the skin [@njaceticacid2016]. Here they are two rows of numbers.

**Before you start.** Put the two into the three kinds of @sec:sur-kinds. Guess a sign and a size for each error.

1. *Compute* the ten errors of SMD, computed minus measured. Do the same for the model with the electric part only.
2. *Draw* both sets on the empty graph of @fig:sur-lab-graph: across the measured value, up the error.
3. *Find* the mean error, the mean size of the error and the worst molecule, for each model.
4. *Say* for which kind the electric part by itself fails most, and in which direction.
5. *Predict.* The programs give {{ETHPCM}} (electric part only) and {{ETHSMD}} (SMD) for ethane, and {{ACIDPCM}} and {{ACIDSMD}} for acetic acid. From your graph, write down the *measured* value that you expect for each, with a range.
6. **Stop.** Do not change your ranges any more. Now read the comparison.
7. *Decide.* Your friend has a molecule with an O-H group and a ring of benzene. Which correction do you give him, and what do you say about it?

:::

::: figure fig:sur-lab-graph {fig=q2-08-lab-ten-molecules width=1}
The empty graph. The grey band is the range of 2.5 kJ/mol that the file gives as the uncertainty of most measured values.
:::

## Compare

Do your own work first.

| | Electric part only | SMD |
| --- | ---: | ---: |
{{TENSTAT}}

{{TENREAD}}

*The two new ones.* The measured values are +7.7 kJ/mol for ethane and −28.0 for acetic acid [@freesolvfile2017]. So the errors of SMD are {{TWONEW}}.

{{TWONEWREAD}}

*One warning.* Ethane and acetic acid are common molecules. The makers of SMD had 318 neutral molecules in their fit, and these two may have been among them. So this was a test of *your* prediction and not a test of SMD.
