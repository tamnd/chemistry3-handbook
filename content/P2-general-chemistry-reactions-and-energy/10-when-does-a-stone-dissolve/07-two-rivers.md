---
title: Two rivers and one stone
---

**A lab on paper.** You need the table below, the constants of this chapter and a calculator. A program typed the numbers from a picture of the page, as Chapter 2 says at its charge balance. No person has compared them with the page yet.

## The question

<!-- chb:allow H008 a thought experiment -->
Put a block of limestone into the Mississippi, and another one into the Amazon. Which one lasts?

Two numbers from a water analysis decide it, and the pH. You have all three. Write your guess before you start: the block in the ______ dissolves faster, because ______.

@fig:sto-three-numbers shows the way through the work. Two of the three numbers are needed twice.

::: figure fig:sto-three-numbers {fig=p2-10-three-numbers width=1}
From three measured numbers to two answers. The carbonate stands in no table, and you get it from the pH and its neighbour. The constants stand beside the steps that use them.
:::

::: lab lab:sto-rivers (Is the river full of stone?) {kind=data data=rivers-hem-1985}

The Mississippi at Luling Ferry is a mean over a year, from October 1964. The Amazon at Obidos is one sample, from 16 July 1963 [@hem1985, Table 3].

| In one litre | Mississippi | Amazon |
| --- | --- | --- |
| calcium, $\ce{Ca^2+}$ | 38 mg | 4.3 mg |
| hydrogencarbonate, $\ce{HCO3-}$ | 113 mg | 19 mg |
| pH | 7.4 | 6.5 |

The analyst did not measure carbonate, because there is too little of it. You compute it. Take 40.078 g/mol for calcium and 61.017 g/mol for hydrogencarbonate. The constants are those for 25 °C: $\mathrm{p}K_\mathrm{a1} = 6.35$, $\mathrm{p}K_\mathrm{a2} = 10.33$, $\log_{10} K_\mathrm{H} = -1.47$ and $\log_{10} K_\mathrm{sp} = -8.48$.

**Your work.**

1. **Moles.** Change the two masses of each river to mol/L.
2. **The hidden ion.** The ratio of carbonate to hydrogencarbonate is $K_\mathrm{a2}/h$. How many hydrogencarbonate ions are there for each carbonate ion? What is $[\ce{CO3^2-}]$?
3. **The stone.** Compute the saturation ratio $\Omega$ for calcite. Can the river dissolve limestone?
4. **The distance.** One step of pH changes $\Omega$ by a factor of ten. Why? At which pH would each river be full?
5. **The gas.** From the first proton and the law of the gas, $[\ce{HCO3-}] = K_\mathrm{a1} K_\mathrm{H}\,p/h$. Find the pressure $p$ of carbon dioxide that belongs to each river. Compare it with the air, $4.2 \times 10^{-4}$ bar.
6. **An open bucket.** Suppose that a bucket of each river stands open until its gas is the gas of the air. This is a sum on paper, so stay away from the river. The hydrogencarbonate stays nearly the same. What is the pH now, and what is $\Omega$?

:::

## Compare

Do your own work first.

- **Moles.** The Mississippi has $9.5 \times 10^{-4}$ of calcium and $1.85 \times 10^{-3}$ of hydrogencarbonate. The Amazon has $1.07 \times 10^{-4}$ and $3.1 \times 10^{-4}$.
- **The hidden ion.** In the Mississippi one carbonate stands beside 850 hydrogencarbonate ions, and in the Amazon beside 6,800. So $[\ce{CO3^2-}]$ is $2.2 \times 10^{-6}$ and $4.6 \times 10^{-8}$.
- **The stone.** $\Omega$ is 0.62 for the Mississippi and 0.0015 for the Amazon. Both can dissolve limestone. The first one is nearly full, the second one is nearly empty.
- **The distance.** At a fixed $[\ce{HCO3-}]$, carbonate grows as $1/h$, and so does $\Omega$. The Mississippi would be full at pH 7.6, the Amazon at pH 9.3.
- **The gas.** You get $4.9 \times 10^{-3}$ bar and $6.5 \times 10^{-3}$ bar. That is 12 times and 15 times the air. Both rivers breathe out.
- **The bucket.** The open buckets are the full dots of @fig:sto-river-saturation. The Mississippi goes to pH 8.5 and $\Omega = 7.2$, and now stone can form. The Amazon goes to pH 7.7 and $\Omega = 0.023$. It stays hungry.

::: figure fig:sto-river-saturation {fig=p2-10-river-saturation width=1}
The saturation of calcite against the pH, for the calcium and the hydrogencarbonate of each river. The open dots are the rivers as measured, the full dots the open buckets. Computed from the table of the lab [@hem1985] at 25 °C.
:::

The two lines have the same slope and never meet. The pH moves a river along its line. Calcium and hydrogencarbonate choose the line. Where do these come from? From the rock under the rain. Water that has met limestone in its valley carries both. Water that ran over other rock and through old, washed-out soil has little of either.

The Mississippi is nearly full, so each litre can take little more stone. The Amazon is nearly empty of it, and each litre can take far more. If the flow and the block are alike, we expect the block to last longer in the Mississippi. A water that is full of stone does not harm a stone.

**What this lab tells.** The size of $\Omega$ is safe for the Amazon. No error that we can think of makes 0.0015 into 1.

**What it does not tell.** For the Mississippi, 0.62 is close to 1, and there the small things count. We let the ions ignore each other. With the formula for the crowd the ratio falls to about 0.4. The river was not at 25 °C all year. The pH is a mean, and the mean of a year is not the water of any day. The table does not say either how long the bottle stood open before somebody read the pH, and you have seen what an open bucket does. So "a little below full" is as much as the numbers carry. And $\Omega$ says how much room the water has, and nothing about speed. How many years the block lasts, no line of this table tells you.

## Change one thing

- Let the pH of the Mississippi be wrong by 0.2, up and down. Between which two values does $\Omega$ lie?
- Your water company prints calcium, hydrogencarbonate (or alkalinity) and pH of your tap water. Do the lab with it. Does your kettle agree?
- Compute $\Omega$ of gypsum for the Mississippi. It has 51 mg of sulfate, $\ce{SO4^2-}$, in a litre, with 96.06 g/mol. Which of the two stones would you rather put into the river?
