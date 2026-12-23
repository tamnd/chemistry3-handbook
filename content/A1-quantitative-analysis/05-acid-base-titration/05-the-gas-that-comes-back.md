---
title: The Gas That Comes Back
---

Somebody titrates vinegar with great care. One drop, and the flask is pink. The person writes the number down and drinks a tea in the next room. Ten minutes later the flask has no colour. Was the end point wrong?

It was right. Something came into the flask through the open mouth, and it is an acid. It is in the air of every room, and in the breath of the person, too.

## An acid from the air {#sec:abt-gas}

Carbon dioxide dissolves in water, and there it can take up two hydroxide ions, one after the other:

$$ \ce{CO2 + OH- -> HCO3-}, \qquad \ce{HCO3- + OH- -> CO3^2- + H2O} . $$ {#eq:abt-gas}

The constants of the acid are $\mathrm{p}K_{\mathrm{a}1} = 6.35$ and $\mathrm{p}K_{\mathrm{a}2} = 10.33$ [@harveyacpka2026]. So at pH 8, where phenolphthalein begins to change, nearly all of the gas has taken its first hydroxide.

How much air does it need to switch the pink off? In our flask, one drop too much means 5 µmol of $\ce{OH-}$. The air in a room holds about 400 to 1000 parts of $\ce{CO2}$ in a million. At 400, a litre of air has 17 µmol. So 0.3 L of air holds enough to use up the last drop. The first lasting pink is what counts, and "lasting" means about half a minute and not ten. @fig:abt-gas shows what the gas does.

::: figure fig:abt-gas {fig=a1-05-gas-stays-and-goes width=1}
Two flasks after the same drop. On the left, dissolved carbon dioxide waits for the next hydroxide. On the right the gas was driven out, and the hydroxide meets only the analyte.
:::

Does it matter for the result? That depends on two things: how much gas is there, and at which pH you stop.

| $\ce{CO2}$ in the full flask of 50 mL, in mol/L | Ethanoic acid, stop at pH 8.2, in mL | Error |
| --- | --- | --- |
| none | 24.99 | −0.03 % |
| $10^{-5}$, water that stood in air | 25.00 | −0.01 % |
| $10^{-4}$ | 25.04 | +0.2 % |
| $10^{-3}$, water that fizzed a minute ago | 25.49 | +2 % |

With a strong solution, water from the air does no harm. With a thin one it does. A strong acid with 0.001 mol/L, with $10^{-5}$ mol/L of the gas in the full flask, needs 25.58 mL up to pH 8.2, and without the gas it needs 25.08 mL.

And if you stop below pH 6? Then most of the gas is still a gas and no ion, and it has taken hardly any base [@harveyac92]. At pH 6 about 31 percent of it is an ion, and at pH 5 only 4 percent. For water that fizzed a minute ago, the last row of the table, this is an error of 0.15 mL at pH 6 and of 0.02 mL at pH 5. A strong acid and methyl red do not even notice the air.

So there are two ways to live with the gas. Stop at a low pH, if the cliff is high enough to allow it. Or drive the gas out: stir, wait, let a stream of clean air or nitrogen run through, or use water that was boiled and cooled. Laboratories do both.

The bottle of the titrant has the same guest. Sodium hydroxide takes carbon dioxide from the air and slowly turns into sodium carbonate. Two hydroxide ions are lost for each molecule of gas. The carbonate can still take two protons, if you titrate down to pH 4, so with methyl orange nothing is lost. But at pH 8.2 it has taken only one. The same old bottle then gives two different concentrations with two dyes. Chapter 3 told you to standardise a base in the way in which you will use it, and here is one more reason.

## A cliff that spreads out {#sec:abt-lost-gas}

Now the trouble becomes larger, because the titrant itself brings the gas. A home lab has no sodium hydroxide, because it burns skin and eyes. It is in many drain cleaners, and they stay closed. But there is washing soda, sodium carbonate, and it is a base. With the acid of a lemon it fizzes:

$$ \ce{2 C6H8O7 + 3 CO3^2- -> 2 C6H5O7^3- + 3 CO2 + 3 H2O} . $$ {#eq:abt-lemon}

For three protons of the acid, one and a half carbonate ions. The sum is easy.

::: example ex:abt-lemon-by-mass (How much washing soda for half a gram of acid?)
A cup has 0.50 g of citric acid, $\ce{C6H8O7}$, with the molar mass 192.12 g/mol. How much washing soda in crystals, $\ce{Na2CO3 . 10 H2O}$, with 286.14 g/mol, takes all three protons?

The amount of acid is $0.50/192.12 = 2.60$ mmol. It needs $1.5 \times 2.60 = 3.90$ mmol of carbonate, and this is $3.90 \times 10^{-3} \times 286.14 = 1.12$ g of crystals. If they are dissolved as 5 g in 100 g of water, it is $1.12 \times 105/5 = 23$ g of the solution.
:::

But where is the end? The colour follows the pH, and the pH now depends on how much gas has left. @fig:abt-lost-gas has the computed end for four cases. If all the gas leaves, there is a good cliff at pH 9. If only 1 mmol/L of the gas stays in the water, the cliff is a slope. Lemonade that has stopped fizzing holds much more than that.

::: figure fig:abt-lost-gas {fig=a1-05-lost-carbon-dioxide width=1}
The end of a lemon titration with washing soda, with different amounts of dissolved $\ce{CO2}$ held in the water. The first 90 percent look alike. Computed for 0.50 g of citric acid in 100 mL.
:::

Before the end, the gas does little harm, because at pH 6.5 most of it is not yet an ion. At 90 percent of the way, the four curves lie between 6.5 and 6.8. After the end they are more than four units apart. This gives an idea for the lab. Do not look for the end. Look for a place on the way that is always the same, and compare with a known acid that went to the same place.

This is a general trick, and you will see it again in this volume: *when an error cannot be removed, make it twice, and divide.*

## Two protons, two dyes {#sec:abt-two-dyes}

The gas can also be a gift. Take a solution of sodium carbonate, 25.00 mL with 0.050 mol/L, and let hydrochloric acid with 0.100 mol/L run in, slowly enough that no bubble leaves. @fig:abt-carbonate-steps shows two cliffs. The first one, at 12.5 mL and pH 8.3, is low. There each carbonate ion has one proton. The second one, at 25.0 mL and pH 4.0, belongs to the second proton.

::: figure fig:abt-carbonate-steps {fig=a1-05-two-carbonate-steps width=1}
Sodium carbonate with hydrochloric acid. Below the curve is the partner that is there. Computed with all the gas kept in the flask. If the gas is boiled out shortly before the second end, this cliff becomes much higher.
:::

The pH at the first step is nearly the mean of the two constants, $(6.35+10.33)/2 = 8.34$. The curve is not steep there. This is because the two constants are only four units apart. The next section comes back to that.

Two cliffs for one substance are a check. Two cliffs for a *mixture* are two equations, and so they can find two unknowns.

::: example ex:abt-two-dyes (What is in the old bottle?)
A bottle of sodium hydroxide stood open for a year. A sample of 25.00 mL is titrated with hydrochloric acid with 0.100 mol/L. The pink of phenolphthalein goes at 20.00 mL. Then methyl orange is added, and it changes at 25.00 mL. What is in the bottle? (The numbers are invented.)

*Up to the first change* each hydroxide takes one proton and each carbonate takes one:
$$ n(\ce{OH-}) + n(\ce{CO3^2-}) = \qty{20.00}{} \times \qty{0.100}{} = \qty{2.00}{} \text{ mmol}. $$

*From the first to the second change* only the hydrogencarbonate takes a proton, one for each carbonate that was there:
$$ n(\ce{CO3^2-}) = \qty{5.00}{} \times \qty{0.100}{} = \qty{0.50}{} \text{ mmol}. $$

So the sample had 1.50 mmol of hydroxide and 0.50 mmol of carbonate. The bottle has 0.060 mol/L and 0.020 mol/L. When it was new, it had $0.060 + 2 \times 0.020 = 0.100$ mol/L of hydroxide. Each litre has taken 0.020 mol of $\ce{CO2}$ from the room, and this is the whole gas of 1.2 cubic metres of air.
:::

@fig:abt-two-accounts shows who is counted by which dye.

::: figure fig:abt-two-accounts {fig=a1-05-two-dyes-two-answers width=1}
The two dyes as two accounts. The first dye counts one proton for each particle, the second one counts all protons that they can take.
:::

People test the water of rivers and wells in this way, with one stop near pH 8.3 and one near 4.5 [@harveyac92]. The volume to the second stop is called the *alkalinity* of the water: how much acid it can take before it turns sour. In many rivers the first volume is zero, because they have hydrogencarbonate and hardly any carbonate. Rain with acid in it does no harm to a lake with a high alkalinity. A lake on granite has little of it.

::: check chk:abt-stir-or-wait
@fig:abt-check-stir shows the pH in two open flasks against the time. One portion of base goes in at the arrow, and then the person waits.

1. In flask A the pH jumps up and comes slowly back. What came into the flask?
2. In flask B the pH jumps up a little, and then it climbs on slowly. The base was a carbonate. What left the flask?
3. A sample of water needs 0.00 mL of acid up to pH 8.3 and 12.4 mL up to pH 4.5. Which of the three is in it: $\ce{OH-}$, $\ce{CO3^2-}$, $\ce{HCO3-}$?
:::

::: figure fig:abt-check-stir {fig=a1-05-check-stir-or-wait width=1}
For the check. The two flasks and their pH against the time. A drawing, not a measurement.
:::
